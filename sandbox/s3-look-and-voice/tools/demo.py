#!/usr/bin/env python3
"""Build a self-contained listening page from the rendered lines.

    uv run sandbox/s3-look-and-voice/tools/demo.py
    open sandbox/s3-look-and-voice/demo.html

One HTML file with the audio embedded as data URIs, so it opens from disk with
no server and no command line: the script you can read, each line playable where
it sits, and a switch to hear the suit dry or in the machine.
"""

import base64
import html
import json
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def duration(path: Path) -> float:
    with wave.open(str(path), "rb") as wav:
        return wav.getnframes() / float(wav.getframerate())


def data_uri(path: Path) -> str:
    return "data:audio/wav;base64," + base64.b64encode(path.read_bytes()).decode()


def main() -> None:
    lines = json.loads((ROOT / "lines.json").read_text())["lines"]
    manifest = {m["id"]: m for m in json.loads((ROOT / "manifest.json").read_text())}

    rows = []
    total = 0.0
    for line in lines:
        entry = manifest[line["id"]]
        plain = ROOT / entry["file"]
        seconds = entry["seconds"]
        total += seconds

        speaker = line["speaker"]

        def variant(suffix: str) -> str:
            path = ROOT / "audio" / f"{line['id']}.{suffix}.wav"
            return data_uri(path) if path.exists() else ""

        cls = "amanda" if speaker == "AMANDA" else "seth"

        rows.append(
            f"""      <div class="line {cls}" data-id="{line['id']}" data-seconds="{seconds}"
           data-plain="{data_uri(plain)}" data-speaker="{variant('speaker')}"
           data-machine="{variant('machine')}">
        <div class="who">{html.escape(speaker)}</div>
        <div class="said">{html.escape(line['text'])}</div>
        <div class="control">
          <button class="play" aria-label="play this line">play</button>
          <span class="dur">{seconds:.2f}s</span>
        </div>
      </div>"""
        )

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>S3 — the shed</title>
<style>
  :root {{
    --night: #10131a;
    --panel: #171b24;
    --edge: #262c38;
    --ink: #d6dbe4;
    --dim: #7b8496;
    --warm: #d9a35e;
    --steel: #8fb3c9;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--night);
    color: var(--ink);
    font: 15px/1.55 ui-sans-serif, -apple-system, "Segoe UI", sans-serif;
  }}
  main {{ max-width: 760px; margin: 0 auto; padding: 48px 24px 96px; }}
  header {{ border-bottom: 1px solid var(--edge); padding-bottom: 20px; margin-bottom: 8px; }}
  h1 {{ font-size: 19px; font-weight: 600; letter-spacing: .01em; margin: 0 0 6px; }}
  .sub {{ color: var(--dim); font-size: 13px; }}
  .bar {{
    position: sticky; top: 0; z-index: 2;
    display: flex; gap: 12px; align-items: center; flex-wrap: wrap;
    background: linear-gradient(var(--night) 78%, transparent);
    padding: 16px 0 18px;
  }}
  button {{
    font: inherit; color: var(--ink);
    background: var(--panel); border: 1px solid var(--edge); border-radius: 7px;
    padding: 7px 13px; cursor: pointer;
  }}
  button:hover {{ border-color: #3b4557; }}
  button.primary {{ background: var(--warm); border-color: var(--warm); color: #1a1409; font-weight: 600; }}
  .toggle {{ display: flex; gap: 0; }}
  .toggle button {{ border-radius: 0; }}
  .toggle button:first-child {{ border-radius: 7px 0 0 7px; }}
  .toggle button:last-child {{ border-radius: 0 7px 7px 0; border-left: none; }}
  .toggle button.on {{ background: #2b3342; border-color: #3b4557; }}
  .meta {{ margin-left: auto; color: var(--dim); font-size: 12.5px; }}
  .note {{
    display: flex; gap: 18px; align-items: center; justify-content: space-between;
    background: var(--panel); border: 1px solid var(--edge); border-radius: 9px;
    padding: 13px 15px; margin: 0 0 14px; color: var(--dim); font-size: 13px; max-width: 100%;
  }}
  .note .label {{
    display: block; color: var(--ink); font-size: 12px; letter-spacing: .08em;
    text-transform: uppercase; margin-bottom: 3px;
  }}
  .note .toggle {{ flex: 0 0 auto; }}
  .note strong {{ color: var(--ink); font-weight: 600; }}
  .line {{
    display: grid; grid-template-columns: 84px 1fr 132px; gap: 14px; align-items: baseline;
    padding: 13px 12px; border-radius: 9px; border: 1px solid transparent;
  }}
  .line.playing {{ background: var(--panel); border-color: var(--edge); }}
  .who {{ font-size: 11.5px; letter-spacing: .09em; color: var(--dim); }}
  .amanda .who {{ color: var(--warm); }}
  .seth .who {{ color: var(--steel); }}
  .said {{ font-size: 16px; }}
  .seth .said {{ font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 14.5px; color: #c3d3dd; }}
  .control {{ display: flex; align-items: center; gap: 9px; justify-content: flex-end; }}
  .dur {{ color: var(--dim); font-size: 12px; font-variant-numeric: tabular-nums; }}
  .play {{ padding: 4px 10px; font-size: 12px; }}
  footer {{ margin-top: 36px; padding-top: 18px; border-top: 1px solid var(--edge); color: var(--dim); font-size: 12.5px; }}
  @media (max-width: 620px) {{
    .line {{ grid-template-columns: 1fr; gap: 6px; }}
    .control {{ justify-content: flex-start; }}
  }}
</style>
</head>
<body>
<main>
  <header>
    <h1>The shed — voice test</h1>
    <div class="sub">Piper, local. Amanda: southern English female. The suit: northern English male.</div>
  </header>

  <div class="bar">
    <button class="primary" id="all">Play the scene</button>
    <div class="meta">{len(lines)} lines · {total:.1f}s</div>
  </div>

  <div class="note">
    <div>
      <span class="label">Seth's voice, three ways</span>
      <strong>Dry</strong>: as the model made it. <strong>Small speaker</strong>: only what a 3&Prime; driver in a
      chassis can reproduce — narrow band, working hard, breaking up slightly. <strong>In the machine</strong>: the
      same, plus the short bright reflections of a metal body, which is a comb rather than a room.
      No motor hum — that is the game's ambience, not part of a line.
    </div>
    <div class="toggle" id="suit">
      <button data-mode="plain" class="on">dry</button>
      <button data-mode="speaker">small speaker</button>
      <button data-mode="machine">in the machine</button>
    </div>
  </div>

  <div id="script">
{chr(10).join(rows)}
  </div>

  <footer>
    Generated by <code>tools/demo.py</code> from <code>lines.json</code> and the renders.
    One scene, one script. The toggle swaps only Seth's audio; nobody else changes.
  </footer>
</main>

<script>
  const mode = {{ value: "plain" }};
  let current = null;
  let playing = false;
  const audio = new Audio();

  document.querySelectorAll(".line").forEach((el) => {{
    el.querySelector(".play").addEventListener("click", () => {{
      stop();
      play(el);
    }});
  }});

  document.querySelectorAll("#suit button").forEach((b) => {{
    b.addEventListener("click", () => {{
      mode.value = b.dataset.mode;
      document.querySelectorAll("#suit button").forEach((x) => x.classList.toggle("on", x === b));
      if (current) {{
        const at = audio.currentTime;
        audio.src = current.dataset[mode.value];
        audio.currentTime = at;
        if (playing) audio.play();
      }}
    }});
  }});

  function srcFor(el) {{
    return el.dataset[mode.value] || el.dataset.plain;
  }}

  function play(el) {{
    current = el;
    el.classList.add("playing");
    audio.src = srcFor(el);
    audio.play();
    playing = true;
    audio.onended = () => setTimeout(next, 340);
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
    const lines = [...document.querySelectorAll(".line")];
    const i = lines.indexOf(current);
    if (i === -1 || i + 1 >= lines.length) {{ stop(); return; }}
    current.classList.remove("playing");
    play(lines[i + 1]);
  }}

  document.getElementById("all").addEventListener("click", () => {{
    if (playing) {{ stop(); return; }}
    const first = document.querySelector(".line");
    if (first) {{ document.querySelectorAll(".line").forEach((el) => el.classList.remove("playing")); play(first); }}
  }});

  window.addEventListener("keydown", (e) => {{
    if (e.code === "Space") {{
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
    print(f"{out.relative_to(ROOT.parent.parent)}  ({out.stat().st_size / 1024:.0f} KB, {len(lines)} lines)")

    quiet = [line["id"] for line in lines if not (ROOT / "audio" / f"{line['id']}.suit.wav").exists()
             and line["speaker"] == "IT"]
    if quiet:
        print(f"note: no treated render for {', '.join(quiet)} — run tools/scene.sh first")


if __name__ == "__main__":
    main()
