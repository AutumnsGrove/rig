#!/usr/bin/env python3
"""Generate tileable pixel-art materials from a palette.

    uv run sandbox/s3-look-and-voice/tools/textures.py
    uv run sandbox/s3-look-and-voice/tools/textures.py --palette palettes/cold-salvage.json

The whole point (D76, D78) is that a look you can regenerate in an afternoon is
cheaper than a look you model. Each texture is 64x64, tileable by construction —
the noise wraps — and quantised onto a four or five step ramp taken from the
palette, with a Bayer dither so the banding reads as texture rather than stripes.

Output goes to `room/textures/generated/`, which is where the Godot project
expects to find it.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SIZE = 64


def hexes(palette: dict) -> dict[str, str]:
    return {c["name"]: c["hex"] for c in palette["colours"]}


def rgb(hexcode: str) -> np.ndarray:
    h = hexcode.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float64)


def value_noise(size: int, cells: int, seed: int) -> np.ndarray:
    """Tileable value noise: a coarse grid, smoothly wrapped up to size."""
    rng = np.random.default_rng(seed)
    grid = rng.random((cells, cells))
    grid = np.pad(grid, ((0, 1), (0, 1)), mode="wrap")

    y = np.linspace(0, cells, size, endpoint=False)
    x = np.linspace(0, cells, size, endpoint=False)
    y0, x0 = np.floor(y).astype(int), np.floor(x).astype(int)
    fy, fx = y - y0, x - x0

    # Smoothstep, so the interpolation has no visible grid.
    fy = fy * fy * (3 - 2 * fy)
    fx = fx * fx * (3 - 2 * fx)

    a = grid[np.ix_(y0, x0)]
    b = grid[np.ix_(y0, x0 + 1)]
    c = grid[np.ix_(y0 + 1, x0)]
    d = grid[np.ix_(y0 + 1, x0 + 1)]

    top = a + (b - a) * fx
    bottom = c + (d - c) * fx
    return top + (bottom - top) * fy


def fbm(size: int, seed: int, octaves=4) -> np.ndarray:
    total = np.zeros((size, size))
    amplitude, cells = 1.0, 4
    for i in range(octaves):
        total += value_noise(size, cells, seed + i) * amplitude
        amplitude *= 0.5
        cells *= 2
    return total / total.max()


BAYER = np.array([
    [0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5],
]) / 16.0


def ramp(stops: list[str], values: np.ndarray, dither_amount: float = 0.35) -> np.ndarray:
    """Map 0..1 to a small set of colours. Dither is deliberately gentle: at
    1:1, a full-strength Bayer pattern reads as checkerboard static rather than
    as texture."""
    colours = np.array([rgb(s) for s in stops])
    dither = np.tile(BAYER, (values.shape[0] // 4 + 1, values.shape[1] // 4 + 1))
    dither = dither[: values.shape[0], : values.shape[1]]
    dither = (dither - 0.5) * dither_amount / len(stops)
    indices = np.clip((values + dither) * len(stops), 0, len(stops) - 1).astype(int)
    return colours[indices]


def concrete(p: dict[str, str]) -> np.ndarray:
    """Cast concrete: coarse mottling, form-board lines, a little staining."""
    base = fbm(SIZE, 11, octaves=3)
    value = 0.45 + base * 0.45

    # Poured in boards, so there are horizontal lines every sixteen pixels and a
    # soft stain hanging under each one.
    y = np.mgrid[0:SIZE, 0:SIZE][0]
    line = (y % 16 == 0)
    stain = (y % 16 < 4) * 0.06
    value = value - line * 0.15 - stain

    # Smooth pockmarks rather than a threshold: blocky holes read as noise.
    pits = np.clip((value_noise(SIZE, 16, 12) - 0.72) * 3.0, 0, 1)
    value = value - pits * 0.18
    return ramp([p["shadow"], p["cool"], p["steel"], p["steel-lit"], p["pale"]],
                np.clip(value, 0, 1), dither_amount=0.2)


def floor_plate(p: dict[str, str]) -> np.ndarray:
    """Diamond tread: raised dashes in a diagonal lattice, scuffed in the middle."""
    y, x = np.mgrid[0:SIZE, 0:SIZE]
    cell = 8
    u = ((x + y) // 2) % cell
    v = ((x - y) // 2) % cell
    tread = (u < 3) & (v < 3)
    wear = fbm(SIZE, 21, octaves=3)
    value = 0.30 + tread.astype(float) * 0.34 + wear * 0.28
    return ramp([p["deep"], p["cool"], p["steel"], p["steel-lit"], p["pale"]],
                np.clip(value, 0, 1), dither_amount=0.25)


def hull(p: dict[str, str]) -> np.ndarray:
    """Steel sheet with rust bleeding out of the seams and the bolts."""
    y, x = np.mgrid[0:SIZE, 0:SIZE]
    seam = ((x % 32) < 2) | ((y % 32) < 2)
    bolts = ((x % 32 - 8) ** 2 + (y % 32 - 8) ** 2 < 6)
    rust = fbm(SIZE, 31, octaves=3)
    value = 0.58 + fbm(SIZE, 32, octaves=3) * 0.22 - seam * 0.16 - bolts * 0.10
    value = np.clip(value, 0, 1)
    steel = ramp([p["cool"], p["steel"], p["steel-lit"], p["pale"], p["bone"]], value)

    # Rust creeps: the mask is soft and blotchy, not a hard threshold, and it
    # pools at the seams it comes out of.
    blot = np.clip((rust + seam * 0.25 + bolts * 0.2 - 0.55) * 2.6, 0, 1)
    blot = blot * blot * (3 - 2 * blot)
    rusted = ramp([p["rust-dark"], p["rust"], p["rust-lit"], p["copper"]], rust)
    mask = blot[..., None]
    return (steel * (1 - mask) + rusted * mask).astype(np.uint8)


def tarp(p: dict[str, str]) -> np.ndarray:
    """Waxed canvas: two broad folds, soft shading, weave rather than stripes."""
    y, x = np.mgrid[0:SIZE, 0:SIZE]
    folds = np.sin(x / SIZE * np.pi * 2 + fbm(SIZE, 41) * 1.5) * 0.5 + 0.5
    weave = (np.sin(x * 1.6) * 0.03 + np.sin(y * 1.6) * 0.03)
    value = np.clip(0.35 + folds * 0.55 + weave + fbm(SIZE, 42, octaves=2) * 0.12, 0, 1)
    return ramp([p["rust-dark"], p["bone"], p["warm-white"], p["paper"] if "paper" in p else p["warm-white"]],
                value, dither_amount=0.15)


MATERIALS = {
    "concrete": concrete,
    "floor-plate": floor_plate,
    "hull": hull,
    "tarp": tarp,
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--palette", default=str(ROOT / "palettes/dusk-salvage.json"))
    args = parser.parse_args()

    palette = json.loads(Path(args.palette).read_text())
    p = hexes(palette)
    out = ROOT / "room" / "textures" / "generated"
    out.mkdir(parents=True, exist_ok=True)

    for name, build in MATERIALS.items():
        image = Image.fromarray(build(p).astype(np.uint8), "RGB")
        image.save(out / f"{name}.png")
        print(f"{name}.png")

    print(f"\n{len(MATERIALS)} materials from {Path(args.palette).name} into {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
