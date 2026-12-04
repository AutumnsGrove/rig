#!/usr/bin/env python3
"""Render the suit's line through candidate treatments, so they can be judged.

    uv run sandbox/s3-look-and-voice/tools/treat.py

Produces, for every spoken line:

  audio/<id>.wav          dry, as the engine made it
  audio/<id>.norm.wav     dry, matched to the same loudness as everything else
  audio/<id>.speaker.wav  the suit only: a small driver, matched for loudness
  audio/<id>.machine.wav  the suit only: that driver inside a metal body

The first version of "in the machine" was quieter than everything else, because
a band-limit a compressor and a comb filter all take level out and nothing put
it back. Every variant is now measured and matched, so a difference in loudness
cannot be mistaken for a difference in character.

No reverb tails and no motor hum: a room is not a body, and an idle machine is
the game's ambience, not something to bake into the dialogue.
"""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# A 3" driver in a sealed chassis: nothing below ~380 Hz, nothing above ~3.4 k,
# and it is working hard, so it compresses and breaks up slightly.
SPEAKER = (
    "highpass=f=380,highpass=f=380,"
    "lowpass=f=3400,lowpass=f=3400,"
    "acompressor=threshold=-24dB:ratio=6:attack=4:release=70:makeup=2,"
    "acrusher=bits=10:mix=0.16:mode=log,"
    "alimiter=limit=0.94"
)

# Reflections inside a metal box are short, bright and close together — a few
# centimetres of air, not a room. This is a comb, not a reverb.
MACHINE = (
    "aecho=0.9:0.35:4|7|11|16:0.30|0.22|0.16|0.10,"
    "equalizer=f=1200:t=q:w=1.2:g=2"
)


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True)


def measure(path: Path) -> dict | None:
    """Integrated loudness of a file, via loudnorm's first pass."""
    result = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-",
    ])
    match = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", result.stderr, re.S)
    if not match:
        return None
    return json.loads(match[-1])


def normalise(src: Path, dst: Path) -> bool:
    """Second pass: the same file, brought to a fixed loudness."""
    m = measure(src)
    if not m or m["input_i"] in ("-inf", "inf", "nan"):
        print(f"  ! {src.name}: no measurable level, left alone")
        return False

    chain = (
        "loudnorm=I=-16:TP=-1.5:LRA=11"
        f":measured_I={m['input_i']}"
        f":measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}"
        f":measured_thresh={m['input_thresh']}"
        f":offset={m['target_offset']}"
        ":linear=true"
    )
    render(src, dst, chain)
    return True


def render(src: Path, dst: Path, chain: str) -> None:
    result = run([
        "ffmpeg", "-loglevel", "error", "-y",
        "-i", str(src),
        "-ac", "1", "-ar", "24000",
        "-af", chain,
        "-c:a", "pcm_s16le",
        str(dst),
    ])
    if result.returncode != 0:
        raise SystemExit(f"ffmpeg failed on {src.name}:\n{result.stderr}")


def main() -> None:
    manifest = json.loads((ROOT / "manifest.json").read_text())

    for line in manifest:
        src = ROOT / line["file"]
        base = src.with_suffix("")

        normalise(src, Path(f"{base}.norm.wav"))

        if line["speaker"] != "SETH":
            continue

        raw = Path(f"{base}.speaker.raw.wav")
        render(src, raw, SPEAKER)
        normalise(raw, Path(f"{base}.speaker.wav"))

        body = Path(f"{base}.machine.raw.wav")
        render(raw, body, MACHINE)
        normalise(body, Path(f"{base}.machine.wav"))

        raw.unlink(missing_ok=True)
        body.unlink(missing_ok=True)

        print(f"{line['id']}  {line['text'][:52]}")

    suit = [line for line in manifest if line["speaker"] == "SETH"]
    print(f"\n{len(manifest)} lines normalised, {len(suit)} treated three ways")


if __name__ == "__main__":
    main()
