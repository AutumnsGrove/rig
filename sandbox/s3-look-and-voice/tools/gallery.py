#!/usr/bin/env python3
"""Build one page where the whole look can be judged at once.

    uv run sandbox/s3-look-and-voice/tools/gallery.py
    open sandbox/s3-look-and-voice/look.html

Every tile is shown as a 3x3 repeat, because that is the only honest view of a
material and the only view in which the defects found this session were visible.
The numbers under each tile come from the same measurement `crush.py --check`
uses, so the page cannot drift from the gate.

The page and the renders it points at are gitignored: they are regenerated, not
authored. What is committed is this script.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///
import base64
import html
import io
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import crush  # noqa: E402  — the gate, reused so the page and the check agree

OUT = ROOT / "look.html"

SETS = [
    ("forged", "room/textures/forged", "Forged on the mini", "SDXL plus the material LoRA, "
     "wrapped for tiling, flattened, crushed to 64 px onto one ramp per material."),
    ("forged-quiet", "room/textures/forged-quiet", "Forged, calmer crush", "The same sources, "
     "four ramp steps instead of five, a fifth of the dither. Less speckle, and the source's "
     "large patches become more obvious, not less."),
    ("pixel", "room/textures/pixel", "Scripted, 32 px", "Drawn by code. Readable, and — per the "
     "gate — none of them actually tile."),
    ("pack", "room/textures/pack", "CC0 photographic, 128 px", "Screaming Brain Studios, "
     "unprocessed. Three of four pass; wood carries its own light and does not join."),
    ("retinted", "room/textures/retinted", "The first crush, 128 px", "The same pack through the "
     "palette. Every one is worse than the source it came from."),
]

LINEUP = [
    ("forged", "Forged 64 px", "generated on the mini, crushed onto the palette"),
    ("forged-quiet", "Forged, calmer crush", "same sources, four steps, a fifth of the dither"),
    ("pixel", "Scripted 32 px", "drawn by code"),
    ("pack", "CC0 photographic", "128 px over 4 m, untouched"),
]

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The look, three ways</title>
<style>
  :root {{
    --night:#0B0E14; --deep:#151A24; --shadow:#232A38; --cool:#333D4E;
    --steel:#4A5568; --lit:#6B7688; --pale:#8C97A6; --text:#C3CAD3; --warm:#E8E2D6;
    --ok:#7d9a7a; --bad:#c08a5a;
  }}
  * {{ box-sizing:border-box; }}
  body {{ background:var(--night); color:var(--text); margin:0;
          font:15px/1.6 ui-sans-serif,-apple-system,"Segoe UI",sans-serif;
          -webkit-font-smoothing:antialiased; }}
  main {{ max-width:1120px; margin:0 auto; padding:48px 26px 90px; }}
  h1 {{ color:var(--warm); font-size:24px; font-weight:600; letter-spacing:-.01em; margin:0 0 8px; }}
  .sub {{ color:var(--pale); font-size:14px; max-width:66ch; margin:0 0 40px; }}
  .sub b {{ color:var(--text); font-weight:500; }}
  h2 {{ font-size:12px; letter-spacing:.12em; text-transform:uppercase; color:var(--pale);
        font-weight:500; margin:52px 0 4px; padding-top:22px; border-top:1px solid var(--shadow); }}
  h2:first-of-type {{ border-top:0; padding-top:0; margin-top:0; }}
  .note {{ color:var(--lit); font-size:13px; margin:0 0 20px; max-width:74ch; }}
  .alcoves {{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }}
  figure {{ margin:0; }}
  figure img {{ display:block; width:100%; height:auto; border-radius:3px;
                border:1px solid var(--shadow); }}
  figcaption {{ color:var(--pale); font-size:12px; margin-top:8px; }}
  figcaption b {{ color:var(--warm); font-weight:500; display:block; font-size:13px; }}
  .tiles {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(168px,1fr)); gap:14px; }}
  .tile {{ background:var(--deep); border:1px solid var(--shadow); border-radius:4px;
           padding:10px; }}
  .tile img {{ display:block; width:100%; height:auto; border-radius:2px;
               image-rendering:pixelated; }}
  .name {{ color:var(--warm); font-size:12px; margin:8px 0 2px; font-variant-numeric:tabular-nums; }}
  .stats {{ color:var(--lit); font-size:11px; font-variant-numeric:tabular-nums;
            display:flex; gap:10px; flex-wrap:wrap; }}
  .ok {{ color:var(--ok); }} .bad {{ color:var(--bad); }}
  .sources {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:16px; }}
  .source img {{ display:block; width:100%; height:auto; border:1px solid var(--shadow);
                 border-radius:3px; }}
  .source p {{ color:var(--lit); font-size:12px; margin:8px 0 0; }}
  .source code {{ color:var(--text); font-size:11px; display:block; margin-top:4px;
                  white-space:pre-wrap; }}
  footer {{ color:var(--steel); font-size:12px; margin-top:56px; padding-top:20px;
            border-top:1px solid var(--shadow); }}
  footer code {{ color:var(--lit); }}
  @media (max-width:720px) {{ .alcoves {{ grid-template-columns:1fr; }} }}
</style></head><body><main>
<h1>The look, three ways</h1>
<p class="sub">One room, three material sets, same geometry, same lamp, same camera — so the only
difference is the surface. Every tile below is a <b>3×3 repeat</b>, because a material that looks
fine at 1:1 has told you nothing. The numbers are the same measurement
<code>crush.py --check</code> makes: seam is how much worse the wrap is than an ordinary step
between two neighbouring pixels (1.0 is invisible, 2.0 is the limit), and light is how much the
tile's own lighting varies.</p>

<h2>The lineup</h2>
<p class="note">Every texture in a set becomes a panel, and each material recedes through three
distances — about 6 m, 11 m and 17 m from the camera, which sits at the height the game actually
plays at (D64: roughly 10 m back, 4 m up). Same dusk key, same fog. The question is not whether a
texture is pretty: it is whether you can tell what a surface <b>is</b>, and whether that survives
distance.</p>
<div class="alcoves">{lineups}</div>

{materials}

<h2>The sources behind the forged set</h2>
<p class="note">1024 px, straight out of the mini, before the crush. The prompt is the record of
how each one was asked for; the seed is in the filename, so any of them can be remade.</p>
<div class="sources">{sources}</div>

<footer>Built by <code>tools/gallery.py</code> from the files on disk. Method and licences:
<code>docs/ART-METHODS.md</code>. The gate: <code>tools/crush.py</code>.
Everything here is regenerated, not authored — this page is not committed.</footer>
</main></body></html>
"""


