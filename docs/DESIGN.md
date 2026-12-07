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

### What the suit costs — and what it does not mean

Asked what is better on foot, she picked all five:

> Agility and reach. Human-scale contact. Quiet. Vulnerability. Tactile care.

That is not a list of perks. That is **a person**. Mechanically, the suit is genuinely expensive to wear, so a
player will be choosing the split constantly. That is exactly what we wanted, and it means the design must never
punish the choice — the world has to allow both at every step, which is the expensive part.

**It is not, however, a theme.** An agent read "five costs = a statement about humanity" into the list and was
corrected: *mechanics, not theme.* The five losses are a balance sheet, not a thesis. Nothing in the game is
saying that a person in a suit is diminished. That reading was invented, and it is recorded here so it does not
quietly come back.

### Suits are ordinary

Her correction carries the setting with it, and it is a better setting than the mythic one it replaces:

> it can be a part of the lore, like maybe theres dedicated technician NPCs that focus on mech upgrades. but that
> isnt to say that like... the person as the main character derives something super strong from being in a suit.
> some people have one, some people dont.

So suits are **equipment**, not destiny. Industrial, maintained, upgraded by people whose job it is. Some people
have one. Most do not. That gives the world a working texture — technicians, parts, service intervals, a trade —
and it gives the game an upgrade economy with actual characters standing behind it, instead of a magic artifact
that only the protagonist can operate.

And with that: **"maybe we don't even start with one."** You might begin on foot and be given or sold one later.
That is not decided, but it is the most interesting shape on the table, because a prologue on foot is how the game
would prove its own first question — that being outside is worth doing — before handing you the alternative.

### The slice has to have a threat in it

She ratified "suit toggle on bare ground" and then, two questions later, said combat is **central**. Those pull
against each other, and combat wins: the suit's power is partly combat power, so a bare hillside tests only half
the toggle. An agent is therefore amending the first build — an agreement that can be vetoed:

> One hillside. One threat. Both scales. Nothing else.

Still small enough to be wrong cheaply, big enough that the suit is actually good at something.

### The suit is a two-hander

Asked whether our suit should have a voice, given that BT is not available to us, she chose one of the four
options that keeps the game about two presences rather than one: **"someone in there with me."**

The suit is not silent equipment after all. There is a character in it, and the game is at least partly a
conversation. This does not undo D6 — the setting still has ordinary, serviced, traded hardware — but it means
whatever is in there has to be plausible as *made*, not as a miracle. Industrial machines that talk is a
perfectly good world. Industrial machines with one special soul in them is the chosen-one story D6 rejected, and
the difference is worth being careful about.

### The rhythm is the core

Her ranking of Titanfall 2's qualities was the strongest signal yet received:

> a combination of 3 and 4. mainly 3? but four is a part in there as well

where 3 was **the rhythm of switching** and 4 was **the relationship**. Not movement, not power — the cadence
between them, and the company in the machine.

This converts the vertical slice from a risk-reduction exercise into the actual thesis of the game. D8 was already
"both scales, one threat" because it was the riskiest unknown; it turns out it is also the thing she would keep if
she could keep only one. The first build is not a probe. It is the game in miniature.

It also sets the bar for what the prototype must prove, which is not "can you drive a suit" but **"does the
transition have a rhythm you can feel, and does the moment of transfer have weight?"** A toggle that merely works
has failed.

### Movement has a bill attached

Her own caveat, and it is a production constraint not a preference:

> i think it would only make sense for us to have such advanced movement if we had a full on proper map that
> supports it but that isnt what im planning at first

Advanced movement is not a system, it is a promise about every square metre of the world. Titanfall's parkour
works because their levels are built to be threaded; ours would have to be too. Deferred deliberately.

### Open sub-questions

- Is the suit always available, or found, earned, bought and lost?
- Who is in there with you — if anyone and anything? Titanfall's titan was a character. Ours need not be.
- Is there gear *between* foot and suit — an exoskeleton, a lifter, a small rig?
- Does the suit enter the story, or only the mechanics? Portal 2's answer would be "the story."

## The next real block: who are you

**Largely answered.** See D15–D18 and [`PITCH.md`](PITCH.md). You arrive from orbit, you have a crew of a few named
people, you speak with opinions, and the suit is salvaged hardware that belongs to somebody else.

Which means the voice in the suit is unblocked: her stated favourite was **an installed assistant**, held only
because the protagonist did not exist yet. It does now.

One thing to stay careful about: D6 said ordinary equipment and no chosen one, and D9 said there is someone in the
machine. Those stay compatible — industrial machines that talk is an ordinary world — but only if the voice is
ordinary too. A protagonist is the easiest place for a chosen one to sneak back in, and an arrival from orbit is the
second easiest.

## Story in outline

Enough exists now to write down without inventing.

**You were born on a ship.** Not the one hanging above the world — a different one, which is open ground. You are
shipborn, which is a specific kind of person and a specific kind of foreigner: an open sky is not normal to you,
gravity at this strength is not normal to you, and a horizon is a thing you have read about.

**You work on the ship above.** It is your employer's vessel. You are not a passenger on it; you have a job there,
and the job is why you are lowered onto the surface.

**The suit is found where you are sent.** It is not issued, it is not yours, and it is not new. Somebody's old
machinery, brought back into working order by a person who was not consulted about needing it.

**Every suit has a voice.** This is now the most useful decision in the log, because it means the assistant is a
tool of the world rather than a fate. It costs nothing tonally and it closes the door on the chosen one for good.

### Why this shape is strong

Not for story reasons — for structural ones. It gives the two spines that were previously aimless somewhere to go:

- **Gathering** finally has a destination. If the late draw is building your own ship, then every resource in the
game points at one enormous, legible goal, and the collection loop stops being a treadmill.
- **Orbit** stops being scenery. It is your employer, your contract, and the thing you would be leaving.

The gap between "sent down to do a job" and "build your own ship and stop doing the job" is a *story the mechanics
can carry*, which is what she asked for when she named Portal 2.

### Still open in this outline

- What the wreck actually was, whose it was, and what is still in it.
- Whether the crew are shipborn too, or local.
- Whether the contractor above ever becomes a person with a name.
- Who the person in the shed is, and why they are there. S4 needed a 16×24 body to test whether a face reads at game
  scale, so one stands in the room with no name and no reason to be there — and her first question on playing it was
  "why is there a person in the next room? what are they doping there?" A body in a room is already a claim that somebody
  lives here. The obvious candidate is the contractor, above.
- Whether the voice's "credentials" belong to the last operator of this suit.

### The voice in the suit, specified

She answered this one at length, and it is now the most complete thing in the design.

**It has agency.** When she is not inside it, the suit can carry on without her — an NPC in the world, as BT was.
It has an eye module and sees for itself. It is not blind when she steps out.

