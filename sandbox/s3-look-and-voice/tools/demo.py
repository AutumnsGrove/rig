#!/usr/bin/env python3
"""Build a self-contained listening page for the scene in lines.json.

    uv run sandbox/s3-look-and-voice/tools/demo.py
    open sandbox/s3-look-and-voice/demo.html

One HTML file, audio inlined, so it opens from disk with no server and no
command line: the script laid out as a script, each line playable where it sits,
stage directions in place, and the silences actually timed.
"""

import base64
import html
import json
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as wav:
        return wav.getnframes() / float(wav.getframerate())


def audio_uri(path: Path, cache: dict) -> str:
    """MP3 rather than WAV: same speech, a tenth of the page."""
    if path in cache:
        return cache[path]

    result = subprocess.run(
        [
            "ffmpeg", "-loglevel", "error", "-i", str(path),
            "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "64k",
            "-f", "mp3", "-",
        ],
        capture_output=True,
    )
    if result.returncode != 0:
        raise SystemExit(f"ffmpeg could not encode {path.name}:\n{result.stderr.decode()}")

    uri = "data:audio/mpeg;base64," + base64.b64encode(result.stdout).decode()
    cache[path] = uri
    return uri


def main() -> None:
    data = json.loads((ROOT / "lines.json").read_text())
    scene = data.get("scene", {})
    lines = data["lines"]
    manifest = {m["id"]: m for m in json.loads((ROOT / "manifest.json").read_text())}

    cache: dict = {}
    rows = []
    spoken = 0
    total = 0.0

    for line in lines:
        if "beat" in line:
            rows.append(f'      <div class="beat">{html.escape(line["beat"])}</div>')
            continue

        entry = manifest.get(line["id"])
        if not entry:
            continue

        base = ROOT / entry["file"]
        base = base.with_suffix("")

        def variant(suffix: str) -> str:
            path = Path(f"{base}.{suffix}.wav")
            return audio_uri(path, cache) if path.exists() else ""

        plain = Path(f"{base}.norm.wav")
        if not plain.exists():
            plain = ROOT / entry["file"]

        length = seconds(plain)
        total += length
        spoken += 1

        speaker = line["speaker"]
        cls = "amanda" if speaker == "AMANDA" else "seth"
        pause = line.get("pause", 0.35)

        rows.append(
            f"""      <div class="line {cls}" data-id="{line['id']}" data-pause="{pause}"
           data-plain="{audio_uri(plain, cache)}" data-speaker="{variant('speaker')}"
           data-machine="{variant('machine')}">
        <div class="who">{html.escape(speaker)}</div>
        <div class="said">{html.escape(line['text'])}</div>
        <div class="control">
          <button class="play" aria-label="play this line">play</button>
          <span class="dur">{length:.2f}s</span>
        </div>
      </div>"""
        )

    title = html.escape(scene.get("title", "voice test"))
    subtitle = html.escape(scene.get("subtitle", ""))
    source = scene.get("source")

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — voice test</title>
<style>
  :root {{
    --night: #10131a; --panel: #171b24; --edge: #262c38;
    --ink: #d6dbe4; --dim: #7b8496; --warm: #d9a35e; --steel: #8fb3c9;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--night); color: var(--ink);
    font: 15px/1.6 ui-sans-serif, -apple-system, "Segoe UI", sans-serif;
  }}
  main {{ max-width: 780px; margin: 0 auto; padding: 44px 24px 120px; }}
  header {{ border-bottom: 1px solid var(--edge); padding-bottom: 18px; }}
  h1 {{ font-size: 20px; font-weight: 600; margin: 0 0 6px; letter-spacing: .01em; }}
  .sub {{ color: var(--dim); font-size: 13.5px; }}
  .bar {{
    position: sticky; top: 0; z-index: 3; display: flex; gap: 12px; align-items: center;
    background: linear-gradient(var(--night) 80%, transparent); padding: 14px 0 16px;
  }}
  button {{
    font: inherit; color: var(--ink); background: var(--panel);
    border: 1px solid var(--edge); border-radius: 7px; padding: 7px 13px; cursor: pointer;
  }}
  button:hover {{ border-color: #3b4557; }}
  button.primary {{ background: var(--warm); border-color: var(--warm); color: #1a1409; font-weight: 600; }}
  .toggle {{ display: flex; }}
  .toggle button {{ border-radius: 0; padding: 6px 11px; font-size: 13px; }}
  .toggle button:first-child {{ border-radius: 7px 0 0 7px; }}
  .toggle button:last-child {{ border-radius: 0 7px 7px 0; border-left: none; }}
  .toggle button.on {{ background: #2b3342; border-color: #3b4557; }}
  .meta {{ margin-left: auto; color: var(--dim); font-size: 12.5px; }}
  .note {{
    display: flex; gap: 18px; align-items: center; justify-content: space-between;
    background: var(--panel); border: 1px solid var(--edge); border-radius: 9px;
    padding: 12px 15px; margin: 4px 0 22px; color: var(--dim); font-size: 12.5px;
  }}
  .note .label {{
    display: block; color: var(--ink); font-size: 11.5px; letter-spacing: .08em;
    text-transform: uppercase; margin-bottom: 3px;
  }}
  .note strong {{ color: var(--ink); font-weight: 600; }}
  .line {{
    display: grid; grid-template-columns: 84px 1fr 128px; gap: 14px; align-items: baseline;
    padding: 11px 12px; border-radius: 9px; border: 1px solid transparent;
  }}
  .line.playing {{ background: var(--panel); border-color: var(--edge); }}
  .who {{ font-size: 11px; letter-spacing: .09em; color: var(--dim); }}
  .amanda .who {{ color: var(--warm); }}
  .seth .who {{ color: var(--steel); }}
  .said {{ font-size: 16px; }}
  .seth .said {{ font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 14.5px; color: #c3d3dd; }}
  .control {{ display: flex; align-items: center; gap: 9px; justify-content: flex-end; }}
  .dur {{ color: var(--dim); font-size: 11.5px; font-variant-numeric: tabular-nums; }}
  .play {{ padding: 3px 9px; font-size: 11.5px; }}
  .beat {{
    color: #6a7488; font-style: italic; font-size: 13.5px;
    padding: 4px 12px 4px 98px; margin: 2px 0;
  }}
  .beat::before {{ content: "("; }}
  .beat::after {{ content: ")"; }}
  footer {{ margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--edge); color: var(--dim); font-size: 12.5px; }}
  @media (max-width: 640px) {{
    .line {{ grid-template-columns: 1fr; gap: 5px; }}
    .control {{ justify-content: flex-start; }}
    .beat {{ padding-left: 12px; }}
  }}
</style>
</head>
<body>
<main>
  <header>
    <h1>{title}</h1>
    <div class="sub">{subtitle}</div>
  </header>

  <div class="bar">
    <button class="primary" id="all">Play the scene</button>
    <div class="meta">{spoken} lines · {total:.0f}s{f" · from {html.escape(source)}" if source else ""}</div>
  </div>

  <div class="note">
    <div>
      <span class="label">Seth's voice, three ways</span>
      <strong>Dry</strong> as the model made it · <strong>Small speaker</strong> what a 3&Prime; driver in a chassis can
      reproduce · <strong>In the machine</strong> the same, plus the short bright reflections of a metal body.
      All three are matched to the same loudness, so a difference you hear is character, not volume.
    </div>
    <div class="toggle" id="suit">
      <button data-mode="plain" class="on">dry</button>
      <button data-mode="speaker">speaker</button>
      <button data-mode="machine">machine</button>
    </div>
  </div>

  <div id="script">
{chr(10).join(rows)}
  </div>

  <footer>
    Generated by <code>tools/demo.py</code> from <code>lines.json</code>. Pauses are the script's own.
    Space plays or stops the scene.
  </footer>
</main>

<script>
  const mode = {{ value: "plain" }};
  let current = null;
  let playing = false;
  const audio = new Audio();

  const lines = () => [...document.querySelectorAll(".line")];
  const srcFor = (el) => el.dataset[mode.value] || el.dataset.plain;

  lines().forEach((el) => el.querySelector(".play").addEventListener("click", () => {{
    stop();
    play(el);
  }}));

  document.querySelectorAll("#suit button").forEach((b) => {{
    b.addEventListener("click", () => {{
      mode.value = b.dataset.mode;
      document.querySelectorAll("#suit button").forEach((x) => x.classList.toggle("on", x === b));
      if (current) {{
        const at = audio.currentTime;
        audio.src = srcFor(current);
        audio.currentTime = at;
        if (playing) audio.play();
      }}
    }});
  }});

  function play(el) {{
    current = el;
    el.classList.add("playing");
    el.scrollIntoView({{ block: "nearest", behavior: "smooth" }});
    audio.src = srcFor(el);
    audio.play();
    playing = true;
    audio.onended = () => setTimeout(next, (parseFloat(el.dataset.pause) || 0.35) * 1000);
  }}

  function stop() {{
    playing = false;
    audio.pause();
    audio.onended = null;
    if (current) current.classList.remove("playing");
    current = null;
  }}

  function next() {{
    if (!playing) return;
    const all = lines();
    const i = all.indexOf(current);
    current.classList.remove("playing");
    if (i === -1 || i + 1 >= all.length) {{ stop(); return; }}
    play(all[i + 1]);
  }}

  document.getElementById("all").addEventListener("click", () => {{
    if (playing) {{ stop(); return; }}
    const first = lines()[0];
    if (first) play(first);
  }});

  window.addEventListener("keydown", (e) => {{
    if (e.code === "Space" && e.target.tagName !== "BUTTON") {{
      e.preventDefault();
      document.getElementById("all").click();
    }}
  }});
</script>
</body>
</html>
"""

    out = ROOT / "demo.html"
    out.write_text(page)
    print(f"{out.relative_to(ROOT.parent.parent)}  ({out.stat().st_size / 1024 / 1024:.1f} MB, {spoken} lines, {total:.0f}s)")


if __name__ == "__main__":
    main()
