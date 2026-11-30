# SensBloxx deep detail audit, and Bad Math gaps (RULES 177)

Research date 2026-11-30. Research only. Sources: `BREAKDOWN.md`, `SCRIPTS.md`, `shorts.csv`, `dl/<id>/` (11 downloads), our renders, `RULES.md`, `WHATIF-TEMPLATE.md`, `ENGINE-OVERHAUL.md`, `AUTOPILOT.md`. A previous agent left no DETAILS.md or faces folder, so this started from BREAKDOWN.md.

## 0. How to trust this file (read first)

| Tag | Meaning |
|---|---|
| **[M]** | Measured by script from the files (frame difference, colour, loudness, word timing). Solid. |
| **[S]** | Seen by me in full-resolution frames or 10-15 fps strips I looked at (listed with timestamps). Solid for what was sampled, not a census. |
| **[E]** | Estimate from [S] samples plus BREAKDOWN. Treat as a range. |
| **[?]** | Not capturable from the downloads (no yt-dlp metadata, no upload hours, no descriptions, no comments). Marked so nobody invents it. |

Limits that matter:
- **Faces are small.** In era C the hero's head is bigger than 3% of the frame in only 1.3-14% of runtime [M] (table in A2). I could not count every face change in every video. A census would need a person-by-person pass, so per-video totals below are [E] ranges built from the close-ups I could read. Everything labelled [S] has a timestamp so you can check it.
- I measured sound, I did not listen to it.
- `faces/` holds 22 crops from the real frames, labelled in `faces/ALL_FACES.png`. They are for study only (SensBloxx art). Our faces must be original drawings from the specs in A5. A few crops are rough (glare_squint is cut low, scared_droop shows the eyes at the bottom edge).

---

# PART A: FACES

## A1. Is a face a decal, a rig or a texture? [S]

- Hero and extras are blank blocky heads with a **thin black line-art decal**: eye rings with a small black pupil dot, **separate eyebrow strokes**, a **small mouth line**. Line weight is about 1.5-2% of head width, hand-drawn wobble (not vector-perfect), slightly dark-grey where it meets a lit head.
- **Brows, pupils and mouth change independently of the eye rings.** Example, Ocean 36.0-39.2 s, one 3.2 s hero close-up (48 frames at 15 fps): the eye rings stay, the brows go flat/angled → one brow raised, the pupils slide, the mouth goes smile → small frown → smile → open smile. That is **4 states, 3 changes in 3.2 s (about 56 per minute inside a close-up)**.
- **No lip-sync.** The mouth never opens and closes per syllable [S: Ocean 36-39 s, Pets 16.8-21.6 s, Stone 21.6-26.4 s at 10-15 fps]. The mouth changes shape on phrase beats (smile → open on "little song").
- **No blinks.** Zero closed-eye frames except as a deliberate expression (eyes-shut "listening", ^ ^ joy, sleep) in about 12 s of hero close-up checked at 10-15 fps [S]. So blinking is NOT part of their language. Do not add a blink to chase parity; the thing that keeps their faces alive is brow, pupil and mouth micro-changes.
- **Eye direction changes** are pupil shifts inside the ring: Pets 16.8-21.6 s the hero's pupils go centre → right (toward the goldfish) → centre across about 4 s with a deadpan face [S]; Stone 24.3 s one eye squints while the other stays round (asymmetric) [S]; Ocean 36.0 s pupils track the shell [S].
- **Head states that hide the face are used on purpose:** Stone 22-24 s the hero tucks his head into his hoodie, the head becomes a **blank white ball with no face** (the face "goes out" with the pose) [S]; Ocean 61.25 s head down, blank, while he picks up the shell [S]. A decal set needs a **no-face state**.
- **Non-human faces follow the same grammar:** a goldfish with **googly eyes whose pupils track** and a round "o" mouth (Pets 17-21 s) [S]; ghost pets are glowing blue meshes with the same eye ring + pupil style [S].

## A2. Face visibility and counts

### Readable-face time [M]
Share of 0.25 s frames in which the largest near-white blob (the hero head) fills at least 3% of the frame, so a face decal is legible. Era A/B (1080 wide) are not comparable on this metric; shown for completeness.

| Video | Frames | Head ≥ 3% of frame | Share of runtime | Where (s) |
|---|---|---|---|---|
| Ocean (29.6x) | 543 | 75 | **13.8%** | 27.5-38.8 (11 s), 44-45.5, 61-63, 73.5-74.5, 80, 92.8-93.5, 100.8-103.5 |
| Stone (20.9x) | 422 | 24 | 5.7% | 1-2, 21.8-27 (hero in the hallway), 35.8-40 |
| Pets (13.1x) | 447 | 25 | 5.6% | 8.8-9.5, 17-21 (hero + fish), 102-107.5 |
| Water/Fire (28.8x) | 507 | 13 | 2.6% | 0-0.5, 4.3, 71.3-71.8, 110-111.3 |
| Blue Line (24.2x) | 476 | 12 | 2.5% | 9.8, 26-26.8, 29.3-29.8, 35.5, 78, 113.8-114 |
| Run Towards Sun (flop) | 478 | 6 | 1.3% | 39.5-40.5, 68 |
| Roman (era B) | 200 | 12 | 6.0% | 0-5.3, 36-36.8 |

So the winners are NOT face-led. Faces are readable in **about 3-14% of the runtime**. The highest-view videos (Ocean, Fire) are the ones with the most world and the fewest face frames, except that Ocean gives its one hero close-up a full 11 s block. Our edit is the opposite: Tally's face is large in most shots (A6).

### Distinct face states (hero), observed [S] in the crops in `faces/`
Names are ours. "Seen at" gives video and time.

