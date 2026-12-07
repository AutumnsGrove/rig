# Sandboxes

Throwaway projects. **Nothing here is the game.** Each one exists to teach one thing, and each may be deleted by
`git rm -r` without consequence to anything else. The plan and the reasoning are in
[`../docs/TECH.md`](../docs/TECH.md) §9.

| Directory | What it teaches | Status |
|---|---|---|
| `s0-rehearsal/` | The engine and the agent workflow: scenes, scripts, signals, input, physics, UI, headless validation, export | **done** — built, played, exported |
| `s1-two-modes/` | Two modes, one hill — the thesis in its smallest form | **done** — playable, and merged |
| `s2-scavenge/` | Gathering, carrying, building one machine, saving | **done** — built, played, and called finished by her |
| `s3-look-and-voice/` | The look and the voice: pixel-art assets, dialogue, TTS, subtitles | **voice half done** — five scenes, a local pipeline, and one script she calls good. The room has not been started |
| `s4-two-maps/` | The shape the game has now: two maps, a door, both bodies, one dispatch, one conversation, one face, at 320×180 | **in progress** — steps 1–2 of 6: the viewport, a walking Amanda, and the door between two maps |

Then the first build (D34) — one hillside, one hazard, one suit-only obstacle — which is *not* a sandbox and lives
somewhere else.

## S0 — the two-bodies rehearsal, as built

A 1600 × 360 side-scroller in three layers of a dusk scrapyard. One body, one machine, one verb.

```bash
godot --path sandbox/s0-rehearsal        # play it
godot -e --path sandbox/s0-rehearsal     # poke at it
open sandbox/s0-rehearsal/build/S0Rehearsal.app   # the exported build
```

**Controls:** A/D or arrows to walk, Space/W/↑ to jump, **F** to step in or out of the rig.

The level is the argument in miniature: a **bulkhead** that only the rig can shove open (it counts 26 px of lean and
drops into its housing), then a **50 px gap** that only the body fits through, and a **beacon** at the end that lights
when the bulkhead opens. The body is 28 px tall and pushes nothing; the rig is 64 px tall and pushes 55 px a second.
Neither difference is a special case in code — it is a collision shape and a number in a scene file.

**The shape worth carrying into S1:**

| File | What it is |
|---|---|
| `scripts/walker.gd` | One movement script for both bodies. Speed, jump, gravity and push strength are `@export`, so the *scene* tunes the body, not the code |
| `scenes/player.tscn`, `scenes/rig.tscn` | Two bodies, each with its own `Camera2D`. Swapping control is swapping which camera is current |
| `scripts/main.gd` | Owns "who is driven" and the reach check. Neither body knows the other exists |
| `scripts/gate.gd`, `scripts/beacon.gd` | The gate emits `opened`; a `[connection]` line in `main.tscn` wires it to `Beacon.light()`. Neither has heard of the other |
| `scenes/main.tscn` | World, four parallax layers, the HUD, both bodies as instances |

Everything is flat `Polygon2D` colour and no textures — the Astroneer argument (D44) taken literally, and it also means
the whole sandbox diffs as text.

### Her verdict, 2026-12-03

> "it feels good enough. but very basic."

The switch is legible and cheap to feel — a slower walk, a different camera, a lower jump, more weight — and she did
not find it tiresome to switch. What S0 cannot show, and what the level has no answer for, is **telegraphing**: nothing
in it says "this bulkhead only moves for the machine". You discover it by walking into it. That is a design question
rather than a sandbox one, and it is recorded in [`../docs/DESIGN.md`](../docs/DESIGN.md).

She is also right that a 2D side-scroller with grey boxes has little left to teach about the *feel* of the thesis. The
workflow was the point, and the workflow works.

### What it taught, in the order it bit

1. **Nothing on screen was moving, so nothing looked like it was moving.** The first version had a flat colour and
   one slab; a working camera read as frozen. Four parallax layers at 0.03 / 0.12 / 0.3 / 0.6 fixed it. Motion needs
   something stationary to be measured against.
2. **Nearer is darker.** The first palette had the near clutter darker than the floor and the far ridge darker than
   the mid skyline, which inverted depth and made the foreground read as holes. Atmospheric perspective is free.
