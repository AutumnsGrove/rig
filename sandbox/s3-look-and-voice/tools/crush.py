#!/usr/bin/env python3
"""Crush a source material into a tile we can ship.

    uv run sandbox/s3-look-and-voice/tools/crush.py room/staging --ramp stone
    uv run sandbox/s3-look-and-voice/tools/crush.py --check room/textures/*/*.png
    uv run sandbox/s3-look-and-voice/tools/crush.py room/staging --sheet

Stages 3 to 5 of `docs/ART-METHODS.md` live here, and they are the same whichever
way the source arrived — an AI generation, a CC0 photo scan, or a screen of our
own pixels:

  3. flatten  divide out the low-frequency light, so a baked vignette or a
              gradient cannot knit into a grid when the tile repeats
  4. crush    downsample, take one per-material ramp from the palette, dither
  5. judge    measure the wrap against the interior, and refuse a visible seam

The order matters. Flattening before quantising is what keeps a photographed or
generated surface from carrying its own lighting into every wall; crushing onto a
per-material ramp is what keeps stone out of the blue end of the palette.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow", "numpy"]
# ///
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palettes/dusk-salvage.json"
RAMPS = ROOT / "palettes/ramps.json"

SIZE = 64
BAYER = np.array([
    [0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5],
], dtype=np.float64) / 16.0 - 0.5

# A wrap boundary no worse than twice the ordinary step between neighbouring
# pixels is invisible in the tiled sheet; beyond that it is a line you can see.
# The ratio is only information: a flat texture has tiny steps, so a small
# absolute error divides into a big ratio. What she can see is the absolute one.
SEAM_LIMIT = 2.0
SEAM_ABSOLUTE = 14.0  # mean difference across the wrap, in 0-255 units
BLOB_LIMIT = 0.30  # share of the tile one shape may own before it reads as a shape, not a surface
GRADIENT_LIMIT = 0.18


def palette(path: Path) -> tuple[str, dict[str, np.ndarray]]:
    data = json.loads(path.read_text())
    colours = {
        c["name"]: np.array([int(c["hex"].lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)],
                            dtype=np.float64)
        for c in data["colours"]
    }
    return data["name"], colours


def ramps(path: Path) -> dict[str, list[str]]:
    return json.loads(path.read_text())["ramps"]


def stops(colours: dict[str, np.ndarray], names: list[str]) -> np.ndarray:
    missing = [n for n in names if n not in colours]
    if missing:
        raise SystemExit(f"no such colour in the palette: {', '.join(missing)}")
    return np.array([colours[n] for n in names])


def blur(channel: np.ndarray, radius: float) -> np.ndarray:
    """Gaussian blur of a float array, via 8-bit, which a big radius can afford."""
    im = Image.fromarray(np.clip(channel, 0, 255).astype(np.uint8), "L")
    return np.asarray(im.filter(ImageFilter.GaussianBlur(radius)), dtype=np.float64)


def flatten(rgb: np.ndarray) -> np.ndarray:
    """Divide out the light, per channel, keeping local contrast and colour.

    An albedo is what a surface is, never how it was lit. Dividing by a heavy blur
    estimates the lighting and removes it; what survives is the material, which is
    what has to tile.
    """
    h, w = rgb.shape[:2]
    radius = max(8.0, min(h, w) / 8.0)
    low = np.stack([blur(rgb[:, :, c], radius) for c in range(3)], axis=2)
    mean = low.reshape(-1, 3).mean(axis=0)
    target = mean / np.maximum(low, 1e-3)
    flat = np.clip(rgb * target, 0, 255)
    # Dividing lifts whatever sat in a corner of the vignette. Percentiles, not
    # min and max, so one bright speck cannot set the ceiling.
    low_p, high_p = np.percentile(flat, 0.5), np.percentile(flat, 99.5)
    return np.clip((flat - low_p) * 255.0 / max(high_p - low_p, 1e-6), 0, 255)


def luminance(pixels: np.ndarray) -> np.ndarray:
    return (0.2126 * pixels[:, :, 0] + 0.7152 * pixels[:, :, 1] + 0.0722 * pixels[:, :, 2]) / 255.0


def crush(image: Image.Image, steps: np.ndarray, size: int, resample: str,
          soften: float, clip: float, dither: float = 0.5) -> Image.Image:
    im = image.convert("RGB")
    method = Image.Resampling.NEAREST if resample == "nearest" else Image.Resampling.BOX
    im = im.resize((size, size), method)
    if soften > 0:
        im = im.filter(ImageFilter.GaussianBlur(soften))

    value = luminance(np.asarray(im, dtype=np.float64))
    low, high = np.percentile(value, clip), np.percentile(value, 100 - clip)
    value = np.clip((value - low) / max(high - low, 1e-6), 0.0, 1.0)

    n = len(steps)
    bayer = np.tile(BAYER, (size // 4 + 1, size // 4 + 1))[:size, :size]
    index = np.clip(np.rint(value * (n - 1) + bayer * dither), 0, n - 1).astype(int)
    return Image.fromarray(steps[index].astype(np.uint8), "RGB")


def seam(pixels: np.ndarray, axis: int) -> tuple[float, float]:
    """The wrap boundary: absolute difference, and how it compares to a step."""
    if axis == 1:
        wrap = np.abs(pixels[:, 0] - pixels[:, -1]).mean()
    else:
        wrap = np.abs(pixels[0, :] - pixels[-1, :]).mean()
    inner = np.abs(np.diff(pixels, axis=axis)).mean()
    return float(wrap), float(wrap / max(inner, 1e-6))


def blobs(pixels: np.ndarray, size: int) -> tuple[float, int]:
    """The largest single shape in the tile, as a share of its area.

    A "foursquare court" is one big bright or dark shape per tile: it wraps
    perfectly and looks wrong, which no seam measure can see. This blurs away the
    fine detail, keeps whatever is left, and finds the biggest connected region —
    the thing the eye lands on first.
    """
    value = blur(luminance(pixels) * 255.0, max(2.0, size / 8.0))
    threshold = value.mean() + value.std() * 0.75
    mask = value > threshold
    seen = np.zeros_like(mask, dtype=bool)
    largest = 0
    regions = 0
    height, width = mask.shape
    for y0 in range(height):
        for x0 in range(width):
            if not mask[y0, x0] or seen[y0, x0]:
                continue
            regions += 1
            stack = [(y0, x0)]
            seen[y0, x0] = True
            area = 0
            while stack:
                y, x = stack.pop()
                area += 1
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ny, nx = (y + dy) % height, (x + dx) % width  # wrap, because tiles do
                    if mask[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
            largest = max(largest, area)
    return largest / float(mask.size), regions


def gradient(pixels: np.ndarray, size: int) -> float:
    """How much the tile's own light varies. A baked vignette is high."""
    low = blur(luminance(pixels) * 255.0, max(2.0, size / 4.0))
    return float((np.percentile(low, 95) - np.percentile(low, 5)) / 255.0)