| # | Name | Eyes | Brows | Mouth | Extras | Seen at |
|---|---|---|---|---|---|---|
| 1 | calm_smile | O O rings, small pupils | none or flat | small curved smile | head tilt | Ocean 33.5, 36.9; Stone 25.6; Run Sun 40.25 |
| 2 | deadpan_flat | O O, pupils centred | **slanted, inner ends down** | short flat, slightly tilted line | none | Pets 17.0-21; Stone 24.75; Blue 113.75 |
| 3 | deadpan_glance | as 2 but pupils shifted to one side | as 2 | as 2 | a pupil move IS the beat | Pets 18-20 (toward the fish) |
| 4 | listen_eyes_shut | closed, flat arcs | angled, low | small frown | head tilt to the shell | Ocean 36.9-37.3 ("ear") |
| 5 | soft_arc_smile | closed arcs (upside-down U) | **one raised arch, one flat** | smile | none | Ocean 37.4-38.1 ("it hums") |
| 6 | joy_open_smile | ^ ^ arcs | arched | open smile | head rotating | Ocean 38.2-38.9 ("little song") |
| 7 | shock_scribble | wide rings with doubled bold outline | up | small jagged teeth mouth | sand/spit particles on the face, orange glow | Ocean 62.5 ("was singing") |
| 8 | glare_squint | half-lidded, narrowed | strongly angled | not visible | orange glow ring VFX in front of the face | Ocean 63.0 |
| 9 | scream | huge rings, tiny pupils | none, wrinkle lines at the eyes | huge open mouth with a tongue and upper teeth | hands cupped at the mouth | Ocean 79.2 |
| 10 | scared_droop | big rings, pupils low | drooping | small frown | cold sweat absent | Stone 21.75 |
| 11 | skeptic_one_brow | **one round eye, one squinted** | **both angled, asymmetric** | small "o" | head tilt | Stone 24.3 |
| 12 | hollow_dot_eyes | solid black circles | none | small tilted mouth | on a grey soot-covered head | Fire 110.75 ("stood silent") |
| 13 | wide_frown_uncomfortable | thin rings inside a bigger ring (glasses look) | none | tiny frown | lying in a bathtub | Blue 29.25 |
| 14 | sleepy_smile | closed arcs (smile-eyes) | none | tiny smile | lying down | Blue 29.75 |
| 15 | blank_no_face | none | none | none | head tucked or looking down | Stone 22-24; Ocean 61.25 |

Faces of non-hero characters [S]: bully laugh (round eyes, big open D mouth with buck teeth; Stone 40), crowd tease (half-lid eyes, wide toothy grin; Ocean 80), commander scream (era B, huge rings, open jaw with teeth; Roman 5.25), neutral dot-eye helmet (Roman 3.5), googly goldfish (Pets 17), plus about 6 more extras on the Ocean seabed (Ocean 93.5: four faces visible, all different: dark-eyed, round-eyed, glasses, round-eyed again).

### Counts per video (estimate [E])

| Video | Distinct hero face states | Distinct faces incl. extras and non-human | Hero face changes (est.) | Notes |
|---|---|---|---|---|
| Ocean | **9-11** (rows 1,4,5,6,7,8,9, plus worried/determined on the mast and the shock beat) | 14-18 | 18-26 | 11 s close-up block gives 7 states alone |
| Stone | 7-9 (2,10,11,1,15 plus smile and shout in the cafeteria) | 12-16 | 14-20 | head-hide gag |
| Pets | 5-7 (2,3, calm, ice-awe, bark joy) | 10-14 | 10-16 | fish has its own faces |
| Blue Line | 5-6 (13,14, 2, wet scared, resolve) | 8-12 | 8-12 | |
| Fire/Water | 4-6 | 8-12 (army faces) | 6-10 | face is hidden by scale, faces are the armies |
| Flop (Sun) | 3-4 | 6-9 | 4-7 | |

**Channel-wide (era C, [E]):** the hero has **about 15 distinct readable looks** (table above) and 5-11 per video. Each extra gets one face per shot; one scene has up to 4 different extras. Total distinct faces on the channel including extras and non-human: **about 25-30**, against our **25 decals** (A4). Face count itself is at parity. What differs is **coverage of the micro-states** and **how often each is on screen readably**.

### Rates, holds, triggers [E unless marked]

| Measure | SensBloxx (era C winners) | Basis |
|---|---|---|
| Hero face change rate while head readable | **~1 per 1.1 s** (3 in 3.2 s) | [S] Ocean 36-39 s |
| Hero face change rate over whole runtime | **1 per 4-8 s = 8-15 per minute** | BREAKDOWN 4.1, consistent with my samples |
| Average hold | 1.0-1.5 s in a close-up; **4-8 s over a whole video**; a deadpan hold of 4+ s is common (Pets 17-21 s) | [S] |
| Faces per shot | 0 readable in about 55-65% of shots; 1 hero face in about 25%; one change inside the shot in about 15% | [E] from the 37-shot sheet (Ocean readable heads in about 14 of 37 shots) |
| Trigger | On the key word, same frame or 1-3 frames after: "ear" → eyes shut, "hums" → arcs, "little" → open mouth, "screamed" → scream on the first frame of the arm move (BREAKDOWN, 60 fps) | [S] Ocean; [M] BREAKDOWN |
| On-the-word vs before | Face changes **on or just after** the word onset (0 to +0.1 s). I saw no anticipation face before the word. | [S] |
| Return to neutral | **Low (about 30-40%).** Faces do not snap back to a default; the next face is another emotion, or the head leaves the frame. The "neutral" is the deadpan (2), not a blank O O. | [E] |
| Mouth moves while talking | **No lip-sync.** A mouth shape changes about once per phrase. | [S] |
| Blinking | **None observed.** | [S] ~12 s of close-ups |
| Eye-direction changes | About 1 per 1-2 s in a dialogue close-up (pupils move, rings stay) | [S] Pets, Ocean |
| Hero vs side vs crowd | Hero: full micro-state set. Side (Mr Finch, Grandpa, bully): 1-2 faces, big and readable. Crowd (100-300): **faces exist but are the same few decals; they read only as dots at distance**. | [S] |

