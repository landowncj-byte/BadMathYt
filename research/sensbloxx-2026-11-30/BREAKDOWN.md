# SensBloxx shorts: frame-by-frame breakdown and Port to Bad Math

Research date 2026-11-30. Source: https://www.youtube.com/@SensBloxx/shorts. Analysis only. No footage, audio or script text is to be reused; we copy the **format and craft**.

## 0. Files in this folder

| What | Where |
|---|---|
| Every short with views, date, length, likes, comments, outlier ratio, rank | `shorts.csv` (33 shorts) |
| Downloads (11 studied shorts), one folder per video id | `dl/<id>/video.mp4` |
| Transcript with segment timestamps / word timestamps | `dl/<id>/transcript.txt`, `dl/<id>/words.json` |
| Every frame at 4 fps (0.25 s), 180 px | `dl/<id>/f4/*.jpg` |
| Auto measurements (cuts, beat grid, BPM, loudness, onsets) / voice + sound stats | `dl/<id>/analysis.json`, `dl/<id>/stats.json` |
| Frame sheets: 1 frame/s (`_1fps_N`), first 6 s at 4 fps (`_hook`), the middle frame of every shot (`_shots_N`) | `sheets/` |
| 60 fps strips: around 4 cuts (`YC7kiScw35Q_cuts_60fps`), the scream action (`YC7kiScw35Q_scream_60fps_every3`), a slapstick hit (`NziMyM6TtcE_action_60fps_every3`); face close-ups (`YC7kiScw35Q_face_*`) | `sheets/` |
| Timed shot lists of the top 6 (shot, t in/out, frame in/out at 60 fps, length, the words spoken over it) + audio hit candidates | `shotlists/<id>_shots.csv`, `shotlists/<id>_hits.csv` |

