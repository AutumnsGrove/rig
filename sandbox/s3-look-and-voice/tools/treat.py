#!/usr/bin/env python3
"""Render the suit's line through candidate treatments, so they can be judged.

    uv run sandbox/s3-look-and-voice/tools/treat.py

Produces, for every line spoken by the suit:

  audio/<id>.wav          dry, as the engine made it
  audio/<id>.speaker.wav  a small driver: narrow band, compressed, a little grit
  audio/<id>.machine.wav  the same, plus the short reflections of a metal body

No reverb tails and no motor hum: a room is not a body, and an idle machine is
the game's ambience, not something to bake into the dialogue.
"""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# A 3" driver in a sealed chassis: nothing below ~380 Hz, nothing above ~3.4 k,
# and it is working hard, so it compresses and breaks up slightly.
SPEAKER = (
    "highpass=f=380,highpass=f=380,"
    "lowpass=f=3400,lowpass=f=3400,"
    "acompressor=threshold=-24dB:ratio=6:attack=4:release=70:makeup=2,"
    "acrusher=bits=10:mix=0.16:mode=log:mix=0.16,"
    "alimiter=limit=0.94,volume=1.2"
)

# Reflections inside a metal box are short, bright and close together — a few
# centimetres of air, not a room. This is a comb, not a reverb.
MACHINE = (
    "aecho=0.9:0.35:4|7|11|16:0.30|0.22|0.16|0.10,"
    "equalizer=f=1200:t=q:w=1.2:g=2"
)


def render(src: Path, dst: Path, chain: str) -> None:
    subprocess.run(
        [
            "ffmpeg", "-loglevel", "error", "-y",
            "-i", str(src),
            "-ac", "1", "-ar", "24000",
            "-af", chain,
            "-c:a", "pcm_s16le",
            str(dst),
        ],
        check=True,
    )


def main() -> None:
    manifest = json.loads((ROOT / "manifest.json").read_text())
    suit = [line for line in manifest if line["speaker"] == "SETH"]

    for line in suit:
        src = ROOT / line["file"]
        base = src.with_suffix("")

        speaker = Path(f"{base}.speaker.wav")
        machine = Path(f"{base}.machine.wav")

        render(src, speaker, SPEAKER)
        render(speaker, machine, MACHINE)

        print(f"{line['id']}  speaker {speaker.stat().st_size // 1024} KB   machine {machine.stat().st_size // 1024} KB")

    print(f"\n{len(suit)} suit lines treated")


if __name__ == "__main__":
    main()