3. **"Not driven" is not "not simulated."** Parking the rig switched its physics off, so it hung in the air at spawn
   height, 107 units from a body standing underneath it — and the reach check was right to refuse.
4. **A parked body walls a one-lane corridor.** In 2D there is nowhere to walk around a 44 px machine, and a solid
   one left at a doorway is a dead end. Bodies live on collision layer 2, look only at layer 1 (the world), and never
   collide with each other. That is a 2D cheat standing in for a 3D corner.
5. **A lever left in the corridor blocks it too.** Anything the rig shoves has to take itself away, which is why the
   gate drops into its housing rather than a separate valve opening it.
6. **Verbs are events, movement is state.** An injected `Input.action_press` stays held for frames and never produces
   an `is_action_just_pressed` edge, so a polled switch was untestable by the harness. The switch moved to
   `_unhandled_input`; walking stayed polled in `_physics_process`.
7. **Look at the picture, not the code.** A grey 3×3 speck after the HUD text looked like a stray glyph and was a
   star authored at exactly the spot the half-transparent panel covers.

## S1 — the two-modes hill, as built

The thesis in its smallest testable form: a person walks up a hill, finds a machine standing beside a wreck, climbs in,
and the hill continues — but only for the machine.

```bash
godot --path sandbox/s1-two-modes
```

**Controls:** WASD to walk, mouse to look, Shift to sprint, Space to jump, **F** to step in or out of the rig, Esc to
release the cursor.

| | body | rig |
|---|---|---|
| view | first person, eyes at 1.55 m | third person, spring arm 10.5 m back and tilted 9° down (D64) |
| speed | 4.5 m/s, 7.65 sprinting | 3.0 m/s, 4.05 running |
| jump | 0.55 m | 0.9 m |
| height | 1.7 m | 3.6 m |
| steepest slope it can stand on | 40° | 55° |
| collides with | the world (layer 1) | the world (layer 1) |

**The shape worth carrying forward:**

| File | What it is |
|---|---|
| `scripts/walker_3d.gd` | Gravity, walking, sprinting, jumping, and driven-or-parked. Every number is `@export`, so the scene tunes the body |
| `scripts/player_3d.gd` | Extends the walker with a first-person head: yaw on the body, pitch on the head, so looking up never rolls |
| `scripts/rig_3d.gd` | Extends the walker with a `SpringArm3D`, which pulls the camera in instead of letting the hill clip through the lens |
| `scripts/main.gd` | Owns who is driven, the reach check, the readout, and the 0.55 s camera handover between the two views |
| `scenes/main.tscn` | Grey world: ground, rim, fog, a walkable hill, a plateau, a wreck, a 50° slope, a summit |

**What it proved.** The switch is a thing you can feel: the view pulls back and the world gets slower and lower, and
one place exists that the person cannot reach and the machine can. Terrain decides, not a door with a rule — which is
closer to what the real game will lean on than S0's gate was. Her verdict on the S0 version applies here too: it works,
it is basic, and a side-by-side grey box cannot tell you whether the *game* is good.

**Deliberately not done here:** animating a person climbing into a machine. That needs a rigged body and a hatch, which
is production work for the game, not for a sandbox — and if the camera move does not carry the moment, no animation
would have saved it.

### What it taught, in the order it bit

1. **Hand-authored 3D geometry is a minefield, and every error is invisible in the file.** A ramp rotated the wrong way
   made her walk underneath it; a floating plateau and a ramp that missed its top by 5 cm made her fall past both; a
   ramp 10 m wide meant she walked around its edge at `x=8.3` and off a cliff. All three read perfectly and only
   failed when something walked them.
2. **`scene preflight` reporting `ready` does not mean the scene works.** A HUD method that did not exist threw every
   frame while the scene booted and settled; the runtime errors were in `diagnostics`, not in `status`.
3. **A `.tscn` referencing a missing sub-resource fails to parse entirely**, and the edit that causes it can be a
   string replace that silently matched nothing. Validate after editing scene text by hand.
4. **`game get` cannot read a 3D node's `position`** — it is derived from `transform`, which is the stored property. And
   `game set` cannot coerce a `Transform3D`, so there is no teleporting a body around with the CLI; walk it.
5. **A grey box has no scale until something else is in frame**, again. The wreck and the mast fixed the emptiness of a
   plane; the rig fixed the emptiness of the hill.

## S2 — the scavenge loop, as built

