#!/usr/bin/env python3
"""Cast Amanda: the same three lines, in four Kokoro voices, on one page.

    uv run sandbox/s3-look-and-voice/tools/cast.py
    open sandbox/s3-look-and-voice/cast.html

The current voice is British and low-quality; the brief is American and better.
Every candidate is rendered through the same sentence-pause pipeline as the
scene, so the comparison is fair.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["kokoro-onnx>=0.4", "numpy"]
# ///
import base64
import html
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from generate import fragments, silence, write_wav  # noqa: E402

VOICES = [
    ("af_heart", "American female, Kokoro's flagship"),
    ("af_bella", "American female, warmer, slightly huskier"),
    ("af_nicole", "American female, soft and low"),
    ("af_sarah", "American female, lighter, quicker"),
]

LINES = [
    ("plain", "That's more than I thought you'd have. I thought you'd say anything was fine."),
    ("long", "I was born on a small ship, a ship of strays, kids and old people, and a captain nobody ever hired. One year it wasn't worth keeping, so they broke it. I watched them do it. I stood on a dock and watched them take a ship apart that I'd lived in since I was born, and it took four days, and it was the least dramatic thing I've ever seen."),
    ("question", "Is it bad? Is it something that changes what we're doing here?"),
]


def uri(path: Path) -> str:
    out = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", "24000",
         "-c:a", "libmp3lame", "-b:a", "64k", "-f", "mp3", "-"],
        capture_output=True, check=True).stdout
    return "data:audio/mpeg;base64," + base64.b64encode(out).decode()


def main() -> None:
    from kokoro_onnx import Kokoro

    home = Path(os.environ.get("KOKORO_DIR", Path.home() / ".local/share/rig/kokoro"))
    model = Kokoro(str(home / "kokoro-v1.0.onnx"), str(home / "voices-v1.0.bin"))
    out = ROOT / "cast"
    out.mkdir(exist_ok=True)

    rows = []
    for voice, note in VOICES:
        cells = []
        for name, text in LINES:
            path = out / f"{voice}-{name}.wav"
            parts = fragments(text)
            audio, rate = [], 24000
            for i, part in enumerate(parts):
                samples, rate = model.create(part, voice=voice, speed=1.0, lang="en-us")
                audio.append(np.asarray(samples, dtype=np.float32))
                if i < len(parts) - 1:
                    audio.append(silence(170, rate))
            write_wav(path, np.concatenate(audio), rate)
            with wave.open(str(path), "rb") as wav:
                secs = wav.getnframes() / float(wav.getframerate())
            cells.append(
                f'<td><button onclick="play(this)" data-src="{uri(path)}">{name} · {secs:.2f}s</button></td>'
            )
        rows.append(
            f'<tr><th><span class="v">{voice}</span><span class="n">{html.escape(note)}</span></th>{"".join(cells)}</tr>'
        )

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Casting Amanda</title>
<style>
  body {{ background:#10131a; color:#d6dbe4; font:15px/1.6 ui-sans-serif,-apple-system,sans-serif; margin:0; padding:40px 24px; }}
  main {{ max-width:900px; margin:0 auto; }}
  h1 {{ font-size:19px; font-weight:600; margin:0 0 6px; }}
  .sub {{ color:#7b8496; font-size:13px; margin-bottom:26px; }}
  table {{ border-collapse:collapse; width:100%; }}
  th,td {{ text-align:left; padding:12px 10px; border-top:1px solid #262c38; vertical-align:middle; }}
  th {{ width:250px; font-weight:400; }}
  .v {{ display:block; color:#d9a35e; font-size:13.5px; }}
  .n {{ display:block; color:#7b8496; font-size:12px; }}
  button {{ font:inherit; font-size:12.5px; color:#d6dbe4; background:#171b24; border:1px solid #262c38;
            border-radius:7px; padding:6px 11px; cursor:pointer; }}
  button:hover {{ border-color:#3b4557; }}
  button.on {{ background:#d9a35e; border-color:#d9a35e; color:#1a1409; }}
  footer {{ margin-top:26px; color:#7b8496; font-size:12.5px; }}
</style></head><body><main>
<h1>Casting Amanda</h1>
<div class="sub">Three lines from the woods scene, in four voices. Same pipeline, same sentence pauses.
The current voice is <code>bf_lily</code>, British and low-quality — none of these are that.</div>
<table>
{chr(10).join(rows)}
</table>
<footer>Lines: a plain reply, the long ship paragraph, and a question. Judge the middle one first.</footer>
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
    (ROOT / "cast.html").write_text(page)
    print(f"{ROOT / 'cast.html'}  ({(ROOT / 'cast.html').stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
