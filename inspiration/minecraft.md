# Minecraft

**Mojang · alpha 2010, full release 2011 · everywhere** — the raw-material world, and the reference for automation that
is built rather than configured. She named the **Create** mod specifically.

## What it is

A sandbox of blocks. Two verbs, mapped to two buttons: **mine** and **craft** — destruction and creation. There are
almost no goals. You are placed in a generated world with nothing but the title as a clue about what to do.

**Create** is a large mod for it — 222 million downloads over seven years, which makes it one of the most played
things in gaming — that adds mechanical automation: water wheels and windmills for power, shafts and cogwheels to
transmit it, belts, presses, mixers, drills, harvesters, deployers. Its own description is the important part:

> Aesthetic Technology that empowers the Player. The added elements of tech are designed to leave as many design
> choices to the player as possible. With Create, the game isn't played inside a bunch of UIs, it challenges you to set
> up contraptions of animated components working together in many possible arrangements.

That single sentence is why it is the automation reference rather than Factorio. Factorio is a machine you configure.
Create is a machine you **build, in space, out of parts you can see moving**.

## Why it works

### 1. The world is made of its own resources, literally

Mining is not an abstraction. You look at a thing, you hit it, and the thing becomes a cube of itself: a tree becomes
wood, a cliff becomes granite, a beach becomes sand. **The world's material vocabulary is its visual vocabulary.**

That is a very different relationship to resources than a loot table. It means a player can look at a landscape and
read what it is made of, and it means building something is a claim about where you have been.

### 2. Almost no goals is a design position, not an absence

> Minecraft places its players in the game's world with few directives… Rather than being told a story through the
> experience of playing a game, Minecraft acts as a canvas on which the players can write their own narrative.

The world supplies pressure without supplying direction: **night falls**, monsters appear, and suddenly building a
shelter matters. Survival gives industry a purpose without ever issuing an instruction — "the threat of the nighttime
monsters brings focus to your industry".

Note that this is a game with no story in the usual sense, and it is not our model. But the *mechanism* — the world
applies pressure, the player supplies reasons — is directly relevant to D38's "events as state".

### 3. Redstone: a system designed to be understood

Notch's own note on the redstone repeater is a small masterclass in designing for legibility. It was built as a diode,
then given a configurable delay; the candidates were delays of 1, 2, 5 and 7 ticks, which were mathematically better
at covering the full range, and the community pointed out 1, 2, 5, 6 would be better still. He shipped **1, 2, 3 and 4**
anyway:

> those would require the lowest number of repeaters to create all delays from 1 through 10… but ultimately I chose 1,
> 2, 3 and 4 because it was more straightforward and easier to understand.

The better-optimised numbers lost to the ones a player could hold in their head. That is the same instinct as Portal
2's "more complex, but not harder", arrived at independently, in a game with no tutorial at all.

### 4. Automation you can watch

Create's power system is **stress and rotation**. Water wheels and windmills make it, shafts carry it, cogwheels change
its direction and speed — big-to-small speeds it up, small-to-big slows it down and raises torque. Most of its blocks
have **no GUI at all**: you right-click an item into a depot, or drop it in, and watch. Engineer's goggles show you the
stress budget.

The consequence is that a factory is a *place*, with a silhouette, that you can walk into and diagnose by looking. It
also means the whole system is legible to a player who has never read a wiki, because every part visibly turns.

### 5. The engineering is where the fun is, not the output

Notch on why redstone and farming exist: he designed them "specifically with engineering in mind… These systems create
gameplay out of understanding how the game works."

The reward for understanding the system is not the iron. It is the moment the contraption runs.

## Context

Created by Markus Persson, alpha in 2010, full release in 2011 with the Adventure Update adding The End. Sold to
Microsoft in 2014. The most commercially successful game of its era by a wide margin, and the ur-example of a game whose
developer did not predict its audience.

Create is made by a separate team (simibubi and contributors), is genuinely huge, and has become a platform of its own
with addon mods for power, cooking, and trains.

## What Autumn takes from it

Hers, recorded 2026-12-03 — picked and quoted.

**Wanted: materials as the visual language.** What a place is made of should be readable by looking at it — the world's
substances are its vocabulary, and a room can say what it is for before anything is said.

**Wanted: automation you can see.** Contraptions in the world that visibly turn and move — D48's Create-mod instinct,
not machines operated through a menu. A thing that turns is a place; a menu is a menu.

**Wanted: simple beats clever.** The number a player can hold in their head wins over the efficient one, every time.
This is the same lesson Portal 2's design talks teach, from the opposite direction.

**Wanted, with the caveat attached: take the resources, not the silence.** The narrative absence is the caution, not the
goal. What is borrowed is resource legibility and mechanical automation; she wants a story, and Portal 2 and Wayfarers
are the references for that.

**Wanted, and unresolved: survival as pressure.** She kept this one, and it is a live tension rather than a decision,
because Minecraft's pressure *is* a meter — hunger, health, nightfall — and D45 forbids counting. If the game ever needs
the adrenaline of a fight it might lose, D45 is reopened deliberately. It does not get eroded quietly by a survival
system arriving with the furniture.


## Where it points

- **Automation was her idea**, tied to Create and to Factorio (which she has not played). It answers three open
  questions at once: what the late game is for, what a large quantity of raw material is *for*, and what the suit is
  for once exploration is done. Recorded as D48, proposed.
- **Visible over configured** is the right instinct for a third-person game where you have hands. Anything operated
  through a menu is a menu; a thing that turns is a place.
- **The suit is the heavy lifter for the factory.** Automation gives it a domestic job that is not combat, which the
  design currently lacks — there is nothing yet for a several-metre machine to do at home.
- **The world's material vocabulary as visual vocabulary** is a cheap, powerful idea for an authored world: what a
  place is made of should be readable from looking at it.
- **Redstone's chosen numbers are a warning about the opposite of good design.** Simplicity for the player beat
  efficiency for the system, every time, in both this and Portal 2.
- One caution. Minecraft is a game with essentially no narrative and it is the most successful sandbox ever made, which
  makes it easy to over-read. What we are borrowing is *resource legibility and mechanical automation*, not the absence
  of story — she wants a story, and Portal 2 and Wayfarers are the references for that.