def data_uri(image: Image.Image) -> str:
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def tile_card(path: Path) -> str:
    image = Image.open(path)
    result = crush.measure(image)
    notes = crush.verdict(result)
    flag = "bad" if notes else "ok"
    label = ", ".join(notes) if notes else "passes"
    return f"""<div class="tile">
<img alt="{html.escape(path.stem)}" src="{data_uri(crush.sheet(image))}">
<div class="name">{html.escape(path.stem)}</div>
<div class="stats"><span>seam {result['seam_x']:.2f} / {result['seam_y']:.2f}</span>
<span>light {result['gradient']:.2f}</span>
<span class="{flag}">{html.escape(label)}</span></div></div>"""


def materials() -> str:
    blocks = []
    for key, folder, title, note in SETS:
        path = ROOT / folder
        files = sorted(path.glob("*.png")) if path.is_dir() else []
        files = [f for f in files if not f.stem.endswith("-x3")]
        if not files:
            continue
        cards = "".join(tile_card(f) for f in files)
        blocks.append(f'<h2>{html.escape(title)}</h2>'
                      f'<p class="note">{html.escape(note)}</p>'
                      f'<div class="tiles">{cards}</div>')
    return "\n".join(blocks)


def lineups() -> str:
    out = []
    for key, title, note in LINEUP:
        render = ROOT / f"room/lineup-{key}.png"
        if not render.exists():
            continue
        out.append(f"""<figure><img alt="{html.escape(title)} lineup"
src="{render.relative_to(OUT.parent).as_posix()}">
<figcaption><b>{html.escape(title)}</b>{html.escape(note)}</figcaption></figure>""")
    return "\n".join(out)


def sources() -> str:
    spec = json.loads((ROOT / "materials.json").read_text())
    prompts = {m["name"]: m for m in spec["materials"]}
    out = []
    for path in sorted((ROOT / "staging").glob("*.png")):
        name = path.stem.split("-")[0]
        material = prompts.get(name, {})
        out.append(f"""<div class="source">
<img alt="{html.escape(path.stem)}" src="{path.relative_to(OUT.parent).as_posix()}">
<p>{html.escape(material.get('used_for', ''))}</p>
<code>{html.escape(material.get('prompt', ''))}</code></div>""")
    return "\n".join(out)


def main() -> None:
    page = PAGE.format(lineups=lineups() or "<p class='note'>no renders yet</p>",
                       materials=materials(), sources=sources() or "<p class='note'>nothing staged</p>")
    OUT.write_text(page)
    print(f"{OUT}  ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
