# Engine overhaul: Town Story Engine → SensBloxx quality (RULES 172-176)

Plan only, written 2026-11-30. Nothing in the engine was changed. Sources: `research/sensbloxx-2026-11-30/BREAKDOWN.md`, RULES 167-176, `WHATIF-TEMPLATE.md`, and the engine code under `inbox/town-story-engine/` (paths below are relative to `bounce/`).

Three facts from the code that shape everything:
- **One beat = one segment = one Blender process on one set** (`tools/plan_story.py: Plan.segments`, `tools/story_render.py: render_seg`). A take can never cross two sets.
- **The engine runs at 24 fps** (`plan_story.FPS = 24`), not 30. 90 s = 2,160 frames; 120 s = 2,880.
- **The defaults push toward fast cuts and posed shots**: `_auto_shots` cuts every ≤ 2.2 s, `_densify` splits anything over 2.8 s, `make_video.py: cmd_check` fails any shot over 3 s, and a `pose` relaxes to an idle after 1.6 s. This is the "still frame" feel, and it is enforced by the checks.

---

## 1. Gap list

| # | SensBloxx technique | Engine today (file: function) | Status |
|---|---|---|---|
| 1 | One-take drone hook, 4.7-9.8 s, no cut | `core/anim.py: Scene.cam_sample` glides between shots on an arc (plan `glide`, default 0.45 s), but it eases to a stop at every waypoint. `camera/shots.py: fly` is an 11-frame actor-to-actor move only. `cmd_check` fails shots > 3.05 s. Two places need two sets, so "field → court in one flight" is impossible today. | PARTIAL |
| 2 | Continuous character acting in ~68% of shots | 45 verbs in `plan_story.build_beat` (walk run carry fall slide jump hop give hold eat ride hug high_five scoop loop point wave…), spring overshoot (`anim.SPRING_CLASS`), always-on sway (`moves/use.py: alive_layer`, 1.6°). Missing verbs: climb, push/drag, throw, pick_up, stack, dig, strain-lift, dive, cheer. Nothing measures whether a shot is acted. | PARTIAL |
| 3 | World motion (flags, water, particles, extras) | Prop `path` keys (`render/sets.py: prop`), `plan_story.bus_pass`, `render/wind_grass.py: add`, effects dust/sparkle/impact (`sets.build_effects`), walkers and idle groups (`moves/crowd.py`). No flags/bunting, no particle emitters (bills, confetti, spray), no helper for staggered build-ups (each clip hand-writes paths in `make_plan.py`). | PARTIAL |
| 4 | 3-4 s takes that always move | Camera never stops: `shots._install_move` eases out then drifts forever. But take length is forced short: `_auto_shots` (2.2 s), `_densify` (`DENSE_MAX` 2.8), `cmd_check` (3 s max). | PARTIAL |
| 5a | Push-in | `shots.shot(move="push")`, plan `"move": "push"` | HAVE |
| 5b | Follow / track | `shots._follow`, plan `"follow": true` | HAVE |
| 5c | Crane reveal | Only the arc inside `cam_sample`'s glide. No keyed height/elevation move. | PARTIAL |
| 5d | Pull-back reveal | `move="pull"` exists (default 15%); plan does not pass `drift`, `dolly`, `orbit`, so a fast pull to extreme wide cannot be written. | PARTIAL |
| 5e | Top-down | `shots.frame(height="top")`, used by the maze aerial | HAVE |
| 5f | Impact shake | `shots.shake`, `shots.kick`, `shots.crash` exist; plan exposes only `kick` and `punch`. | PARTIAL |
| 5g | OTS / behind the hero | `shots.ots` exists, not reachable from plan.json; `tools/shot_check.py` flags any back-of-head as BACK. | PARTIAL |
| 6 | Cuts on the spoken word (83-93%) | `"at": "wN"` cues exist, but `plan_story._snap` moves beat starts and every plain word cue to the nearest **music** beat within 0.22 s (`Plan._time_beats`, `_at`). That is the opposite priority. | PARTIAL |
| 7 | Face-decal swap on the key word | Verb `face` at `wN`; `render/blender_render.py: _apply_frame` swaps the decal per frame; 24 faces in `assets/generated/faces`. | HAVE |
| 7b | Mascot (Tally) with his own faces | No `tally` in `assets/avatars_classic`; no `$ $`, `X X`, squint or strain decals. | MISSING |
| 8 | Film lighting + grade per act | `sets.LOOKS` (day, golden, dusk, night, neon, aerial), raytraced shadows in `--quality final`, bloom and haze, per-beat `"look"`. Grade is one preset per episode (`story_render.py` reads plan `"grade"`). No desaturated "crisis" look. | PARTIAL |
| 9 | Crowds of 100-300 extras | `crowd.walkers` / `crowd.groups` / `plan_story.add_followers` make full rigs; STORY_PIPELINE caps followers at 40 "for render time". Every actor is keyframed per frame per joint in `blender_render.py` and written into `bake.json`. | MISSING |
| 10 | Motion blur + shallow DOF | `--blur 0.5` (4 steps in final); `blender_render.auto_fstop` with a per-look DOF table by framed height. | HAVE |
| 11 | Designed sfx in every pause + CAPS sfx captions | `tools/foley.py: segment` (steps, falls, landings), plan `"sfx"`, per-clip `gfx/sfx_cues.py` → `sfx_layer.wav` mixed by `tools/compose_nogfx.py`. No pause detector, no sfx captions, ambience beds off unless `--ambience`. | PARTIAL |
| 12 | Cinematic underscore 5-8 dB under the voice | `audio_tools/mix.py`: bed at `MUSIC_DB` (default 22-23 dB under) and ducked a further 45% under speech; fallback bed is a synth marimba loop. | PARTIAL |
| 13 | One-word captions at ~69% height | `story_render.py` step 3 + `tools/post.py: STYLES["word"]`: one word, lowercase, Fredoka, outline, pop-in, baseline at **61%**. RULES 154 bans overlays. | PARTIAL |
| 14 | In-world signs | `sets._sign` (auto-centred), plan `"signs"` with show/hide, `sets._photo_sign` | HAVE |
| 15 | 2-minute story template | `WHATIF-TEMPLATE.md` is 15 beats / 42-48 s. Nothing for 90-120 s. | MISSING |