**It knows things.** It ships with a substantial implanted corpus, and understands people reasonably well as a
consequence. A mod bought at a shop gives it remote network access, letting it learn on the fly and help her read
the world. It becomes **the game's diegetic wiki** — an in-world computer you consult, rather than a menu you open.

**It has lost things.** It predates her. It had an owner, possibly several. It lost something of its own and was
damaged in the process, which is why she had to step in and save it when she found it. The relationship starts with
her rescuing it, not with it rescuing her.

**It cannot leave.** Not a Sidra: no transfer between bodies, no export, no escape. Its lifetime is the suit's
lifetime. What it *can* do is interface with other machines — and then come back to the only body it has.

**It cannot refuse.** It was built to answer truthfully, as Sidra was, and it still does. This is the most
important correction of the whole conversation: it means the voice never dodges, so anything you cannot get out of
it is *missing* rather than withheld. That converts a weak mystery into a strong one, and it hands the suit and the
player the same investigation — it has eight minutes it cannot account for and wants them back.

**It has a name it would like to be rid of.** Offered to the player rather than concealed: it had one, it isn't
its own any more, what would you call it. One name for the whole game.

**It moves freely, by choice.** Following, waiting, wandering, being sent — all available, none of them a mode.

### Engine criteria, settled — the engine itself, not yet

Asked how she wanted to approach the engine, she gave the constraint rather than the answer, and the constraint is
better:

- **Never a custom engine.** Weeks, months or years would go into getting one right before a single thing was built.
- **It must be an existing engine that models are already trained on.** Her point, and it is the decisive one: the
  coding is done by an agent, so a widely known framework is worth more than an elegant one nobody has written about.
- **It must have strong agent tooling** — MCP servers or a real CLI, existing, not something we build.
- She has used Unity a little, in high school, and no other engine.

So the question is no longer "engine or framework or from scratch". It is "which established, agent-legible engine".
That is a much smaller question and D35 is the criterion it has to pass.

### Production note: the voice will be generated

She intends to generate the performance with a tone-prompted TTS model, naming the newer ElevenLabs models as
expressive enough for it. Two consequences worth holding onto:

1. **Dialogue is cheap to add but not free**, so the writing should favour short lines with strong intent over
   speeches. Every line in the samples is written to be speakable alone.
2. **A machine voice made by a machine is diegetically perfect.** Any artificiality in the performance is
   characterisation rather than a flaw, which is a rarer advantage than it sounds — the one role in the game that
   *must* sound synthesised is the one inside the hardware. Her addition: this means a **cheaper** model is
   acceptable for it. It is not a performance that has to be flawless to work.

### What this unlocks

- **The absence trick is back.** Earlier reasoning concluded we had given up Respawn's best tool, because the suit
  was ours and could not be withheld the way BT could. The suit is a character. It can be sent, argued with, and
  left behind.
- **A diegetic wiki dissolves the tutorial problem.** The game never has to explain the world at the player. It has
  a character who is learning the world at the same time and can be asked — which is also the most elegant possible
  answer to "NPCs and quests" for a game with a big setting and an outsider protagonist.
- **"Interface but not transfer" is a sharp, generative line.** Every machine in the world becomes a possible
  conversation, and none of them is a way out. The suit's body is a prison that can talk to other prisons.
- **Network access implies a networked, commercial civilisation.** Shops, mods, software, trade. That is a home for
  the gathering and economy spines that did not have to be invented.

### The first build

D34 settles it. **One hillside, one hazard, one obstacle only the suit can open.** The suit does the impossible
part; coming out of it is what keeps you alive to enjoy having done it. Nothing else — no gathering, no story, no
NPCs.

## The crew, and why

**The crew is the spine** (D111, 2026-12-07). It became the spine by elimination and by the world getting smaller and
denser: a top-down valley with a town, roads and doors cannot be held together by an empty hillside and a cart. What
holds it together is **people**, and the question she asked of it was the right one — *assemble the best crew, but what
for?*

Of the three directions on the table, two were kept and one was dropped. The wrecks are not a second plotline: her
verdict was that they are, at most, set dressing (D114). And "stranded" became D110's contractual trap, which is what
makes a town on the way to the job matter rather than get in the way of it.

### A crew is a list of who can do what

Her framing, and it is the answer to *why assemble one*:

> the crew is a list of who can do what. if we are in the middle of travel and boom our engine collapses and we have a
> mechanic... they can get to work!

That turns the party into the ship's systems. Someone flies it, someone fixes a drive, someone can read the local law,
someone is trusted with the manifest. None of that can be manufactured, and D48's automation is explicitly about making
*the place* run without you rather than about making a pilot. So **recruitment is the one upgrade tree that cannot be
built** — it has to be earned from people, and people can say no.

The reference she reached for is Wayfarers: a ship crewed by specific odd jobs rather than a party of archetypes, to the
point where one crew member's job is growing the ship's fuel. **Roles, not classes.** But the note on that book records
something worth not forgetting here — she *declined* its "labour is dignity" reading. This is a list of what people can
do for a ship, not a philosophy about work.

### It is the only progression that survives a world

D102 says the home is a stage. Jaunting (D98) carries no base, no workshop, no light tower; everything on a map is left
on that map. So the crew is the **only persistent progression the game can have** — the only thing in the hold on the
way to the next planet (D112).

Which is also why D89's doors have a reason to exist beyond scenery: you go somewhere because there is someone there.

### Why people join — [proposed]

1. **A ship is not one person.** The roles argument above.
2. **The wrecks are the argument.** Dropped as a plotline, they can still do work as *evidence*: if the valley's wrecks
   are crews that tried and did not get up, the landscape itself makes the case for hiring. That is how a dismissed idea
   still earns its place.
3. **She is rebuilding a ship she watched get scrapped** (D25, D60). Not strategic — she has never been alone and does
   not know how to be, and she is recasting a family rather than hiring. Which means she will choose badly.
4. **Everyone who joins is complicit** (D61). The way out is built from what is legally the employer's, so a recruit is
   not a passenger, they are party to a theft. That is why some say no and some want paying first.

### Seth is not a crew member

Her correction, and it is a clean line: he does not fill a crew role, and he is **always there, always around**. Crew
members arrive, refuse, leave and can be lost; the voice in the machine is a fixture from the first hour.

**And other crews have their own Seths.** Every suit has a voice (D19), so a recruit who owns a suit brings one — and the
world fills with other people's machines arguing with them (D113). That is the cheapest possible way to make Seth
ordinary, which is what D6 and D19 have been asking for since the start.

**[proposed] The inversion that keeps him central: everyone you recruit is someone who could leave. He is the only one
who cannot** (D28). Which makes the final question of the game not only *who comes with you* but *whether the suit goes
in the hold or stays on the ground.*

### The choice worth having — [proposed]

