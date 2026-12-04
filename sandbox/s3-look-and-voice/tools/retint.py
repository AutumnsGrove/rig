#!/usr/bin/env python3
"""Take a human-made texture, keep its structure, give it our palette.

    uv run sandbox/s3-look-and-voice/tools/retint.py

The first generator pass produced pixel-level noise with no metre-level
structure, which reads as placeholder rather than as style. The pack reads
because a person put blocks, seams and stains at the scale you see from across a
room. This keeps that structure, drops it to a 64 px grid, and quantises it onto
the dusk-salvage palette with an ordered dither — so the material is borrowed
and the look is ours.

Source textures stay CC0; see room/textures/pack/SOURCE.md.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palettes/dusk-salvage.json"
SRC = ROOT / "room/textures/pack"
OUT = ROOT / "room/textures/retinted"

SIZE = 128

BAYER = np.array([
    [0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5],
], dtype=np.float64) / 16.0 - 0.5

# Quantising against all sixteen colours lets a pale stone pick a blue, which is
# how the first pass turned into speckle. Each material gets its own ramp: the
# texture supplies the shape, the ramp supplies the colour, and three or four
# steps is what limited-palette art actually uses.
RAMPS = {
    "stone": ["shadow", "cool", "steel", "steel-lit", "pale", "bone"],
    "metal": ["deep", "cool", "steel", "steel-lit"],
    "wood": ["rust-dark", "rust", "rust-lit", "copper", "amber"],
    "plaster": ["shadow", "cool", "steel-lit", "pale", "bone", "warm-white"],
}


def palette() -> dict[str, np.ndarray]:
    data = json.loads(PALETTE.read_text())
    return {
        c["name"]: np.array([int(c["hex"].lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)],
                            dtype=np.float64)
        for c in data["colours"]
    }


def ramp(colours: dict[str, np.ndarray], names: list[str]) -> np.ndarray:
    return np.array([colours[name] for name in names])


def luminance(pixels: np.ndarray) -> np.ndarray:
    return (0.2126 * pixels[:, :, 0] + 0.7152 * pixels[:, :, 1] + 0.0722 * pixels[:, :, 2]) / 255.0


def quantise(image: Image.Image, stops: np.ndarray) -> Image.Image:
    """Luminance onto a ramp, dithered just enough to avoid flat bands."""
    small = image.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)

    # Soften first. A photograph carries grain at the pixel scale; quantising
    # that to a four-step ramp turns grain into speckle, which is what the
    # 64 px pass did. Blur kills the grain and leaves the blocks.
    small = small.filter(ImageFilter.GaussianBlur(radius=1.6))
    small = ImageEnhance.Contrast(small).enhance(1.08)

    value = luminance(np.asarray(small, dtype=np.float64))
    low, high = np.percentile(value, 4), np.percentile(value, 96)
    value = np.clip((value - low) / max(high - low, 1e-6), 0.0, 1.0)

    dither = np.tile(BAYER, (SIZE // 4, SIZE // 4)) * 0.5 / len(stops)
    index = np.clip((value + dither) * len(stops), 0, len(stops) - 1).astype(int)
    return Image.fromarray(stops[index].astype(np.uint8), "RGB")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    colours = palette()

    for src in sorted(SRC.glob("*.png")):
        stops = ramp(colours, RAMPS[src.stem])
        out = OUT / src.name
        quantise(Image.open(src), stops).save(out)
        print(f"{src.name} -> {out.name}  ({len(stops)} steps)")


if __name__ == "__main__":
    main()
