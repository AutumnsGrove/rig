# Grim Fandango

**LucasArts · 1998 · Windows** — the art reference. A pre-rendered-era look that turned the limits of late-90s 3D
into a style, and the proof that a *split* look — painted places, simple actors — can carry a whole world.

## What it is

A graphical adventure in the Land of the Dead. Manny Calavera sells travel packages to the newly dead, and the plot is
a noir: a corporation, a contract that is not what it says, a man digging into a conspiracy with no authority to dig.
The player walks Manny through roughly ninety locations, talks, picks things up, combines them, and solves puzzles in
the adventure-game tradition. There is no HUD and no combat.

The look is the reason it is on our list, and it is two technologies in one frame:

- **Places are pre-rendered.** Every set was built as 3D geometry, lit, and rendered out to a flat image. The game is
  a slideshow of photographs of rooms that no longer exist.
- **Actors are real-time 3D.** Manny is about **250 polygons**, and the game is roughly fifty characters against ninety
  sets. Characters are small, faceted, and move in three dimensions against backgrounds that do not.

The art direction is a deliberate mash-up, and it is documented as such by the studio: Mexican Day of the Dead
folklore and *calaca* figurines, the *Nightmare Before Christmas* silhouette, Art Deco interiors, Aztec and Mayan
architecture, film-noir staging, and Ed "Big Daddy" Roth hot-rod exaggeration for the vehicles.

## Why it works

### 1. It made the technical constraint into the art direction

The characters are skeletons, which is not a coincidence — it is the solution to a rendering problem. Skin and hair
and human faces are exactly what late-90s real-time 3D could not do. Bones are pointy, hard-edged and faceted, so a
low polygon count reads as *correct* rather than cheap. Schafer's summary of the approach:

> Instead of fighting the tech limitations of 3D, you have to embrace them and turn them into a style.

Faces are not modelled at all. They are **painted onto the texture map**, and characters "speak" by manipulating that
texture rather than by moving geometry. It is the cheapest possible face, and at the resolution the game ran at it was
indistinguishable from the alternative.

### 2. The split is what makes it look expensive

A painted place with a simple actor over it is a cheat that reads as richness: the frame is detailed everywhere the
player is not, and the player never looks closely at the thing that had to be cheap. Holding the actors back also
keeps the *world* in charge of the mood.

### 3. Pre-rendering bought iteration, not just fidelity

The stated reason for rendering the sets from geometry rather than painting them was economic and practical: a
workstation could produce images *"far more quickly than an army of pixel artists, at a fraction of the cost per
image"*, and a scene could be re-shot from a new angle **by changing a few parameters** instead of redrawing it. It is
the ancestor of the argument we have been having about slicing a painted map — the point was never the resolution, it
was that the expensive thing became a parameter.

### 4. Readability was engineered

Manny's head turns independently of his body so the player's eye is drawn to the object worth looking at. There is no
HUD, no highlight system and no tutorial. Attention is directed by animation and by the composition of the frame,
which is a discipline a small project can adopt cheaply and a large one usually forgets.

### 5. The remaster is a cautionary tale about resolution mismatches

The 2015 remaster repainted the character textures at higher resolution and re-lit the character models with a new
dynamic system, and **left the original pre-rendered backgrounds alone** — the art director is explicit that the new
lighting "primarily affected the real-time 3D character models", with a few tricks used to project new real-time
shadows onto the old images.

The result is the failure mode to avoid: the actors got sharp while the places stayed soft. Rock Paper Shotgun's
review of it describes models from a newer game "superimposed over an older game's environments", and notes that in
the wide birds-eye shots it "could look like someone who stuck a papercraft figure to my monitor". The reviewers who
preferred the original mode said so because the characters then *blended in*.

At least one reviewer also argues the remaster's new lighting flattened shadowplay that the original had baked into
its textures, and that this cost the game some of its noir. That claim is contested and we are reporting it as a
claim, not a fact.

## Context