---

## 2. Overhaul plan (ordered by impact on the "live animation" feel)

Everything goes behind one plan switch, `"style": "live"`, so old clips still build.

| # | Change | Where | New plan.json keys | Size | Render cost |
|---|---|---|---|---|---|
| 1 | **Motion gate.** Score every shot from the bake and fail posed/static ones (spec in §3). Replace the "max 3 s" rule with it. | New `tools/motion_check.py`; call from `make_video.py: cmd_check` | beat `"hold": "reason"` (waiver) | ~130 lines | none |
| 2 | **Long takes, cut on the word.** In live style: skip `_densify`; `_auto_shots` limit 2.2 → 4.5 s; `cmd_check` max 3 → 6 s (hook 10 s); `_snap` only when the music beat is within 0.10 s of the word, else keep the word. | `plan_story._snap`, `_time_beats`, `_at`, `_auto_shots`; `make_video.cmd_check` | `"style": "live"`, `"snap": "word"` | ~25 lines | none (fewer cuts) |
| 3 | **Camera vocabulary in the plan.** One key `"cam"` per shot mapped onto calls that already exist: `push`, `track` (follow + side az), `reveal` (pull, big amount, full dolly), `crane_up` / `crane_down` (key `el` and `dist` with `Camera.move`), `orbit`, `top`, `ots` (`shots.ots`), plus `"shake": "wN"` (`shots.shake`). Pass through `amount`, `drift`, `dolly`. | Shot loop at the end of `plan_story.build_beat` | shot `"cam"`, `"shake"`, `"over"`, `"amount"`, `"drift"` | ~50 lines | none |
| 4 | **Drone one-take.** A `"fly"` list of waypoints in one beat: compute each waypoint with `shots.frame(...)` and key them on ONE `anim.Camera` so it flows through without stopping (add a pass-through "spline" ease to `anim.Channel`; unwrap `az`). For "A → B in one flight", build one hook set holding both places side by side. | `plan_story.build_beat`, `anim.Channel`; one new set in `render/setlib/` | beat `"fly": [{"at", "on", "size", "height", "az"}]` | ~60 lines + the set | **RISK**: the hook set holds two full places; keep each place's far side low-detail |
| 5 | **New verbs** (each 15-30 lines in `moves/act.py`, registered in `build_beat`): `push` / `drag` (lean + walk + strain face), `throw` (arm arc + prop path), `pick_up`, `stack` (pick-place loop), `climb` (alternating limbs + root z), `dig`, `cheer`, `dive`. | `moves/act.py`, `plan_story.build_beat`, `core/picture_words.json` | verb names | ~200 lines | none |
| 6 | **Build-up helper.** One prop entry that expands into N staggered drop-ins with a bounce and a tick sfx per item (thinning as it speeds up). Replaces the hand-written loops in every `make_plan.py`. | `plan_story.build_beat` (props section) | prop `"build": {"n", "at", "until", "accel"}` | ~40 lines | N objects; cap N ≈ 150 per shot |
| 7 | **Act-based look.** Add `LOOKS["crisis"]` (desaturated teal, low sun) and reuse `golden` / `day`. Grade per beat instead of per episode. | `render/sets.py: LOOKS`; `story_render.py` (group `pairs` by segment before `grade.grade_files`) | beat `"act": "hook" \| "normal" \| "trap" \| "payoff"` → look + grade | ~35 lines | none |
| 8 | **Sound pass.** (a) A pause check: every gap ≥ 0.4 s in `timings.json` must have an sfx inside it. (b) sfx captions: a 4th value on a plan sfx becomes a caps caption. (c) Music level as a plan key, default 8 dB under for live style. (d) Ambience bed on, one per set. | New `tools/gap_check.py` (~40 lines); `story_render.py` step 3 + `post.STYLES["sfx"]` (~20 lines); `story_render --music-db`, `--ambience` defaults | sfx `["boom", "w5", 0.8, "BOOM"]`; plan `"music_db"`, `"ambience"` | ~80 lines | none |
| 9 | **Captions at 69%.** `STYLES["word"]["base"]` 0.61 → 0.69, switchable. | `tools/post.py`, `story_render.py` | plan `"captions": true \| false` | ~5 lines | none |
| 10 | **Tally.** Avatar via `new_character.py`; 4 new face PNGs (`dollar`, `squint`, `xx`, `strain`); coin backpack as a held/attached lib prop. | `assets/avatars_classic/tally`, `assets/generated/faces`, `render/proplib_badmath.py` | cast `"tally"` | assets + ~30 lines | none |
| 11 | **Instanced crowd.** A new prop kind: N block people as collection instances of ~8 pre-posed variants, moved by a noise modifier (bob, sway) and one shared "cheer" key, never in `bake.json`. Real rigs stay for the ≤ 40 nearest the camera. | `render/sets.py: prop` (new `kind="crowd"`), `plan_story.build_beat` | beat `"crowd": [{"area", "n", "seed", "cheer": "wN"}]` | ~120 lines | **RISK**: see below |
| 12 | **World-life props.** `flag` / `bunting` (wave modifier), emitters `bills`, `confetti`, `spray` built on the existing billboard effects. | `render/proplib.py`, `sets.build_effects` | effect kinds, prop names | ~100 lines | emitters: cap ~200 billboards |
| 13 | **2-minute template.** Rewrite `WHATIF-TEMPLATE.md` around action beats (SensBloxx beat map × trap-choice spine). | `WHATIF-TEMPLATE.md` | — | doc | — |

