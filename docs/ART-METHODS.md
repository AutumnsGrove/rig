# How the look gets made, free

Written 2026-12-04, after the alcove comparison left the art half of S3 at a fork and she ruled out buying packs:
"i want to do this whole project as cheaply as possible. hence using ai generated voices and ai generated code."
Her one standing constraint on the method: "i'd RATHER have our own assets if thats a possibility."

This is a map of what exists, what it costs, where the licences are, and the pipeline we would run. It is **not a
decision**: the look is still hers to call ([`DESIGN.md`](DESIGN.md) D76, D78), and nothing here pre-empts it. Anything of
mine is marked `[proposed]`.

## The short version

Three ways to get a material for nothing, and all three end in the same place: a 64 px PNG in our palette, made here.

1. **Local AI.** A diffusion model on our own machine, plus a LoRA trained for materials or for pixel art. Slowest per
   image, best at invention — wear, stains, variation. Free, and the only route that can make something nobody has
   seen before.
2. **CC0 photo scans.** Poly Haven and ambientCG, no account, no cost. This is how the commercial PS1 texture packs on
   itch are actually made: "starts from a real CC0 photo scan, then graded, reduced to PS1 resolution and colour by a
   script". Deterministic, instant, and the same pipeline.
3. **Code.** What `tools/pixels.py` already does. Free, instant, diffs as text, total control — and the hardest to
   make charming.

## Why the first attempt at this failed

From the `pixelmon` project's own write-up: *"real pixel art needs a model trained on pixel art. A general model
downscaled just looks like a crushed photo."*

