# stillwet / claude-paint

**Alice (@aliceisplaying) · September–October 2026 · stillwet.art, open source** — not a game. Named by her as the
model for how Rig's assets might be made: an AI given **tools** and a long sitting, rather than one prompt and one
image.

## What it is

An art project with an open-source engine under it. AI models paint original pictures by writing code against a
physical simulation of oil paint — no image model, no reference images, no off-the-shelf art software. The painters
never see a photograph of a Friedrich; they work from what they know, and from looking at their own canvas.

The engine, [`claude-paint`](https://github.com/aliceisjustplaying/claude-paint) (MIT; paintings and logs CC BY 4.0):

| Crate / area | What it is |
|---|---|
| `crates/paint` | The simulation. Canvas and ground are a height field in micrometres with a linen weave; paint is wet, has volume, mixes by Mixbox pigment mixing, has hiding power and stiffness; it levels as it dries (Orchard's law with a yield-stress floor); layers composite by **Kubelka–Munk** optics; pigment comes from fourteen named tubes and must be knifed into piles on a palette first; there is a clock, and cracks and varnish at the end |
| `crates/easel` | A live **Lua** session over the engine. Every chunk that runs is appended to the painting's log |
| `harness/easel_mcp` | An MCP adapter exposing the tools to the painter |

The tools a painter gets, from `notes/easel_guide.md`:

| tool | what it does |
|---|---|
| `paint` | runs a chunk of Lua — brush, palette, canvas |
| `look` | the canvas as it is now, or the palette, as an inline image |
| `probe` | the paint at a point or a crop, **in numbers**: colour and value, and whether it is open, setting, tacky or dry |
| `note` | an entry in the painter's journal |
| `status` / `log` / `read` / `reference` | what the canvas is, what has been painted so far, the brief, the research notes |

Three rules hold for every session, and they are the interesting part:

1. **Every chunk that runs stays on the canvas.** There is no undo. To change something you paint over it, lift wet
   paint with a rag, or scrape it off.
2. **A chunk that errors changes nothing** — canvas, variables, brushes and clock are as they were.
3. **The log is the painting.** Replaying the log repaints the same canvas exactly.

And the principles, in the project's own words (`notes/principles.md`), are the reason any of it works:

> **Tools give physics and constraints, not answers.** […] A tool that computes the result […] takes the decision away
> from the painter and puts a machine's perfection into the picture. That's the "digital" look.

> **Prefer the human process.** […] When a design choice is "compute it" vs "let the painter do it the way a person
> would", choose the second.

> **Entropy.** […] "the less entropy we have the more digital everything looks." […] variation has to come from the
> process (the hand, the palette, the physics, the painter's decisions), at every scale, and not from noise sprinkled
> on a perfect result (that's still a formula).

The project's yardstick is Alice's own, from a round of studies: **"less digital and more bad painter."**

## Why it works

**Every mark is a decision, and the picture is the sum of thousands of them.** One prompt produces a picture that is
plausible at a glance and hollow on inspection. A thousand deliberate strokes, each made after looking, produce
something that holds up when you get close — because the unevenness is where a hand would put it, not sprinkled on.

**Looking is a tool.** The loop is: paint a passage, step back, look, decide, keep or paint over. The painters said the
looking and undoing "felt like painting", and that drawing shapes felt "like programming" — which is exactly the split
this project wants: the model does the seeing and deciding, the code does the geometry.

**Constraints produce a coherent look.** Fourteen tubes, finite hand time, paint that sets between sittings, one
palette. The palette is small enough to learn and the time is long enough to revise, and the result reads as one
painter's work rather than as a sample from a distribution.

**Honest failure is part of the publication.** Sessions ran out of API credits mid-painting and the pages say so.
A model with a bug that made it look at stale images (MiMo saw the wrong image in 147 of 158 looks) is recorded rather
than hidden. Alice judges blind, before the keys are opened, and AI critics score independently.

**The log is the artefact.** The painting is reproducible, inspectable and diffable. You can read what was tried and
abandoned — which is the part a one-shot generator throws away.

## Context

One person, three weeks, ~21 rounds between 22 September and 12 October 2026, **75+ paintings by 14 models**. Claude
Opus 5.5 painted 53 of them and won most blind comparisons.

Cost is real but not absurd: the site reports **≈$10–13 per painting** at list prices for a full Friedrich session
(41–58 minutes of painting), and the repo prices a "typical" Opus 5.5 painting at ≈$30 and a "heavy" one at ≈$60. Some
sessions died when credits ran out; one painter, Gemini 3.8 Flash, noticed the automatic critic in its own harness.

What the rounds found about models, which matters for anything else built this way:

- **Left free, they converge.** Six models asked for a free subject produced the same still life of jugs and lemons;
  asking Opus to plan a painting with no tools, it chose jug and lemons 6 times out of 6. Of 65 titled paintings, 31
  had *evening, dusk, twilight* or *sunset* in the title.
- **Given the same brief, six models painted six leafless trees.** Two Opus painters six hours apart produced
  near-identical compositions without seeing each other's work.
- **The way out is constraint**, not encouragement: a specific affiliation, a narrow commission, an ordinary subject,
  and a tool that refuses to do the work for you.

## What Autumn takes from it

Hers, quoted and organised from the conversation.

**The goal is assets for this game, not art for its own sake.** This is the correction that makes the whole project
different from stillwet:

> we are not trying to see "how good of art can it make" we are tryign to get it to help us generate assets for our
> game. kind of a different goal.

**The log stays.** Every iteration is kept so a piece can be forked and continued rather than restarted:

> we keep track of everything, every iteration, so if needed we can fork a piece and continue drawing based off of it.

**Undo is wanted, carefully.** She is not taking stillwet's no-undo rule as written:

> i think we might benefit from an undo, but that will take some nuance.

**She steers, but slowly and loosely.** Present, not in the way:

> The art room needs prompt steering inputs as well so i can check in and steer things.
>
> i think i do want to loosely be in teh loop, but not the point where it slows down the art proces. i think it should
> be able to work for a long time.

**Guidance is the input, and it is not optional.** She rejected the idea that an asset can be looser than a painting:

> thats the wrong instinct. it still needs to be tight. i think us giving good guidance like our framework drawing that
> i do, a list of what is needed, maybe a few lines of description abotu the world, all of that is very much needed as
> input before we get started with it.

**Budget decides the model, and the model is not the expensive one.**

> we might give it a try using claude. but the real model that will very likely be used is you, deepseek v4.1 flash
> 1017. we can get it form opencode go. a go sub is 10$. i could get a second one that is just used for this, and it can
> rip thru tokens like crazy. wont be as "nuanced" or detailed as claude, sure, but itll cost a hell of a lot loess. and
> thats the point here. we are balling on a BUDGET. we are trying to get done what we CAN WITH WHAT WE HAVE. not trying
> to go overboard.

A stillwet sitting at $10–60 is "very expensive" by her reckoning and is not the shape of this project.

**It runs on the homelab, not on her laptop.**

> i think we could stick this one the homelab to run. it doesnt need a lot of compute or memory, we coudl write it in
> rust liek stillwet, and we could let it rip there in quiet. that way it can run for a long time and i dont have to keep
> my laptop open. we dev it on the laptop, but then we ship it to the homelab.

## Where it points

- **A studio for Rig's assets, not a generator.** The tools would be: a pixel or tile grid to paint into, a palette of
  named colours with piles mixed from them, a `look` that returns the tile as a 3×3 repeat and the asset in a lineup,
  a `probe` in numbers, the tile gate as a tool the painter can run itself, and a journal. One asset per sitting, an
  hour, many passes, no undo.
- **The asset becomes a log.** A script of decisions, committed to the repo, replayable, diffable — which is the same
  argument that chose Godot and GDScript (D54), and it means an asset can be revised after a review comment instead of
  regenerated.
- **The failure mode to avoid is the one we already hit.** Our texture work this session was one-shot generation
  followed by a crush: plausible at a glance, hollow at 64 px, and the model never looked at what it had made. This is
  the opposite process.
- **Open question:** whether a painting-style studio transfers to something as small as a 64 px tile, where there is
  very little room for a "hand". It may need to be a whole asset — a sprite, a prop, a room — rather than a single
  material.