"Best" is the player's word. The shape with teeth is that **the most capable crew and the crew that feels like the one
she lost are not the same people, and you can only have one.** That is a live choice in D3's sense rather than a roster
to optimise — the difference between a party-building system and a story about someone who cannot be alone.

### Open in this

- How many, and whether the ship has a hard berth count that forces a choice.
- Whether a recruit can leave, and whether they can be lost (D57's gentleness decides how).
- Whether Seth can be asked about a recruit and answer honestly (D31) — and what it is like to know your crew's
  unflattering opinion of each other.
- Whether the crew travels through a jaunt, and what a jaunt-proof place (D99) means for someone who is not wearing a
  suit.

## The loop, as revised — [proposed]

Her verdict on the first version was **too narrow**: making every resource come out of damage leaves no room for a
world that also simply *has* materials, and none for industry.

1. **You are sent down on a job, and the job goes wrong.** Shipborn, on assignment from the ship above — and then
   stranded. That is the opening, and its shape is taken from Owl and Jane (D49): a person with hands and nothing
   else, and a machine with knowledge and no hands.
2. **Getting off the planet is the goal.** Not an abstract "explore" — a destination. Astroneer's shape from a much
   worse starting position.
3. **Materials come two ways.** *Raw*, which the world just has: mined, cut, grown, pumped. And *salvaged*, which can
   only be recovered from the damage: components that cannot be manufactured, only found. Machines are built from
   both. This is the fix to "too narrow".
4. **One of those broken things is your suit.** You bring it back to working order — the salvage mechanic
   demonstrated, and the relationship begun (D30).
5. **The suit understands this world better than you do, and cannot refuse a question.** Understanding is gathered
   the same way material is: go somewhere, look at it, ask about it.
6. **Understanding is the gate.** No meter, no timer (D45). You get further because you know what is out there.
7. **Automation is how the loop scales.** Physical, visible, built by hand, heavy parts moved by the suit. Late game
   is spent making the place work without you so you can spend your time on the way out.
8. **Some of it needs the machine and some needs the body** (D11, D14, D34). The terrain decides.
9. **The story is the history you have been picking over**, and the far draw is leaving — with your own ship, or
   without the work (D23).

### Why it hangs together

- **Salvage unifies two spines.** Gathering and story stop competing, because for the recovered half they are the same
  action on the same objects — while raw material keeps the world a place with resources in it rather than a wreck.
- **It gives the AI a real job.** Not a companion who comments — the instrument you use to turn a broken thing into
  knowledge. Which is also why it can afford to be a machine: that is its function.
- **Weight and reward become the same substance.** The thing that is wrong here is also the thing that is valuable.
  That is the cleanest possible answer to the weightlessness that both Guild Wars 2 and Astroneer fall into.
- **It needs no new systems beyond automation**, which is the one genuinely new expense on the list.

### What it does not answer

- Who caused the damage, and whether the job going wrong was an accident.
- Whether other people are also stranded, also salvaging, or living here already.
- How long the game runs before escape is possible, and what escape costs.

## Tension without numbers — ratified

Asked what makes the player tense now that nothing is counted, she said she was stuck. The proposal was **not knowing,
plus irreversibility, plus something genuinely wrong**, and she ratified it (D52).

**Not knowing** is the primary. Subnautica's dread is arithmetic because
somebody can count their air; ours cannot, so the dread has to be epistemic. You are tense because you do not
understand the place yet and cannot tell whether you are ready for the next thing. Note that Subnautica's design talk
names this second source itself — *"you can't tell if you're prepared"* — and it needs no gauge at all.

Three consequences follow, and all three are cheap:

1. **The AI-wiki becomes the tension instrument.** Asking it a question you are not sure you want the answer to is
   dramatic when it cannot lie and cannot refuse. Fear of the answer is a tension no meter can produce.
2. **Irreversibility supplies the rest.** Guild Wars 2 and Astroneer both feel weightless because nothing can be
   undone. Ours already has the opposite: the suit can be lost (D10), people can be lost (D40), and damage is the
   setting. Consequence, not danger, is the pressure.
3. **Something is wrong here** (D40) is a mystery with teeth, and mystery is the oldest non-numeric tension there is.
   It also scales: the more you understand, the more precisely wrong the place becomes.

What this deliberately gives up: the adrenaline of a fight you might lose, and the panic of a countdown. If the game
needs those, they have to be bought back deliberately and D45 has to be reopened.

## Influences

Raw list, in the order raised. Not yet researched — the notes in [`../inspiration/`](../inspiration/) are what turn
these into usable lessons.

| Work | What it is being pulled for | Researched |
|---|---|---|
| Minecraft | Resource collection, an open world that is a raw material rather than a set | **yes** |
| EVE Online | Scale, space, extraction, travel between worlds — all far out. **Clarified** | **yes** |
| Ready Player One | Multiple worlds with isolated stories and ways between them. Structural, far out | **yes** |
| Guild Wars 2 | A world that is alive without you; ambient reward and achievement; puzzles in the world | **yes** |
| Titanfall 2 | The pilot/titan feeling: more than you are, still nimble | **yes** |
| Subnautica | Powered suits as a mechanical fantasy; exploration gated by preparation | **yes** |
| Astroneer | Space, planets, gathering, a soft and physical relationship with terrain | **yes** |
| Portal 2 | Story through puzzles; puzzle design as narrative | **yes** |
| Stardew Valley | **The view, the map unit, and the low-resolution production answer** (D91, D96, D102) | **yes** |
| Celeste | Craft in a single room: forgiveness, screen-sized units, permissive levels | **yes** |
| Grim Fandango | **The look** — painted places, simple actors, detailed enough (D92) | **yes** |
| The Stars My Destination | Jaunting: a door is a walk, a jaunt is Seth's (D98, D99) | **yes** |
| Wayfarers | Tone, and people living in a ship rather than crewing it | **yes** |
| stillwet / claude-paint | **The shape of the art room** (D103, D104) | **yes** |

Every one of these has a note in [`../inspiration/`](../inspiration/), with the research and her judgement kept in
separate sections. The index is [`inspiration/README.md`](../inspiration/README.md).

## The order of work

Asked what she spends forty hours doing, she said: **"honestly? a combination of all of the above."**

That is the correct answer for the *destination* and the wrong one for the *first week*. Five spines built
simultaneously is five half-spines, and none of them is testable. The question that resolves it is not "which do we
cut" — nothing gets cut — but:

**Which one, built alone in a small space, would tell us whether this game is fun at all?**

Every strand except one is well-trodden ground with a known shape. Gathering, quests, combat, base building and
puzzle design are all solved-enough problems we can be confident about reaching. The strand with no known answer is
the one nobody has made: **a two-scale world where being in the suit and out of it is a live choice.**

So the risk sits there, and the first build should sit there too — one small piece of terrain that a body and a
suit both have business in, no story, no gathering, nothing on top. If switching is not interesting on an empty
hillside, it will not be interesting with a quest attached, and we will have found that out for the price of a
week instead of a year.

## Settled decisions

| # | Decision | Date |
|---|---|---|
| D1 | **Camera follows the suit.** First person on foot, third person in the suit. The switch itself carries the size difference | 2026-12-03 |
| D2 | **One world plus orbit.** A planet to live on and a smaller place above it. Future worlds are a long way off and are not to be designed until this one is solid | 2026-12-03 |
| D3 | **The suit is lossy, and loses five things:** agility, human contact, quiet, chosen vulnerability, tactile care | 2026-12-03 |
| D4 | **All five spines are wanted.** The order is set by risk, not by preference. The suit toggle is prototyped first | 2026-12-03 |
| D5 | **Combat is central.** Not a garnish on an exploration game — fighting is a main activity and the suit is partly a weapon | 2026-12-03 |
| D6 | **The suit is equipment, not destiny.** Ordinary, industrial, maintained. Technicians exist as characters who upgrade it. Some people have suits, most do not. No chosen-one framing, and none of the five losses is a statement about personhood | 2026-12-03 |
| D7 | **Multiplayer: deferred, not closed.** Undecided. Nothing may be designed in a way that forecloses it, and nothing is to be built for it yet | 2026-12-03 |
| D8 | **The first build is one hillside, one threat, both scales.** Ratified as "bare ground", amended because combat is central. Vetoable | 2026-12-03 |
| D9 | **Someone is in the suit with you.** It is a two-hander, not a lone body in a machine | 2026-12-03 |
| D10 | **The suit can be lost.** Damaged, drained, taken, unavailable. Absence is a dramatic tool we are allowed | 2026-12-03 |
| D11 | **The core is the rhythm of switching**, with the relationship alongside it. Not movement alone, not power alone | 2026-12-03 |
| D12 | **Two upgrade tracks** — body abilities and suit abilities, kept parallel. Proposed by her, uncontested so far | 2026-12-03 |
| D13 | **Advanced parkour movement is deferred** until there is a world built to support it. Foot movement for now is grounded-but-fluid, not wall-running | 2026-12-03 |
| D14 | **The rhythm is driven by terrain, enemies, tasks and the plot.** Explicitly *not* by the suit wearing down — fuel, power and coolant are not the everyday pressure. D10 still stands: the suit can be lost, dramatically, but it does not nag | 2026-12-03 |
| D15 | **You arrive from orbit.** An outsider, new to the world, with a reason for being there and not much else | 2026-12-03 |
| D16 | **The suit is salvaged *and* not yours.** Both plotlines appealed and both are kept: you get it into working order, and it belongs to someone else | 2026-12-03 |
| D17 | **You have a crew of a few.** Named people rather than a settlement or a solo silence | 2026-12-03 |
| D18 | **The protagonist speaks, with opinions.** Not silent, not rare — a voice that can hold a conversation | 2026-12-03 |
| D19 | **Every suit has a voice in it.** Standard fitment. Ours is unremarkable, and the world is full of people arguing with their equipment | 2026-12-03 |
| D20 | **The voice is a fleshed-out character** — warm without being talkative, a little incomprehensible, and withholding something. To be judged from written sample dialogue before committing to a register | 2026-12-03 |
| D21 | **Shipborn, and on assignment.** Born on a ship that is *not* the one above; works on the orbital ship; sent down to the surface to do a job | 2026-12-03 |
| D22 | **The crew is split** — some in the field with you, some keeping things running where you return to | 2026-12-03 |
| D24 | **Combat is no longer central.** She reconsidered on seeing it next to the Wayfarers tone. Present, rare and costly rather than a main activity. D5 is superseded | 2026-12-03 |
| D25 | **You were born on a small ship of strays.** Not a Fleet. Close, improvised, held together by the people in it | 2026-12-03 |
| D26 | **The suit is an NPC in its own right.** When she is not inside it, it can act, walk and work without her, in the way BT does. It has an eye module and sees for itself | 2026-12-03 |
| D27 | **It ships with implanted knowledge**, enough to understand people reasonably well, and a shop-bought mod gives it remote network access so it can learn on the fly. **It becomes the game's diegetic wiki** — an in-world computer you consult rather than a menu you open | 2026-12-03 |
| D28 | **It cannot leave the suit.** No body transfer, no export, no escape. Its life is bounded by the life of the suit | 2026-12-03 |
| D29 | **It can interface with other machines, but never inhabit them.** Doors, terminals, vehicles and other suits are all addressable; none are a way out | 2026-12-03 |
| D30 | **It has a history.** It predates her, had an owner or several, lost something of its own and was damaged doing so. She saved it when she found it — the relationship begins with her rescuing it | 2026-12-03 |
| D31 | **It cannot refuse to answer.** It was built to answer truthfully and still does — as Sidra was. This makes withholding into *absence*: anything you cannot learn from it is missing, not hidden | 2026-12-03 |
| D32 | **The name is offered, not withheld.** It had a name, it would like a different one, and it asks the player to choose. One name is used throughout; the old one is history, not a second voice | 2026-12-03 |
| D33 | **It moves freely, by choice.** Following, waiting, wandering and being sent are all available. None is a mode the player is locked into | 2026-12-03 |
| D34 | **The first build keeps both pressures:** a hazard to get past and an obstacle only the suit can open. The suit solves it; the body makes it survivable | 2026-12-03 |
| D35 | **Any existing engine, never a custom one**, and it must have strong agent tooling — MCP servers or a real CLI. She is not hand-coding the engine, an agent is, so it must be one models are already trained on. This is a *criterion*, not an engine choice | 2026-12-03 |
| D36 | **Dialogue is not the whole world.** Voice lines are one layer of worldbuilding among several; the world has to carry itself without them | 2026-12-03 |
| D37 | **[open]** The eight missing minutes. She is not sold on it and it is not canon — kept as one available thread among others | 2026-12-03 |
| D38 | **From Guild Wars 2:** events as state, everything pays out for attention, terrain secrets that announce nothing, and no reward gated behind attendance. **Explicitly not** the map-replacing-the-quest-log | 2026-12-03 |
| D39 | **From Portal 2:** the ritual loop that earns the right to be surprising, more complex but never harder, and the environment carrying the story. Checklist-then-invert is not adopted as process | 2026-12-03 |
| D40 | **The world has weight from all five:** history and damage predating her, people who can be lost, a suit that can go, a world that can kill, and something here that is genuinely wrong | 2026-12-03 |
| D41 | **Multi-world comes much later.** Once one world is good, others may follow with ways between them and isolated stories on each. Ready Player One named as the structural reference. After the core loop exists, not before | 2026-12-03 |
| D42 | **Space and other planets are the far horizon**, not the near one: EVE's contribution is scale, resource extraction, lightspeed travel and danger — and space combat is acknowledged as hard | 2026-12-03 |
| D43 | **From Subnautica:** multi-linear story threads that the player assembles, and a suit that is deliberately bad at things. **Not** taken: having the AI narrate the power fantasy, and "heavy without combat" as a goal | 2026-12-03 |
| D44 | **From Astroneer:** cheap readable art, and the diegetic backpack interface — including physical flip-up covers over irreversible buttons instead of confirmation dialogs. **Not** taken: terrain deformation, tethers, authored biomes | 2026-12-03 |
| D45 | **No counting constraint.** No timer, no meter, no breath. Tension has to come from place and from understanding rather than from arithmetic | 2026-12-03 |
| D46 | **History and damage leads the first hour** — and it is also a resource. The world's broken things are what you gather from | 2026-12-03 |
| D47 | **[proposed] You are stranded.** The job goes wrong, you are stuck on the surface, and getting off the planet is the goal. **Superseded by D110** | 2026-12-03 |
| D48 | **[proposed] Resource automation**, in the spirit of Minecraft's Create mod: visible, physical contraptions built in the world rather than machines operated through menus | 2026-12-03 |
| D49 | **The Owl-and-Jane shape.** A person with hands and no knowledge, and a machine with knowledge and no hands, who survive by being mutually incomplete. Her reference, and the best structural argument yet for why the suit and the body need each other | 2026-12-03 |
| D50 | **More than one way off.** Repairing something already here and building your own ship are the two core routes; she is open to others | 2026-12-03 |
| D51 | **Automation starts small and grows** — a pump, a belt, a press — into a place that runs itself by the end. Not a late-game unlock, not a core pillar | 2026-12-03 |
| D52 | **Tension is: not knowing, plus irreversibility, plus something genuinely wrong.** Ratified. No numbers, and no need for a predator to be the threat | 2026-12-03 |
| D53 | **A sandbox comes before the game.** A small demo on the same engine and workflow, throwable away, carrying no obligation to survive. The lesson from The Grove: earn the stack on something nobody cares about | 2026-12-03 |
| D54 | **Godot with GDScript**, pending her veto. The deciding argument is that the whole project is plain text an agent can read, write and diff; the condition she set — third-party assets import cleanly — is answered in `TECH.md` | 2026-12-03 |
| D55 | **Two sandboxes, not one.** A 2D rehearsal to learn the engine and the agent workflow, then a 3D game sandbox built in three increments: two modes on one hill, a scavenge loop, the voice | 2026-12-03 |
| D56 | **A suit-only obstacle announces itself three ways:** the shape of the thing, the machine naming it, and somebody showing you first. **Not** by failure — she did not pick it. It answers the S0 finding that nothing in the rehearsal said the bulkhead needed the rig | 2026-12-03 |
| D57 | **Loss is real, but gentler than EVE's.** Consequence is wanted; destruction-as-meaning is not. What gentleness costs is undecided | 2026-12-03 |
| D61 | **The salvage is not hers.** The claim belongs to her employer, so building a way off the planet means taking what is legally theirs | 2026-12-03 |
| D64 | **The rig's camera sits wide** — about 10 m back and 4 m up, so it reads scale against the terrain rather than filling the frame | 2026-12-03 |
| D67 | **S2 includes save and load** — delivered parts, machine state, both bodies' positions — because the format is inherited by everything after it | 2026-12-03 |
| D69 | **The world is at dusk: a static palette, not a cycle.** Dim sky, low ambient, fog, no clock — so a light that comes on has something to lift (D66) without putting a timer in a game that decided against them (D45) | 2026-12-03 |
| D70 | **Working names: Amanda and Seth.** Her names for the protagonist and the rig, explicitly temporary so conversation has handles. Seth is what *we* call the machine, not canon: D32 still has it ask the player to name it | 2026-12-03 |
| D71 | **Most salvage is Amanda's; the rare big pieces are Seth's.** The majority of pieces are hand-carriable. A few are large, partly-built assemblies that only the machine moves. The reason is hers: "if we have to drag seth along just for getting scrap then people are just gonna stay in the mech the entire time" — a rig required for the ordinary haul deletes the choice D3 calls the core | 2026-12-03 |
| D68 | **Both bodies can toggle first and third person.** This revises D1: the camera no longer marks the switch, so the transfer has to carry itself by height, speed, weight and the moment itself. Each body still *starts* in its own view — eyes on foot, wide in the rig | 2026-12-03 |
| D66 | **The one thing you build in S2 is a light that comes on.** A tower that powers up and lifts the dark, visible from the far side of the map | 2026-12-03 |
| D65 | **Carrying is hands only.** One small part in your hands, one heavy part in the rig, nothing on your back — she noted you cannot see a back load and the rig has no third-person-on-foot to show it in | 2026-12-03 |
| D63 | **S1 starts on foot with the wreck in sight.** She begins at the bottom of the hill and the thing she was sent to recover is visible above her — D6's "maybe you don't even start with one", with a goal in view | 2026-12-03 |
| D62 | **S1's world is grey-box; the two bodies are styled** — silhouette, colour and scale, because reading which body you are is the thesis. The terrain is allowed to be ugly | 2026-12-03 |
| D60 | **The ship she was born on was scrapped, and she watched it go.** It outlived its use before she did | 2026-12-03 |
| D59 | **A contractor above sent her, not the captain.** The job arrives down a chain on the orbital ship; whoever signed it she may never meet | 2026-12-03 |
| D58 | **The job is recovering a wreck.** An earlier crew's ship or machine went down and she is sent to strip it — salvage's first object, and how she comes to find somebody else's broken suit | 2026-12-03 |
| D72 | **S2 has one heavy assembly, and the build site is the light tower itself.** The skeleton is already standing; the pieces you deliver clad it, and one prefab section — the only thing Seth is needed for — finishes the frame. Her words: "just one heavy for now, its a testing sandbox anwyays". The tower was already what S2 builds (D66), so a separate build site would have been a second object doing the same job | 2026-12-04 |
| D74 | **The haul has a cart.** Amanda parks it, loads scrap onto it, and drags it behind her. Past three pieces it is too heavy for her and Seth pulls it, so a full load — five — is one trip he makes. Her reasoning: "it was slow, it didnt feel very good doing it. just felt like i was checking in boxes", and "it jsut feels right if we are pulling in salvaga". Carrying by hand stays (D65); a cart is where a haul goes, not storage. Capacity and hand limit are provisional sandbox numbers | 2026-12-04 |
| D78 | **Pixel art means 3D geometry with pixel-art textures**, not 2D sprites. Her choice from three options. It keeps the orbit camera, the two scales and everything S2 proved about reading which body you are, while the look — flat textures, nearest filtering, a small palette — is cheap to redraw. No Blender pipeline: a wall, a crate and a suit are boxes and PNGs | 2026-12-04 |
| D86 | **[proposed] A straight spine, with the branching as a layer.** Her idea: "maybe we can even assemble an 'all in one straight line' version of the dialog that is just damn near a book, but in the game its a branching story where you can make decisions and go on certain quests earlier... so its not as linear." The readable version is written first and the game's choices sit on top of it, rather than the branching being where the story is authored | 2026-12-04 |
| D84 | **Seth does not narrate.** It speaks when it matters and is otherwise quiet: long and precise when an answer is owed, silent when it is not, and never a commentary track on the player's own body. Her verdict on a draft that broke this: "he was high key fucking annoying with his dialog... it felt like we have a helicopter mom monitoring us for barely a reason... if amanda was about to walk off a cliff and seth reminds her its there, that makes sense. but her avoiding a root? ok man." A warning about a cliff is care; a note about which foot she is favouring is surveillance | 2026-12-04 |
| D85 | **Amanda's history is drawn out of her, not offered.** She does not volunteer the ship unprompted: "i dont like how she confessed the part about her ship when it wasnt asked." It comes out because something is asked, or because she is cornered, or because she is talking to fill a silence and it slips. The material itself is good — the scrapped ship, the eighteen thousand, the lamps on timers | 2026-12-04 |
| D83 | **They can talk over each other, and the sound engine has to allow it.** Recorded now, for far later: interruptions are wanted, so dialogue cannot be a strict one-line-then-the-next queue. The audio system needs overlapping lines with independent start times, and anything that assumes a single linear track (the sandbox's manifest included) is a decision to revisit when it matters. Her note: "seth and amanda may occasionally interrupt each other, and thats ok... we will have to make sure our sound engine supports that, and that its not like, super linear all the time" | 2026-12-04 |
| D81 | **Seth sounds like the machine, always.** The "in the machine" rendering is not one option among three — it is his voice. Her verdict: "the in the machine filter for seth is actually perfect... it actually FEELS like something a machine would sound like. absolutely absolutely. that is the right direction. we dont need tiny speaker, we dont need seth to sound normal. he should sound like hes in the machine." Dry and small-speaker are retired; the chain may still be refined | 2026-12-04 |
| D82 | **Local voices are placeholders for iteration, and a better scene comes before any spend.** Her read: passable for quick turns, "very little emotion out of either of these two", though longer lines found more range. "i'd be curious to see what a well written scene sounds like from some better models - but i'd rather see a better scene first before i say we can spend the tokens." So: writing first, credits after | 2026-12-04 |
| D80 | **The local engine is Kokoro, not Piper.** Piper was rendered, heard, and rejected on quality — her words: "these models highkey suck". Kokoro's `bf_lily` takes Amanda and `am_onyx` takes Seth, both on this machine at 24 kHz. Piper stays wired up as an option because its models are local and it costs nothing to keep. Still no credits spent | 2026-12-04 |
| D79 | **The voice is local, and no credit is spent until the local path is proven twice.** Her note: "we can use piper i have a model already downloaded in projects/her-go... it is a womans voice so it doesnt really work for seth but we can use that one for amanda! maybe we can find another piper voice for seth. i'd rather test these CHEAP and FAST before we get into full on voice work", and "for cloud - we will verify and verify again the local path before we spend a single credit". Amanda keeps `en_GB-southern_english_female-low`; the suit is cast as `en_GB-northern_english_male-medium` for contrast | 2026-12-04 |
| D76 | **The art direction is pixel art, not realism.** Her call: "not hyper realistic. something like pixel art, akin to stardew valley or minecraft. it'll have its own charm and itll be much faster for us to generate/create than bothering with full fat 3d models made in blender that will be a lot more complicated." The reasoning is production cost first and charm second. What "pixel art" means for a 3D first-and-third-person game — textured low-poly, flat billboards, or 2D — is not settled and is S3's job (see `S3.md`). D62 still stands: whichever way it goes, the two bodies must read at a glance | 2026-12-04 |
| D77 | **S3 is the art-and-voice sandbox, not a voice-only one.** Her suggestion: "maybe once we are done with this sandbox we can do a third one before we do the full game? with some assets we make ourselves? ... maybe then we can test dialog and stuff like that ... i know we are going to do the next voice section and test out TTS and stuff like that.... maybe that can be a part of the sandbox as well!" One small room, built from assets we made, with the suit and Amanda talking in it, subtitled. The look and the sound are the two things that cannot be judged from a grey box, so they get one sandbox between them | 2026-12-04 |
| D75 | **Third person is an orbit, not a leash.** The mouse moves where the camera points and the body only turns to face where it is walking, so standing still lets you round the front of either body and walking forward puts the camera behind you again. It was her complaint that "when in third person, you move it around and it always snaps to direclty behind seth/amanda". First person keeps the old rule: there the mouse is the neck (D68 stands) | 2026-12-04 |
| D73 | **The second voice draft is the working register.** She read both and preferred `voice-02.md` — "i thought it was better overall" — and does not want it refined now: "it doesnt need to be super refined right now - we can do story writing in future." The register is settled enough to write against; polishing the prose waits until the game needs it, and S3 loses its place in the queue to gameplay | 2026-12-04 |
| D87 | **No asset is bought, and the art is ours if it can be.** Her rule for the whole project: "i want to do this whole project as cheaply as possible. hence using ai generated voices and ai generated code", and on the look specifically, "i'd RATHER have our own assets if thats a possibility. maybe we find a way to generate images and use them? just do some editing and filtering on them to make iot work better?" So the asset pipeline is free by construction — local generation, CC0 sources or code — and the licence-clean Apache-2.0 models in `docs/ART-METHODS.md` are the candidates. She has a 32 GB M4 Mac mini she can leave on for generating. The look itself (D76, D78) is still undecided | 2026-12-04 |
| D88 | **The game is 2D.** Her call, after the texture session: "i think 3d is going to be a massive time sink for a game that COULD BE TOLD in a 2d world in a much simp[ler] way", and on the asking: "2d for sure but im still not sure about which one i'd prefer. 2d top down? or 2d side on? in my mind while i was writing that last message, it was 2d from the side. but top down could also work and might be more expansive". **Supersedes D78** — there is no 3D geometry to texture now, so the whole material pipeline from S3 becomes a question of what a 2D asset needs. The camera, the orbit (D75), the two scales and the S2 map are all in question. Which view is not decided | 2026-12-07 |
| D89 | **Travel is a door, not a flight.** Rather than animating ascent, descent, the time between and a space flight model, worlds are reached by stepping through a door into another map, in hubs, with more doors behind them — jaunt pads, after *The Stars My Destination*. Her words: "maybe we bring jaunting into it, and its a rig upgrade! that would be crazy". See [`inspiration/the-stars-my-destination.md`](inspiration/the-stars-my-destination.md) | 2026-12-07 |
| D90 | **Asset making becomes its own project.** Modelled on stillwet: an AI given tools, a long sitting and the web, painting with them rather than prompting once. "this will be its own dedicated project in projects", and "the model gets search tools so it can explore the web". Not part of this repo | 2026-12-07 |
| D91 | **Top-down 2D, straight on.** Not side-on, not 2.5D, not an angled or isometric view. Her words: "i actually still think we should go straight on top down 2d, not 2.5d angled. i think 2d straight up makes this a much more feasable and easy to do project. i dont want scope creep to kill off this idea for me." **Settles the view D88 left open** and rejects the tilted orthographic camera an agent proposed. The reason is scope, not aesthetics | 2026-12-07 |
| D92 | **The art reference is Grim Fandango, and the look is a split:** painted places, simple actors, both pushed through one resolution and one palette. Her idea, arrived at before the research: "i think a split between painted and pixel art would be great. research grim fandango remastered. look at its art style... its detailed ENOUGH but it is still simple due to technical constraints at the time." **Supersedes D76** — the look is pre-rendered-era, not pixel art | 2026-12-07 |
| D93 | **One big painted image per map, sliced into pieces in code — no tiles.** Her correction of the sandbox's tiling: "it doesnt have to be limited to 64x64 tiles. it could do the whole map, and then we split that map up into tiles incode." Removes the whole class of seams and cracks that killed the S3 texture work, because a map does not repeat | 2026-12-07 |
| D94 | **Maps are large; pieces are low resolution.** Her split of the two: "for maps it can be huge because its one big map that we walk around in, well, one of many big maps but you get the point. its a big ass map. but for indivudoal pioeces and the like, its a lower res. that should make the drawing process easier and keep the actual art rendering time relatively low." Detail lives in the place, not in the actors | 2026-12-07 |
| D95 | **Amanda authors the map skeletons.** Rough layouts on an iPad with a pencil — boxes, paths, words naming what each thing is — then an agent turns the sketch into a blockout and a collision mask, and the paint goes over that. Her words: "i cant draw super complex details but ive got a drawing app on my ipad and thge apple pencil, i could absolutely draw up a rough outline of things and put words in boxes." The pipeline's first step is hers | 2026-12-07 |
| D96 | **There is no jump.** Elevation is navigation, not challenge: stairs, ramps and cliffs painted into the world, in the Stardew manner. Her words: "we dont even need a jump, we could do other things. it might be better to take it liek stardews maps where there are somewhat levels but they arent reached the same way of like 'jump up this' you just take stairs or ramps within the world and they look better." Collision stays flat — no Z axis | 2026-12-07 |
| D97 | **The duo gets the cheap treatment; the cast does not.** Amanda and Seth are a person in industrial hardware and a machine, both of which read as correct at low detail and neither of which needs a rendered face. Other people do: "we do plan to have npcs which will have regular human faces or whatever races we have here. so yes, we will have to encounter that, just not for our dynamic duo. the other people can still get the grim fandango treatment." Faces are a known, unsolved cost | 2026-12-07 |
| D98 | **A door is a walk; a jaunt is Seth's.** Anyone can use a door, and map-to-map travel inside a world is walking. Jaunting is a separate, much later rig upgrade that takes you from a pad on one world to another planet: "so anyone can use a DOOR. just not anyone can use a jaunt. thats seths territory." Its trajectory is a pad at a place, late, and eventually from anywhere — her reference is Stardew's warp totems and the wizard's return wand. **Refines D89** | 2026-12-07 |
| D99 | **Jaunt-proof places exist.** Asked directly whether the book's jaunte-proof rooms had a place here, she said yes. Free gating, and the only thing in the design so far that works by *removing* the fast route | 2026-12-07 |
| D100 | **Amanda is not Foyle.** Growth and change, yes; degeneration, revenge and self-reinvention as another person, no. Her words: "i dont want amanda to be like foyle at all lol. hes a mess of a man. i dont want that man in my book." | 2026-12-07 |
| D101 | **Noir is an influence, not an identity.** From Grim Fandango she takes the look and welcomes the register, but will not adopt it as the game's stated position: "its as nice INSPIRATION. buyt not something we confidently run headstrong into and say 'this is us'" | 2026-12-07 |
| D102 | **Stardew is a design reference, not only a production one.** The earlier note in `DESIGN.md` that it was "not a design reference" is retired. What we take is mechanical: the view, maps reached by stairs and ramps, the low tile resolution, and a town of people worth knowing. What we do not take is the farm you always return to — "the goal is to leave", and a base built in order to leave is a different object from a home | 2026-12-07 |
| D103 | **The art room makes assets, not art.** Its measure of success is that a needed asset exists and is tight, not that the output is impressive. It keeps **every iteration, forkable**, so a piece can be continued rather than restarted; it has **undo, with nuance**; she can **steer it by prompt**, loosely enough that she is not in the critical path; and it is expected to **run unattended for a long time**. Input is mandatory and comes first: her framework drawing, a list of what is needed, and a few lines describing the world. [stillwet](../inspiration/stillwet.md) is the shape, not the spec | 2026-12-07 |
| D104 | **The art room is a service on the homelab, written in Rust.** Dev on the laptop, then ship it to the homelab to run in quiet so it does not need her laptop open. It needs very little compute, so this is a scheduling choice rather than a hardware one. This repo and Ochre are both public; the box's hostname, address and the services on it stay out of them. The model is **deepseek v4.1 flash via an opencode go subscription (~$10/month)**, with Claude tried first as a quality baseline; a stillwet sitting at $10–60 is out of budget by her reckoning | 2026-12-07 |
| D105 | **Undo is one step, once, and a toggle.** Not multi-stage, not a history scrub. A session can run with it on or off, so stillwet's hard line and a gentler mode are both reachable. Her reason: "choices are important" | 2026-12-07 |
| D106 | **Steering is a queue that is appended to the next prompt.** She drops a note whenever; it joins the next step's input. This is explicitly a **harness with a loop**, so the loop needs a defined injection point: "this whole thing will be a harness of sorts, a loop, so it needs to have a way to have the next message get added" | 2026-12-07 |
| D107 | **Studio first, batch second.** One asset at a time until the thing is proven, then it can be given a list and left to work through it over a day: "i think we make it as a studio FIRST, then make it so it can batch multiple things over the course of a day, so that i can get more work done once we prove that it works" | 2026-12-07 |
| D108 | **The art room is its own project, its own repository, with its own history.** Repeatedly emphasised: "this will be its own project with its own git repo and everything". Nothing about it is built inside this repo, and Rig keeps only the decisions that constrain its output. It is called **Ochre**, at [`../ochre`](../ochre) and [github.com/AutumnsGrove/ochre](https://github.com/AutumnsGrove/ochre); its own decision log is `../ochre/docs/DECISIONS.md`, and the constraints in this table are copied there as K1–K12 so the agent working there does not need this repo open | 2026-12-07 |
| D109 | **The game canvas is 320×180 pixels.** One number for the whole game, arbitrary scaling never applied — it multiplies cleanly to 1920×1080 at 6×, which is why it beat the larger candidates. Sets every asset's size: a cart is about 24×16, a person 16×24, a building up to about 128×96. **Closes D94's open number.** The grid cell within it — 8 or 16 — is still open | 2026-12-07 |
| D110 | **You are not stranded on the surface; you are stranded on the planet.** The valley has a town, roads, people and doors to other maps, so "stranded" in the geographic sense is something a player disproves in ten minutes. What traps you is **what has been signed** — the contract, the claim, the fact that everyone who has tried is still here. Her words: "we arent fully stranded. we are stranded on the PLANET. we are stuck THERE. as are most people. but we are trying to get OFF OF IT." **Supersedes D47.** Turns the town and the doors from an inconvenience into the premise (D98, D99) | 2026-12-07 |
| D111 | **The crew is the spine, and a crew is a list of who can do what.** "we could recruit people to be a part of our crew... the crew is a list of who can do what. if we are in the middle of travel and boom our engine collapses and we have a mechanic... they can get to work!" Roles rather than classes, and the reference she named is Wayfarers' ship of specific odd jobs. Not the book's labour-as-dignity reading, which she declined when that note was written | 2026-12-07 |
| D112 | **The crew is the only progression that travels between worlds.** Bases, workshops and machines are left on their map; the people in the hold are what crosses. Her point: "this could carry over to future worlds as well" | 2026-12-07 |
| D113 | **Seth is not a crew member, and other people's suits have their own voices.** "he doesnt fill the same kind of shape or role as a crew memeber anyways, and hes always there, always arround", and "maybe some of the other crew mates come with their own version of seth, as well!" A crew role is a job someone can be hired for; a fixture is not. D19 already says every suit has a voice, so recruits arrive with theirs | 2026-12-07 |
| D114 | **The wrecks are not a second plotline.** Her verdict was that the "every wreck is a mirror" direction is "more or less just be set dressing". They may still function as evidence — the landscape arguing that nobody gets off alone — but they are not what the game is about | 2026-12-07 |
| D115 | **[proposed] Everyone you recruit is someone who could leave; Seth is the only one who cannot.** The inversion that keeps the crew from making him redundant (D9, D28), and the reason the endgame question is not only who comes but whether the suit goes in the hold | 2026-12-07 |
| D116 | **[proposed] The palette is nine ramps of six steps, about 46 colours, not one set of sixteen.** Autumn's call that sixteen is "just not enough", with material ramps accepted as the structure that keeps a bigger palette coherent: stone, metal, plaster, wood, rust, ground, foliage, skin and light, six steps dark to light, nine anchors shared between ramps. Grown from the S3 `dusk-salvage` sheet, whose sixteen colours are kept. **The ramps are the decided part; the hexes are a proposal**, so this stays marked proposed. The canonical file is `palettes/dusk-salvage.json`, and Ochre vendors a copy so the studio and other projects can use it. It does not disturb D92: the palette is still one, and still dusk | 2026-12-07 |
| D117 | **Top-down bodies are simple; the detail lives in dialogue.** Amanda, Seth, the crew and every NPC are read from above as silhouette, footprint and a handful of colours, and the unique, characterful rendering of a person is a *dialogue* asset rather than a map asset — her words: "we are going to end up needing much simpler assets for our top down characters. we could still have unique cool looking assets for the people and stuff, but that would be in dialog, not from the top down." Follows D92's split (painted places, simple actors) and **lowers D97's known face cost**: the face is drawn once for a conversation instead of squeezed into six pixels on the ground. "this might end up being the best decision we've made. top down 2d fucking rocks" | 2026-12-07 |

## What the 2D turn retires

Bookkeeping for D88 and D91–D97, so nothing is quietly still being designed for a game we are no longer making.

**Dead as written:**

- **D1, D64, D68, D75** — four decisions about cameras, third person, orbits and a rig camera 10 m back. There is one
  camera now, fixed, looking down, following the player. Mouse-look does not exist.
- **D78** — already superseded by D88; pixel-art textures on 3D boxes is gone.
- **D76** — superseded by D92. The look is pre-rendered-era, not pixel art.
- **The two-scale terrain (D8's "world built at two scales")** — survives as a *navigation* idea, not a camera one. A
  tunnel is too low, a doorway too narrow, a stair too weak. Its power is now that you can see the machine you left
  behind.
- **Panning and framing as a way to read scale** — the view no longer does that work. Silhouette, footprint and
  speed do it.

**Strengthened by it:**

- **D26 / D33 / D10** — the suit as an independent NPC becomes *visible* in a way first-person 3D could never show.
  Parking it and walking away, seeing it across a map, coming back to an empty place it should be standing in: these
  are top-down's best cards, and they are exactly what the voice's design already asked for.
- **D62** — still the thesis test, now cheaper to satisfy: read the body from above, at speed, in one glance.
- **D71 / D74** — the haul and the cart are native to this view.
- **D69** — a static dusk palette is one grading pass, applied to maps and actors alike.
- **D89** — jaunting becomes the map graph, which is what a top-down game is anyway.

## Open questions

- ~~**What tells you the suit is needed?**~~ *Part-settled by D56:* the shape of the thing, the machine naming it, and
  somebody showing you first — not failure. S2 made this concrete: she lifted the heavy assembly as far as "too heavy for
  Amanda" and still asked "so how do i get it????". The prompt now names Seth, and her read is that a real answer is a
  gameplay decision rather than a sandbox one — the sandbox only has to not leave the player stuck.
- **"The suit in that one"** — two Subnautica suits were mentioned. Which one, and what is the second thing?
- **Quests.** She declined GW2's map-instead-of-a-log, so the story spine is probably conventional — a log, asks, objectives. Not designed.
- **EVE Online** — is the pull its *scale and player-driven economy*, its *space as a place to be*, or the fact that
  it is a world where other people matter? These lead to very different games.
- **Multiplayer or single player.** Deferred by D7. Revisit before the world is authored, not after.
- **Combat.** Raised only indirectly, through Titanfall. Is this a fighting game?
- ~~**Who is in the suit?**~~ Settled by D26–D33: an installed assistant that is an NPC in its own right, asks the
  player to name it, cannot leave and cannot refuse.
- ~~**Does every suit have a voice, or only ours?**~~ Settled by D19: standard fitment, and the world is full of people
  arguing with their equipment.
- **What forces a switch?** Terrain, enemies, tasks, wear, story. This is the mechanism behind D11 and it is not designed yet.
  D68 made this sharper: with both bodies in both views, the camera no longer marks the switch at all.
- **Do you start without a suit?** Her own suggestion, unbeaten so far: on foot first, equipped later.
- **What is in orbit, and why would you go up?** D2 barely sketches it.
- **Design language.** Explicitly unknown by her own account. Fine — it follows from the above.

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
