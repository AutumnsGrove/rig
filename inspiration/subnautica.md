# Subnautica

**Unknown Worlds · early access 2014, released 2018 · PC, consoles** — the reference for a powered suit that is genuinely
a suit, and the proof that a world can have enormous weight with no combat in it at all.

## What it is

An open-world survival game set in the shallows and depths of an alien ocean, after your ship is destroyed. You gather,
craft, build, and descend. The world is handcrafted rather than generated: a dozen or so biomes inside a dormant
volcanic crater.

Three vehicles, and the third one is why it is on this list:

- **Seamoth** — a small submersible. Fast, fragile, shallow.
- **Cyclops** — a mobile base. Huge, slow, a home you drive.
- **PRAWN suit** — an exosuit. Walks. Drills. 900 m crush depth, 1,700 m fully upgraded. Bad at swimming, bad on
  land, enormous in a fight, and the only way into several places.

Every vehicle has a **crush depth** that upgrades raise, and you have to get out of all of them to gather and to fit
through tight spaces.

## Why it works

### 1. Depth is a lock, and equipment is the key

The progression loop is explicit in the design talk: *"submarines, which let you go deeper. Air tanks… so you can stay
underwater longer. Which means you can go deeper, which give you access to more loot."*

The gate is not a level requirement, it is **physics** — pressure, and how long you can breathe. Rarer materials are
not "higher tier", they are *further down*, and the only way to survive further down is to have built the thing that
was only buildable with what you found shallower. It is a perfect lock-and-key loop because the world itself is the
lock.

### 2. Oxygen is the constraint that makes the whole ocean tense

You start with **forty-five seconds of air.** That single number does more atmospheric work than any monster. Every
greedy extra scoop of ore, every cave that goes deeper than expected, every vehicle that gets damaged at depth turns
into a count of breaths.

The design paper's framing is worth carrying: *"you have to go down there, you can't tell if you're prepared, and
there's no guarantee you'll make it back."* The dread is not in the creatures; it is in the arithmetic.

### 3. The suit is designed to make you feel wrong about your own size

The PRAWN suit's own in-fiction description is the best sentence anybody has written about this feeling:

> It is normal when first piloting a Prawn suit to feel a sense of limitless power. Prawn operators receive weeks of
> training to counteract this phenomenon. You will have to make do with self-discipline.

Note what that does. The power fantasy is stated, acknowledged, and then framed as a *hazard to the operator* — and it
is delivered by the suit itself, in a line of dialogue, not by a tutorial. **We have an AI in the suit. This move is
available to us directly.**

### 4. The suit is deliberately bad at things

The PRAWN is slow vertically, useless at swimming, and worse than walking on land — its thrusters are nearly useless
on the surface. It is not an upgrade over your body; it is a different tool with different failures, and the Cyclops
exists because the PRAWN cannot cross open water on its own.

That is our lossy-suit principle, shipped and working, in a game that did not have to invent reasons for the player to
get out — the geometry and the crush depth did it.

### 5. No combat, and it still has teeth

They built it without guns, on purpose, after a violent news event made the director want to make something less
violent. Creatures are "overwhelming obstacles to be avoided" rather than enemies to fight. Only small fish can be
killed, to eat.

And it is still described as one of the most frightening games of its decade. The dread comes from four psychological
hooks the studio named themselves — **thalassophobia** (the sea), **megalohydrothalassophobia** (large things
underwater, chiefly the enormous burning wreck of your own ship), **submechanophobia** (man-made objects underwater),
and **acrophobia** (a drop-off in front of you).

For us this is the important proof: **a game can be heavy and frightening without being a combat game**, and the
mechanisms are scale, depth, breath, and being far from safety.

### 6. Guiding without markers

Two techniques worth stealing. The world's most vertical structures — tall vines — grow **only** in the kelp forests,
so they are pretty scenery and a signpost downward at the same time. And the story is told in **several parallel
threads** (the crashed ship, a radio signal, the survivors who came before you, the alien precursor) that can be
encountered in almost any order, so the player assembles a narrative in their own sequence without being walked
through it.

Their design rule, stated flatly in the slides: *"Never tell the player what to do… frustration leads to
exhilaration."* They also name the tension honestly — the *"wiki problem"*, where letting players discover everything
means many will look it up instead.

## Context

Unknown Worlds, previously known for the *Natural Selection* mod. **Early access December 2014 on a $3M budget**, three
years and roughly thirty "headliner" updates, then 1.0 in 2018 on a $10M budget. Over four million copies and $60M+
gross. Around 28–30 people in the credits.

The world was **handcrafted, not procedural**, and the decision was made from a marketing test: they built one small
environment by hand to show at PAX — with no real game loop in it — and the reaction was strong enough that they
abandoned procedural generation. The stated conclusion was that people are afraid of the ocean, and a believable ocean
has more emotional impact than anything a generator can produce.

Their prototyping shorthand is worth adopting wholesale. They distinguish a **minimum viable product** from a
**minimum *crappy* playable** — the smallest thing that is actually fun rather than merely complete — and then count
**minutes of fun**, extending it deliberately:

| Time | What exists |
|---|---|
| 5 min | music at the main menu |
| 20 min | swim, explore one biome, collect loot |
| 40 min | mobile raft + fabricator, craft a knife, harvest kelp |
| 1 hr | the raft now looks like a sub and can be driven |
| 2 hr | dive to a new biome for better loot, craft a submersible |
| 4 hr | vehicles can flood, weld repairs, grow kelp to add oxygen |

## What Autumn takes from it

Hers, quoted and organised from the conversation.

**Wanted:** multi-linear story threads, and a suit that is bad at things.

**Notably not wanted:** the AI narrating the power fantasy, and "heavy without combat" as a stated goal. The first is
the more interesting refusal — the power-fantasy line is a good line, and she declined it anyway, which suggests the
suit should not be *telling* you how to feel about it.

**Also declined, from this note's own argument:** the counting constraint. See D45 — no timer, no meter.

## Where it points

- **The PRAWN's power-fantasy line is a gift.** Our suit has a voice that cannot refuse a question and is honest. It
  can tell you that feeling enormous is a known hazard. That single move does the "feel bigger than you are" work in
  fiction rather than in UI.
- **Five things the suit is bad at** is not a design flaw to manage, it is the feature — Subnautica ships a suit that
  cannot swim, and the game is better for the gap.
- **Oxygen's job could be ours to fill.** We have no stamina, no fuel (D14), and no breath. The equivalent constraint
  in our game is probably *distance from safety* or *being seen* — and whichever it is, it should be a number the
  player is always counting.
- **Handcrafted over generated** is a direct argument for authoring our world, and it was proved with a marketing test
  rather than an argument.
- **The multi-linear story** is a good fit for an open world with a crew: several threads, discoverable in any order,
  assembled by the player.
- **"Minimum crappy playable" and minutes-of-fun** is a better unit of progress than features, and it is how the first
  build (D34) should be measured.
