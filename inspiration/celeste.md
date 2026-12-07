# Celeste

**Maddy Makes Games (Maddy Thorson, Noel Berry and a small team) · 2018 · PC, consoles** — named by her as the second
half of the Stardew thought, and not yet played. The craft reference for how a small room can feel good, and the
clearest published account of a game choosing to be *forgiving* rather than easy.

## What it is

A single-screen platformer about a young woman climbing a mountain and arguing with herself on the way up. Each room
is one screen, entered from a door or an edge, and left by solving it. Death is instant, restart is instant, and there
are no lives, no timers and no score.

The verb set is tiny and the whole game is built from how three moves interact:

- **Jump** — an ordinary jump, but the shape of it is tuned.
- **Dash** — a burst of speed in any of eight directions, usable once in the air, recharged by touching ground.
- **Climb** — grip a wall and move up it, paid for from a stamina pool.

Every room is a small problem about which of the three to spend, in what order. Because the moves all produce vertical
progress but cost different things, most rooms can be solved more than one way.

## Why it works

### 1. The game does what you meant, not what you did

This is the most transferable thing in the note, and the team published it themselves as a list. Their own summary of
the principle:

> A lot of our intentions with coding were based on what we think the player wants to do. […] Instead of "miss and
> you're done", we want to make the difficulty about the environment and levels.

The specific techniques, from their write-up *Celeste & Forgiveness*: **coyote time** (you can still jump briefly after
walking off a ledge), **jump buffering** (a jump pressed just before landing fires on the landing frame), **halved
gravity at the jump apex** (more time to adjust, and it looks better), **corner correction** on both jump and dash
(clipping a corner nudges you around or pops you onto the ledge rather than stopping you), **momentum storage** from
moving platforms, and **a wall-jump window two pixels wide** — which sounds absurd until you remember the game canvas
is 320×180, so that is a quarter of a tile.

None of these make the game easier in the sense of removing challenge. They remove the *feeling of being cheated*. That
distinction is the whole thesis: the player should always lose to the room, never to the controls.

### 2. Rooms are screens and dying is free

Every room is exactly one screen. Every screen is a checkpoint. Failure costs a fraction of a second. This is the
cheapest possible retry loop and it changes the emotional register completely — you cannot be afraid of a room you can
restart before you have finished flinching.

It also means the level designer's unit is a single frame of the game, which is a profoundly smaller thing to get right
than a level.

### 3. Hard-looking easy rooms and easy-looking hard rooms

A deliberate trick, described in interview: rooms that require precise execution are made to *look* obvious, so the
player believes it is possible and tries again; rooms that are actually simple are dressed to look intimidating, so
finishing them feels like an achievement. Difficulty is a presentation choice layered on top of the real difficulty.

### 4. Levels are permissive, because players do not obey

Thorson has said she originally designed rooms with one intended solution and playtesters reliably found another. The
design response was to widen rooms rather than narrow them:

> because rock climbing uses your body and everyone's body is different, routes in rock climbing are usually designed
> loosely enough that they can be solved in a lot of different ways.

The result is a room that supports an ordinary route and a harder, faster route, which is how the same level serves a
first-time player and a speedrunner. Their playtesting process for this was blunt: build, hand it to a friend, watch
where the bad placement is, fix it, hand it back.

### 5. The resolution was chosen first, and scaled by an integer

The pixel artist, Pedro Medeiros, picked **320×180** as the game canvas before drawing anything, and the game draws
sprites at that size and then scales the whole canvas to fit the screen — 6× for 1080p. He is explicit about why the
integer matters: scaling pixel art to a non-integer resolution produces a jagged image. The lesson is that the
resolution is a *project-level constant*, decided up front, not a per-asset preference.

### 6. The mountain is the story and the mechanic is the metaphor

Climbing is what the character is doing and what the game is about. The difficulty is the subject. This is the cleanest
example available of a mechanic that is not decorated by the theme but *is* the theme.

## Context

It began as a **PICO-8** game made by Maddy Thorson and Noel Berry in **three or four days** in August 2015, working as
roommates, originally titled *Everest*. PICO-8's screen is 128×128, so the first version was deliberately tiny. They
released it, left it alone for a few months, then rebuilt it without PICO-8's restrictions. The plan was a few months;
it took about **two years**, and the team has been open that the timeline was never realistic and that they spent the
second year believing it would be finished next month.

Released 25 January 2018. Built by a small team around two programmers — the full game added a dedicated pixel artist,
an artist, a composer and others to the two-person jam team. The original PICO-8 version ships inside the finished game
as an unlockable, retroactively called *Celeste Classic*, and porting it in took about a day.

The story is drawn from Thorson's own experience of anxiety and depression, which is why the game's subject and its
difficulty are the same thing. The game includes an **Assist Mode** that lets a player slow the game, add dashes or
become invincible — a design decision worth noting for a project that has already decided against numeric pressure:
accessibility was treated as a supported way to play, not a concession.

*Sales figures for Celeste were not verified for this note and are deliberately omitted.*

## What Autumn takes from it

Hers. Written after reading this and discussing it. Unattributed means unverified. **She has not played it**, so this
section waits until she has — the research is here so she can read it first.

## Where it points

- **It is a craft reference, not a world reference.** Celeste has no town, no valley and no cast to speak of. Everything
  we want from Stardew, Celeste does not have. What it has is the best available account of how a *room* feels good.
- **Forgiveness is a general principle, not a platformer one.** The list translates directly: walking into a doorway
  should not snag on the jamb, a walk around a corner should not stop dead, and a misplaced input should bend rather
  than fail. In a top-down game this is collision and input handling rather than jump physics, and it is cheap to get
  right at the start and miserable to retrofit.
- **Room-sized units, instant transitions, no loading between them.** D89's doors should open like this — a step and
  you are somewhere else — rather than like a corridor.
- **320×180 is a concrete precedent for the open resolution question** (D94), chosen for the same reason we are
  choosing one: a fixed canvas that scales by an integer, decided once for the whole project.
- **[proposed] The permissive-room lesson is about playtesting, not about rooms.** The transferable habit is
  "build a small thing, watch someone else use it, widen it", which applies as much to an interface or a haul loop as
  to a platforming challenge.
- **Assist Mode is a precedent for a game with no difficulty settings**: accessibility can be designed in as a first
  class option without changing what the game is.