## A3. Face grammar to copy (the part nobody notices)

1. **A deadpan default**, not a smile: slanted brows, flat mouth. The big expressions are measured against it.
2. **Brows carry the emotion** and change separately: raised arch = amusement, one raised = "hm", inner-down slant = determined or annoyed.
3. **Pupils move**: looking at the thing the line is about, one beat before or on the noun.
4. **Eyes closed arcs for joy and for "listening"** (two different brows).
5. **Faces hide**: head down, tucked in the hoodie, turned away, or too small. A face is never forced onto every shot.
6. **Extras get faces too** and they react to the hero's beat (bullies laugh on the nickname word).
7. **Non-human things have eyes**: a fish with googly eyes that look where the hero looks.

## A4. Our face set vs theirs

Our set (`assets/generated/faces/`, 25 PNGs, 1024 px RGBA): angry blank blushing cry dizzy evil furious greedy grin happy joy love neutral pain sad scream shock sleep smug sob sus talk teary terror worried. Style: white-fill eye rings, black pupils, thick black outline, brows only on some, pink blush, saturated colour extras (green $, red hearts, blue tears). They are bigger, bolder and more cartoony than SensBloxx's thin line art; that is our look and it is fine.

**Gap table: SensBloxx face → our closest → status**

| SensBloxx face | Our closest | Status | Why |
|---|---|---|---|
| calm_smile | happy | OK | |
| deadpan_flat (slanted brows, flat mouth) | neutral (no brows), sus (half-lids) | **MISSING** | We have no brow-slant + flat-mouth default |
| deadpan_glance (pupil shift) | none | **MISSING** | All our faces have centred pupils. No look-left/right/up/down |
| listen_eyes_shut | sleep (no brows) | **MISSING** | needs closed arcs + angled brows + frown |
| soft_arc_smile (one raised brow) | joy, grin | **MISSING** | the asymmetric-brow gentle smile |
| joy_open_smile | joy | OK | |
| shock_scribble (spit, teeth, double outline) | shock, terror | PARTIAL | missing "gag/spit" and double-outline panic |
| glare_squint | angry, furious | OK | |
| scream | scream | OK | |
| scared_droop | worried, terror | OK | |
| skeptic_one_brow (asymmetric squint) | sus | **MISSING** | no asymmetric eyes |
| hollow_dot_eyes | none | **MISSING** | solid-black eyes for awe/stare/shell-shock |
| wide_frown_uncomfortable | sad, worried | OK | |
| sleepy_smile | sleep | OK | |
| blank_no_face | blank (has small dot eyes) | **MISSING** | need a truly empty decal for head-down and hidden-head beats |
| bully laugh (open D mouth, teeth) | grin | PARTIAL | needs eyes-squeezed laugh with a big open mouth |
| crowd tease (half-lid wide grin) | smug, evil | OK | |
| commander scream | scream | OK | |
| googly eyes non-human | none | **MISSING** | for coins, a calculator sidekick, animals, props with a face |
| (generic) mouth shapes for dialogue | talk | PARTIAL | one "talk" only; they use a mouth change per phrase |

Result of the 20 rows: **9 OK, 3 partial, 8 missing**. Not "we lack 20 faces". The gap is eight micro-states, plus the frequency and the readability of faces (A6).

## A5. Drawing specs for the missing faces (original art, our style)

Canvas 1024x1024 RGBA, transparent background, same eye-centre positions, ring radius, line weight (about 14 px), pupil size and colours as `neutral.png`, so any face can be swapped on any head without shifting. Keep white eye fills and the thick-outline cartoon look; do not trace SensBloxx's thin lines.

| New face | Spec |
|---|---|
| `deadpan` | `neutral` eyes, **both brows slanted** (inner end 20 px lower), mouth a flat dash tilted 4 degrees. The default for Tally between jokes. |
| `look_l`, `look_r`, `look_up`, `look_down` | `neutral` with both pupils moved 55% of the ring radius toward that side; brows as `deadpan`. Four PNGs. Also `deadpan_look_l/r` can be a runtime pupil offset if the engine supports it. |
| `listen` | Eyes: two flat downward arcs (closed), 90 px wide. Brows: angled, low. Mouth: small frown arc. |
| `content` | Eyes: two smile arcs. Brows: left a high arch, right flat. Mouth: gentle smile with a small cheek mark. |
| `skeptic` | Left eye a full ring with pupil. Right eye a half-closed ring (a lid line across it). Left brow high, right brow low and angled. Mouth: small "o" or a small side-pulled line. |
| `hollow` | Two large solid black circles (no pupil, no white). Small tilted mouth. Optional faint white glint dot at the top of each. For awe, stare, shell-shock. |
| `no_face` | Fully transparent. Triggers on head-down, hood-tuck, turn-away. |
| `laugh` | Eyes: squeezed arcs. Brows: arched. Mouth: wide open D shape, teeth strip on top, small pink tongue. A tear drop optional. |
| `gag` | `shock` plus a green tinge on the cheeks and a wavy mouth; a spit droplet sprite. |
| `awe` | `hollow` with two white four-point sparkle stars over the pupils and a small "o" mouth (our signature version of wonder). |
| `googly` (non-human sheet) | Two circles with a loose black pupil each, offset 20% to one side, plus an optional small "o" mouth. Pupils move per beat. |
| `squeeze` (strain face) | `>` `<` eyes, teeth gritted (we have `pain`; keep it for hits, and add this with a vein mark for lifting). |
| `smirk_side` | Calm eyes, brows one up, mouth pulled to the left with a dimple. Fast "easy money" tell for Tally. |

That is 16 PNGs (13 names, 4 of them the look_* variants). After it we hold **about 41 faces**, above their 25-30.

## A6. What Bad Math does now, and the faces target