That is exactly what the retint pass did — it took a photograph of stone and asked it to be a 16-colour drawing. And it
is what the same failure looks like from the other side: [a workflow that graded its own outputs](https://github.com/Er2oneousbit/claude-code-game-kit/blob/main/workflows/local-pixel-art/README.md)
marks "32 px tiles, whole-scene maps" as **not good enough**, which is the ceiling our 32 px script hit, independently.

So the fix is not more effort at the drawing stage. It is a source trained or chosen *for the material*, plus a crush
stage that is the same every time.

## The pipeline `[proposed]`

Five stages. The last three are code that either exists or is written now; the first two are where the choice lives.

1. **Get a flat, evenly-lit, seamless material at 1024 px.** Not a picture of a wall — a *surface*. Material first,
   marks second (see the rules below).
2. **Make it genuinely tileable at generation time**, by wrapping the model's own convolutions (circular padding), not
   by repairing the seam afterwards. If a source cannot tile, say so and don't hide it.
3. **Flatten the light.** Divide out the low-frequency luminance so a baked vignette or a gradient cannot knit into a
   grid when the tile repeats. `tools/crush.py --flatten` is this stage.
4. **Crush.** Downsample to 64 px, take a per-material ramp from the palette, and dither with a 4×4 Bayer so a
   five-step ramp reads as texture rather than as bands.
5. **Judge it tiled, never at 1:1.** Render 3×3 and measure the wrap boundary against the interior. `tools/crush.py
   --check` is this stage, and it exits non-zero.

Stages 3–5 are the part that makes 40 unrelated sources look like one game. That is ours regardless of where the
source came from.

## What the gate already found

`tools/crush.py --check` measured every tile S3 has made so far. Run on 2026-12-04, seam values are how much worse the
wrap boundary is than an ordinary step between two neighbouring pixels — 1.0 means invisible, 2.0 is the limit here.

| Set | Result |
|---|---|
| `pack/` — the CC0 photographic scans | `metal`, `plaster`, `stone` **pass** (seams 0.85–1.95, light 0.01–0.02). `wood` **fails**: seam_y 6.9, and the tile carries its own lighting (0.28) |
| `retinted/` — our first crush onto the palette | **all four fail**, and each is worse than the source it came from: stone's seam_x went 0.87 → 2.68. The palette pass introduced the defect it was supposed to fix |
| `pixel/` — the scripted 32 px tiles | **none of them tile.** They were drawn as though they would, but `panel` puts a highlight on one side only (first column 63, last 28), `crate`'s frame is asymmetric, and `planks` leaves a plank edge that does not meet its neighbour |

Then the same four pack sources through the new crush stage, flatten included:

- `metal`, `plaster`, `stone` pass every gate, seams 0.72–1.26.
- `wood`'s baked light drops from 0.28 to 0.04 and its seam from 6.9 to 3.3. It still fails, and that is the honest
  answer: the scan's plank ends do not meet, and no amount of grading makes two edges agree.

Which is the argument for the gate existing at all: every one of those defects was invisible in the PNG and obvious the
moment the tile repeated, and we had already shipped two of the three sets past our own eyes.

## What already exists, and under what licence

Verified from the model card or page on 2026-12-04. "Unverified" means the licence was not stated where we looked and
must be confirmed before anything is built on it.

| Model or pack | Base | Licence | What it does |
|---|---|---|---|
| [`Limbicnation/pixel-art-lora`](https://huggingface.co/Limbicnation/pixel-art-lora) | FLUX.2-klein-4B | Apache 2.0, base too, training data CC0 | Pixel-art sprites and game assets, 4-step inference, 512×512 RGBA |
| [`lizozom/pixel-icon-lora-sdxl`](https://huggingface.co/lizozom/pixel-icon-lora-sdxl) | SDXL | Apache 2.0 | Draws a true 16×16 lattice on a 512 canvas, one logical pixel = 32 screen pixels, so extraction samples block centres rather than downscaling. Trained on 522 hand-made 16×16 icons |
| [`dog-god/texture-synthesis-sdxl-lora`](https://huggingface.co/dog-god/texture-synthesis-sdxl-lora) | SDXL | Apache 2.0 | A *material* LoRA: `colormap` for albedo, plus `roughmap`, `normalmap`, `specmap`, `ambmap`, `heighmap`, `metalmap`. One prompt, a whole map set |
| [`unsupervised-abdullah/pixel-art-sdxl-lora`](https://huggingface.co/unsupervised-abdullah/pixel-art-sdxl-lora) | SDXL | OpenRAIL++-M | 16×16 single-object sprites, plus a snap-to-grid post-process. Its card is explicit that characters, scenes and **tilesets** are out of scope |
| [`nerijs/pixel-art-xl`](https://huggingface.co/nerijs/pixel-art-xl) | SDXL | **unverified** | The long-standing reference pixel LoRA; "pixel" is the trigger |
| [Pixel Art Styles](https://civitai.com/models/629354/pixel-art-styles) | SDXL, FLUX, Pony, SD1 | FLUX dev is **non-commercial**; card says trained on MidJourney images | Popular, and a trap: not usable for a shippable game |

**The trap worth naming once.** Most of the most-downloaded pixel-art LoRAs on Civitai are trained on MidJourney output
and/or sit on FLUX-dev's non-commercial licence. The two Apache-2.0 models above are the ones that can sit under a game
we intend to sell.

**The pairing `[proposed]`.** FLUX.2-klein + the pixel LoRA for objects and props; SDXL + the material LoRA with
`colormap` for surfaces; then `crush.py`. Apache 2.0 end to end.

## Rules people learned by getting them wrong

Taken from a texture set that was regenerated after each mistake, and from the pixel LoRA cards. They read like this
project's own traps, one layer up.

1. **Steps, not adjectives, produce detail.** At 8 steps limestone comes back as knitting; at 20 it comes back as
   blocks with joints. Raise steps before rewriting the prompt.
2. **Never phrase a prompt as a negation.** "No vertical streaks" returns vertical streaks. Say what you want.
3. **Describe the material, not the object.** "Beams with lime plaster between them" gives a rigid grid. "Rough dark
   oak timber boarding, wide aged planks" gives timber. Let the geometry make the shapes.
4. **Do not anchor physical scale in the prompt.** Naming centimetres made every texture more abstract, not less.
5. **An albedo is what a surface is, never how it was lit.** A baked vignette is invisible at 1:1 and quilts the moment
   it tiles — one run baked a 4×4 grid of vignettes inside a single tile and rendered as a padded cell.
6. **Judge textures tiled, never at 1:1.** Every defect above is invisible in the raw PNG.
7. **Cross-fade a seam; never blur it.** Offset-and-blur removes the seam and bakes a smeared grey cross that repeats
   across every wall, worse than the seam. Better still: make the model wrap, so there is no seam.

## What the machine can do

Her M4 Mac mini, 32 GB, which she has offered for asset generation and can be left on. It is in the class that published
benchmarks cover, unlike the M2 laptop.

| Model | Measured | Note |
|---|---|---|
| FLUX.2 klein 4B, 1024², 4 steps | **≈57 s per image** on M4 / 32 GB | Matched hardware, so this one is a real number rather than an extrapolation |
| SDXL, 1024², 20–30 steps | ≈25–30 s on an M4 Pro; somewhat slower on a base M4 | ComfyUI on Metal is slower than Draw Things on the same Mac, by roughly 3× |

A 40-texture set is roughly 40 minutes, unattended, for nothing. The M2 laptop with 16 GB would run the same thing with
swap and take several times as long, which is why the mini matters.

## How it is driven

Installed on the mini on 2026-12-06, and this is what is actually there rather than the plan.

| Thing | Where | Why |
|---|---|---|
| ComfyUI 0.47.0, `~/rig-gen/ComfyUI` | internal disk | ~50 MB of code; the interpreter and its packages have to be on a POSIX filesystem |
| conda env `comfy`, Python 3.12, torch 2.15 | internal disk | **the external drive is ExFAT**, which has no symlinks or POSIX permissions, so an environment cannot live there |
| models, output, input, temp, user, custom nodes | `/Volumes/External/rig-gen` | `--base-directory`, so everything large lands on the 451 GB free volume and only a couple of GB of tooling sits internally |
| `caffeinate -dimsu -t 86400` | running | the machine stays awake for a day without touching `pmset` |

Launch, on the mini:

```sh
cd ~/rig-gen/ComfyUI && ~/Miniforge3/envs/comfy/bin/python main.py \
  --base-directory /Volumes/External/rig-gen --listen 127.0.0.1 --port 8188
```

Note that `--base-directory` also moves `custom_nodes`; a node cloned into the ComfyUI folder is silently skipped, which cost ten minutes to find. `ComfyUI-seamless-tiling` lives at
`/Volumes/External/rig-gen/custom_nodes`.

From this machine, through a tunnel rather than exposing the server:

```sh
ssh -N -L 8188:127.0.0.1:8188 mini@mini
uv run sandbox/s3-look-and-voice/tools/forge.py --only stone
uv run sandbox/s3-look-and-voice/tools/crush.py sandbox/s3-look-and-voice/staging --out room/textures/forged --sheet
```

`forge.py` reads `materials.json`, fills `tools/material-workflow.json` and posts it. The graph is SDXL plus the
Apache-2.0 material LoRA, with the model wrapped by `SeamlessTile` and decoded through a circular VAE — so the tile
repeats because the model wrapped, not because a seam was repaired. 1024 px sources land in `staging/`, which is
gitignored; the crushed 64 px tile is what gets committed, with its manifest line.

Models live outside the repo, like Kokoro does. Nothing that is gigabytes goes in git.

Training our own LoRA is the later cohesion move, not the first one: it needs fifty approved textures to learn from, and
the cheaper levers (a fixed prompt template, a seed family, and stage 3–5) come first.

## The bake-off, and what she scored

Three materials — stone, planks, plaster — sent to six hosted models with the same prompts, at 2K, on 2026-12-06.
Twenty-one images, **$1.05 total**. Her scores and notes are in
[`sandbox/s3-look-and-voice/bakeoff-scores.json`](../sandbox/s3-look-and-voice/bakeoff-scores.json); the sheet that
collected them is `tools/bakeoff.py`.

| Model | $/img | Her mean | Scores | Her words |
|---|---|---|---|---|
| `openai/gpt-image-2.6` | 0.053 | **4.00** | 5, 4, 3 | "good variety but washed out color", "second most tilable" |
| `microsoft/mai-image-2.7` | 0.035 | 3.00 | 5, 2, 2 | "most interesting, most vibrant color wise" on stone; "not that tilable" on plaster |
| `recraft/recraft-v4.1` | 0.035 | 2.67 | 4, 3, 1 | "uniqueness, cooler blue"; "looks terrible" on planks |
| `bytedance-seed/seedream-5.5` | 0.035 | 2.67 | 5, 2, 1 | "most tilable" on plaster; "nails in corner???" on planks |
| `google/gemini-nano-banana-2.1` | 0.039 | 1.67 | 2, 2, 1 | "too washed out" |
| `black-forest-labs/flux-3.1` | 0.015 | 1.33 | 2, 1, 1 | "far too uniform, almost looks grainy" |

**Nobody wins everywhere, and the winners are per material.** Stone: MAI 5, gpt-image-2.6 4, recraft 4. Plaster:
seedream 5, gpt-image-2.6 5. Planks: gpt-image-2.6 3, and that is the best anyone managed.

Three things fall out of her notes, and they are all about the prompt rather than the model:

1. **"Too uniform" is the recurring complaint** — five of eighteen notes. The prompts ask for a material and never
   for variation within it: some blocks cracked, some stained, some replaced. Every model obliged with one stone,
   repeated.
2. **Scale is wrong more often than texture is** — "too big of holes", "too big of plaster", "big planks though".
   The prompts avoid naming size on purpose (rule 4), so the models pick their own, and pick badly. Describing
   proportion *within the frame* — "about six plank widths across the image" — is not the world-scale anchoring that
   rule was about, and is worth testing.
3. **Wood is the hard material.** No model got above 3 on planks. If a model is chosen per material, planks is where
   the search should concentrate, not stone.

### FLUX.2 klein, locally

The same three prompts on the mini: FLUX.2 klein 4B, Q4_K_M GGUF, 4 steps, **64–91 s an image and $0**. It is the only
generator that produced convincing **wood** — weathered boards with knots and grain, better than anything hosted managed
for planks.

It does not tile, and that is structural rather than a setting: `SeamlessTile` works by circular-padding convolutions,
and FLUX's transformer is attention-based, so there are no convolutions to wrap. All three failed the seam gate (2.2× to
6.6×). Tiling has to come from somewhere else — a circular VAE decode, a prompt that asks for it, or mirroring the tile,
which is seamless by construction and symmetric by consequence.

### The wasteland set, and why it matters more

Fieldstone, oak and lime plaster are not what Rig is made of. The second set is: hull plate, corrosion, dry ground,
poured concrete — four materials, six models, 24 images, **$0.63**. Scores in
[`bakeoff-scores-wasteland.json`](../sandbox/s3-look-and-voice/bakeoff-scores-wasteland.json).

| Model | Fantasy set | Wasteland set | Her words |
|---|---|---|---|
| `bytedance-seed/seedream-5.5` | 2.67 | **4.50** | "this looks disgusting and it works" (rust), "this one looks great" (ground) |
| `microsoft/mai-image-2.7` | 3.00 | 3.50 | "this looks great and flaky" (rust), "very large tiles here" (hull) |
| `klein-local` | 3.67 | 2.25 | 5 on ground, 1 on hull: "wtf is going on here lol. foursquare court?" |
| `recraft/recraft-v4.1` | 2.67 | 1.75 | "too much going on" |
| `openai/gpt-image-2.6` | **4.00** | **1.00** | "this model really just sucks for this im being so honest" |
| `klein-mirror` | — | **1.00** | "the mirroring effect looks horrible", "like a hippie carpet when tiled" |

Three findings, and the first two are the important ones:

1. **The ranking inverts.** The best model on fantasy materials is the worst on ours, and the middling one is the best.
   Nothing about stone predicts rust. Test on the world, not on a proxy for it.
2. **The seam gate is not a proxy for "looks good".** Mirroring measures 0.00/0.00 — perfect by construction — and she
   scored every mirrored tile 1. A tile can wrap flawlessly and still look wrong. The gate catches seams; only she can
   catch a hippie carpet.
3. **Large structure is the enemy of tiling.** Hull plate asked for seams and rivets and got a cross that repeats per
   tile — "foursquare court". The fix is to ask for a plain, uniform surface and let the geometry draw the seams, which
   is what the mesh is for.

### Round two, plainer prompts, and the swing

Stripping the large features out (no plate seams, no rivets, no patches) fixed the foursquare court — klein's hull is a
continuous surface now — but it moved the ranking again:

| Model | Fantasy | Wasteland | Plainer | Her words in round two |
|---|---|---|---|---|
| `microsoft/mai-image-2.7` | 3.00 | 3.50 | **4.00** | "best looking on here by far" (concrete), "good looking rust" |
| `klein-local` | 3.67 | 2.25 | 3.00 | "perfectly acceptable ground, too cracked" |
| `bytedance-seed/seedream-5.5` | 2.67 | **4.50** | 2.50 | "not tilable at all tiles look terrible", "why is it so cracked omg" |

**MAI is the stable one** — 3.00, 3.50, 4.00, improving every round. Seedream is the volatile one: 2.67, 4.50, 2.50,
best in the world at its best and worst at its worst. For a project run by one person in spare evenings, the model that
does not swing is worth more than the model that peaks.

Her notes also name the next failure: **"too cracked"** appears three times. Cracks are large features, and a prompt
asking for weathering gets them. The same lesson as the plate seams, one level down.

`[proposed]` **One model per material**, chosen from her scores: MAI 2.7 for stone and masonry, gpt-image-2.6 or
seedream-5.5 for plaster and other continuous surfaces, and something still to be found for wood. The three models she
rated highest cost $0.035–$0.053; the most expensive, nano-banana-pro at $0.138, was never scored above the middle.

## What is not settled

- **The look itself.** D76 says pixel art; D78 says 3D geometry with pixel textures; neither says which of the three
  sources above, and the lineup has not been judged on looks alone.
- **Whether the low-res framebuffer** (render at 240p, upscale nearest, grade the frame) is the thing that finally
  unifies mixed sources. It is the standard trick in this style and it is untested here.
- **Whether a bought or generated character can stand next to our box-built suit** and still read as two bodies at a
  glance (D62). This is the question the whole asset budget hangs on.
- **Licences marked unverified above.** Confirm from the model card before depending on them.

## Sources

Read 2026-12-04.

- `Limbicnation/pixel-art-lora`, `lizozom/pixel-icon-lora-sdxl`, `dog-god/texture-synthesis-sdxl-lora`,
  `unsupervised-abdullah/pixel-art-sdxl-lora`, `nerijs/pixel-art-xl` — Hugging Face model cards.
- `pixelmon` (ComfyUI + SDXL + Pixel Art XL CLI, Mac MPS support, `--surface`, `--tile`, `--palette`) —
  <https://github.com/grymmjack/pixelmon>.
- Texture prompting rules, albedo and seam advice — <https://github.com/loktar00/agent-skills/blob/master/comfyui-krea2/SKILL.md>.
- Agent-facing pixel-art workflows with an honest asset-type scorecard —
  <https://github.com/Er2oneousbit/claude-code-game-kit/blob/main/workflows/local-pixel-art/README.md>.
- Seamless tiling by circular padding, and the ComfyUI node stack for it —
  <https://github.com/coffeegrind123/game-texture-forge-comfyui>.
- On-device timing on M4 / 32 GB for FLUX.2 klein — <https://eight-engineering-blog.com/p1000>; Mac memory guidance —
  <https://heiss-ui.vercel.app/hardware/mac-apple-silicon>.
- CC0 scan sources: Poly Haven, ambientCG. The "scan then grade" recipe is described on the PS1 texture packs at
  <https://the-atr0city.itch.io/psx-surfaces-architecture-masonry>.
- Copyright: US Copyright Office, *Copyright and Artificial Intelligence, Part 2: Copyrightability* (Jan 2025),
  <https://www.copyright.gov/ai>. Steam's content survey and AI disclosure,
  <https://partner.steamgames.com/doc/gettingstarted/contentsurvey>.