def measure(image: Image.Image) -> dict[str, float]:
    pixels = np.asarray(image.convert("RGB"), dtype=np.float64)
    size = min(pixels.shape[:2])
    wrap_x, ratio_x = seam(pixels, 1)
    wrap_y, ratio_y = seam(pixels, 0)
    blob, regions = blobs(pixels, size)
    return {
        "seam_x": wrap_x, "seam_y": wrap_y,
        "ratio_x": ratio_x, "ratio_y": ratio_y,
        "blob": blob, "regions": regions,
        "gradient": gradient(pixels, size),
        "range": float(np.percentile(luminance(pixels), 97) - np.percentile(luminance(pixels), 3)),
    }


def verdict(result: dict[str, float]) -> list[str]:
    notes = []
    for axis, ratio in (("seam_x", "ratio_x"), ("seam_y", "ratio_y")):
        if result[axis] > SEAM_ABSOLUTE:
            notes.append(f"{axis} {result[axis]:.0f}/255 ({result[ratio]:.1f}x)")
    if result["gradient"] > GRADIENT_LIMIT:
        notes.append(f"lit {result['gradient']:.2f}")
    if result["blob"] > BLOB_LIMIT:
        notes.append(f"one shape {result['blob'] * 100:.0f}%")
    return notes


def mirror(image: Image.Image) -> Image.Image:
    """Seamless by construction: one quadrant, flipped into the other three.

    For architectures with no convolutions to wrap — FLUX among them — the edges
    can only be made to agree by building them that way. The cost is symmetry:
    the tile repeats as a four-way mirror, which is visible on anything with a
    direction, and fine on anything without one.
    """
    half = image.convert("RGB")
    width, height = half.size
    quadrant = half.crop((0, 0, width // 2, height // 2))
    out = Image.new("RGB", (width, height))
    out.paste(quadrant, (0, 0))
    out.paste(quadrant.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (width // 2, 0))
    out.paste(quadrant.transpose(Image.Transpose.FLIP_TOP_BOTTOM), (0, height // 2))
    out.paste(quadrant.transpose(Image.Transpose.ROTATE_180), (width // 2, height // 2))
    return out


def sheet(image: Image.Image, across: int = 3) -> Image.Image:
    tile = image.convert("RGB")
    w, h = tile.size
    out = Image.new("RGB", (w * across, h * across))
    for y in range(across):
        for x in range(across):
            out.paste(tile, (x * w, y * h))
    return out


def sources(paths: list[Path]) -> list[Path]:
    found: list[Path] = []
    for path in paths:
        if path.is_dir():
            found.extend(sorted(p for p in path.glob("*.png") if not p.stem.endswith("-x3")))
        elif path.suffix.lower() == ".png":
            found.append(path)
        else:
            raise SystemExit(f"not a PNG or a directory: {path}")
    if not found:
        raise SystemExit("nothing to do")
    return found


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def check(paths: list[Path]) -> int:
    print(f"{'file':34s} {'seam x':>7s} {'seam y':>7s} {'blob':>6s} {'light':>6s} {'range':>6s}  verdict")
    failed = 0
    for path in sources(paths):
        image = Image.open(path)
        result = measure(image)
        notes = verdict(result)
        failed += bool(notes)
        name = f"{path.parent.name}/{path.name}" if path.parent.name else path.name
        print(f"{name:34s} {result['seam_x']:7.1f} {result['seam_y']:7.1f} "
              f"{result['blob'] * 100:5.0f}% "
              f"{result['gradient']:6.2f} {result['range']:6.2f}  "
              f"{'ok' if not notes else 'FAIL ' + ', '.join(notes)}")
    print(f"\nseam limit {SEAM_ABSOLUTE:.0f}/255 across the wrap, light limit {GRADIENT_LIMIT:.2f}, "
          f"one shape limit {BLOB_LIMIT * 100:.0f}% of the tile")
    if failed:
        print(f"{failed} file(s) would show a seam or a baked light when tiled")
    return 1 if failed else 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", type=Path, nargs="+", help="PNG files or directories of them")
    parser.add_argument("--out", type=Path, default=None, help="where crushed tiles go")
    parser.add_argument("--size", type=int, default=SIZE)
    parser.add_argument("--palette", type=Path, default=PALETTE)
    parser.add_argument("--ramps", type=Path, default=RAMPS)
    parser.add_argument("--ramp", default=None,
                        help="ramp name from ramps.json, or a comma-separated list of colours")
    parser.add_argument("--resample", choices=["box", "nearest"], default="box",
                        help="box for material, nearest for art drawn on a lattice")
    parser.add_argument("--blur", type=float, default=0.0, help="soften after crushing")
    parser.add_argument("--clip", type=float, default=3.0, help="percentile dropped at each end")
    parser.add_argument("--dither", type=float, default=0.5,
                        help="Bayer amplitude in ramp steps; 0 is flat, 0.5 is the classic look")
    parser.add_argument("--ramp-steps", type=int, default=0,
                        help="keep only this many stops, spread evenly along the ramp")
    parser.add_argument("--no-flatten", action="store_true", help="leave the lighting in")
    parser.add_argument("--sheet", action="store_true", help="also write a 3x3 tiled preview")
    parser.add_argument("--mirror", action="store_true",
                        help="build the tile from one mirrored quadrant, seamless by construction")
    parser.add_argument("--check", action="store_true", help="measure only, change nothing")
    args = parser.parse_args()

    if args.check:
        raise SystemExit(check(args.paths))

    name, colours = palette(args.palette)
    known = ramps(args.ramps)
    written: dict[Path, dict[str, dict]] = {}
    warned = 0

    for src in sources(args.paths):
        # A material is looked up by its whole stem, then by the part before the
        # first dash — `stone-1101` is still stone, and the seed stays in the name.
        stem = src.stem
        key = stem if stem in known else stem.split("-")[0]
        if args.ramp:
            names = args.ramp.split(",") if "," in args.ramp else known.get(args.ramp, [])
            if not names:
                raise SystemExit(f"unknown ramp: {args.ramp}")
        elif key in known:
            names = known[key]
        else:
            names = known["stone"]
            print(f"{src.name}: no ramp of its own, using stone — pass --ramp to say otherwise")
        steps = stops(colours, names)
        if args.ramp_steps and args.ramp_steps < len(steps):
            keep = np.linspace(0, len(steps) - 1, args.ramp_steps).round().astype(int)
            steps = steps[keep]
            names = [names[i] for i in keep]

        image = Image.open(src).convert("RGB")
        if args.mirror:
            image = mirror(image)
        if not args.no_flatten:
            image = Image.fromarray(flatten(np.asarray(image, dtype=np.float64)).astype(np.uint8))

        tile = crush(image, steps, args.size, args.resample, args.blur, args.clip, args.dither)
        result = measure(tile)
        notes = verdict(result)
        warned += bool(notes)

        target_dir = args.out or src.parent / "crushed"
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / f"{src.stem}.png"
        tile.save(target)
        if args.sheet:
            sheet(tile).save(target_dir / f"{src.stem}-x3.png")

        written.setdefault(target_dir, {})[target.name] = {
            "source": str(src),
            "sha256": digest(src),
            "palette": name,
            "ramp": names,
            "size": args.size,
            "resample": args.resample,
            "dither": args.dither,
            "flattened": not args.no_flatten,
            "mirrored": args.mirror,
        }
        print(f"{src.name} -> {target}  seam {result['seam_x']:.2f}/{result['seam_y']:.2f}  "
              f"light {result['gradient']:.2f}  {'ok' if not notes else 'CHECK ' + ', '.join(notes)}")

    for target_dir, entries in written.items():
        path = target_dir / "manifest.json"
        if path.exists():
            kept = json.loads(path.read_text())
            kept.update(entries)
            entries = kept
        path.write_text(json.dumps(dict(sorted(entries.items())), indent=2) + "\n")
        print(f"manifest -> {path}")

    if warned:
        print(f"\n{warned} tile(s) flagged — look at the 3x3 sheet before using them")


if __name__ == "__main__":
    main()