Measured from our plans [M]: Field vs Court 19 face events and 6 distinct faces in 51 s; Everest vs Giraffe 28 events and 7 distinct in about 47 s; Earth vs Empire 30 events, 7 distinct; Eiffel vs Suitcase 25 events, 5 distinct. Used faces are almost only `grin, sus, joy, shock, worried, sad`. Rate: **about 20-35 events per minute, with a hero and a host**, so our **change rate is already above theirs**. What we lack is variety (6-7 distinct against their 9-11 per video for the hero alone), eye direction (0), brow-only changes (0), faces that disappear (0), and a deadpan default.

**Target per Bad Math video (2 min):**

| Metric | Target |
|---|---|
| Distinct hero (Tally) faces per video | **at least 10** (deadpan, content, listen, skeptic, look_l/r, awe, laugh, shock, scream/terror, joy, greedy or squeeze) |
| Distinct faces on screen incl. host, extras, a prop with eyes | **at least 16** |
| Hero face changes | **1 per 5 s overall (24+ per 2 min)**; in a hero close-up **1 per 1.2 s** |
| Eye-direction (pupil) changes in a dialogue close-up | 1 per 1.5 s |
| Longest same-face run for the hero | 8 s (matches ENGINE-OVERHAUL FACE check); a deliberate deadpan up to 5 s is fine |
| Faces on the word | on the key word's onset, not before; never on a beat with no word |
| Hero close-ups | ~10-14% of runtime, in 2-3 blocks of 3-8 s each, not tiny insert cuts |
| Faces hidden/small shots | at least 40% of shots show no readable face (world, hands, props) |
| Extras reacting | every side character in a hero shot gets 1 face from the set, and at least 3 different extra faces in a crowd shot |
| Non-human face | at least 1 prop or animal with googly eyes per video (the calculator sidekick Calc, a coin, a mascot) |

---

# PART B: THE UNNOTICED DETAILS (numbers + timestamps)

## B1. Frame, encode and look

| Detail | SensBloxx | Bad Math today | Basis |
|---|---|---|---|
| Canvas | **1440x1920 (3:4)** for all 6 era-C winners and the flop; 1080x1920 (9:16) for eras A and B | 1080x1920 (9:16) | [M] ffprobe |
| Frame rate | **60 fps** for every file (A, B and C) | 24 fps | [M] ffprobe; engine `plan_story.FPS = 24` |
| Bit rate | era C 4.3-6.9 Mbit/s (AV1 as downloaded); era A/B 1.6-3.8 | not measured | [M] |
| Loudness | **-10.1 to -11.1 LUFS integrated, LRA 1.6-2.8 LU** (heavily limited, very loud and even) | **-14.0 LUFS, LRA 3.1** (quarters-vs-hundreds) | [M] ebur128 |
| Vignette | **none**: corner/centre luminance ratio 0.97-1.17 (about 1.0) | RULES 170 asks for vignette/blur to control the eye | [M] |
| Grade per act | see B2 | one preset per episode | [M] |