Reuse, no new code needed: face swaps on words (`face` verb), signs, follow shots, top-down, push-ins, DOF, motion blur, `kick`/`punch`, prop `path` for anything thrown or rolled, `carry`, `give`, `hold`, `scoop`, `hug`, `high_five`, `ride`, `loop`, `followers` for a small crowd that copies the hero.

### Render-time budget and risks

Target: a few hours on one PC. Measured today: about 2 s/frame at 1080x1920.

| Length | Frames at 24 fps | At 2 s/frame | At 3.5 s/frame |
|---|---|---|---|
| 90 s pilot | 2,160 | 1.2 h | 2.1 h |
| 120 s | 2,880 | 1.6 h | 2.8 h |

- **Stay at 24 fps.** 30 fps adds 25% for no visible gain in this style.
- **Crowds are the main risk.** 300 full rigs means 300 × 7 objects keyframed per frame in Python and a huge `bake.json`; scene setup alone would take minutes per segment. Only the instanced crowd (item 11) is safe. Raytraced shadows on 300 bodies will also cost: turn shadows off on crowd instances beyond ~60 studs.
- **Fewer, longer segments** (about 30 beats instead of 28 shots in 45 s) mean less per-segment set rebuild. Keep `--jobs 3`; all jobs share one GPU, so more jobs do not help.
- **The hook set with two places** is the heaviest scene. Budget it at up to 5 s/frame for ≤ 8 s (≈ 190 frames, 16 min).
- **Do not add**: volumetric fog, Cycles (`BM_CYCLES`), fluid sims. Haze stays the existing mist; water and waves stay animated meshes.
- **Build-ups and emitters**: cap at ~150 animated objects per shot.
- Unknown until measured: the real s/frame with the instanced crowd and longer DOF-heavy close-ups. Time one 5 s segment of each kind before the full pilot render.

