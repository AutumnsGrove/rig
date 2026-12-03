# Astroneer

**System Era Softworks · early access 2016, released 2019 · PC, consoles** — the reference for a world you can physically
reshape, and the best example in the folder of an art style chosen because a small team could afford it.

## What it is

A space exploration and survival game across several procedurally generated planets. You land, gather resin and
compound, print tethers, extend your safe radius, dig, build, launch, repeat. **There is no combat and no hunger or
thirst.** The meters are oxygen and power, and they live on your backpack.

The defining mechanic is **terrain deformation**: you can dig anywhere, tunnel to a planet's core, and build terrain up
as well as remove it.

## Why it works

### 1. The terrain is the game's vocabulary

It is a voxel system, but not a blocky one. Each voxel stores a **density value**; positive is solid, negative is air;
the surface is where it crosses zero; and a polygonising algorithm (marching cubes) turns that into the smooth geometry
you see and collide with. Digging modifies density values in a chunk and re-generates only that chunk's mesh.

The consequence is that terrain is not scenery — it is the single system everything else is expressed through. Bases,
vehicles, tunnels and routes are all terrain operations.

The studio is refreshingly honest about the cost: *"We like to joke that we decided to make the hardest possible game
on all dimensions… a lot of the advice is 'pick one thing that you do that's different and focus on that, and
everything else just do the easy way.' And we were like man, in hindsight, we picked the hard way on everything."*

### 2. Tethers: safety as something you extend, and see

Oxygen and power hold steady near your base and drain once you leave it. **Tethers** extend that radius, chained back
home. So exploration is a physical act of *extending safety*, and the result is a visible web of every journey you have
made, branching out from your base.

A review caught why this matters: standing on a mountain looking down at your own tether network is "a visual
representation of your tale that is being woven into the world". No quest list; the map is the diary, and you wrote it
with cable.

It also solves the "why leave safety" problem beautifully — you leave because you made it safe to leave, and you can
see exactly how far you have gone.

### 3. The art style is a production decision wearing a hat

Minimalist, untextured, big shapes, vibrant colours — described by the lead designer as *"a mixture of NASA and
Playskool"*. It was **born of necessity**: four people, two of them artists, and no appetite for UV unwrapping and
texture painting.

> This art style means no textures in the game… We can go from having an idea for the game, to getting its visuals done
> in a very short amount of time.

It also turned out to be eye-catching from a distance, cheap in memory, and — with a single shared master material and
a texture atlas for emissive icons — able to make machinery visibly react to the player at one draw call.

### 4. Reshaping is not the same as generating

Their procedural generation was **completely rewritten during early access**. The first version generated the entire
planet up-front from an actor hierarchy, which capped complexity and produced sparse worlds. The second generates
terrain and object placement on the fly from layered noise, without needing to know about neighbouring areas, with
biome and cave layers on top for authoring control.

Then the important part: **biomes are hand-designed and placed semi-randomly; only the contents are random.** The
studio's reasoning was that if you hand too many parameters to a generator you get noise that is not fun, so they
constrained it to combinations they already knew worked.

### 5. Tranquillity was an accident, and they kept it

Reviews landed on "a nice and relaxing survival game". The studio's own explanation is co-op: *"Survival games often
tend to be bleak, lonely experiences. While we certainly have moments like that, we capitalize on it with moments when
you're rejoined with a friend and the world suddenly seems a safer place."*

Worth noting for us, because it is the same warmth-plus-weightless problem in another costume: Astroneer's calm is
pleasant and undemanding, and its danger is mild. Nobody in Astroneer is ever really at risk.

## Context

System Era Softworks, Seattle, formed 2014 by veterans of Ubisoft, Valve, 343 Industries, EA and Disney. **Four people
at the start.** Early access December 2016, 1.0 in February 2019, and years of free content after: creatures, trains,
automation, flying vehicles, narrative expansions.

The studio's retrospective is unusually blunt about two taxes:

1. **Co-op.** *"every new gameplay feature must be built with multiplayer in mind, and this requires extra time and
   effort over a purely single-player experience."*
2. **Touching everything.** The codebase and engineering guidelines "changed significantly" over early access, and the
   terrain and generation systems were each rewritten in place — while trying not to break players' saves.

Their UI detail is worth remembering: the backpack is the interface, and buttons with irreversible consequences get a
small **flip-up physical cover** rather than a confirmation dialog.

## What Autumn takes from it

Hers, quoted and organised from the conversation.

**Wanted:** cheap readable art, and the diegetic backpack interface — the physical flip-up covers over dangerous
buttons in particular.

**Declined, and this is the important part: terrain deformation.** The most expensive mechanic in the folder, and the
one the studio itself called picking "the hard way on everything". It is out. Also declined: tethers, and authored
biomes.

So Astroneer's contribution to this project is almost entirely **production and interface** rather than world: how to
look deliberate on a small budget, and how to put the information on the character instead of on the screen.

## Where it points

- **Tethers are the answer to a question we haven't asked yet.** We established that leaving the suit is vulnerable by
  choice (D3) and that the world must argue for the body too. Astroneer's model — safety as a radius you physically
  extend, made visible as a web of your own travels — is the most elegant existing solution to "make danger legible
  without punishing curiosity". It is worth considering as the *on-foot* counterpart to the suit.
- **Terrain deformation is probably not for us.** It is genuinely the hardest thing in the folder, it forces voxel
  everything, and our suit's power is strength rather than sculpting. Recorded so nobody adds it because it looked fun.
- **Art style as a schedule decision** is directly relevant to a small team with an agent doing the implementation:
  untextured, bold, geometric work is cheap to produce and cheap to make look deliberate.
- **Biomes authored, contents random** is the sane middle path if we ever want a bigger world than we can hand-place.
- **The co-op tax is the strongest argument yet against multiplayer by design**, and D7 already deferred it. Astroneer
  paid that tax on every feature for years.
- **Weightlessness appears again.** Astroneer is calm to the point of being weightless, and it got there by having no
  combat and no hostile pressure. Two of the three worlds in this folder have the same failure mode, which suggests
  our weight has to come from somewhere neither of them looked: **people who can be lost, and something genuinely
  wrong about the place** (D40).
