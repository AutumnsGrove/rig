#!/usr/bin/env python3
"""Chunky pixel-art materials, designed at 32 px rather than downsampled.

    uv run sandbox/s3-look-and-voice/tools/pixels.py

The first generator made noise and lost at distance. These are drawn: panels with
borders and rivets, planks with seams, brick with courses, canvas with folds. At
32 px a texture covers two metres, so a pixel is six centimetres and every edge
is a decision — which is the whole point of a limited palette.

Output: room/textures/pixel/
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///

import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palettes/dusk-salvage.json"
OUT = ROOT / "room/textures/pixel"
S = 32


def palette() -> dict[str, tuple[int, int, int]]:
    data = json.loads(PALETTE.read_text())
    return {c["name"]: tuple(int(c["hex"].lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
            for c in data["colours"]}


def canvas(p: dict) -> np.ndarray:
    return np.zeros((S, S, 3), dtype=np.uint8)


def fill(img, colour):
    img[:, :] = colour


def rect(img, x0, y0, x1, y1, colour):
    img[y0:y1, x0:x1] = colour


def panel(p):
    """Riveted steel panel: border, rivets, a highlight down one side."""
    img = canvas(p)
    fill(img, p["steel"])
    rect(img, 0, 0, S, 1, p["steel-lit"])          # top light
    rect(img, 0, S - 1, S, S, p["cool"])           # bottom shadow
    rect(img, 0, 0, 1, S, p["cool"])               # left seam
    rect(img, S - 1, 0, S, S, p["deep"])           # right seam
    rect(img, 2, 2, S - 2, 3, p["steel-lit"])      # inner bevel
    for x, y in ((3, 3), (S - 5, 3), (3, S - 5), (S - 5, S - 5)):
        rect(img, x, y, x + 2, y + 2, p["pale"])   # rivets
        rect(img, x, y + 2, x + 2, y + 3, p["cool"])
    # A couple of scratches, deliberately placed.
    rect(img, 6, 12, 20, 13, p["steel-lit"])
    rect(img, 10, 20, 24, 21, p["cool"])
    return img


def planks(p):
    """Floor boards with seams, grain and staggered ends."""
    img = canvas(p)
    fill(img, p["rust"])
    for row, y in enumerate(range(0, S, 8)):
        if row % 2:
            rect(img, 0, y, S, y + 1, p["rust-dark"])   # seam
        else:
            rect(img, 0, y, S, y + 2, p["rust-dark"])
        rect(img, 0, y + 1, S, y + 2, p["rust-lit"])    # lit edge
        offset = 0 if row % 2 else 12
        rect(img, offset, y, offset + 1, y + 8, p["rust-dark"])  # plank end
        for i in range(3):
            x = (offset + 5 + i * 9) % S
            rect(img, x, y + 3 + i, x + 6, y + 4 + i, p["copper"])
    return img


def brick(p):
    """Small courses, offset, with mortar lines."""
    img = canvas(p)
    fill(img, p["cool"])
    for row, y in enumerate(range(0, S, 8)):
        rect(img, 0, y, S, y + 1, p["shadow"])
        offset = 0 if row % 2 else 8
        for x in range(offset, S + 8, 16):
            rect(img, x % S, y + 1, x % S + 1, y + 8, p["shadow"])
            rect(img, (x + 1) % S, y + 1, (x + 15) % S, y + 7, p["steel"])
            rect(img, (x + 1) % S, y + 1, (x + 15) % S, y + 2, p["steel-lit"])
    return img


def canvas_cloth(p):
    """Waxed tarp: two folds, no dither, hard edges."""
    img = canvas(p)
    fill(img, p["bone"])
    for x in range(S):
        fold = abs(((x + 6) % 16) - 8)
        if fold < 2:
            rect(img, x, 0, x + 1, S, p["pale"])
        elif fold > 6:
            rect(img, x, 0, x + 1, S, p["warm-white"])
        elif fold == 2:
            rect(img, x, 0, x + 1, S, p["cool"])
    rect(img, 0, S - 2, S, S, p["cool"])
    return img


def crate(p):
    """A small crate face: frame, braces, nails."""
    img = canvas(p)
    fill(img, p["rust-lit"])
    rect(img, 0, 0, S, 3, p["rust"])
    rect(img, 0, S - 3, S, S, p["rust-dark"])
    rect(img, 0, 0, 3, S, p["rust"])
    rect(img, S - 3, 0, S, S, p["rust-dark"])
    for i in range(S):
        rect(img, i, i, i + 1, i + 2, p["rust"])      # diagonal brace
    for x, y in ((4, 4), (S - 6, 4), (4, S - 6), (S - 6, S - 6)):
        rect(img, x, y, x + 2, y + 2, p["copper"])
    return img


MATERIALS = {
    "panel": panel,
    "planks": planks,
    "brick": brick,
    "canvas": canvas_cloth,
    "crate": crate,
}


def main() -> None:
    p = palette()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, build in MATERIALS.items():
        Image.fromarray(build(p), "RGB").save(OUT / f"{name}.png")
        print(f"{name}.png  {S}x{S}")


if __name__ == "__main__":
    main()
