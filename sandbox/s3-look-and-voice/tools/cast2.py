#!/usr/bin/env python3
"""Casting Amanda, round two: the rest of the voice set, and a tone pass.

    uv run sandbox/s3-look-and-voice/tools/cast2.py
    open sandbox/s3-look-and-voice/cast2.html

The first four were judged "bright", and nearly identical to each other. This
page tests whether that is the voice or the set: seven more voices, then three
tone treatments on the least bright of them, since warmth may be manufactured
more cheaply than found.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["kokoro-onnx>=0.4", "numpy"]
# ///
import base64
import html
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from generate import fragments, silence, write_wav  # noqa: E402

LINES = [
    ("long", "I was born on a small ship, a ship of strays, kids and old people, and a captain nobody ever hired. One year it wasn't worth keeping, so they broke it. I watched them do it. I stood on a dock and watched them take a ship apart that I'd lived in since I was born, and it took four days, and it was the least dramatic thing I've ever seen."),
    ("question", "Is it bad? Is it something that changes what we're doing here?"),
]

REST = ["af_alloy", "af_aoede", "af_jessica", "af_kore", "af_nova", "af_river", "af_sky"]

WARM = "bass=g=3.5:f=170:w=0.7,treble=g=-4.5:f=4600:w=0.6,acompressor=threshold=-20dB:ratio=3:attack=8:release=120"
WARM_ROOM = WARM + ",aecho=0.85:0.3:13|21|34:0.16|0.11|0.07"

TONES = [
    ("af_river · slow + warm", "af_river", 0.92, WARM),
    ("af_heart · slow + warm", "af_heart", 0.92, WARM),
    ("af_river · slow + warm + room", "af_river", 0.92, WARM_ROOM),
]


def mp3_uri(path: Path) -> str:
    out = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", "24000",
         "-c:a", "libmp3lame", "-b:a", "64k", "-f", "mp3", "-"],
        capture_output=True, check=True).stdout
    return "data:audio/mpeg;base64," + base64.b64encode(out).decode()


def treat(src: Path, dst: Path, chain: str) -> None:
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-af", chain, str(dst)],
        check=True)


def main() -> None:
    from kokoro_onnx import Kokoro

    home = Path(os.environ.get("KOKORO_DIR", Path.home() / ".local/share/rig/kokoro"))
    model = Kokoro(str(home / "kokoro-v1.0.onnx"), str(home / "voices-v1.0.bin"))
    out = ROOT / "cast2"
    out.mkdir(exist_ok=True)

    def synth(voice: str, speed: float, text: str, path: Path) -> float:
        parts = fragments(text)
        audio: list[np.ndarray] = []
        rate = 24000
        for i, part in enumerate(parts):
            samples, rate = model.create(part, voice=voice, speed=speed, lang="en-us")
            audio.append(np.asarray(samples, dtype=np.float32))
            if i < len(parts) - 1:
                audio.append(silence(170, rate))
        write_wav(path, np.concatenate(audio), rate)
        with wave.open(str(path), "rb") as wav:
            return wav.getnframes() / float(wav.getframerate())

    def row(label: str, note: str, voice: str, speed: float, chain: str | None) -> str:
        cells = []
        for name, text in LINES:
            raw = out / f"{voice}-{name}-raw.wav"
            secs = synth(voice, speed, text, raw)
            final = raw
            if chain:
                final = out / f"{voice}-{name}.wav"
                treat(raw, final, chain)
                raw.unlink(missing_ok=True)
            cells.append(
                f'<td><button onclick="play(this)" data-src="{mp3_uri(final)}">{name} · {secs:.1f}s</button></td>'
            )
        return f'<tr><th><span class="v">{html.escape(label)}</span><span class="n">{html.escape(note)}</span></th>{"".join(cells)}</tr>'

    rows = [row(v, "untouched", v, 1.0, None) for v in REST]
    tone_rows = [row(label, "same voice, darker and slower", label.split(" · ")[0], speed, chain)
                 for label, label_voice, speed, chain in TONES]

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Casting Amanda, round two</title>
<style>
  body {{ background:#10131a; color:#d6dbe4; font:15px/1.6 ui-sans-serif,-apple-system,sans-serif; margin:0; padding:40px 24px; }}
  main {{ max-width:920px; margin:0 auto; }}
  h1 {{ font-size:19px; font-weight:600; margin:0 0 4px; }}
  h2 {{ font-size:13px; letter-spacing:.09em; text-transform:uppercase; color:#8fb3c9; font-weight:500;
        margin:32px 0 2px; }}
  .sub {{ color:#7b8496; font-size:13px; margin:0 0 8px; }}
  table {{ border-collapse:collapse; width:100%; }}
  th,td {{ text-align:left; padding:11px 8px; border-top:1px solid #262c38; vertical-align:middle; }}
  th {{ width:290px; font-weight:400; }}
  .v {{ display:block; color:#d9a35e; font-size:13.5px; }}
  .n {{ display:block; color:#7b8496; font-size:12px; }}
  button {{ font:inherit; font-size:12.5px; color:#d6dbe4; background:#171b24; border:1px solid #262c38;
            border-radius:7px; padding:6px 11px; cursor:pointer; }}
  button:hover {{ border-color:#3b4557; }}
  button.on {{ background:#d9a35e; border-color:#d9a35e; color:#1a1409; }}
  footer {{ margin-top:30px; color:#7b8496; font-size:12.5px; }}
</style></head><body><main>
<h1>Casting Amanda, round two</h1>
<div class="sub">The long ship paragraph is the test line. Everything here goes through the same sentence pauses.</div>

<h2>The rest of the set</h2>
<div class="sub">Seven American female voices, untouched, so the comparison to round one is honest.</div>
<table>{''.join(rows)}</table>

<h2>A tone pass</h2>
<div class="sub">The same voice with the low end lifted, the top softened, and the read slowed. If this works,
warmth is a mix decision rather than a casting one.</div>
<table>{''.join(tone_rows)}</table>

<footer>If none of these land, the next step is a different engine rather than more Kokoro voices.</footer>
<script>
  const a = new Audio();
  function play(btn) {{
    document.querySelectorAll("button").forEach(b => b.classList.remove("on"));
    btn.classList.add("on");
    a.src = btn.dataset.src;
    a.play();
  }}
</script>
</main></body></html>
"""
    (ROOT / "cast2.html").write_text(page)
    print(f"{ROOT / 'cast2.html'}  ({(ROOT / 'cast2.html').stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
