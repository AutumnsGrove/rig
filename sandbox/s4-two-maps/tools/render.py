#!/usr/bin/env python3
"""Render this sandbox's lines with the S3 voice pipeline, then treat them.

    uv run sandbox/s4-two-maps/tools/render.py

The pipeline itself lives in `sandbox/s3-look-and-voice/tools/` and is the
thing she already judged good; this wrapper only points it at S4's directory.
Nothing is duplicated from it, so a fix there arrives here.

Output, all gitignored because it is generated:

  audio/<id>.wav          dry, as the engine made it
  audio/<id>.norm.wav     dry, matched for loudness
  audio/<id>.machine.wav  the suit, in the machine (D81)
  manifest.json           id, speaker, text, file, seconds — the game's input
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["kokoro-onnx>=0.4", "piper-tts>=1.4", "numpy"]
# ///

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve()
PROJECT = HERE.parent.parent
TOOLS = HERE.parent.parent.parent / "s3-look-and-voice" / "tools"


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    generate = load("s3_generate", TOOLS / "generate.py")
    generate.ROOT = PROJECT
    generate.main()

    treat = load("s3_treat", TOOLS / "treat.py")
    treat.ROOT = PROJECT
    treat.main()


if __name__ == "__main__":
    main()