LucasArts, released the last week of October 1998, in active development for almost three years from a concept in
summer 1995. It **cost as much as $3 million**, at least two and a half times *Full Throttle*, and was "way behind
schedule and way over budget" by early 1998, with crunch described as "protracted and brutal even by the industry's
usual standards".

The engine was new and written for this game. **Bret Mogilefsky** concluded that SCUMM could not practically be
adapted to 3D and got permission to build a replacement — **GrimE**, pronounced like the synonym for dirt. It mixed
pre-rendered and real-time 3D, borrowed code including from *Jedi Knight*, and used **Lua** as its scripting
language. In the remaster, a new point-and-click interface was reportedly implemented in in-engine Lua scripts without
re-programming the engine at all.

3D was chosen for two reasons, and the honest one is the second. Schafer's stated motive was cinematic — dramatic
angles, close-ups, putting the player *in* the world rather than looking down at it. The practicality was that 3D
sets could be re-angled by parameter instead of redrawn, which was cheaper per image and pointed at the PlayStation's
much larger installed base. That plan failed: **GrimE was too demanding to port to the PlayStation**, and the game
required a high-end PC at a time when that probably cost it sales.

Commercial performance is genuinely disputed. The long-standing story is that it flopped; Schafer later said it sold
close to half a million copies; the Digital Antiquarian's reading is that somewhere around a quarter of a million is
plausible. The adventure market was contracting regardless. Critically it was received rapturously — story,
characters and setting praised, interface and puzzle problems mostly relegated to a paragraph at the end of reviews —
and it now appears on best-adventure lists, sometimes at the very top, while being described in the same breath as a
"promising might-have-been" on the strength of its puzzles.

## What Autumn takes from it

Hers, quoted and organised from the conversation. The direction came first and the research was commissioned to check
it, so this section is partly a verdict on that research.

**The split, and the specific reason for it.** She named this before the note existed:

> i think a split between painted and pixel art would be great. research grim fandango remastered. look at its art
> style. that is something i would love to gun for. its detailed ENOUGH but it is still simple due to technical
> constraints at the time. that like... ps1 era graphics.

"Detailed enough" is the whole brief. Not maximal, not minimal — a level of detail that reads as rich without being
costly, because the cost was never a choice in the original.

**The research confirmed the direction rather than redirecting it.**

> grim fandango. YES. the research direction does confirm a lot of what i wanted.

**Noir is an influence, not an identity.** This is the one place she pulls back:

> i like the noir feel as well, but i dont think we lean on that one as much. its as nice INSPIRATION. buyt not
> something we confidently run headstrong into and say "this is us".

So the look transfers. The *register* — contractor, claim, a past that will not account for itself — is available and
welcome, but it is not to be adopted as the game's stated position.

**The cheap treatment is for the duo only, and faces are a known problem.**

> we do plan to have npcs which will have regular human faces or whatever races we have here. so yes, we will have to
> encounter that, just not for our dynamic duo. the other people can still get the grim fandango treatment.

## Where it points

- **The split is our look, and it is enforceable.** Painted place, simple actor, both pushed through one resolution
  and one palette so they cannot drift apart — the Remastered failure is a rule, not a risk, if we make the shared
  degrade step structural.
- **Design the characters so low detail reads as correct** rather than as a compromise. Our two leads already do:
  a person in industrial hardware and a machine. Neither needs a face rendered well.
- **[open] NPCs are the exception and we know it.** Other people in this world have ordinary faces, and some are not
  human. The duo gets the Grim treatment cheaply; the cast does not, and the cost of faces has not been solved yet.
- **Embracing a constraint has to be a choice, consistently.** The original constraints are gone — we can render
  anything. What makes an era look *deliberate* rather than *dated* is applying its limits uniformly, including to the
  things that did not originally have them.
- **[proposed] The map is a parameter, not a drawing.** Grim's sets were re-shot rather than redrawn. Ours should be
  sliced, re-graded and re-composited in code, so changing how a map looks is a setting rather than a repaint.