```bash
godot --path sandbox/s2-scavenge
```

**Controls:** WASD, mouse to look, Shift to sprint, Space to jump, **F** in and out of Seth, **V** to change view (D68),
**E** to take, load, deliver or take the tow, **F5** save, **F9** load, **F10** throw the save away and reset, Esc to
release the cursor.

Five hull panels lie in the wreck's field. One prefab head section lies apart from them. A cart stands clear of the
pile. One tower stands at the far edge of the plateau with six cells in its face — one already patched, five empty —
and its top missing.

| | Amanda | Seth |
|---|---|---|
| carries | one panel at a time (D65) | the head, and only the head |
| carries how | in her hands, at 35% speed | in its hands, at 35% speed |
| can drag a cart | up to three panels | any load |
| gets to the tower by | walking | walking |

**The cart is the point of the loop** (D74). Load it, take the tow, walk; it follows behind. Past three panels it is
too heavy for her and she has to let go, so a full load of five is Seth's trip — which is the two-body choice showing
up as labour rather than as a gate.

A delivered piece snaps into its cell and stops being salvage; the cell's faint outline goes out. A loaded cart at the
tower hands the whole haul over in one press, cell by cell. The head goes on last, and when it does the lamp comes on
over 1.4 s and throws a shaft that reads from the hill above.

**Third person is an orbit** (D75). The mouse points the camera and the body turns to face where it is walking, so you
can stand still and walk the camera round to the front of either body. First person is unchanged: the mouse is the
neck.

`user://s2-save.json` (D67) holds which cell each piece reached, who is being driven and where both bodies stand. It
autoloads at boot and autosaves on delivery and on quit — so without a reset, the second run is the first run's world.
**F10 is the way back.**

**The shape worth carrying forward:**

| File | What it is |
|---|---|
| `scripts/part.gd` | A piece of salvage: take it, put it down, lock it in. `needs_machine` is a flag on the part, not a rule in the code |
| `scripts/section.gd` | The one heavy assembly, and the only thing that knows how "lit" looks |
| `scripts/tower.gd` | Which cell is next, whether it is complete, what gets saved. The tower owns *when* the light comes on; the head owns *how* |
| `scripts/cart.gd` | A load, a hand limit and a tow bar. `hauls` is a property of the *body*, so Seth's strength lives in his scene |
| `scenes/cart.tscn` | Bed, rails, four wheels, drawbar |
| `scripts/main.gd` | The reach check, the switch, save and load, and a readout that says where you are in metres |
| `scenes/tower.tscn` | Six cells, one pre-fitted and five ghosted |
| `tests/playthrough.gd` | A headless walk of the entire loop, 28 checks |

**Verified, and how.** `godot --headless --path . --script res://tests/playthrough.gd` loads three panels by hand,
checks the tow lets go when the fourth makes it too heavy, saves with a full cart, reloads it, then tows the cart round
the wreck to the tower with real movement input, hands the haul over, carries the head up, checks the lamp, and reloads
the finished world. What no headless run can see is pixels. The look of the thing is her call, and always will be.

### Her verdict, 2026-12-04

> "i think on the lowkey.... this sandbox is done!"

It got there by being played and disliked in specifics, which is the whole point of a sandbox:

- **The haul was the problem, not the tower.** One piece at a time "was slow, it didnt feel very good doing it. just
  felt like i was checking in boxes" — which produced the cart (D74), and the cart is what made carrying feel like
  carrying.
- **The camera was the other problem.** Third person snapped behind whoever you were, so you could never see their
  front. The orbit model (D75) drew her strongest reaction of the session: "the orbit cam feels AMAZING so much better
  for sure".
- **First person needed to be a body, not a camera with arms.** Two attempts: one where her torso was hidden and the
  ground shadow had no head, one where her own boxes filled the bottom of the frame. What works is a chest low enough to
  look down at, arms at shoulder height, and hidden parts that still cast.
- **The heavy piece asked a question instead of answering one.** "it was kind of like 'ok its too heavy for amanda....
  so how do i get it????'" The prompt names Seth now. She is right that the real answer is a gameplay one.

### What it taught, in the order it bit

