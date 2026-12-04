#!/usr/bin/env python3
"""Render one WAV per line in lines.json, and a manifest with durations.

    uv run sandbox/s3-look-and-voice/tools/generate.py
    uv run sandbox/s3-look-and-voice/tools/generate.py --speaker AMANDA

The manifest is the game's only input: id, speaker, text, file, seconds. Nothing
in the game knows how the audio was made, so the same pipeline can be pointed at
a cloud voice later without touching the game.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["piper-tts>=1.4"]
# ///

import argparse
import json
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--speaker", help="only this speaker")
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
        speaker = line["speaker"]
        if args.speaker and speaker != args.speaker:
            continue

        voice_cfg = voices.get(speaker)
        if not voice_cfg:
            print(f"skip {line['id']} ({speaker}): no voice configured yet")
            continue

        if speaker not in loaded:
            from piper_tts import PiperVoice

            print(f"loading {speaker}: {Path(voice_cfg['model']).name}")
            loaded[speaker] = PiperVoice.load(voice_cfg["model"])

        voice = loaded[speaker]
        path = out_dir / f"{line['id']}.wav"

        from piper_tts.config import SynthesisConfig

        config = SynthesisConfig(length_scale=voice_cfg.get("length_scale", 1.0))
        with wave.open(str(path), "wb") as wav:
            voice.synthesize_wav(line["text"], wav, syn_config=config)

        with wave.open(str(path), "rb") as wav:
            seconds = wav.getnframes() / float(wav.getframerate())

        entry = {
            "id": line["id"],
            "speaker": speaker,
            "text": line["text"],
            "file": str(path.relative_to(ROOT)),
            "seconds": round(seconds, 2),
        }
        manifest = [m for m in manifest if m["id"] != line["id"]] + [entry]
        manifest.sort(key=lambda m: m["id"])
        print(f"{line['id']}  {speaker:7} {seconds:5.2f}s  {line['text']}")

    manifest_path.write_text(json.dumps(manifest, indent="\t") + "\n")
    print(f"\n{len(manifest)} lines in {manifest_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
