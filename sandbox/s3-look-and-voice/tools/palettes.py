#!/usr/bin/env python3
"""Three candidate palettes for the pixel-art look (D78, D76).

    uv run sandbox/s3-look-and-voice/tools/palettes.py
    open sandbox/s3-look-and-voice/palettes.html

Each is sixteen colours taken from the dusk lighting the sandboxes already use,
reduced and pushed in different directions. They are candidates to argue with,
not a system: the point of the page is to see how each one shades — a palette
with no room between its darks is a palette that makes muddy textures.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow"]
# ///
import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "palettes"

PALETTES = {
    "dusk-salvage": {
        "note": "The sandbox's own dusk. Cool steel and shadow, warmed only where rust and the eye are.",
        "colours": [
            ("night", "#0B0E14"), ("deep", "#151A24"), ("shadow", "#232A38"), ("cool", "#333D4E"),
            ("steel", "#4A5568"), ("steel-lit", "#6B7688"), ("pale", "#8C97A6"), ("bone", "#C3CAD3"),
            ("warm-white", "#E8E2D6"), ("rust-dark", "#3A2E28"), ("rust", "#5C4033"), ("rust-lit", "#8A5A3B"),
            ("copper", "#B07C4A"), ("amber", "#D9A35E"), ("oxide", "#7A4A3A"), ("moss", "#2E3B33"),
        ],
    },
    "cold-salvage": {
        "note": "Pushed cold and green. Reads more alien, more machine, less friendly — and loses the dusk.",
        "colours": [
            ("black", "#070A0C"), ("night", "#101619"), ("deep", "#1A2428"), ("slate", "#25343A"),
            ("teal", "#354A52"), ("teal-lit", "#4C666E"), ("grey", "#6B878F"), ("pale", "#8FA9B0"),
            ("bone", "#C2D2D6"), ("brown-dark", "#2A2320"), ("brown", "#463229"), ("rust", "#6B4A38"),
            ("copper", "#8E6A45"), ("orange", "#C08A52"), ("sand", "#E0B070"), ("moss", "#43563F"),
        ],
    },
    "warm-dusk": {
        "note": "Pushed warm. Softer, more fireside; risks looking like a different game to the one S2 played.",
        "colours": [
            ("black", "#120D0A"), ("umber", "#1E1512"), ("brown", "#2C201A"), ("brown-lit", "#3D2C23"),
            ("leather", "#52392C"), ("rust", "#6B4A37"), ("copper", "#8A6244"), ("tan", "#A87A52"),
            ("sand", "#C79A6B"), ("cream", "#E0B98A"), ("paper", "#F0DCC0"), ("stone", "#5A4A3F"),
            ("grey-green", "#47504A"), ("sage", "#8A8F7E"), ("red", "#B03A2E"), ("amber", "#D98E3C"),
        ],
    },
}

SWATCH = 96
LABEL = 26
GUTTER = 8


def swatch_png(colours) -> str:
    cols = 4
    rows = (len(colours) + cols - 1) // cols
    width = cols * (SWATCH + GUTTER) + GUTTER
    height = rows * (SWATCH + LABEL + GUTTER) + GUTTER

    image = Image.new("RGB", (width, height), (16, 19, 26))
    draw = ImageDraw.Draw(image)

    for i, (name, hexcode) in enumerate(colours):
        x = GUTTER + (i % cols) * (SWATCH + GUTTER)
        y = GUTTER + (i // cols) * (SWATCH + LABEL + GUTTER)
        draw.rectangle([x, y, x + SWATCH, y + SWATCH], fill=hexcode)
        draw.text((x, y + SWATCH + 4), name, fill=(187, 194, 206))
        draw.text((x, y + SWATCH + 14), hexcode, fill=(123, 132, 150))

    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def ramp_png(colours) -> str:
    """Each colour as a vertical strip, to see whether the palette has range."""
    width = len(colours) * 24
    height = 120
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)
    for i, (_, hexcode) in enumerate(colours):
        draw.rectangle([i * 24, 0, i * 24 + 23, height], fill=hexcode)
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def main() -> None:
    OUT.mkdir(exist_ok=True)
    cards = []
    for key, data in PALETTES.items():
        cards.append(f"""
    <section>
      <h2>{key.replace('-', ' ')}</h2>
      <p class="note">{data['note']}</p>
      <img class="swatches" alt="{key} swatches" src="{swatch_png(data['colours'])}">
      <img class="ramp" alt="{key} ramp" src="{ramp_png(data['colours'])}">
    </section>""")

        json.dump({"name": key, "note": data["note"],
                   "colours": [{"name": n, "hex": h} for n, h in data["colours"]]},
                  open(OUT / f"{key}.json", "w"), indent=2)

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Palettes</title>
<style>
  body {{ background:#0B0E14; color:#C3CAD3; font:15px/1.6 ui-sans-serif,-apple-system,sans-serif;
         margin:0; padding:44px 26px; }}
  main {{ max-width:760px; margin:0 auto; }}
  h1 {{ font-size:20px; font-weight:600; margin:0 0 6px; color:#E8E2D6; }}
  .sub {{ color:#7b8496; font-size:13px; margin-bottom:34px; }}
  section {{ border-top:1px solid #232A38; padding:22px 0 30px; }}
  h2 {{ font-size:13px; letter-spacing:.1em; text-transform:uppercase; color:#8C97A6; font-weight:500; margin:0 0 4px; }}
  .note {{ color:#7b8496; font-size:13px; margin:0 0 16px; }}
  img {{ display:block; max-width:100%; height:auto; margin-bottom:14px; }}
  .ramp {{ border-radius:4px; }}
</style></head><body><main>
<h1>Three palettes</h1>
<div class="sub">Sixteen colours each, from the dusk the sandboxes already use, pushed in three directions.
Judge the ramp at the bottom as much as the swatches — that strip is what a texture has to shade with.</div>
{''.join(cards)}
</main></body></html>
"""
    (ROOT / "palettes.html").write_text(page)
    print(f"{ROOT / 'palettes.html'}  ({(ROOT / 'palettes.html').stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