---

## 3. plan.json authoring spec: action beats

A beat is **one action we watch**, not one line with poses. Old keys keep working; live style adds the ones marked NEW.

```json
{
  "style": "live", "snap": "word", "captions": true, "music_db": 8,
  "cast": {"tally": "tally", "baron": "baron"},
  "beats": [
    {
      "text": "But they're hundreds. That's four point two million dollars.",
      "action": "Three towers of hundreds rise out of the floor; Tally stumbles back and falls on his butt.",
      "chain": "towers rise -> Tally falls -> (next beat) the Baron drops his clipboard",
      "act": "trap",
      "set": "basketball_court",
      "place": {"tally": [0, 2, 180]},
      "props": [{"prop": "hundred_tower", "name": "towers", "pos": [0, -8, 0],
                 "build": {"n": 60, "at": "w0", "until": "w3", "accel": true}}],
      "do": [{"who": "tally", "do": "backwards", "dist": 3, "at": "w1"},
             {"who": "tally", "do": "face", "face": "shock", "at": "w2"},
             {"who": "tally", "do": "fall_back", "at": "w3"}],
      "shots": [{"at": "w0", "on": "prop:towers", "cam": "crane_up", "height": "ground"},
                {"at": "w3", "on": "tally", "cam": "push", "size": "close", "shake": "w3"}],
      "sfx": [["thunk", "w3", 0.9, "THUNK"]]
    }
  ]
}
```