1. **A save file makes every later run a different game.** A screenshot harness crashed on `Node not found: "Plate1"`,
   because the plates had already been delivered and reparented into the tower by an earlier run's save. It then hung
   with its window open on her desktop, because a runtime error inside an awaited coroutine means `quit()` is never
   reached. Wipe state in anything automated, and give a sandbox a visible reset.
2. **An unbounded windowed capture is a window on somebody's desktop.** The screenshots are worth it; leaving one
   running is not. Bound it (`--quit-after`, a timeout) before starting it, every time.
3. **A speech model does not stop at a full stop.** Kokoro reads a long turn in one breath, so the punctuation that
   makes a paragraph readable disappears in the audio. Cutting each line at its sentence endings, synthesising a
   sentence at a time and inserting real silence between them is the whole fix — and it is the same one the Piper server
   in `her-go` already used. Steal from the working thing next door before inventing.
4. **A filter chain takes level out, and the ear hears that as character.** "In the machine" was judged as "just
   quieter" — rightly, because a band-limit, a compressor and a comb filter had all removed energy and nothing had put
   it back. Every rendering is now measured and normalised to the same integrated loudness, so a difference that
   survives is a real one. Match before you argue.
4. **A translucent ghost with emission is not translucent.** The first empty slots were glowing unshaded boxes at
   alpha 0.16, and they rendered as pale solid slabs that dominated the tower. A hint has to be fainter than a thing.
4. **A build site has to look like one.** The first tower was four posts and some rings: delivered panels read as
   planks stacked inside a ladder. It became a solid pylon with a six-cell face and one cell pre-fitted, which gives the
   empty cells a grammar — you can see what finished looks like before you finish it.
5. **A straight-line walk test is the wrong test for a diorama.** The wreck blocks the straight line from the field to
   the tower, which is correct behaviour, not a broken level. Measure the closest approach over time and walk a route a
   person would take — and stop on arrival, or the helper reports the best moment of an overshoot thirty metres past the
   target.
6. **A towed object with proportional follow will outrun its own physics.** The cart pulls at `7 × distance`, so a target
   that jumps fifteen metres gives it a velocity of a hundred metres a second — and a body standing near it inherits
   that, getting flung thirty metres sideways. A speed cap fixed it, and the cap was needed anyway: an uncapped cart
   tunnels through walls.
7. **A hidden mesh casts no shadow.** Amanda's head was hidden in first person because the camera sat inside it,
   and the result was a headless silhouette on the ground beside her — arms and legs with nothing above them. A mesh
   can be visible to the shadow pass and invisible to the camera (`SHADOW_CASTING_SETTING_SHADOWS_ONLY`), which is
   exactly the shape of the problem: hide it from the eye, keep it for the light.
8. **A thing you drag will pin you.** The cart was solid, so a body standing where it wanted to be got wedged
   between it and the ground, slowed to a metre a second, and — because a `SpringArm3D` pulls in rather than
   clipping — had its camera driven into the back of its own head. "Stuck, and I can't see" was one cause, not two.
   The cart is now on a layer nothing collides with, while still colliding with the world itself.
9. **A cart that chases a point behind you lurches; a cart that swings on a drawbar tows.** The first version moved
   toward `body + back × 2.6` and yawed toward its own velocity, so any turn made the target jump sideways and the cart
   snap after it — her words: "it feels really janky... its literally hitching onto their back". Pinning the drawbar's
   tip to a hitch behind the body and letting the cart pivot on it is both simpler and right.
10. **Interaction priority is a promise the prompt makes.** The cart was first parked inside the scrap pile, so "E near
   the cart" outranked "E pick up" and stole the pickup; the prompt said *take the tow* while the key took a panel.
   Whichever verb the prompt shows has to be the verb the key runs, in the same order — and the cart belongs parked
   clear of the pile anyway.

## S3 — the look and the voice, in progress

Planned in [`../docs/S3.md`](../docs/S3.md). The room does not exist yet; the voice pipeline does.

```bash
# render every line, from lines.json, with the local voices
uv run sandbox/s3-look-and-voice/tools/generate.py

# three candidate renderings of Seth's voice: dry, small speaker, in the machine
uv run sandbox/s3-look-and-voice/tools/treat.py

# build one file you can listen to
sandbox/s3-look-and-voice/tools/scene.sh
open sandbox/s3-look-and-voice/audio/scene-shed-suit.wav

# or build the page: the script, a player on every line, and a switch for the
# suit's treatment. Self-contained, opens from disk, no server.
uv run sandbox/s3-look-and-voice/tools/demo.py
open sandbox/s3-look-and-voice/demo.html
```