What the 3:4 canvas implies [E, check on a phone]: on a 9:16 player the picture is probably fit-to-width with black bars, or YouTube crops. Either way a **caption placed at 69% of a 3:4 frame lands near 64% of a 9:16 screen** (y about 1234 on a 1080x1920 screen), which is inside the platform safe zone. Ours sits at about 61% of 9:16 (y about 1170 in RULES 144's box). They are within about 60 px of each other, so keep ours; do not move to "69%" on a 9:16 canvas, that would be y 1325, inside the app UI. ENGINE-OVERHAUL item 9 (0.61 → 0.69) is a **mistake on a 9:16 canvas**; fix it (C table row C21).

## B2. Colour per act [M]

Mean luma/saturation (0-255) per fifth of the runtime. Dark acts have HIGH saturation: it is a darker, richer grade, not a grey one.

| Video | 0-20% | 20-40% | 40-60% | 60-80% | 80-100% | Reading |
|---|---|---|---|---|---|---|
| Ocean | 112/91 | 125/86 | 140/63 | 123/76 | 142/68 | warm golden → bright, sat dropping into the wave; no dark act |
| Fire/Water | 99/76 | 94/103 | **62/167** | **58/132** | 78/125 | dark and very saturated for the war and lava |
| Blue Line | 129/126 | 94/84 | 106/124 | 115/73 | 115/88 | high-sat opening, storm mid |
| Stone | 129/79 | 147/76 | **62/90** | 86/70 | 82/92 | bright school → dark rain/cliff |
| Pets | 110/95 | 123/76 | **60/157** | **56/156** | 99/101 | warm home → dark purple/blue night/ice, then back |
| Run Sun (flop) | 106/94 | 98/115 | 72/123 | 94/111 | 97/96 | never bright; grim all through |
| Ours (quarters-vs-hundreds) | 131/78 | 142/61 | 122/151 | 123/105 | 124/71 | flat, no dark act |

So the winners have **one deliberately dark, saturated act (luma 56-62, sat 130-167) at 40-80% of the runtime**, then recover to 80-100. The flop never brightens. Rule: the trap/crisis act is the darkest and most saturated, the finale returns to bright.

## B3. Camera motion [M]

Global frame shift between 0.25 s frames (phase correlation, caption band masked), as a percent of frame width per 0.25 s; "static" = under 0.3%.

| Video | Median | p90 | Static frames |
|---|---|---|---|
| Ocean | 3.8% | 42.6% | 6% |
| Fire | 4.9% | 40.4% | 8% |
| Blue Line | 3.7% | 33.8% | 6% |
| Stone | 5.4% | 33.2% | 3% |
| Pets | 5.9% | 36.7% | 6% |
| Run Sun | 5.2% | 41.1% | 5% |
| Roman (B) | 0.8% | 11.6% | 22% |
| Benched (A) | 0.6% | 13.2% | 30% |
| Anime girl (A) | 0.6% | 21.3% | 38% |
| Karen (A) | 1.5% | 14.5% | 18% |
| **Ours** quarters-vs-hundreds | **0.54%** | 8.1% | **26%** |

**The picture is moving about 7-10x more in era C than in what we ship, and ours has 4-8x more static frames.** Their median 4-6% per 0.25 s = the whole image shifts 15-24% of its width every second, even in a "calm" shot. The era A/B channel that failed looks like ours (0.6-0.8%, 22-38% static). The ENGINE-OVERHAUL CAM-STILL test (2% per second) is far too low: use **at least 8% of frame width per second as the median over a shot, and at least 3% in every 1 s window of a take**.

Movement kinds seen: push-in on faces and signs, tracking beside a runner, crane up/down, pull-back reveals (Ocean 78.6-79.6 s: pull-back with ease-out in about 36 frames), top-down vertigo on ladders (Ocean 108.6-115.8), slow orbits. Camera shake only on impacts; BOOM at Ocean 118.0: a hard cut to a **white-foam flash frame** on the word, the caption "BOOM" is the same size as other words, and the camera rolls and jitters for about 12 frames (0.2 s) while the whole frame drifts [S, 30 fps strip 117.9-118.6].

## B4. Details list with numbers (secondary motion to finish)

| Detail | What they do | Timestamp / number | Source |
|---|---|---|---|
| Anticipation | 6 frames (0.1 s) of neutral pose before an action starts on the verb | scream, Ocean 78.6 s | BREAKDOWN [M] |
| Overshoot | arms snap past the pose and settle about 3 frames (0.05 s) later; 2-3 degree wobble on a held pose | Ocean scream hold | BREAKDOWN |
| Squash/stretch | none; rigid blocks. Energy from overshoot, root bounce on landings, shake | all | BREAKDOWN |
| Head-turn-before-body | in follow shots the head leads and the body follows (look direction first) | Pets 16.8-21 s hero looks at the fish before his body turns [S] | [S] |
| Head-tuck / collapse | the head sinks into the hoodie and becomes a ball | Stone 22-24 s | [S] |
| Idle motion | background extras always do something (look-around, arm sway, hug, dig, picnic); bunting, flags, gulls, a cat | Ocean 22-31 s | BREAKDOWN, [S] |
| Reflections | characters and objects reflect in wet sand and water | Ocean 40.5 s (wet beach), 63 s | [S] |
| Particles | dust sweeps on the run (Ocean 88-93); spray rain after the wave (119-123); sparks and ash specks floating in the army shots (Fire 110 s); snowfall in every Pets winter shot (102-107); falling leaves on the ground in the autumn scenes (Pets 18-21); sand grains burst when the shell sings (Ocean 62.5-63 s) | listed | [S] |
| Contact shadows | long, soft, directional shadows from the sun on every character; hero never floats | Ocean 40.5; Stone 61 | [S] |
| Rim/back light | golden-hour sun behind the hero gives a bright rim on the head and shoulders; sun in frame (Ocean hook 0.0 s, Run Sun 68 s) | [S] |
| Light colour per scene | golden orange-pink hook (Ocean 0-31 s), pastel dusk (31-33, magenta-grey), warm interior wood (33-50), bright noon blue (58-79), green-teal wave (100-106), white spray (118-123); Fire: blue daylight → red-orange lava (71 s) → grey steam (110 s); Pets: warm porch, white snow, deep purple night | [S] |
| Haze / god rays | aerial haze on distant cliffs and horizons; no visible volumetric god rays | Ocean 0-14, 100-106 | [S] |
| DOF | shallow on hero close-ups (background shelves soft, Ocean 36-39); deep on aerials | 1 focus per shot, no focus pulls seen | [S] |
| Motion blur | strong on fast moves: first frame of Fire is a motion-blurred tumbling hero, Ocean hook crowd blur, Pets hook | Fire 0.0 | [S] |
| Camera micro-shake | none while "calm"; only impact shake | B3 | [M][S] |
| Lens | wide (about 18-28 mm feel) on everything, even close-ups, so the head is slightly barrel-large and the shelves behind it still read; aerials wide | Ocean 36-39; Stone 21.75 (extreme wide: lockers bend) | [S] |
| Entering / exiting frame | things enter along the camera move rather than appear: crowds already in shot, the wave rising on the horizon over 8 s (Ocean 68-76), kids walking in from the frame edge, hero in a drone fly-in | [S] |
| Background life | 100-300 extras on the promenade (Ocean 0-7), seabed picnics (Ocean 76-80), cafeteria crowd (Stone 36-40) | [S] |
| Set-dressing density | every interior is dressed: shell shelves, hanging shell strings, rugs, a framed photo (Ocean 33-50); lockers + paw-print stickers + "DREAM BIG" wall text (Stone 21-27); fish mobiles on the classroom ceiling (Blue 113) | [S] |
| In-world text | signs, plaques ("BACK ON SHORE BEFORE SUNSET", "NEXT LOW TIDE / BLOW AT NOON"), school name arch "STONEGATE ELEMENTARY" with a "WELCOME FIRST DAY!" banner, "HOME" sign, "WALK!" posters | [S] |
| Hero signature colour always visible | the blue jacket is in frame in every hero shot, even from behind, even tiny in a wide (Ocean 61 s tiny blue dot on the seabed); a tuck, hood or satchel never hides it | [S] |
| Hero continuity | same outfit all videos; story props added per episode (satchel of shells, shell necklace, hood up, red scarf in the finale) | [S] |
| Hero centring and headroom | hero is centred horizontally in dialogue shots; in close-ups the head sits in the upper-middle and the **caption lands across his chin/mouth**; no one moves the caption to dodge a face | Ocean 38.5 "little" over the mouth, Pets 17-21 | [S] |
| Character scale per shot | close-up: head 25-40% of frame height; medium: body fills 50-70%; wide: hero under 5%; **the hero is almost always visibly smaller than the world** | [S] |
| Ending | warm callback image, face of the hero or an object held in the last frame (Pets: goldfish; Ocean: the conch plaque), caption on the last word; the last frame is **not** the first frame, so no seamless loop | [S] |
| First frame | the frame is already in motion, the first caption word ("in") is visible on frame 0, the first sound is the voice at 0.0 s | [M] first word at t=0.00 in all six; frames 0 of five winners are motion-blurred or mid-flight | [M][S] |
| Pacing bursts | voice runs 150-264 words/min inside a video (10 s windows), standard deviation 14-28; Blue and Pets burst to 264 | [M] |
| Silence | median pause 0.00 s; only 2-12 gaps over 0.5 s per video, each filled with a designed sound | [M] |

## B5. Captions [M][S]

- One word at a time, white heavy rounded sans (Poppins/Montserrat ExtraBold class), **black outline about 8% of letter height plus a soft shadow**, lowercase as spoken, centred, about 69% of the 3:4 frame height. **No colour on keywords, no scale pop** (60 fps strip at Ocean 14.10-14.48: the new word appears full size on the exact frame it starts, "it" → "people" at 14.17 s). Hard cut-on, hard cut-off.
- **Every spoken word is captioned**; no word is skipped. Word durations: mean 0.21-0.24 s, median 0.20-0.22 s [M]. A new word replaces the old one at the next word onset.
- **Onomatopoeia use the same size** and caps ("BOOM") and are not stretched in what I looked at (Ocean 118.0); they are the same font. BREAKDOWN mentions stretched forms ("BWAAAAAAAH"); I did not re-check them.
- Captions start at frame 0 and end on the last word.
- Era B used a 2-line sentence caption at the top with a red keyword (e.g. "CHARGE!" red); era A the same. That style lost.
- The caption sits across the face in close-ups and nobody moved it. Do not copy that: our RULES 144 safe zone and "eyes visible" rule are better. If Tally's close-up has the mouth at y 1080-1220, shift the face up or the caption down 60 px for that shot.

## B6. Sound and music [M][E]

- **Voice:** one narrator, F0 median 163-186 Hz (p10 120, p90 300-360), no breaths or gaps, loud, heavily limited master at -10 to -11 LUFS.
- **Music bed:** 5-8 dB under the voice (BREAKDOWN), harmonic cinematic (H/P 9-13), swells in gaps, changes with the location.
- **SFX:** about 1 designed hit per 6-10 s on its exact word; ambience bed per location (surf, crowd, rain, fire).
- **Underwater low-pass** on the mix in the Blue Line underwater section (54-68 s) [BREAKDOWN]; **a dip to black 0.3 s** before the Fire reveal at 74.97.
- **Music swells vs story turns:** the pad swells into the pause before "Boom!" (Ocean 118) and before the reveal, both on the same second as the picture change.
- **Where we differ:** -14 LUFS, a "catchy" bed under RULES 162, music at -22 dB (ENGINE-OVERHAUL gap 12).

## B7. Channel packaging and cadence

| Item | SensBloxx | Bad Math today | Basis |
|---|---|---|---|
| Era C titles | 3-5 words, Title Case, no emoji, no ellipsis, often a rule or a warning ("The Ocean Pulls Back", "Water And Fire Don't Mix", "Don't Cross The Blue Line", "Powers Come From Stars") | question-form long titles ("A Stack of Pennies as Tall as Everest or a Stack of $100s as Tall as a Giraffe?") | [M] shorts.csv |
| Era B/A titles | ALL CAPS first person "I BECAME…", ellipsis; 0.14-1.9M | | |
| Cadence era C | 13 shorts from Oct 26 to Nov 28 (34 days) = **1 per 2.6 days**; 4 in the first 6 days (Oct 26, 29, 30, 31), then Nov 1, 2, 4, 5, 8, 10, then a **10-day gap** (Nov 10 → 20), then Nov 20, 22, 28. After the gap: 2.0M, 5.3M, 0.52M (the last is under 3 days old) | 3 per day per platform (RULES 106, AUTOPILOT) | [M] |
| Era A cadence | 13 in 19 days (0.7 per day) and the worst numbers | | [M] |
| Hashtags / description / first comment / pinned comment / upload hour | **not captured** [?]. Fetch with `yt-dlp --skip-download --print-json` (not installed here) | We write structured socials.md with sources and a first comment | [?] |
| Comments per 1k views | era C 0.04 (era A 0.34): shares and views carry it, comments do not | we add a first comment "A or B? 👇" | [M] |
| Like rate | era C 0.99-1.6%, below era A 1.28% | | [M] |

---

# PART C: MASTER US vs THEM TABLE

Priority: **P0** = ship blocker for the next What If, **P1** = before the series, **P2** = polish. "ENG#" = ENGINE-OVERHAUL.md plan row, "G#" = its gap list row.

| # | Area | What they do (number) | What Bad Math does today | Gap | Exact fix and where | Pri |
|---|---|---|---|---|---|---|
| C1 | Script: format | "In this world, [rule]" in the first 3-4 s; 389-439 words; 6.3 words/sentence; 58% sentences ≤ 6 words; flop ≠ winners by hook | What-if trap-choice, 150-170 words (WHATIF-TEMPLATE) | needs the 2 min story | Rewrite WHATIF-TEMPLATE for 90-120 s using SCRIPTS.md §0 numbers (ENG#13) | P0 |
| C2 | Script: words | ~204 wpm, 80% one-syllable, 1 question per 325 sentences | 190-225 wpm | ok | keep; add a "no questions except the hook" lint to the script gate | P2 |
| C3 | Voice | one narrator, F0 163-186, loud master -10 to -11 LUFS, no gaps | Titan, -14 LUFS, gaps 0.22 s | loudness and gap fill | master final to -11 LUFS with a limiter in `compose_nogfx.py`/`audio_tools/mix.py` | P1 |
| C4 | Faces: count | hero 9-11 distinct per video, 15 channel-wide; 25-30 incl. extras | 5-7 distinct per video, 25 PNGs | micro-states | draw 16 PNGs (A5) into `assets/generated/faces/`; add the names to the ENGINE.md list | P0 |
| C5 | Faces: eye direction | pupil shift every 1-2 s in dialogue close-ups | none | MISSING | add `look_l/r/up/down` PNGs, or a pupil-offset in `blender_render.py: _apply_frame` | P0 |
| C6 | Faces: brows | brows change alone, asymmetric brows | brows baked into each face | MISSING | `deadpan`, `skeptic`, `content` PNGs; optional brow layer later | P1 |
| C7 | Faces: hide | no-face states (head tucked, down) | none | MISSING | `no_face.png` (transparent), plan `face: "none"` when `head.nod` > 40 or the head is tucked | P1 |
| C8 | Faces: readability | head readable in 3-14% of runtime; faces absent in 55-65% of shots | Tally face large in most shots | OVER-exposed | compose hero close-ups into 2-3 blocks of 3-8 s, 10-14% of runtime; keep faces small or hidden in the rest | P1 |
| C9 | Faces: no blink | none | one clip has a `blink` helper | none needed | do not add blinks | P2 |
| C10 | Faces: extras | each side char has a face per shot, bully laughs on the nickname | extras reuse the hero's set | thin | give extras 1 reaction face on the key word (`laugh`, `smug`, `shock`) in the same beat | P1 |
| C11 | Faces: non-human | googly fish | none | MISSING | `googly` PNG sheet; Calc sidekick uses it | P1 |
| C12 | Body animation | action in 68% of shots, 6-frame anticipation, 3-frame overshoot, no squash | spring overshoot exists, many posed shots | motion gate not built | ENG#1, ENG#5, ENG#6 | P0 |
| C13 | Camera: motion | median 3.7-5.9% frame width per 0.25 s, 3-8% static | median 0.54%, 26% static | **7-10x less motion** | raise the CAM-STILL threshold to ≥ 8% frame width per second median; implement ENG#3, ENG#4; `tools/motion_check.py` must use frame measurement on the rendered file | P0 |
| C14 | Camera: take length | median 2.4-4.0 s, hook 4.7-9.8 s no cut | 1.8 s | ENG#2, ENG#4 | | P0 |
| C15 | Camera: lens | wide 18-28 mm feel everywhere, DOF only on close-ups | wide HERO close-ups fov 75 | OK | keep `HERO = fov=75`; DOF only on hero close-ups, deep on aerials | P2 |
| C16 | Camera: impact | cut on the word to a flash frame + 12-frame roll/shake | plan has `kick`/`punch` only | partial | ENG#3 `shake`; add a 1-frame white flash option (`flash` in plan, `post.py`) | P1 |
| C17 | Look: palette | one dark saturated act (luma 56-62, sat 130-167) at 40-80%, bright finish | flat luma 122-142 | MISSING | ENG#7 `crisis` look; set luma target and saturation target per act in `grade.py` | P0 |
| C18 | Look: vignette | none | RULES 170 vignette | decide | drop the blanket vignette; keep a vignette only for "eye control" beats (RULES 170) | P2 |
| C19 | Look: frame/format | 1440x1920 (3:4), 60 fps | 1080x1920 24 fps | decision | keep 1080x1920 (platform spec for IG/TT); add a 30 fps motion-interpolation pass? No. Only if the owner wants the smoothness: render at 30 fps (+25% cost); 60 fps motion in their files is mostly the camera | P2 |
| C20 | Look: light | golden rim, long soft shadows, reflections on wet ground, snow, spray, embers | day/golden/dusk/night, raytraced shadows | reflections missing | add a wet-floor reflective material in `render/sets.py` (roughness 0.1, planar probe) for rain/beach/vault floors | P2 |
| C21 | Captions: position | 69% of a 3:4 frame ≈ 64% of 9:16 | 61% baseline (y ≈ 1170) | **ENG#9 is a mistake** | do NOT apply 0.61 → 0.69 on 1080x1920; keep baseline in the RULES 144 box (y 1080-1220) | P0 |
| C22 | Captions: style | one word, white heavy sans, black outline about 8%, **no key-word colour**, no pop, every word captioned | Fredoka, outline, pop-in, lowercase, one word | pop-in differs; font likely fine | switch `STYLES["word"]` to no scale pop (cut-on); outline 8%; captions on from frame 0 | P1 |
| C23 | Captions: sfx words | CAPS onomatopoeia in the same style | none | ENG#8b | | P1 |
| C24 | Captions: face clash | caption across the chin | RULES 144 box | ours better | shift the hero's close-up up 60 px when the mouth is in the caption zone | P1 |
| C25 | Transitions | hard cuts; 0.3 s dip to black before a reveal; flash on impact | hard cuts | add the dip | `post.py` `dip: 0.3` plan key | P2 |
| C26 | First/last frame | caption + motion on frame 0; hero or prop in the last frame; no seamless loop | "loop to hook frame" in WHATIF-TEMPLATE | minor | keep the loop; also put the first word on frame 0 | P2 |
| C27 | Sets and crowds | 100-300 extras, dressed interiors with 30+ props, text on walls | 2 places, ≤ 40 followers, sparse | MISSING | ENG#11, ENG#12; add a set-dressing checklist: ≥ 25 props per interior, 3 wall texts, 5 floor props | P1 |
| C28 | World motion | flags, bunting, gulls, snow, leaves, spray | little | ENG#12 | | P1 |
| C29 | Sound/music | cinematic bed 5-8 dB under voice, ambience per location, music swells into the pause | catchy bed 22 dB under | ENG#8, #12 | cinematic pad + 1 swell per act; ambience on | P1 |
| C30 | SFX | 1 hit per 6-10 s, every gap filled | about 20 hits per 45 s (denser) | ok | add the gap check | P2 |
| C31 | Story | underdog, planted mantra, trigger at 36%, pivot 57%, reversal ending, warm callback | trap-choice, verdict | needs the 2 min arc | RULES 176 + SCRIPTS.md | P0 |
| C32 | Length | 106-136 s | 43-51 s | RULES 176 | 90 s pilot, 120 s normal | P0 |
| C33 | Titles | 3-5 words, Title Case, rule/warning, no emoji | long question | change | `socials.md` title ≤ 5 words, rule form, e.g. "Never Stack Pennies" | P1 |
| C34 | Thumbnails | Shorts, no custom thumbnail; first frame is mid-action | covers set manually | ok | keep first frame hero or spectacle | P2 |
| C35 | Cadence | 1 per 2.6 days (quality over volume); a 10-day gap followed by a drop | 3/day/platform | quality risk | AUTOPILOT: reduce to **1 per day** until the engine passes the motion gate; never miss more than 3 days | P0 |
| C36 | Posting times | [?] not captured | 11/15/19 ET | unknown | pull `yt-dlp` upload timestamps for all 33 and chart by hour | P2 |
| C37 | Branding | named hero, same outfit forever, name said at ~25% | Tally, "I'm Tally" at 8-10 s | ok | keep; avoid blue | P2 |
| C38 | Description/hashtags | [?] not captured | structured | unknown | fetch before deciding | P2 |
| C39 | Comments | none asked, 0.04 per 1k | "A or B? 👇" | ok | keep | P2 |
| C40 | Faces vs ENGINE-OVERHAUL | gap 7 / 7b only mention the 24 faces and Tally's 4 | | **ENGINE-OVERHAUL missed** faces micro-states, eye direction, no-face, extras | add rows to the plan (this table) | P0 |

**What ENGINE-OVERHAUL.md did not plan (add):** eye-direction and brow micro-states (C5, C6), no-face state (C7), face readability balance (C8), a dark saturated crisis act with numeric targets (C17), loudness -11 LUFS (C3), the real camera-motion threshold (C13), no pop caption (C22), the 0.61 → 0.69 caption mistake (C21), cadence to protect quality (C35).

---

# THE LIST: "Every Bad Math video must…" (prioritised, checkable)

## P0
1. [ ] The first 3-4 s are one continuous camera move with no cut, the hook line is spoken in it, the first caption word is on frame 0.
2. [ ] Median frame shift is at least 8% of frame width per second, and at least 3% in every 1 s window of every take; static frames under 8% of runtime (measure with phase correlation on the rendered file, like B3).
3. [ ] At least 70% of shots show a cast member doing a moving verb; at most 1 hold per video.
4. [ ] Every cut is within 0.12 s of a word onset for at least 85% of cuts.
5. [ ] Average take 2.5-4 s; none under 1.2 s (except an impact flash), none over 6 s (hook up to 10 s).
6. [ ] Hero uses at least 10 distinct faces; at least 16 distinct faces on screen in total; one non-human face.
7. [ ] Hero face changes at least once per 5 s overall and once per 1.2 s inside a close-up; no hero face unchanged for 8 s (a deadpan up to 5 s is allowed).
8. [ ] Pupils move at least every 1.5 s in a dialogue close-up (the `look_*` faces or a pupil offset).
9. [ ] Hero close-ups total 10-14% of the runtime in 2-3 blocks of 3-8 s; at least 40% of shots have no readable face.
10. [ ] One dark, saturated act at 40-80% of the runtime (luma 55-70, saturation 130-170), bright again in the last 20%, warm golden in the hook.
11. [ ] Length 90 s (pilot) or 110-130 s; 389-439 words at 190-225 wpm; trigger at 31-39% of the runtime, pivot at 44-66%, warm callback ending.
12. [ ] Captions: one word at a time, white with black outline, cut-on with no pop, every word, inside the safe box (y 1080-1220), no colour keywords.
13. [ ] The hero's signature colour (orange hoodie, coin backpack) is visible in every hero shot; he is the smallest thing in every wide.
14. [ ] Cadence is at most 1 video per day until the motion gate passes on the pilot.

## P1
15. [ ] Dark/saturated act and golden hook are in the plan (`"act"`), not baked into one grade.
16. [ ] Extras in a hero shot each have a face and at least one reacts on the key word.
17. [ ] An interior has at least 25 props, 3 words of in-world text, and moving things (flag, bunting, steam, snow, leaves).
18. [ ] Every crowd shot has idle motion on every extra (look, sway) and at least 3 distinct extra faces.
19. [ ] Every pause of 0.4 s or more has a sound; one hit per 6-10 s; ambience bed per location; one music swell into each act change.
20. [ ] The final master is at -11 LUFS (limited), voice 5-8 dB above the bed.
21. [ ] Impact: cut on the word to a 1-frame flash and 12 frames of camera roll/shake.
22. [ ] Title is at most 5 words, Title Case, rule or warning form, no emoji.
23. [ ] Face moved off the caption zone in a close-up.

## P2
24. [ ] 0.3 s dip to black before a big reveal (once per video).
25. [ ] Wet or reflective floor in at least one set.
26. [ ] Last frame is the hero or the callback prop, held 1.5-2 s.
27. [ ] Titles, tags and upload hours checked against SensBloxx's real values once `yt-dlp` metadata is pulled.
28. [ ] A reference-check contact sheet at 4 fps compared with a SensBloxx winner of the same act, looked at frame by frame.

---

## Appendix: files

- `faces/ALL_FACES.png` and `faces/<name>.png` (22 crops).
- Scripts used (scratch, not in the folder): phase-correlation camera motion, per-fifth luma/saturation, face-visibility blob test, ebur128 loudness.
- Frames and strips I read: Ocean 36.0-39.2 s (15 fps), 117.9-118.6 s (30 fps), Pets 16.8-21.6 s and Stone 21.6-26.4 s (10 fps), close-up frames of the 7 listed videos, the first and last frames of the 5 winners.
