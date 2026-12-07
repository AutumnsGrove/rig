# Stardew Valley

**ConcernedApe (Eric Barone) · 2016 · PC, then everywhere** — the view and the production proof: one person, a small
valley, a low-resolution look, and enough content that people stay for a decade.

## What it is

A country-life RPG. You inherit a run-down farm, you clear it, you plant things, you meet the thirty-odd people in
Pelican Town, and you play however you like for as long as you like. There is no fail state and no clock that can run
out on you — days pass, seasons turn, and the game simply waits.

The loop is a day. You wake, you spend the day on whatever you have decided matters, the light goes amber, and you
sleep and get a fresh one. Underneath that sit five or six independent progression tracks — farming, fishing, mining,
foraging, ranching, and relationships — and the crucial structural fact is that **none of them gate another**. A player
who only fishes has a complete game. A player who only farms has one too.

Geography is tiny, and this is the part that matters for us. The valley is a small number of screens. There is no
wilderness to get lost in and no map to cross. The size of Stardew is its *content*, not its space: crop calendars,
weather, festivals, gift preferences, and schedules for every resident.

## Why it works

### 1. The world runs whether or not you are watching

Every named NPC has a daily routine that exists independently of the player — they walk to work, stand in a particular
place at a particular hour, go home. Seasons change what grows and which events happen. Birthdays are known, tracked
and missed. The player is not the engine of the town; they are a resident of it.

This is the cheapest possible aliveness, and it is entirely authorial: it is schedules and dialogue, not simulation.
It is also the thing that makes a small map feel like a place rather than a level.

### 2. Low resolution is a staffing decision

The game draws at a **16×16 tile size**, scaled up by an integer factor. Barone is explicit that this is what makes
the scope survivable:

> Sticking with the 16×16 tile size helps keep the amount of art manageable for a game with such a big scope.

That is the same reasoning as our own low-resolution split, stated by the person who shipped one of the most content-rich
2D games ever made. The constraint is not a look he chose and then paid for — the constraint is *why* there are thirty
characters and five hundred items.

### 3. He is honest that it was learning, not talent

Asked about the art, Barone describes a long incompetent period rather than a vision:

> At first, I had to really scrutinize the art to improve it. I was pretty bad at colors originally, and if you look at
> the early art for Stardew, it all has a sort of washed-out look to it. But after doing it for thousands of hours, you
> get a sort of "feel" for how to do it, which is really liberating.

And on the cost of that:

> part of that was me redoing pretty much everything in the game multiple times, because when I first started I had no
> pretty much no experience. I had never done pixel art before, I had just very little coding experience, and the
> earliest versions of the game were, in my opinion, pretty horrible.

On his next game he says he will deliberately **not** redo everything repeatedly, because the redoing was not
efficient — it was how a beginner gets to competent.

### 4. The grid is a creative constraint, and he names it

> I like how "discrete" it is. You're confined to (usually) a small grid of pixels and that creates a limitation that
> can breed creativity. In order to convey what you want, you have to find small, simple ways to do it.

### 5. Individual systems are deep and connected to nothing

Fishing is a whole game. Mining is a whole game. Neither is required. This is the opposite of a designed critical path
and it is why players report hundreds of hours: there is always a system you have not touched, and no guilt attached to
ignoring the ones you have.

## Context

Eric Barone, solo, under the name ConcernedApe. **Four and a half years** of full-time work, by his account at least
eight hours a day and up to twelve hours a day seven days a week, teaching himself pixel art, music and design as he
went. Budget was his part-time wage as an evening usher at a local theatre. Tools: Visual Studio, **C# on XNA**, the
**xTile** map library, Paint.NET for art, Propellerhead Reason for music. The game moved to MonoGame in 2021.

It was originally called *Sprout Valley* and was built explicitly as an answer to later *Harvest Moon* games, which
Barone felt had declined after *Back to Nature*. Chucklefish approached him roughly halfway through and offered to
publish, which let him focus on finishing.

Released 26 February 2016 on PC. **Over a million copies in two months.** 3.5 million by the end of 2017, 41 million by
December 2024, and past 50 million by early 2026. He did not use Early Access, deciding it did not suit the game. The
1.0 and 1.1 updates were also solo; from 1.3 onward he has worked with a small team, with multiplayer networked by a
then-Chucklefish programmer.

A detail worth holding onto for anyone planning a low-resolution look: the game's art was redone repeatedly during
development by someone learning as he went, and the finished product is what four years of iterating to a *consistent*
16-pixel grid produces. The look is not one pass of anything.

## What Autumn takes from it

Hers, quoted and organised from the conversation.

**What we are leaning on is mechanical, not narrative.** Her words:

> the part we are leaning on is mechanical, not as much lore and story wise. we are getting to know the people around
> us, just like you do in stardew, but the goal is to leave.

So: the top-down view, the map built from screens reached by stairs and ramps rather than jumps (D96), the low tile
resolution, and the habit of a town full of people worth talking to. Not the farm, and not the calendar-for-its-own-sake.

**The home is a stage, not a destination.** She is explicit that the difference is motivation, not layout:

> i do think there will be a stage of "i need to build a base so that i can progress, and i might come back here later",
> but its not the same as having a farm that you always go back to. totally different worlds, totally different
> motivation to do things.

A place you build *in order to leave* is a different object from a place you build *because you live there*. When this
note was being written, `DESIGN.md` still called Stardew "not a design reference, a production reference"; that is no
longer true, and this section is why.

**And jaunting is a late game upgrade, not a walk.** She reaches for Stardew's warp totems and the wizard's return
wand as the shape: something you earn late that collapses a journey you were making the slow way (D89).

## Where it points

- **A small map with a large cast beats a large map with a small one**, and it is the only version of "open world" that
  survives a low-resolution 2D budget. Our valley should be a handful of screens that are worth knowing.
- **Schedules are the cheapest aliveness available.** If people move on their own and places change without the player
  triggering them, a nine-screen valley reads as a world.
- **[open] Stardew's aliveness runs on a calendar, and D45 bans counters.** The distinction to make deliberately is
  between a day that *paces* (Stardew) and a timer that *pressures* (which D45 rejected). Ours cannot have crops that
  die for missing a season, but it can have evenings.
- **[proposed] Independent, non-gating systems** — the reason Stardew keeps people for a decade — is compatible with
  our five spines: gathering, salvage, building, people and the story can each be ignorable without breaking the
  others, as long as the story is the one thing that eventually points somewhere.
- **A 16-pixel grid is a defensible choice for a project this size**, and it is evidence rather than theory.