Rules for authors:
- `"action"` (NEW, required): one sentence with a subject and a moving verb. A sentence with only a state ("Tally is shocked") is rejected.
- `"do"` must contain at least one **moving verb** for a cast member: walk run scurry carry push drag throw pick_up stack climb dig dive cheer fall fall_back slide backwards jump hop get_up give eat ride hug high_five scoop loop fly. `pose`, `face`, `look`, `nod`, `point`, `wave`, `shock` are accents and do not count on their own.
- The beat starts on its first word; that is the cut. Every shot `"at"` is a word cue (`"wN"`), the word that names what the shot shows.
- Each shot has `"cam"` (NEW): `fly` (hook only, via the beat's `"fly"` list), `push`, `track`, `crane_up`, `crane_down`, `reveal`, `orbit`, `top`, `ots`. `hold` is not allowed in live style. Optional `"shake": "wN"` on an impact.
- 1 or 2 shots per beat. Three list items = three beats.
- `"chain"` (NEW, optional text): how this action causes the next beat's.
- `"act"` (NEW): hook / normal / trap / payoff; picks the look and grade.
- `"hold": "reason"` (NEW): waives the motion gate for that beat. At most 2 per video (end card, an eerie pause).

### Checks that fail a posed/static shot (`tools/motion_check.py`, from `bake.json`)

A shot = the frames between changes of `fr["cut"]`. Per frame:
- A cast member (not an extra) is **moving** if its root travels faster than 0.5 stud/s or any joint turns faster than 25°/s. The idle sway (1.6°) stays under this on purpose.
- The **world** is moving if a prop with a `path` travels faster than 0.5 stud/s, a build-up is dropping items, or an emitter/effect is live.
- Only actors and props projected inside the frame count (`shots.project`).

| Tag | Fails when |
|---|---|
| STATIC | under 50% of the shot's frames have a moving cast member AND under 50% have world motion |
| POSED | a cast member is on screen and nobody moves for more than 1.0 s in a row |
| CAMERA-ONLY | any 1 s window where only the camera moved (RULES 173's own test) |
| CAM-STILL | the image scale and aim change less than 2% per second across the shot |
| TAKE | a shot is under 1.2 s or over 6 s (hook: up to 10 s) |
| NO-VERB | a beat has no moving verb in `"do"` and no `"hold"` |
| OFF-WORD | (video level) under 85% of cuts fall within 0.12 s of a word onset |
| ACTED | (video level) under 70% of shots pass as character action; average take outside 2.5-4 s |
| GAP | a speech gap ≥ 0.4 s with no sfx inside it |
| FACE | the hero's face does not change for more than 8 s |

`check` prints the per-shot table (ACT %, WORLD %, longest still run, take length) so a failing shot can be fixed before anything renders.

---

## 4. Pilot plan (one 90-second What If with Tally)

**Minimum to build first** (about 600 lines plus assets):
1. Live style: word-first snap, no densify, long takes allowed (plan item 2).
2. Motion gate + gap check (items 1 and 8a). This is what stops stills from shipping.
3. Camera vocabulary `"cam"` + `"shake"` + the `"fly"` hook (items 3 and 4), with one two-place hook set.
4. Only the verbs the pilot script uses, likely `push`/`drag`, `pick_up` + `stack`, `throw`, `cheer` (item 5), and the build-up helper (item 6).
5. Tally avatar, his 4 faces and the coin backpack (item 10). The top-hat mayor stands in as host.
6. Per-beat act look and grade with one new `crisis` look (item 7).
7. Sound: sfx caps captions, music level key, ambience on, one real underscore track (items 8b-d).
8. Captions at 69% behind the `"captions"` switch (item 9).
9. A 90 s beat sheet written in the §3 format (about 28-32 beats, 2.8-3.2 s average).

**Can wait until after the owner's OK on the pilot:**
- Instanced 100-300 crowd (item 11). The pilot uses ≤ 40 real extras near the camera plus the stadium's existing stands.
- Flags, bunting and the confetti/spray emitters (item 12).
- Baron Von Broke and Calc as new characters.
- `climb`, `dig`, `dive` and other verbs the pilot script does not need.
- The full 2-minute template rewrite and the RULES hygiene pass (RULES 175).
- A dip-to-black transition; relaxing the BACK check for every shot (the pilot only needs it for `ots`).

**Owner decisions needed before the pilot:**
- Captions on (SensBloxx) or off (RULES 154)? The plan makes it a switch; the pilot should ship with them on.
- Music 8 dB under the voice (SensBloxx) against the current "≥ 10 dB in the gaps" check, and cinematic underscore against the catchy beat of RULES 162.
- Back-of-head / over-the-shoulder shots of Tally, which today's rules forbid.
