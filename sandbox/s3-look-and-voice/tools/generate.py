#!/usr/bin/env python3
"""Render one WAV per line in lines.json, and a manifest with durations.

    uv run sandbox/s3-look-and-voice/tools/generate.py
    uv run sandbox/s3-look-and-voice/tools/generate.py --speaker AMANDA
    uv run sandbox/s3-look-and-voice/tools/generate.py --engine piper

The manifest is the game's only input: id, speaker, text, file, seconds. Nothing
in the game knows how the audio was made, so the engine — or a cloud voice — can
be swapped without touching the game.

Two engines are wired up because the first was judged and rejected on quality:

  kokoro  — the default. 24 kHz, and the voices are the good ones.
  piper   — kept because it was the cheap first pass and the models are local.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["kokoro-onnx>=0.4", "piper-tts>=1.4", "numpy"]
# ///

import argparse
import json
import os
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent


class Kokoro:
    name = "kokoro"

    def __init__(self, cfg: dict) -> None:
        from kokoro_onnx import Kokoro as Model

        home = Path(os.environ.get("KOKORO_DIR", Path.home() / ".local/share/rig/kokoro"))
        self.model = Model(str(home / "kokoro-v1.0.onnx"), str(home / "voices-v1.0.bin"))
        self.cfg = cfg

    def render(self, text: str, path: Path) -> None:
        samples, rate = self.model.create(
            text,
            voice=self.cfg["voice"],
            speed=self.cfg.get("speed", 1.0),
            lang=self.cfg.get("lang", "en-us"),
        )
        pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype(np.int16)
        with wave.open(str(path), "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(rate)
            wav.writeframes(pcm.tobytes())


class Piper:
    name = "piper"

    def __init__(self, cfg: dict) -> None:
        from piper_tts import PiperVoice

        self.voice = PiperVoice.load(cfg["model"])
        self.cfg = cfg

    def render(self, text: str, path: Path) -> None:
        from piper_tts.config import SynthesisConfig

        config = SynthesisConfig(length_scale=self.cfg.get("length_scale", 1.0))
        with wave.open(str(path), "wb") as wav:
            self.voice.synthesize_wav(text, wav, syn_config=config)


ENGINES = {"kokoro": Kokoro, "piper": Piper}


def build_engine(cfg: dict):
    engine = cfg.get("engine", "kokoro")
    if engine not in ENGINES:
        raise SystemExit(f"unknown engine {engine!r} in voices.json")
    return ENGINES[engine](cfg)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--speaker", help="only this speaker")
    parser.add_argument("--engine", help="override the engine for every speaker")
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
        loaded[key].render(line["text"], path)

        with wave.open(str(path), "rb") as wav:
            seconds = wav.getnframes() / float(wav.getframerate())

        entry = {
            "id": line["id"],
            "speaker": speaker,
            "text": line["text"],
            "file": str(path.relative_to(ROOT)),
            "seconds": round(seconds, 2),
            "engine": loaded[key].name,
        }
        manifest = [m for m in manifest if m["id"] != line["id"]] + [entry]
        manifest.sort(key=lambda m: m["id"])
        print(f"{line['id']}  {speaker:7} {seconds:5.2f}s  {line['text']}")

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