How it was measured: cuts were detected with the ffmpeg scene score (0.22) and checked with `scdet`. It misses about 10% of the hard cuts between shots of similar colour (for #1 it found 37 shots; `scdet` found 41). Word timing comes from faster-whisper small.en. BPM, onsets and loudness come from librosa. Voice pitch is pyin F0 over the first 40 s. **I measured the sound; I could not listen to it.** Where I describe how it sounds (genre, timbre), that is inferred from the numbers and marked as such.

---

## 1. The channel in numbers

- 33 shorts, 185.4 M total views, 236 k subscribers. Everything was posted between 2026-08-09 and 2026-11-28.
- **The median is 1.05 M views** over the 32 shorts older than 3 days ("Summer And Winter", 28 Nov, is excluded). Outlier ratio = views ÷ 1.05 M.
- The channel has had **three eras**, and the jump between them is the whole story:

| Era | Dates | Format | Length | n | Median views | Mean | Like % | Comments/1k views |
|---|---|---|---|---|---|---|---|---|
| A | Aug 9 - Aug 27 | 2-character dialogue skit ("Karen says…", "He wished for an anime girl"), Roblox in-engine look, sentence captions at the top | 30-56 s | 13 | 0.35 M | 0.50 M | 1.28 | 0.34 |
| B | Aug 30 - Oct 14 | "I BECAME A ROMAN SOLDIER…", one-narrator slapstick chain, sentence captions | 35-54 s | 7 | 0.47 M | 3.84 M | 1.24 | 0.19 |
| C | Oct 26 → | **"In this world, …" what-if worlds**, cinematic Blender-quality 3D, one-word captions, Sens as narrator-hero | **106-136 s** | 12 | **7.90 M** | 12.6 M | 0.99 | 0.04 |

Era C is about **17x era B** and **22x era A**. In C, 11 of 12 shorts beat the old channel median. In C, the length and the quality jump arrived together, so the length effect cannot be separated from them.

### Ranked (outlier ratio = views / 1.05 M)
| # | Title | Views | Len | Date | Ratio |
|---|---|---|---|---|---|
| 1 | The Ocean Pulls Back | 31.2 M | 136 s | Nov 10 | **29.6x** |
| 2 | Water And Fire Don't Mix | 30.3 M | 127 s | Nov 8 | **28.8x** |
| 3 | Don't Cross The Blue Line | 25.5 M | 119 s | Oct 31 | **24.2x** |
| 4 | The Stone Gives You Animal Powers | 22.0 M | 106 s | Oct 26 | **20.9x** |
| 5 | I BECAME A ROMAN SOLDIER… | 16.0 M | 50 s | Sep 6 | **15.2x** |
| 6 | Your Pets Turn Into Ghosts | 13.8 M | 112 s | Oct 29 | **13.1x** |
| 7 | Midnight Radio Tower | 10.5 M | 119 s | Nov 5 | 10.0x |
| 8 | I WOKE UP ON A GIGANTIC SHIP… | 7.6 M | 54 s | Sep 9 | 7.2x |
| 9-16 | Thunder 5.0x, Powers From Stars 3.6x, Horse 3.4x, Controller 2.8x, Frozen Creature 1.9x, Soldier 1.9x, Cousin 1.3x, Strange fruit 1.1x | | | | |
| … | | | | | |
| 20 | **Run Towards The Sun** (worst of era C) | 0.52 M | 120 s | Nov 4 | **0.50x** |
| 29 | Bro had a GENIUS plan! | 0.19 M | 33 s | Aug 14 | 0.18x |
| 30 | **HE BENCHED ME DURING THE CHAMPIONSHIP…** | 0.19 M | 45 s | Aug 24 | **0.18x** |
| 31 | **He was a dangerous criminal…** | 0.19 M | 33 s | Aug 12 | **0.18x** |
| 32 | **He wished for an ANIME girl!** | 0.18 M | 31 s | Aug 16 | **0.17x** |
| 33 | **Karen says she has a boyfriend..** | 0.15 M | 40 s | Aug 11 | **0.14x** |

Studied in depth: the top 6 (bold ratios at the top) and the bottom 4, **plus "Run Towards The Sun"**, the only era-C flop, because it is the fair comparison (same quality, same length, 60x fewer views than #1).

---

## 2. Measured numbers per studied short

| Short | Ratio | Dur | Words | **WPM** | Shots | **Avg shot** | Median shot | Cuts on a word onset (±0.12 s) | Cuts on a music beat (±0.08 s) | Music BPM (est.) | Voice F0 median (p10-p90) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ocean Pulls Back | 29.6 | 135.8 | 441 | 195 | 37-41 | 3.3-3.7 s | 3.4 | 83% | 47% | 123 | 186 Hz (134-357) |
| Water And Fire | 28.8 | 126.9 | 396 | 190 | 41 | 3.1 s | 2.5 | 85% | 42% | 112 | 163 Hz (118-308) |
| Blue Line | 24.2 | 119.1 | 416 | 213 | 28 | 4.3 s | 3.7 | 93% | 44% | 129 | 165 Hz (112-283) |
| Stone / Animal Powers | 20.9 | 105.6 | 390 | 224 | 25-35 | 3.0-4.2 s | 3.9 | 88% | 50% | 99 | 182 Hz (127-294) |
| Roman Soldier (era B) | 15.2 | 50.0 | 228 | **274** | 37 | **1.35 s** | 1.18 | 86% | 28% | 129 | 131 Hz (70-197) |
| Pets → Ghosts | 13.1 | 111.8 | 401 | 218 | 27 | 4.1 s | 4.0 | 85% | 42% | 103 | 179 Hz (125-361) |
| Run Towards The Sun (flop C) | 0.50 | 119.6 | 411 | 208 | 45 | 2.7 s | 2.4 | 84% | 52% | 117 | 175 Hz (119-355) |
| Benched (A) | 0.18 | 44.9 | 213 | 287 | 28 | 1.6 s | 1.4 | 89% | 15% | 108 | multi-voice |
| Criminal (A) | 0.18 | 33.0 | 156 | 287 | 31 | 1.07 s | 0.85 | 87% | 27% | 96 | multi-voice |
| Anime girl (A) | 0.17 | 30.8 | 142 | 279 | 17 | 1.8 s | 1.8 | 75% | 31% | 108 | multi-voice |
| Karen (A) | 0.14 | 39.6 | 201 | **307** | 14 | 2.8 s | 2.0 | 92% | 0% | 123 | multi-voice |

What the numbers say:
- **The winners are slower and longer-take.** Era C narrates at 190-224 wpm (fast, but not the 275-307 wpm gabble of eras A/B), with 3-4 s takes instead of 1-1.6 s. The camera *moves through* each take instead of cutting.
- **Cuts land on words, not on the beat.** 83-93% of cuts in every video sit within 0.12 s of a word onset. Only 42-50% hit a beat, which is about chance at these tempos. Cuts are cut to the voice; the music follows the picture. (This is the opposite emphasis from our RULES 162 beat-snap. Snap to the *word* first.)
- **There is no silence.** The median pause between words is 0.00 s; a 0.5 s+ pause happens only 2-17 times per video, and those gaps are as loud as the voice (gap RMS ≈ voice RMS, −13.6 to −15.5 dB). Every pause is filled by a designed sound: an onomatopoeia, a swell or a hit.
- **The music bed is harmonic, not drum-driven.** In the music-only tails, harmonic energy is 9-13x the percussive energy (the zombie flop is 151x, almost pure pads). The bed sits about **5-8 dB under the voice** (tail RMS −19 to −22 dB vs voice −14 to −15 dB). Inferred: a cinematic, orchestral/adventure underscore with light percussion. It is not a beat track.
- **Pacing:** 106-136 s, about 400 words, about 35 sentences, **6 words per sentence on average**, kid-simple.

---

## 3. Frame-by-frame: #1 "The Ocean Pulls Back" (31.2 M, 29.6x)

Frames are at 60 fps. Shot boundaries come from `shotlists/YC7kiScw35Q_shots.csv`; 4 extra cuts that `scdet` found are marked (+). "ACT" = a character performs a continuous action in the shot; "ENV" = the world itself moves (water, wave, glow); "HOLD" = nothing but the camera moves.

| # | t in-out (frames) | Size / angle / lens feel | Camera move | What moves (action) | Face | Words over it |
|---|---|---|---|---|---|---|
| 1 | 0.00-7.27 (1-435) | Starts OTS behind Sens at the railing → extreme wide aerial → low along the cliff | **One-take drone flight**: push forward over a crowd of ~300 on the promenade, bank right, dive down the cliff face, skim out over the exposed seabed, turn back to the cliff, descend to the ladder foot. Wide lens (~18-20 mm), motion blur on the fast parts. Golden hour, sun in frame. | ACT: the crowd shuffles and looks out; flags flap; water drains | Sens neutral (back to camera) | "In this world, once every 100 years, the ocean pulls back for one whole day…" |
| 2 | 7.27-11.00 (436-659) | Wide, eye level, night with lanterns | Slow lateral track | ACT: townsfolk carry and lower ladders | — | "You see, the night before, the whole town builds ladders…" |
| 3 | 11.00-14.17 | Aerial high wide, sunrise | Crane down / drift | ENV: the sea recedes in time-lapse, channels draining | — | "At sunrise, the water just leaves. Miles of it." |
| 4 | 14.17-15.93 | Low wide, rusted hull dominates | Slow push | ACT: people walk between wrecks | — | "People walk between shipwrecks." |
| 5 | 15.93-18.27 | Low angle on coral cliffs | Tilt up | ACT: kids climb | — | "Kids climb coral cliffs taller than houses." |
| 6 | 18.27-22.50 | Medium, high 3/4 on Mr. Finch | Slow push-in | ACT: he opens a chest, sand pours out, he grins | ^ ^ happy | gag line "full of sand. He's still happy about it." |
| 7 | 22.50-27.47 | Wide → medium on the in-world sign "BACK ON SHORE BEFORE SUNSET" | Push-in on the sign | ACT: a cat walks, bunting flaps | — | "And there's only one rule…" |
| 8 | 27.47-31.40 | Tilt from rooftops to the sky | Tilt up + drift | ACT: a flock of gulls flies inland | — | "But here's the weird part…" (REHOOK) |
| 9 | 31.40-33.03 | Wide, empty beach, pastel dusk | Slow drift | HOLD (eerie emptiness is the point) | — | "Not one stayed on the beach." |
| 10 | 33.03-36.07 | Close OTS at a desk → wide of a shell-collection room | Continuous fly-back through the room | ACT: Sens sorts shells | neutral | "My name is Sens. I collect shells." |
| 11 | 36.07-40.07 | **Extreme close-up face**, wide lens, DOF | Slow push | ACT: lifts a shell to his ear | eyes close to ^ ^ + smile on "little song" | "Hold one to your ear…" |
| 12 | 40.07-42.27 | Low wide on the beach | Static-ish drift | ACT: kids laugh and point; Sens holds up a shell | O O | "Kids say it's the most boring hobby…" |
| 13 | 42.27-49.57 (+cuts ~44, ~46) | Two-shot close → insert of a framed old photo → close on Grandpa | Push-ins | ACT: Grandpa hands over the conch; leans in | Grandpa ^ ^ → serious brows on "the shells start to sing" | the planted mantra |
| 14 | 49.57-53.40 | Medium two-shot at the railing → crowd on the ladders | Crane down | ACT: the town climbs down | O O | "At sunrise, the sea pulled back…" |
| 15-16 | 53.40-58.10 | Low wide | Tracking through glowing coral and under whale-bone arches | ACT: kids walk through | — | "Glowing coral. Giant whale bones." |
| 17 | 58.10-63.30 (+60.8) | Wreck wide → high wide (Sens tiny, alone) → close on hands | Follow, then push-in | ACT: walks 3 miles, crouches, picks up a shell; a glowing ring VFX pulses | close: shock O O | "Noon. I picked up a shell. It was singing." |
| 18 | 63.30-68.27 | Aerial pull-back | **Crane up / pull-out reveal** | ENV: hundreds of shells glow orange in rings | — | "Every shell on the sea floor singing at once." |
| 19 | 68.27-76.10 (+70.4) | OTS Sens → horizon | Slow push on the horizon | ENV: a white wave-line rises on the horizon | worried | "I looked at the horizon. It was rising…" (TWIST) |
| 20 | 76.10-78.63 | High wide of the busy seabed | Drift | ACT: people dig and picnic, oblivious | — | "And the whole town was miles out…" |
| 21 | 78.63-79.57 | Medium full-body → extreme wide | **Fast pull-back zoom (0.6 s), ease-out** | ACT: see §4.1 (cup hands, scream) | O O → scream mouth | "I screamed." |
| 22 | 79.57-80.53 | Wide on families, wave behind | Static | ACT: families picnic, nobody turns | — | "Nobody heard me." |
| 23 | 80.53-83.97 | Dark close → low angle up the mast | Tilt up following the climb | ACT: climbs the pirate-ship mast | determined | "Then I remembered Grandpa's conch." |
| 24 | 83.97-88.30 | Low 3/4 on the crow's nest | Slow orbit | ACT: big inhale (chest up), blows; a **white shockwave ring** VFX; caption "BWAAAAAAAH" | eyes shut, cheeks | "…And blew." |
| 25 | 88.30-93.80 (+90.7) | Ground-level wide | Fast forward track | ENV: a dust/sound wave streaks across the seabed. ACT: everyone turns | — | "like thunder. Everyone turned." |
| 26-28 | 93.80-100.63 | Low wides / top-down on ladders | Tracking with the runners; top-down tilt | ACT: families sprint, dads carry kids, grandmas climb | panic | 3 list beats, one shot each |
| 29 | 100.63-105.77 | Low wide, huge translucent green wave | Lateral track along the wave face | ENV: the wave advances, sunlight through it | — | "The wave was a wall now." |
| 30-31 | 105.77-108.60 | Medium | Follow | ACT: slides down the mast, runs under the whale bones | — | "slid down the mast and ran. Three miles." |
| 32 | 108.60-112.77 | **Top-down vertigo** down the ladder, whitewater below | Crane up with him | ACT: climbs | — | "Behind me, the roar got louder." |
| 33 | 112.77-115.80 | Top-down | Static | ACT: a hand grabs his wrist and pulls him over | — | "A hand grabbed my wrist…" |
| 34 | 115.80-118.03 | Medium, from behind the family at the railing | Static → shake | ACT: they watch the wave arrive | — | "the wave slammed…" |
| 35 | 118.03-123.33 (+121.8) | Wide → aerial over the town | **Camera shake on impact** → crane over the town | ENV: the wave explodes on the cliff, spray rains down, a rainbow; caption "BOOM" | — | "Boom! Spray shot a hundred feet…" |
| 36 | 123.33-128.07 | Medium crowd → wide | Pan along the hugs | ACT: families hug | ^ ^ | "Every family… Everyone made it." |
| 37 | 128.07-135.79 | Interior medium → close on the plaque "NEXT LOW TIDE / BLOW AT NOON" with the conch | Slow push-in | HOLD (end card) | — | callback ending + "Thanks for watching!" |

**Share:** of 41 shots, **28 (68%) show a character performing a continuous action**, 8 (20%) show the environment moving (water, wave, glow), and only **3 (7%) are holds** (empty beach, sign-led, end plaque). Even the holds have a moving camera and moving elements (gulls, bunting). Across all 11 videos, **0-2% of the time is fully static picture** (4 fps frame-difference test, caption band masked). The camera never stops.

---

## 4. Technical breakdown for Blender (Roblox-style blocks, EEVEE, Python shots)

### 4.1 Character animation
- **Rig:** six rigid blocks (head, torso, 2 arms, 2 legs), with no bending of the limbs. All acting comes from **whole-limb rotation + root motion + face decal swaps**. This fits our engine exactly.
- **Face = 2D decal swap, not lip-sync.** There is no mouth animation tied to the words. Faces are thin dark line-art on the blank head: `O O` small-pupil eyes (neutral/surprised, the default), `^ ^` closed happy arcs + a smile (joy), angled brows + a flat mouth (determined/angry), a big open trapezoid mouth (scream/shock), eyes shut + puffed cheeks (blowing). **The face changes on the emotional key word** ("little song" → ^ ^; "screamed" → scream mouth), about **once every 4-8 s for the hero** and once per shot for side characters. Each face holds for the whole beat.
- **Action timing (measured at 60 fps, the scream shot, shot 21):** cut lands on the word "screamed" → **6 frames** of neutral pose with an O O face (the anticipation read) → **9 frames** to swing both arms up to cupped-mouth (ease-in-out), with the **face switching to scream on the first frame of the arm move** → hold the pose with a small 2-3° wobble while the **camera pulls back fast (~36 frames, strong ease-out)** until he is tiny on the empty seabed. That one move *means* "Nobody heard me". The camera does the emphasis; the body does one clean pose change.
- **Era B slapstick (Roman, shot 14, 60 fps strip):** impact frame → **a frozen hold of ~1.5 s** on the hit pose (shield in the face), with a slight camera drift. Holds are used as the comedy beat. Era C barely uses frozen holds; it keeps limbs swinging.
- **Squash/stretch:** none on the bodies (rigid blocks). The energy comes from **overshoot on rotations** (arms snap up past the pose and settle back about 3 frames later), **root bounces** on landings, and **camera shake** on impacts.
- **Walk/run:** classic block cycle, legs ±35-45°, arms opposite, a body bob of about 0.05 of the height. The run is about 12-14 frames per cycle (it reads fast); crowds run with offset phases. Crowds are everywhere (100-300 extras in the town shots), each with a small idle (look-around, arm sway), so **no frame is ever lifeless**.
- **Action vocabulary seen in the top 6:** walk, run/sprint, climb (ladder, mast, cliff), carry (ladders, kids on shoulders, a person like a backpack), dig/open (a chest), pick up / hold up (shell, necklace), hand over (the conch), blow (the conch), scream (hands cupped), point/laugh (bullies), fall/slide (down a cliff, down a mast), grab/pull (wrist, collar), swim/dive, skate, stomp, throw (fireballs, a rope, a stick), slam hands on the ground (the power move), hug, clap, fly (an owl, gulls, a ghost fish). Typical length: **one action per shot, 1.5-4 s, started on the verb's word**.
- **How often:** the hero is doing something in about 70% of his shots; side characters and crowds are doing something in 100% of theirs.
- **Secondary/idle motion that keeps frames alive:** flags and bunting flapping, water shimmer, drifting clouds, particles (spray, dust, embers, bubbles, rain), glows pulsing, background extras idling, a cat walking past a sign.

### 4.2 Camera
- **Shot mix (all era-C top 5, from the shot sheets):** establishing aerials / drone flights about 25%, wide or low-wide with a character in the world about 35%, medium full-body about 20%, close-up / extreme-close face about 15%, inserts (sign, map, plaque, prop) about 5%.
- **Average take 3.1-4.3 s (median 2.5-4.0 s), and every take moves.** Moves in order of frequency: slow push-in (on faces, signs, the horizon), **follow/track alongside a moving character**, crane up/down reveals, **pull-back reveals** (isolation, scale), lateral tracks along big things (the wave, armies), slow orbits on hero moments, **top-down vertigo** looks down cliffs/ladders, and camera shake only on impacts.
- **The hook is always a one-take FPV/drone flight** (4.7-9.8 s with no cut): it starts on or near the hero, then flies over and through the world while the "In this world…" line is said (Ocean, Stone, Fire: a hard zoom-out from Sens to the whole map). Wide lens (~16-20 mm), banking turns, motion blur.
- **Lens:** wide almost everywhere (18-28 mm feel), even on close-ups, so faces dominate and the background still shows. Close-ups have strong DOF (shallow focus, background soft); aerials are deep-focus.
- **Angles:** low angles on the hero and on big things (masts, waves, volcanoes); high/top-down for danger and scale; OTS from behind the hero looking at the threat. The hero is often seen **from behind** (back of the head) looking at the world. This is the "you are with him" angle.
- **Cut sync:** a hard cut on the onset of the key noun/verb (83-93% within 0.12 s). There are no transitions except: a **dip to black for 0.3 s** before a reveal (Fire, 74.97-75.27 "For 300 years…"), and match-motion cuts during fast moves. The words make one shot = one idea: three list items = three shots (shipwrecks / kids / Finch; families / dads / grandmas).
- **Inserts that explain:** a cutaway "diagram" shot in-world (Fire: a geological cross-section showing 300 years of fireballs and waves sinking into the ground). The cause is shown, not just told.

### 4.3 Look
- **Render:** near-photoreal lighting on toy-simple geometry: physically based sky + sun, AO, soft shadows, bloom on the sun, volumetric haze in the distance, high-res textures on the environment (sand ripples, wet rock, wood grain, crumbly cliffs). The characters stay flat-coloured blocks with a subtle bevel; the contrast "toy characters in a real-looking world" is the signature look.
- **Grade follows the story mood:** golden-hour warm for the hook/wonder; bright neutral daylight for the normal world; **desaturated grey-green / dark teal for the crisis** (storm, underwater); **red-orange for danger** (lava); bright and clean again for the resolution. One grade per act.
- **Density:** every establishing shot is packed: 100-300 extras, props everywhere (benches, lamps, bunting, boats, ladders, shells littering the ground). Close-ups still carry background props.
- **Effects:** glow rings/ripples for magic (shells singing, the stone choosing), shockwave rings (the conch blow), whitewater and spray sims, rain, embers/fireballs with trails, lava cracks with emission, bubbles, lightning-blue "glowing line". Motion blur is on during fast moves.
- **Captions (era C): ONE word at a time, centred horizontally, at about 69% of the frame height** (lower-middle, above the UI zone). The style is a white heavy rounded sans (Poppins/Montserrat ExtraBold class), lowercase as spoken, with a thin dark outline + a soft drop shadow, at about 6% of the frame width per letter height. Each word appears on its own onset (karaoke pacing, no pop animation visible at 4 fps). **Onomatopoeia are written in caps and stretched**: "BOOM", "CRASH", "TSSSSSSS", "BWAAAAAAAH". Era A/B used 2-line sentence captions at the top with one keyword in red. That is the old, losing style.
- **In-world text** carries the rules and the ending: signs ("BACK ON SHORE BEFORE SUNSET", "NEVER MIX"), plaques ("NEXT LOW TIDE BLOW AT NOON"), hanging boards ("YEAR 300"), a hand-drawn map. This fits our RULES 154.

### 4.4 Storytelling: the era-C template (5 of 5 top era-C shorts follow it)
| Beat | Ocean | Fire/Water | Blue Line | Stone | Pets | Job |
|---|---|---|---|---|---|---|
| **Hook** "In this world, [one-sentence magic rule]." | 0-7 s | 0-6.7 | 0-5.8 | 0-3.6 | 0-4.4 | the what-if premise, said in the first 2-4 s, while the drone flies through it |
| "You see, …" + 3 concrete, funny examples | 7-22 | 7-15 | 6-16 | 3.8-16 | 4.8-13 | world texture, one shot per example, one gag ("full of sand. He's still happy about it.") |
| **"And there's only one rule. [rule]."** | 22.5 | 15.9 | 0 (in hook) | "you keep forever" | "a ghost can only go where it could go alive" | the constraint that the climax will test |
| **"But here's the weird part."** (rehook) | 27.5 | 21.4 | — | — | — | the mystery seed |
| **"My name is Sens."** + his worst trait (boring hobby / mud power / snail / goldfish) | 33 | 28.7 | 20 ("I always wear my hood") | 16.3 | 13.6 | the underdog |
| Bully + nickname: "Now everyone calls me X." | — | 38 "Mudboy" | 23.6 "wet turtle" | 39 "slime" | 35 "Fishboy" | stakes for his pride |
| **The planted mantra / object** (said by Grandpa/Dad/Mom) | 42-49 conch | 40-46 "Together they make something new" | 34-36 shell necklace | — | — | the setup that pays off |
| **Inciting event**: "Then came… / Until… / One stormy afternoon…" | 49.6 (37%) | 49.2 (39%) | 36.8 (31%) | 41.4 (39%) | 39.6 (35%) | at 31-39% of the runtime |
| Escalation; **everyone else tries and fails** (2-3 tries) | 68-80 | 66-73 | 49-52 | 57-68 | 51-62 | "the fire army threw fire… the water army threw waves…" |
| **"Anyone except me." / "Except a fish."** | 80 | 81 | 52.9 | 69.4 (66%) | 66 (59%) | the weakness becomes the answer |
| Climax action with the mantra repeated | 84-118 | 85-108 | 53-106 | 70-96 | 67-94 | payoff of the plant |
| **Reversal ending**: "Nobody called me X again. Now, every…" + a warm callback image | 123-136 | 109-125 "everybody wants to be Mud Boy" | 107-117 | 99-104 "Rex walks me to school, slowly." | 99-110 | an emotional button and a callback |

- **Narrator vs dialogue:** about 95% first-person narration by Sens; dialogue is 1-6 very short quoted lines ("Slime, hurry!" "I can't hurry. I'm a snail!"), delivered inline.
- **Rehooks** every 5-10 s: "You see," / "And there's only one rule." / "But here's the weird part." / "Then, there's Rex." / "Until…" / "Then I remembered…" / "That's when I understood."
- **Stakes:** a public humiliation (the nickname) plus a life-or-death set piece (a wave, lava, drowning, a cliff). **Twist** = the threat comes from the world's own rule (the sea "pulled back to take a breath"; "the war made the volcano").
- **Ending:** a warm, specific callback image, not a CTA. Only #1 adds "Thanks for watching!". No comment bait is spoken; comments are low (0.04/1k). The win comes from views and shares, not comments.
- **Era B (Roman, 15.2x):** one premise line ("I traveled back in time and accidentally became a Roman soldier") → a 20-link chain of accidental cause-and-effect, each link one shot ("threw the sword → missed → hit our commander → he fell off his horse → the horse charged the enemy → the enemy panicked…") → a hero misunderstanding as the payoff. That is the same cause→effect-per-shot engine at 2.5x speed.

### 4.5 Sound
- **Voice (measured):** one narrator for Sens across all era-C shorts, F0 median 163-186 Hz with a wide range (p10 about 120, p90 about 300-360 Hz). That is a light, youthful, very expressive delivery with big pitch jumps on emotion (inferred: a teen-boy storyteller voice, likely AI TTS). The pace is 190-224 wpm with essentially no gaps. Shouted words (onomatopoeia, "Go!") spike in pitch. Era A skits used several different character voices (Karen F0 235 Hz, an old man) at 279-307 wpm. That was rushed, and it lost.
- **Music (measured/inferred):** a continuous cinematic underscore under the entire video, harmonic-dominant (H/P 9-13), BPM estimate 99-129 (weak beat), about 5-8 dB under the voice, swelling into the gaps. The flop (zombies) is almost pure ambient pad (H/P 151), with no drive.
- **SFX: word-locked, in the gaps (each also appears as a caps caption).** These were located from the transcript, the caps captions, the speech gaps and the visible events, not by ear, so check them by listening before copying exact timings:
  - Ocean: conch "BWAAAAAAAH" 86.2-88.0 s (gap, shockwave ring) · rumble "like thunder" 88-90 · wave roar rising 108-115 · "Boom!" impact 118.0 + camera shake · spray/rain 119-123. Ambient layers throughout: crowd murmur, gulls (27-31), surf.
  - Fire/Water: "Whoosh!" 53.5 · "Crash!" 56.3 (caption CRASH, tidal wave) · "Boom!" 61.1 (volcano) · "TSSSSSS" steam hiss 71.1 · black-frame silence dip 75.0 · "Splat!" 92.3 · earth rumble 95-99.
  - Pets: "Crack!" 46.5 (ice) · a howl ~52 · bubbles underwater 68-73 · "Glow. Glow. Glow." spoken rhythm 81.7.
  - Stone: "Crack!" 52.9 (rock breaks) · rain bed from 43 s onward · wind 76.
  - Blue Line: bells ringing 49.5-52 · storm/rain bed 37-55 · a muffled underwater shift 54-68 (low-pass on the mix).
- **Pattern:** about 1 designed hit every 6-10 s on its exact word, plus a constant ambience bed that matches the location (crowd/surf/rain/fire). The bed changes on location cuts. All `shotlists/*_hits.csv` onsets are listed; most of them are voice consonants, so the curated list above is the one to use.

### 4.6 The recurring hero: Sens
- **Look:** a blank **white rounded-cube head** (like a default/blank avatar head, a "could be anyone" slate), a **royal-blue puffy jacket** with darker-blue trim over a white/grey shirt, black shorts, white legs, purple/pink sneakers (era A/B: pink spotted shoes). Story props are added per episode (a satchel of shells, a shell necklace, a hood up).
- **Face:** minimal line-art decals (O O / ^ ^ / scream), so he reads at thumbnail size and every emotion is unambiguous.
- **Why he's recognizable:** one saturated colour block (blue) against a white head is unique on a busy screen; the same outfit in every video; the **name is said in every script at about 25% in** ("My name is Sens", also the channel name); always the underdog with a "worst" power who wins by being himself; and often framed from behind, so the viewer rides along.
- **Use:** era C = narrator + hero of every story (first person). Era A/B = the "I" in every skit.

### 4.7 BEST vs WORST: what the top shorts do that the bottom ones don't
1. **A world-rule what-if premise in the first 3 s** ("In this world, …") vs a mundane situation ("I saw this woman struggling…", "I was working a night shift…").
2. **Spectacle you can't see elsewhere** (the sea floor, a lava river, an underwater kingdom) vs a parking lot, a bedroom, a store.
3. **Cinematic Blender-grade lighting and dense worlds** vs a flat Roblox-engine capture with empty sets (Karen: one parking lot, 14 shots).
4. **A continuously moving camera with one action per shot** vs a static camera on two characters talking.
5. **An underdog arc with a planted mantra and an emotional payoff** vs a single gag ("Bro what the heck?", "I already have a wife").
6. **One narrator at 190-224 wpm with designed sound in every gap** vs several TTS voices at 280-307 wpm.
7. **One-word captions at the lower-middle** vs 2-line sentence captions at the top.
8. **Original archetypes** vs borrowed IP and brands (a Miku look-alike, Walmart signage). Those got 0.14-0.17x.
9. **Within era C, the flop "Run Towards The Sun" (0.50x)** has the same craft but: the premise is an abstract object (a map) with no wonder; the hook opens on a ruined city with no hero and no spectacle; the palette is grim and desaturated throughout; it is horror (zombies); the hero's "power" is negative (can't read maps); **the friend dies** (a sad ending, where the winners all end warm and triumphant); and the hero's name comes late (27 s). Wonder + warmth wins; grim + loss loses.

---

## 5. Mascot input

### What makes Sens instantly familiar (the archetype, not the IP)
A blank, default-looking blocky head (the "every-player" slate), **one loud signature colour** on a simple outfit worn identically every time, a minimal readable face, a name said out loud in every episode, and an **underdog personality** whose flaw becomes the win. Familiarity comes from the *archetype of a Roblox player avatar*, not from any specific character.

**Warning about our current cast:** our "you" kid (jax) wears a **blue hoodie**. Next to Sens's blue puffer jacket, that reads as a knock-off. Change it.

### Three original concepts for Bad Math (fit our block rig + decal faces)

**1. TALLY, the "you" contestant (recommended as the every-video mascot)**
- **Look:** a block kid with a warm tan head, a **safety-orange hoodie** with a mint-green zipper stripe and one big white "+" patch on the chest, charcoal joggers, **lime-green high-tops**. The signature silhouette prop is a **round gold-coin backpack** (a big disc on his back), so at thumbnail size he reads as "block kid + circle". A pencil tucked behind the ear.
- **Face decals:** round eyes with big pupils (neutral); **eyes become two "$" glints** when greedy (the trap moment); squint + side-mouth (doing math); X X eyes + a wobbly mouth (busted); ^ ^ grin (won).
- **Personality:** overconfident, fast, always grabs the "obvious" option first. Lovable, never mean.
- **Catchphrase:** "Easy money!" He always says it right before the trap springs. BROKENOMICS! stays the channel sign-off.
- **In a trap-choice What If:** he IS the "you". He picks the obvious option, physically acts it out (runs to it, hugs the pile), the trap reveals itself on him, then he does the math and wins with the other option. He is named in every script at ~20%: "I'm Tally. I'm great at math. Mostly."
- **Why it's legally distinct:** an original name, an original colour set (orange/mint/lime, not blue/white or yellow/green "noob" colours), an original prop (coin backpack), original face decals, and no logos. It is a generic block-avatar archetype, which no one owns.

**2. BARON VON BROKE, the host / deal-maker**
- **Look:** a lanky, tall block body (1.3x Tally's height), a **deep-purple tailcoat** with gold coin-shaped buttons, a white glove on one hand only, and a **hat that is a tall wobbly stack of gold coins** instead of a top hat (a unique silhouette; it jiggles on every move, which is free secondary motion). A thin curled moustache decal and one monocle that is a magnifying glass showing a tiny "%".
- **Personality:** a sly game-show host who loves offering deals that sound amazing; theatrical, never actually evil; he gets outsmarted at the end.
- **Catchphrase:** "One choice. No take-backs." He also yells "BROKENOMICS!" when someone picks wrong.
- **In a trap-choice What If:** he presents both options in the hook, starts the countdown, physically wheels in the props (pulls a lever, the cash slams down), reacts big when Tally's math beats his trap, and his coin hat topples on the payoff (a recurring gag).
- **Why it's legally distinct:** the coin-stack hat + purple + monocle-magnifier combination is original. Avoid top hats, Monopoly-style mustache-tycoon styling, and "Count" naming (Sesame Street). No resemblance to any brand mascot.

**3. CALC, the walking-calculator sidekick**
- **Look:** a small block robot shaped like a chunky pocket calculator: a teal body, rubber buttons as a belly, stubby block legs, and an **LCD screen face** (a green-grey screen with black segment-digit eyes/mouth). It can switch its face to show numbers.
- **Personality:** honest, nervous, beeps when it's right; it is Tally's conscience.
- **Catchphrase:** "Beep: check the math." (The screen shows the result.)
- **In a trap-choice What If:** its face IS the in-world scoreboard (RULES 154: no overlays). Every number beat is Calc running in, skidding, and flashing the figure on its face; it shows the countdown clock on its face too. Great for the dopamine-hit beats.
- **Why it's legally distinct:** a generic object-creature archetype (an appliance with a face) with an original design and colour; no resemblance to existing calculator characters, toys or brands. Avoid making it a pig/piggy bank: "Piggy" is a famous Roblox game IP.

Recommendation: Tally as the face of every video (named, same outfit forever), the Baron as the host replacing the current top-hat mayor, and Calc optional as a living scoreboard.

---

## 6. Port to Bad Math: trap-choice What If, executed SensBloxx-style

Our rules stay: RULES 167-171 and `WHATIF-TEMPLATE.md` (two options, flip fact, math, physical twist, verdict, in-world boards, countdown, BROKENOMICS). Below, each SensBloxx technique is mapped 1:1 onto that skeleton, and **every beat is written as an on-screen ACTION** (RULES 173: live animation, not posed stills).

### 6.1 Global settings to copy
| SensBloxx | Bad Math setting |
|---|---|
| Hook = a one-take drone flight through the world while the premise is spoken | Beat 0 = a 4-6 s **continuous camera flight**: start tight on Tally's back, fly up and over Place A (carpeted in cash) → whip over to Place B, on "or". No cuts in the hook. |
| "In this world, [rule]." | Opening line form: **"What if [someone] offered you [A]… or [B]?"** said in the first 3 s, with both places in that one flight. |
| Avg take 3-4 s, always moving; 1 action per shot; cut on the noun/verb onset | Target **~2.5-3.5 s per take** (our 1.8 s was a pose-cutting habit). Fewer shots (14-18 in 45 s), each with a camera move + a character verb. Snap cuts to the **word onset first** (±0.1 s), then nudge to the beat only if within 0.1 s. |
| 68% character-action shots, ≤7% holds | Ship gate: **≥ 70% of shots show a character doing a verb**; ≤ 1 hold per video; 0% fully static frames (the camera always drifts at least 2-5%/s). |
| One-word captions at 69% height, white heavy sans, caps onomatopoeia | **Owner decision needed:** this conflicts with RULES 154 (no overlays). SensBloxx's winners all use them. Suggest an A/B test: one What If with one-word captions vs one without. |
| Cinematic grade per act; dense worlds with 100+ extras | Grade: warm golden hook → bright daylight math → a **cooler/desaturated or red tint on the trap reveal** → warm on the payoff. Every place gets a crowd of idle extras + flags + particles. |
| Narrator 190-224 wpm, no gaps, gaps filled with designed sfx | Titan at ~195-215 wpm (we're at 192, which is fine). Every gap gets a word-locked hit **and its caps caption if captions are on**. Music: a cinematic/quirky underscore 6-8 dB under the voice (it can keep a light beat per RULES 162), swelling into the gaps. |
| Named hero at ~25%, underdog flaw, planted mantra paid off | "I'm Tally" at about 8-10 s (shorter video). A plant: a one-line rule from the Baron or Calc ("Bigger isn't richer") at ~10 s, repeated at the verdict. |
| Warm callback ending, no CTA | Already in the template §5: the verdict + question ≤ 2 s → BROKENOMICS! → loop to the hook frame. Add a warm button: Tally walks off with the winning pile while the Baron's hat topples. |

### 6.2 The 15 beats as ACTIONS (Field vs Court skeleton; swap places/numbers per episode)
| # | Line (shape) | Action on screen (who does what) | Camera (moves WITH the action) | Face / SFX |
|---|---|---|---|---|
| 0 | "What if someone offered you a football field of $1s… or a court of $100s?" | The Baron **yanks a lever**; a cash carpet **rolls out tile by tile** across the field; Tally **runs in and dives** onto it | **One-take drone**: from behind Tally → crane up over the field → whip-pan to the court as $100 stacks **slam down** on "or" | Tally $ $ eyes; slam boom on "court" |
| 1 | "You get ONE pick. 24 seconds. Easy, right?" | The Baron **slaps the shot-clock button**; the clock starts; Tally **cracks his knuckles**, then **strikes a hips pose** | Push-in from medium to a low hero close | Buzzer tick starts; Tally grin |
| 2 | "I'm Tally. Biggest pile wins. Obviously." | Tally **sprints across the field, kicking up bills**, then makes a **money angel** | **Tracking follow at his side**, then a crane-up reveal of the whole field | ^ ^ joy; whoosh |
| 3 | (FLIP FACT) "But a bill's a bill. Same size, $1 or $100." | Calc **skids in**, holds up two bills side by side; Tally **snatches them and squints** | Close insert → push to Tally's squint | Calc beep; Tally side-eye |
| 4 | "The field holds about half a million bills: $518,000." | Tally **feeds bills into a counting machine**; the counter **spins**; the stack **grows one by one** | Slow orbit around the machine as the stack rises | Rising tick sfx thinning out; Calc's face shows $518,000 |
| 5 | "Now the court. Only 42,000 bills." | Tally **walks onto the court**, unimpressed, **kicks a stack** | Follow from behind (OTS) as he walks in | Sus face |
| 6 | "But they're hundreds: $4.2 million." | **Three towers of $100s rise** out of the floor; Tally **stumbles back** and falls on his butt | Low angle tilting up the towers; camera shake on the last thunk | Shock O O; thunk |
| 7 | (PAYOFF) "8 times MORE." | Tally **jumps, spins, lands**; the Baron **drops his clipboard**, his coin hat wobbles | Pull-back to a wide two-shot | Stamp slam "8x" on the jumbotron; Baron shock |
| 8 | "And the field's money weighs half a ton." | Tally **tries to lift a duffel** of $1s; it won't budge; he **strains and slips** | Side medium, handheld-ish wobble | Strain face; creak sfx |
| 9 | "The court's? 90 lb. Two bags." | Tally **swings two duffels** over his shoulders and **struts off** | Tracking follow (walk cycle) | Smug; zip sfx |
| 10 | "So when does the field win?" | Tally **stops mid-strut, turns back**, scratches his head | Push-in on the turn | Think face |
| 11 | "In fives? Still loses." | Calc **flashes $2.6M**; Tally **facepalms**; the Baron **shrugs** | Quick two-shot | Sad trombone-style hit |
| 12 | "In tens, it finally wins: $5.2M." | Tally **jumps and fist-pumps**; Calc's face shows $5.2M | Low hero close, small push | Joy; ding |
| 13-14 | "Under a ten? Take the court. Field or court?" (≤ 2 s) | Tally **drops the duffels, points at the camera**; the clock **hits 0**; the Baron's **coin hat topples** | Fast push to a front-on hero close | Buzzer; "BROKENOMICS!" ≤ 0.8 s |
| loop | — | Hard cut to beat 0's first frame (Tally's back) | — | — |

**Cause-and-effect carry (Roman/Ocean trick):** every shot's action causes the next shot's ("lever → carpet rolls → Tally dives"; "towers rise → Tally falls → the Baron drops his clipboard"). Write the shot list as a chain: `shot N ends with [motion] → shot N+1 opens on its result`.

### 6.3 Where SensBloxx disagrees with our current template (owner calls)
1. **Length:** their winners are 106-136 s; their ~45 s era got 0.47 M median. Our FvC held retention at 51 s. Suggest testing **one 75-90 s What If** with a stronger story layer (Tally's flaw, a plant and payoff) against the 45 s version.
2. **Shot rate:** their takes are about 2x longer than ours (3-4 s vs 1.8 s), but every take is moving action. Fewer, richer shots.
3. **Captions:** they use one-word captions; we ban overlays (RULES 154). A/B test it.
4. **Music:** they use harmonic cinematic underscore and cut to the words; RULES 162 wants a catchy beat track. Keep the catchy bed if the owner wants it, but **cut to the word**.
5. **Hero colour:** our blue-hoodie kid collides with Sens. Replace it with Tally (orange).
