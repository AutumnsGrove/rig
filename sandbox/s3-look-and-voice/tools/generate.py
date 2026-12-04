#!/usr/bin/env python3
"""Render one WAV per line in lines.json, and a manifest with durations.

    uv run sandbox/s3-look-and-voice/tools/generate.py
    uv run sandbox/s3-look-and-voice/tools/generate.py --speaker AMANDA
    uv run sandbox/s3-look-and-voice/tools/generate.py --engine piper

The manifest is the game's only input: id, speaker, text, file, seconds. Nothing
in the game knows how the audio was made, so the engine — or a cloud voice — can
be swapped without touching it.

**Punctuation becomes time.** A text-to-speech model reads a whole line in one
breath, so a full stop inside a long turn goes by almost unmarked; a person
stops, breathes and starts again. Every line is therefore cut at sentence
endings, synthesised a sentence at a time, and reassembled with real silence
between the sentences. That is the same trick the Piper server in `her-go` uses
(`clean_for_tts` + `split_punctuation`), ported here because it is the part that
made sentences land.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["kokoro-onnx>=0.4", "piper-tts>=1.4", "numpy"]
# ///

import argparse
import json
import os
import re
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent

# How long a reader stops for a full stop. Not a musical value — it is tuned
# against 24 kHz Kokoro, where a period inside a long line otherwise vanishes.
SENTENCE_PAUSE_MS = 170

# Punctuation that ends a thought, and what a human does after it.
_SENTENCE_END = re.compile(r"(?<=[.!?;])\s+")


def clean_for_tts(text: str) -> str:
    """Characters a speech model handles badly, rewritten as ones it handles."""
    text = re.sub(r"\s*[—–]\s*", "; ", text)      # dashes are breath pauses
    text = re.sub(r"\s*--+\s*", "; ", text)
    text = re.sub(r"\s+-\s+", "; ", text)
    text = re.sub(r"\.{2,}", ".", text)          # ellipsis muddles the pause
    text = re.sub(r"\bhuh\b", "hmm", text, flags=re.IGNORECASE)
    return text.strip()


def fragments(text: str) -> list[str]:
    """The line, cut where a person would stop."""
    parts = [part.strip() for part in _SENTENCE_END.split(clean_for_tts(text))]
    return [part for part in parts if part]


def silence(ms: int, rate: int) -> np.ndarray:
    return np.zeros(int(rate * ms / 1000), dtype=np.float32)


def write_wav(path: Path, samples: np.ndarray, rate: int) -> None:
    pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(pcm.tobytes())


class Kokoro:
    name = "kokoro"

    def __init__(self, cfg: dict) -> None:
        from kokoro_onnx import Kokoro as Model

        home = Path(os.environ.get("KOKORO_DIR", Path.home() / ".local/share/rig/kokoro"))
        self.model = Model(str(home / "kokoro-v1.0.onnx"), str(home / "voices-v1.0.bin"))
        self.cfg = cfg

    def say(self, text: str) -> tuple[np.ndarray, int]:
        samples, rate = self.model.create(
            text,
            voice=self.cfg["voice"],
            speed=self.cfg.get("speed", 1.0),
            lang=self.cfg.get("lang", "en-us"),
        )
        return np.asarray(samples, dtype=np.float32), rate


class Piper:
    name = "piper"

    def __init__(self, cfg: dict) -> None:
        from piper_tts import PiperVoice

        self.voice = PiperVoice.load(cfg["model"])
        self.cfg = cfg

    def say(self, text: str) -> tuple[np.ndarray, int]:
        from piper_tts.config import SynthesisConfig

        config = SynthesisConfig(length_scale=self.cfg.get("length_scale", 1.0))
        pieces: list[np.ndarray] = []
        rate = 22050

        for chunk in self.voice.synthesize(text, syn_config=config):
            audio = getattr(chunk, "audio_float_array", None)
            if audio is None:                      # older piper: (samples, rate)
                audio, rate = chunk
            else:
                rate = getattr(chunk, "sample_rate", rate)
            pieces.append(np.asarray(audio, dtype=np.float32))

        return (np.concatenate(pieces) if pieces else np.zeros(1, np.float32)), rate


ENGINES = {"kokoro": Kokoro, "piper": Piper}


def render(engine, text: str, path: Path, pause_ms: int) -> None:
    """Sentence by sentence, with silence where the sentences end."""
    parts = fragments(text)
    audio: list[np.ndarray] = []
    rate = 24000

    for i, part in enumerate(parts):
        samples, rate = engine.say(part)
        audio.append(samples)
        if i < len(parts) - 1:
            audio.append(silence(pause_ms, rate))

    write_wav(path, np.concatenate(audio), rate)


def build_engine(cfg: dict):
    name = cfg.get("engine", "kokoro")
    if name not in ENGINES:
        raise SystemExit(f"unknown engine {name!r} in voices.json")
    return ENGINES[name](cfg)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--speaker", help="only this speaker")
    parser.add_argument("--engine", help="override the engine for every speaker")
    parser.add_argument("--sentence-pause", type=int, default=SENTENCE_PAUSE_MS,
                        help="milliseconds of silence after a full stop")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    voices = json.loads((ROOT / "voices.json").read_text())
    lines = json.loads((ROOT / "lines.json").read_text())["lines"]

    out_dir = Path(args.out) if args.out else ROOT / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)

    manifest_path = ROOT / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else []

    loaded: dict[str, object] = {}

    for line in lines:
        # Stage directions are part of the script and not part of the audio.
        if "speaker" not in line:
            continue

        speaker = line["speaker"]
        if args.speaker and speaker != args.speaker:
            continue

        cfg = voices.get(speaker)
        if not cfg:
            print(f"skip {line['id']} ({speaker}): no voice configured")
            continue
        if args.engine:
            cfg = {**cfg, "engine": args.engine}

        key = f"{speaker}:{cfg.get('engine', 'kokoro')}:{args.engine or ''}"
        if key not in loaded:
            engine = build_engine(cfg)
            print(f"loading {speaker} via {engine.name}: {cfg.get('voice') or Path(cfg['model']).name}")
            loaded[key] = engine

        path = out_dir / f"{line['id']}.wav"
        render(loaded[key], line["text"], path, args.sentence_pause)

        with wave.open(str(path), "rb") as wav:
            seconds = wav.getnframes() / float(wav.getframerate())

        entry = {
            "id": line["id"],
            "speaker": speaker,
            "text": line["text"],
            "file": str(path.relative_to(ROOT)),
            "seconds": round(seconds, 2),
            "engine": loaded[key].name,
            "sentences": len(fragments(line["text"])),
        }
        manifest = [m for m in manifest if m["id"] != line["id"]] + [entry]
        print(f"{line['id']}  {speaker:7} {seconds:5.2f}s  {entry['sentences']}s  {line['text'][:60]}")

    # The manifest describes the scene that exists now: entries for lines that
    # have been cut, or whose audio is gone, would be lies the game would play.
    wanted = {line["id"] for line in lines if "speaker" in line}
    manifest = [
        m for m in manifest
        if m["id"] in wanted and (ROOT / m["file"]).exists()
    ]
    manifest.sort(key=lambda m: m["id"])

    manifest_path.write_text(json.dumps(manifest, indent="\t") + "\n")
    print(f"\n{len(manifest)} lines in {manifest_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
