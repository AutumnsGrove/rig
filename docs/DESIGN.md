# Design

A living document. This is raw thinking, not a spec — it is expected to contradict itself, and it is expected to be
wrong in places. Each pass through it gets committed.

## The pitch, as it stands

An open world you live in and gather from, driven by a story you actually follow: quests, NPCs, places. Big enough
to get lost in, possibly more than one world, with a way to travel between them. And you do it in a suit — something
that makes you feel larger than you are, without losing the agility of being small.

## Pillars named so far

Nothing here is settled. These are the loves she reaches for, in her own words.

1. **An open world that feels alive.** Guild Wars 2 is the reference: the world keeps doing things whether or not
   you are the one doing them, and rewards arrive for wandering as much as for questing. "Walking around and start
   to get achievements for various things."
2. **Gathering, and making something out of it.** Minecraft and Astroneer: resource collection as the spine, not a
   side activity bolted onto combat.
3. **The suit, which you are not required to be in.** Titanfall 2 is the emotional reference — "makes you feel
   bigger than you are as just a pilot" — but inverted: instead of the big thing being separate from you, *you* have
   the abilities of the larger counterpart. Subnautica's powered suits are the mechanical reference. It is a power
   fantasy about embodiment, not about vehicles. And crucially: **you can be inside it or outside it.** See below.
4. **Puzzles embedded in the world.** Portal 2 for how a puzzle can be a story beat and how the solution feels
   inevitable; Guild Wars 2 for puzzles that live in the terrain instead of in a menu, so you stumble into them.
5. **Story that earns its place.** Portal 2 again: the story is not cutscenes between gameplay, it is the reason the
   gameplay is shaped the way it is.

## The suit, in and out

Her correction, and it is load-bearing: "you dont HAVE to be in the suit. i think that is a point here. you can be
within it, or outside of it."

That single line moves the suit from an item to a **mode of play**, and it comes with a design obligation attached.

### The suit has to be lossy

The moment you can leave the suit, every player will opt out of it — permanently — unless the world punishes that,
and a world that punishes it is a world that nags. So the better answer is the opposite: **being outside has to be
worth doing.** Something must be better, not merely possible, on foot.

The suit gives power and takes away verbs. Naming what it takes is the design work, and it is the fork that
currently matters most: agility and reach, human-scale conversation, quiet, the ability to be *small*.

Whoever wrote the two of them is careful that the choice stays live. If the suit is strictly superior, it is not a
choice, it is a delay. If it is never worth wearing, it was never a pillar.

### The world must be built at two scales

A world you walk and a world you pilot through are not the same level. Titanfall's maps are the clearest existing
statement of this: pilot routes and titan routes are woven through the same space, and reading which corridor you
are in is half the navigation. Subnautica does the same with seamoth and on-foot cave systems.

This is a wonderful constraint and a genuinely hard one. It means terrain authoring, doorways, sightlines and even
NPCs must hold up at two sizes at once — and it means the answer to "can we afford this" depends enormously on
whether the game is 2D or 3D.

### Open sub-questions

- What does being outside give you that the suit cannot?
- Is the suit always available, or found, earned, bought and lost?
- Who is in there with you — if anyone and anything? Titanfall's titan was a character. Ours need not be.
- Is there gear *between* foot and suit — an exoskeleton, a lifter, a small rig?
- Does the suit enter the story, or only the mechanics? Portal 2's answer would be "the story."

## Influences

Raw list, in the order raised. Not yet researched — the notes in [`../inspiration/`](../inspiration/) are what turn
these into usable lessons.

| Game | What it is being pulled for | Researched |
|---|---|---|
| Minecraft | Resource collection, an open world that is a raw material rather than a set | no |
| EVE Online | Scale, space. **Needs clarifying** — see open questions | no |
| Guild Wars 2 | A world that is alive without you; ambient reward and achievement; puzzles in the world | no |
| Titanfall 2 | The pilot/titan feeling: more than you are, still nimble | no |
| Subnautica | Powered suits as a mechanical fantasy; exploration gated by preparation | no |
| Astroneer | Space, planets, gathering, a soft and physical relationship with terrain | no |
| Portal 2 | Story through puzzles; puzzle design as narrative | no |
| Stardew Valley | Not a design reference — a **production** reference. See below | no |

## Open questions

- **"The suit in that one"** — two Subnautica suits were mentioned. Which one, and what is the second thing?
- **EVE Online** — is the pull its *scale and player-driven economy*, its *space as a place to be*, or the fact that
  it is a world where other people matter? These lead to very different games.
- **Multiplayer or single player.** Not yet raised, and it changes the cost of everything above by an order of
  magnitude.
- **Combat.** Raised only indirectly, through Titanfall. Is this a fighting game?
- **2D or 3D, and camera.** The single most consequential question, and the one currently being asked.
- **Design language.** Explicitly unknown by her own account. Fine — it follows from the above.

## Decisions

None yet.

## The engine question

She asked whether this could be code-driven without Unity or Unreal, the way Stardew Valley was.

**Stardew Valley was not written without an engine, but it was written without an *editor*.** It is C# on XNA, and
later MonoGame — Microsoft's game framework. XNA/MonoGame handle the window, the input, the audio, the sprite
drawing and the content pipeline; ConcernedApe wrote the game itself: tilemaps, collision, crop growth, NPC
schedules, dialogue, the save format. It is one person writing a game, not one person writing a renderer.

Two things made that tractable, and neither is free here:

1. **It is 2D on a fixed grid.** A 16×16 tile world with no physics engine, no streaming, no lighting model, no
   animation state machines, no cameras that move in three axes. Collision is "is this tile solid".
2. **The scope was deliberately small in space and enormous in content.** One valley. The depth is in the writing,
   the systems and the years of polish — not in the world's technical complexity.

So the honest answer is a scale, not a yes or no:

| Route | You write | Frameworks | Cost |
|---|---|---|---|
| **Engine** | Just the game | Godot, Unity, Unreal | Least, and it is not close. Engines are the accumulated labour of hundreds of people |
| **Framework** | The game + its systems, on top of someone else's window/input/audio/draw | MonoGame, raylib, Bevy, LÖVE, FNA | Feasible solo for a 2D game. Hard for 3D |
| **From scratch** | Also the renderer, the physics, the asset pipeline, the editor | SDL2, Vulkan, wgpu | A decade, for this scope |

**This is not the decision to make yet.** Engine choice is downstream of 2D-or-3D, which is downstream of the suit
and the camera, which is downstream of the feeling. Deciding the engine first is how projects die: you spend six
months building the thing that would let you start, and never start.

The plan is to answer the feeling questions, then prototype the smallest possible thing that tests whether the
feeling is achievable at all — before any of it is called an engine.