`lines.json` is the only hand-written input: id, speaker, text. `generate.py` writes one WAV per line plus
`manifest.json` with each line's duration, which is all the game will ever read — so the voice can be swapped for a
cloud one later without touching the game. Generated audio is gitignored; the text and the tooling are not.

Voice models live **outside the repo** (`~/.local/share/rig/voices/`, plus Amanda's in `Projects/her-go`), because a
public repo is the wrong home for 60 MB of weights. Absolute paths are in `voices.json` and only work on this machine.

## S4 — the two-map sandbox, in progress

Planned in [`../docs/S4.md`](../docs/S4.md): six steps, each independently runnable. **All six are built.**

```bash
cd sandbox/s4-two-maps

godot --path .                                                  # play it
godot --headless --path . --script res://tests/walk.gd           # 56 checks, no window
godot --path . --script res://tests/capture.gd --quit-after 1200 # 1:1 screenshots into screenshots/

uv run sandbox/s4-two-maps/tools/render.py                      # the lines, from lines.json
uv run sandbox/s4-two-maps/tools/draw_person.py                 # the 16 x 24 person, from a text grid
```

**Controls:** WASD or arrows to walk, **E** beside the hatch to send Seth, **F** to hand control between Amanda and
Seth when they are within 28 px. No jump (D96). The hatch's handle turns amber when the order is actually available, so
reach is visible instead of guessed.

**Step 1 — the viewport and a walking Amanda.** The yard is one 320×180 screen: a walled dusk space, a cargo hatch, a
doorway, three crates and a few ground marks, all flat rectangles. The window opens at 1280×720, exactly 4×, with
stretch mode `viewport`, integer scale mode, nearest filtering and 2D transforms snapped to pixels.

The body is the only thing that is styled: Amanda is 16 px across, a cream rectangle with a terracotta head rectangle
that slides 4 px toward travel, so facing reads at game scale without animation. She walks at 72 px/s, and the scene
sets that, not the script.

| | |
|---|---|
| ground | `#34304a` |
| wall | `#141320` |
| ground marks | `#272338` |
| hatch, crates, door trim | `#55507a` |
| the hatch's hole | `#0b0a10` |
| Amanda | `#efe3c2`, head `#b06f4e` |

Six entries, no art, deliberately dull.

S4's six colours predate D116's palette ramps and are not drawn from `palettes/dusk-salvage.json`. The sandbox is
deliberately not evidence about the palette; it only had to be dark enough for the hatch light to land.

**Step 2 — the shed, and a door that is a walk.** The yard's doorway is an `Area2D` over the threshold; stepping into
it moves the body and the view into the other map in the same frame, with no fade and nothing above the map changing.
The shed is the second 320×180 screen: a darker floor, a bench, a table and a stool, and the same 16 px doorway in its
south wall.

A door is data, not code. Each `Door` exports the `target_map` and an `arrival` point in the target map's coordinates,
so a third map is another scene and another pair of exports rather than another branch.

**Step 3 — Seth, and maps that stay resident.** Two things at once, because the second is needed by the first: Seth is a
second body, and a map that Amanda leaves has to keep existing for him to stand in.

| | Amanda | Seth |
|---|---|---|
| width | 16 px | 30 px across the shoulders |
| shape | cream torso, terracotta head | steel torso, dark visor, two shoulder blocks |
| speed | 72 px/s | 48 px/s |
| footprint | 10×8 | 20×16 |
| fits through the shed doorway | yes | no |

Both maps now sit in the scene side by side — the yard at 0, the shed at 360 — and the camera sits over whichever one
the player is in. Only one is ever in frame, but both are alive, which is what will let Seth work at the hatch while
Amanda is indoors (step 4). Bodies live above the maps and `main.gd` decides which one reads input; only that body can
carry the view through a door.

**Step 4 — sending Seth.** Amanda stands beside the hatch and presses E: Seth is not driven there, he is *sent*. He
walks over on his own, the job takes three seconds, and the hatch's recess turns from a dark hole into a warm panel while
the glow lifts around it. From inside the shed the same event arrives as a thin amber strip widening under the door — no
HUD, no dialogue, no audio yet. He is 360 px away and completely out of frame.

The dispatch is one verb and one walker state: `send_to(point)` plus a `working` flag. There is no pathfinding; he walks
a straight line and slides if a crate is in the way, which is honest for one open yard.

**Step 5 — the conversation.** Five placeholder lines, rendered by S3's voice pipeline and played from the generated
manifest. The band at the bottom names the speaker in that speaker's colour and prints the line beneath it in an 8 px
system monospace with antialiasing off — at 320×180 that is the difference between text and mush. Seth's take is the
`machine` render D81 settled on, and it arrives with no body in the room.

The scene is a beat, not a queue. `scripts/shed_talk.gd` says which line and how long after the previous one started;
the fourth starts 2.4 s into Amanda's third and stops her mid-sentence because D83 says it can. That is why the dialogue
node owns one player per speaker instead of a playlist.

The audio is generated, never committed: `tools/render.py` points S3's `generate.py` and `treat.py` at this project
rather than copying them, so the pipeline stays in one place. The game loads the WAVs with
`AudioStreamWAV.load_from_file`, which skips Godot's import cache entirely, and falls back to the dry take if the
treated one is missing.

**Step 6 — one person with a face.** A 16×24 person stands in the shed. It is drawn as a grid of characters in
`tools/draw_person.py` — one letter per colour, palette as a table — and generated to `art/shed-person.png`, so the art is
reviewable in a diff and the PNG is reproducible. This is not Ochre's work: it is the cheap test of D97 that D117
reframed, and whether a six-pixel face is a person is her verdict, not a measurement.

**To see the conversation:** stand by the hatch until its handle goes amber, press **E**, let the three seconds run, then walk north through the doorway. The talk starts on entering the shed while the hatch is working or open; going in earlier is silent on purpose.

**Her verdicts, pending.** S4's four milestones are hers and none has been given yet:

1. The two bodies read, at game scale, cold.
2. Being separated from Seth is interesting, or it is not.
3. The conversation sounds right and the subtitles carry it.
4. A six-pixel face is a person, or it isn't.

First reads, 2026-12-07, neither one a verdict yet: on the dispatch, "it brought seth over for that! i thought that was
interesting"; on the person in the shed, "why is there a person in the next room? what are they doping there?"

**What it taught, in the order it bit:**

1. **A map you leave has to keep existing before it can keep doing anything.** Step 2's swap freed the old map; with
   Seth in it, that deletes the body. Resident maps forced themselves the moment there were two bodies that cannot both
   go through one door.
2. **A map the size of the viewport retires the camera question.** The first build was 480×270 with a following camera;
   the walls sat outside the frame and the yard read as an empty field. At 320×180 the whole walled space is visible,
   the doorway is legible, and "the same fixed camera" stops being something to tune.
3. **Two maps in one coordinate space need separation, not just visibility.** At the same origin they collide with each
   other's walls wherever the layouts coincide. The shed is 360 px east, so a body is only ever inside one room.
4. **Narrow doors sort bodies for free.** The 16 px doorway and Seth's 20 px footprint mean he stops against the wall
   with his edge on the threshold, never overlapping the door's `Area2D` — no "too big" message and no special case.
5. **`Control.position` is the top-left offset, not the centre.** Assigning the facing vector to the head's `position`
   threw away its authored offset and made Amanda two loose blocks. A `Node2D` pivot with the rectangle centred inside
   it fixed the silhouette and the facing in one change.
6. **Moving a body inside a door's `body_entered` is a move during a physics callback.** The swap is deferred to the end
   of the frame, with a flag that stops a second signal arriving in between.
7. **Instancing both maps in the scene is cheaper than loading one at the door.** A `load()` on the threshold is a hitch
   exactly where the design says there should not be one, and a second visit hides it because the resource is cached.
8. **`Input.parse_input_event` drives `_unhandled_input`; `Input.action_press` does not.** The F handover is tested
   through a real input event. Held actions are fine for movement and useless for verbs.
9. **A headless `root.size` is 64×64, but the camera sees the 320×180 canvas.** The camera checks are still real
   headless; do not assert on the window size.
10. **`root.get_texture().get_image()` from a windowed `SceneTree` script gives the exact 320×180 frame.** That is the
    only honest way to judge pixels, and it needs no daemon session, so no gda harness files land in the project.
11. **A dispatch is a body that walks itself.** `send_to(point)` plus `working` covers the whole mechanic. Pathfinding
    is the thing that would make it a system rather than a line, and one open yard does not need one yet.
12. **Without audio or a HUD, light is the sentence.** The hatch's lit recess and the shed's widening strip under the
    door are one event seen from two rooms, wired together in `main.gd` so neither scene has heard of the other.
13. **The first warm colour belongs to the first thing that lights.** The palette had nothing amber in it, which is why
    a lit hatch reads at all; but alpha over a dark ground is a trap — the first glow at 0.28 turned mustard and looked
    like a brown slab. 0.16 and a paler amber read as light.
14. **Work takes time she can miss.** Three seconds means a player who gives the order and walks in sees the end of the
    fill rather than a room that was already finished. The strip is evidence of him, not a progress bar.
15. **Subtitle text at 320×180 is a rendering problem before it is a font problem.** An 8 px system monospace with
    `antialiasing = 0` and `subpixel_positioning = 0` gives clean one-bit glyphs; the same font with defaults gives mush.
16. **A system font is not a face you own.** `font_names` resolves to Menlo here, DejaVu Sans Mono on Linux and Courier
    New on Windows, so this is a good look to *copy*, not to ship. If it stays, the real game bundles a pixel font.
17. **Generated audio can skip the import pipeline.** `AudioStreamWAV.load_from_file` reads a WAV at runtime, so nothing
    in `audio/` touches the import cache or the repo, and a missing treated take degrades to the dry one.
18. **An interruption is a beat, not a system.** The cut lives in `shed_talk.gd` as a timing; the dialogue node only
    offers "start this over the top and stop the other one". A queue in the dialogue node could not have expressed D83.
19. **Draw the sprite against the floor it stands on.** The first person had near-black hair and boots that read on the
    yard's ground and vanished on the shed's darker floor, cropping the head and feet off the silhouette. Plum hair and
    lighter boots fixed it; a 1 px outline is the other answer, and the one to try when the art is real.
20. **A text grid is reviewable art.** Sixteen columns by twenty-four rows of characters, plus a palette table, means a
    pixels change shows up as a readable diff. `godot --headless --import` still has to run before the PNG arrives in the
    engine — the old trap, paid again on the first sprite.
21. **A shadow grounds a sprite more than detail does.** One dark rectangle under the feet does more for "standing
    there" than any extra pixel in the face.
22. **A reach measured from an object's centre is a reach for standing on it.** The hatch is 32×20, so its 26 px
    circle only covered the middle of its own lid: standing beside it, where anyone would stand, was out of range and E
    did nothing. It measures to the rim now, with a 24 px margin, and the handle lights warm when the order is live — a
    silent refusal is indistinguishable from a broken key.

## Engine and toolchain, as installed on 2026-12-03

| | Version | Where |
|---|---|---|
| Godot | 4.7.2 stable, official | `/Applications/Godot.app`, `godot` on PATH via Homebrew |
| Blender | 5.3.0 | `/Applications/Blender.app`, `blender` on PATH via Homebrew |
| gda | 0.25.0, with the `[mcp]` extra | `~/.local/bin/gda`, `~/.local/bin/gda-mcp` (uv tool) |
| Godot export templates | 4.7.2.stable | `~/Library/Application Support/Godot/export_templates/4.7.2.stable/` (1.9 GB unpacked) |
| Python / uv | 3.13.13 / 0.10.12 | system / Homebrew |

Export templates are **outside this repo on purpose** — a public git repo is the wrong home for a gigabyte of platform
binaries. They are shared by every project on the machine, so S1 will find them already installed. To reinstall on a
new machine, download `Godot_v4.7.2-stable_export_templates.tpz` from the Godot release page (1.28 GB), unpack its
`templates/` directory to that path, and delete the archive.

## The MCP server

`.pi/mcp.json` at the repo root registers **`gda-mcp`** as a *project-scoped* server, so it exists only in this project
and never in any other. It is read only for a trusted project.

Two environment variables make it work, and both are mandatory — `gda` finds neither on its own:

- **`GDA_GODOT`** — the Godot binary. Without it, every call fails with `binary_not_found`.
- **`GDA_PROJECT`** — the Godot project directory. `gda-mcp` resolves the target project from this first, then from the
  MCP workspace roots, then from cwd. cwd is unreliable across clients, so this is set explicitly.

**When we move to the next sandbox, `GDA_PROJECT` is the one line to change.** One server drives one project at a time.

`GDA_PROJECT` is an absolute path, so **it only works on this machine**. This repo is public; if anyone clones it, they
change that one line to their own checkout.

Exposure is `deferred`: 80 tools are not declared to the model until `tool_search` finds one, which keeps the context
cost off until a tool is actually needed. Change `"exposure"` in `.pi/mcp.json` to `direct` or `codemode` if that turns
out to be the wrong trade.

`gda` also ships its own agent skill, vendored at [`.agents/skills/gda/SKILL.md`](../.agents/skills/gda/SKILL.md) and
version-locked to the CLI. Regenerate with `gda skill --install --dir .agents/skills/gda`.

## Verified working

Done end to end against `s0-rehearsal`, headless, no GUI involved:

```bash
gda scene create scenes/main.tscn --root-type Node3D
gda node add scenes/main.tscn --type CharacterBody3D --name Player
gda script attach scenes/main.tscn --node Player --script player.gd
gda script validate scripts/walker.gd     # structured errors with line numbers
gda scene validate scenes/main.tscn       # {"valid": true}
gda scene preflight scenes/main.tscn      # boots headless, runs _ready, reports failures
gda daemon start --windowed              # live session: inject input, read state, capture frames
gda export run --preset macOS             # build/S0Rehearsal.app
gda export smoke build/S0Rehearsal.app --quit-after 120 --strict
```

The live daemon is what makes the loop real: it can press an action, read a node's properties from the running game,
and capture the viewport with a receipt tying the image to a session and frame. Two things it cannot do: produce an
`is_action_just_pressed` edge from an injected action (see trap 6 above), and read a computed method like
`Camera2D.get_screen_center_position()` — only declared `GDA_CALLABLE` methods are callable.

Also proven: `blender --background --python export.py` produces a `.glb` in under a second, importable by Godot with
no GUI, and both engines run fully headless, so an agent can drive the whole chain.

## Traps found so far

- **`gda` needs `GDA_GODOT` set explicitly.** It does not discover the Homebrew symlink. Every operation fails with
  `binary_not_found` until it is set.
- **Attach a script with `gda script attach`, not `gda node set --property script`.** The latter refuses on purpose
  and tells you why; the former verifies the script compiles and that its base type matches.
- **`gda script validate` reports a false error on any script with `class_name`** — `Class "X" hides a global script
  class` — while `godot --headless --check-only --script` compiles the same file clean. Use a local
  `const Foo := preload("res://…")` for the type instead of a global class name.
- **Universal and arm64 macOS exports need `rendering/textures/vram_compression/import_etc2_astc`**, which defaults
  to off. The export fails with a configuration error that reads like a bug in the preset.
- **`gda node set` cannot write a `PackedVector2Array`**, so `Polygon2D.polygon` is hand-written in the `.tscn`. That is
  fine — it is the point of a text format — but do not expect gda to author art.
- **A windowed daemon session is a second copy of the game.** If somebody plays it while the daemon is stopped, held
  injected input can make the world look broken. Start it, capture, stop it, and say so when a window will appear.
- **A first launch after new materials is slow, and it is the pipeline cache, not the scene.** The same project boots
  in 4.6 s with a warm `.godot` shader cache and half a second of CPU; the cold compile after a batch of new
  materials is what brings the machine to its knees. If a boot is slow, time it before blaming the level.
- **A filled slot holds its own ghost first.** `get_child(0)` on an occupied build slot returns the outline mesh, not
  the delivered piece, so anything that goes looking for the piece has to ask which child can do the thing rather than
  trusting an index. This cost a "the tower is complete but dark" failure that every other check passed through.
- **Piping a long-running process through `tail` hides its output until it exits.** A hung windowed run therefore looks
  exactly like a run that has not printed yet, which is how one sat open on her desktop. Write to a file and read it,
  or bound the process first.
- **Blender's FBX exporter writes at 100× scale** unless `Apply Scalings` is `FBX Units Scale`, and Godot is 1 unit =
  1 metre. This will bite on the first imported model and looks like a Godot bug.
