# Palettes

One palette for the whole game (D92), at dusk (D69). **The colours on it are Autumn's decision and are not made yet** —
what is here is a proposal to look at.

## What it is

Eleven ramps of six steps, dark to light, 58 distinct colours because eight of them are shared anchors used by more
than one ramp:

| Ramp | For |
|---|---|
| `stone` | concrete, rock, the hull, anything structural and cool |
| `metal` | panel, pipe, the suit, machinery: cooler and higher contrast than stone |
| `plaster` | painted walls, paper, anything that needs to read as light |
| `wood` | planks, crates, a cart, timber |
| `rust` | corroded metal, brick, oxide: warmer and redder than wood |
| `clay` | earth pigment, canvas, dry ground: the yellow-orange between wood and light |
| `ground` | dirt, road, mud: what an asset is measured against (C5) |
| `foliage` | moss, weeds, green growth |
| `verdigris` | oxidised copper, wet stone, the teal side of green |
| `skin` | the human body, Amanda included |
| `light` | lamplight and fire: the thing dusk has to lift (D69) |

The structure is the decided part: **ramps, not a bag of colours**. A bigger palette only holds together if each
material keeps its own rungs, which is what the S3 experiment found the hard way ("nothing forces stone and rust and
canvas onto the same rungs"). Six steps plus a 4×4 Bayer dither is enough for a painted surface; fewer is not.

## The file

```jsonc
{
  "name": "dusk-salvage",
  "version": 2,
  "status": "PROPOSAL",              // PROPOSAL until Autumn says otherwise
  "colours": [ { "name": "deep", "hex": "#151A24" } ],
  "ramps":   { "stone": ["deep", "shadow", "cool", "steel", "steel-lit", "pale"] },
  "roles":   { "structure": ["stone", "metal", "plaster"], "light": ["light"] }
}
```

- **Hex only.** Luminance is CIE L\*, computed from the hex by whatever reads the file, never stored — one number per
  colour or two sources of truth.
- **A colour shared by two ramps appears once** and both ramps name it.
- **Ordered by luminance** within a ramp, so a contrast check is arithmetic rather than taste.

## Looking at it

```bash
python3 ../ochre/palettes/render.py palettes/dusk-salvage.json
```

Writes `palettes/dusk-salvage.png`: every ramp as swatches with names and hexes, then each ramp as a gradient twice —
snapped to its six rungs, and dithered between them. The second strip is the honest test of a ramp.

## Where the canonical copy lives

Here. **Ochre vendors a copy** at `ochre/palettes/dusk-salvage.json` so the studio can work offline from this repo and
so the format can be exported to other tools (hex list, JASC `.pal`, GIMP `.gpl`). A change to the palette is made here
and copied there, not the other way around.
