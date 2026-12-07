#!/usr/bin/env python3
"""Draw S4's one NPC, 16 x 24, pixel by pixel.

    uv run sandbox/s4-two-maps/tools/draw_person.py

S4 asks for one person drawn by hand and judged at game scale (D97, D116).
Doing it as a grid rather than as brush strokes keeps it reviewable: every
pixel is a character in the file, the palette is a table, and the PNG beside
it is generated. Nothing here is Ochre's work — this is the cheap test of
whether a 16 x 24 body can be a person at all.
"""
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pillow"]
# ///

from pathlib import Path

from PIL import Image

PROJECT = Path(__file__).resolve().parent.parent
OUT = PROJECT / "art" / "shed-person.png"

# One character per colour; '.' is transparent.
PALETTE = {
    "h": (74, 53, 80),     # hair: plum, so it separates from both floors
    "s": (201, 152, 115),  # skin
    "S": (168, 122, 92),   # skin in shadow, under the jaw
    "c": (107, 90, 122),   # coat
    "C": (74, 63, 87),     # coat in shadow: sleeves and the hem
    "b": (58, 44, 68),     # boots
    "e": (26, 22, 32),     # eyes
    "m": (104, 62, 62),    # mouth
}

SPRITE = """
................
................
.....hhhhhh.....
....hhhhhhhh....
...hhhhhhhhhh...
...hhhhhhhhhh...
...hssssssssh...
...hssssssssh...
...hssssssssh...
...sseesseess...
...ssssssssss...
....sssmmssss...
....ssssssss....
.....ssssss.....
......ssss......
....cccccccc....
..cccccccccccc..
.cccccccccccccc.
.CccccccccccccC.
.CccccccccccccC.
.CccccccccccccC.
.ssCccccccccCss.
....bbbbbbbb....
....bbbbbbbb....
"""


def main() -> None:
    rows = [row for row in SPRITE.strip("\n").split("\n")]
    width = max(len(row) for row in rows)
    image = Image.new("RGBA", (width, len(rows)), (0, 0, 0, 0))
    pixels = image.load()

    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key == ".":
                continue
            colour = PALETTE[key]
            pixels[x, y] = (*colour, 255)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT)
    print(f"wrote {OUT.relative_to(PROJECT)} {width}x{len(rows)}")


if __name__ == "__main__":
    main()
