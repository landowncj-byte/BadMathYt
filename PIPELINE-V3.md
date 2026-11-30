> **Partly outdated as of 2026-11-30: RULES.md (167-175) and WHATIF-TEMPLATE.md are the current system.**

# Bad Math pipeline v3: acted 3D episodes (from 2026-11-29)

The owner approved this recipe on the Fake Prince pilot ("now that you have created it and it looks good… you got the system pretty down"). It replaces the engine-v2 canvas Shorts for new posts. Rules it rests on: RULES 117–130 and `research/diagnosis-2026-11/FINDINGS.md`. Everything is made and shipped **on the owner's PC**; the Town Story Engine lives at `inbox/town-story-engine` (git-ignored, never pushed).

Reference episode (copy it for every new one): **`inbox/town-story-engine/bounce/clips/toy_plane_airline/`** (RULES 140; was fake_prince). Its `make_plan.py`, `gfx/episode.js`, `gfx/sfx_cues.py` (hits + place ambience) and `CAST-SETS.md` are the templates.

## 0. Cadence and format
- **3 Shorts a day per platform at 11:00 · 15:00 · 19:00 ET, mixed Decoded / What If, + 1 long-form a week on YouTube** (owner 2026-11-29, RULES 140). Never schedule more than 7 days out.
- **One video per topic**, posted to YouTube, TikTok, Instagram and Facebook with **captions, first comment and hashtags written per platform** (owner 2026-11-29). This replaces STYLE §15's three cuts per topic.
- Length 45–60 s (FINDINGS: YouTube's 60–90 s bucket was weakest). Narration ~190–210 wpm.
- Show the owner the preview before the final only when asked; otherwise ship (owner: "just go ahead").

## 1. Ideas machine (always keep 6+ vetted ideas ahead) — `ideas-v3.md`
Score every idea 0–2 on each line; script only at **9+/12**, never with a 0 on lines 1–3:
1. **Hook:** sentence 1 can name a person doing something (or the viewer's choice) **and** a dollar figure. Stakes + urgency (RULES 122).
2. **Acted:** every beat can be shown with Roblox characters, sets and props (RULES 126). List the props/sets it needs; anything missing gets built.
3. **True:** every number has a primary source or two independent ones (STYLE §19). Decoded: convicted / pleaded / judged only, and a free-licence real photo of the person exists (RULES 118).
4. **Fresh:** not in `ideas.md`, not a famous over-told con (FINDINGS 3c: Madoff/Ponzi/Fyre/Theranos/FTX retellings get ~5 views for small channels), not penny-doubling.
5. **Twist:** a head-fake or tell the viewer won't see coming (RULES 119).
6. **Peg / share:** a news peg, or a "send this to…" reason.
Research format: `research/<date>/<slug>/research.md` (copy `research/2026-11-26/gignac-fake-prince/research.md`).

## 2. Script
Loop chain (RULES 119): stakes + deadline in sentence 1 → big question → head fake → re-hook → payoff → callback ending, then ONE comment-question CTA tied to the story (RULES 140; never follow/like/subscribe). Grade 3 or lower on brand/tools/readability.py (RULES 137). Stakes first, context second (FINDINGS §4). 160–190 words. Decoded opens on the person and the money, never on a date. Use the research file's safe wording only.

## 3. Voice
ElevenLabs **Owen** (`83MXTnoLsr3jX4Sl4gL4`, model `eleven_v4`), **one take** (`generations_count: 1`) via the ElevenLabs connector. Download the take to `bounce/clips/<slug>/audio/vo_raw.mp3`, then `py make_video.py voice <slug> --target <s>` (target = words ÷ 3.25, i.e. ~195 wpm; keep the speed-up ≤ 1.15).

## 4. Cast, sets, props
- Cast: bundled characters + made ones (`prince`, `guard1/2`, `cop`); recolour an existing outfit with `tools/recolor_outfit.py`, mix with `new_character.py`. Never caricature a real nationality or religion.
- Sets: driveway, mansion (SULTAN plaque), courtroom (judge/defendant seats), dining_room, map_room (office/investigation), park, school_front, school_hall_night, bedroom, baseplate, etc. Build missing sets/props in code (`render/setlib/*.py`, `render/proplib.py` + `core/propinfo.py`), check with `bounce/scenes/proptest.py` / `settest.py`.
- Money props: `twenty_pile`, `hundred_tower`, `cash_brick` (hand), `bathroom_scale`; story props: `ferrari` (DIPLOMAT plates), `pork_plate`, `pork_bite`, `badge`, `gavel`.

## 5. Staging (`make_plan.py` per clip, writes `plan.json`)
- One unique scene per sentence; each place where it really happens (RULES 125).
- **Close-up on every name** the narration says (RULES 127). Prop close-ups via a `frames` box + shot `"on": "prop:<name>"` with a numeric size (e.g. `0.3`) and `height` in studs.
- Shots need an actor in the subject list when `follow` is on; `az` is measured from the subject's front at the shot start.
- Figurative words the picture check flags ("gave him away") get a `not_shown` note — honest ones only.
- `py make_video.py check <slug>` → **0 problems**, then `preview`.

## 6. Motion graphics (`gfx/`, only what props can't show — RULES 124/126)
- `gfx/overlay.html`: one page, `window.seek(t)`, springs (damping ≥ 0.72), brand fonts/colours (VISUAL-V2 §0), cues from `timings.json` by phrase. Allowed: the real photo (Decoded, first seconds), money counters, the urgency fuse, name/place lower thirds, FAKE-style stamps over prop close-ups, timelines/counts, verdict, recap. Cards stay in the band above the heads (y 280–600) or the lower band (y 1330–1700); never over faces or the captions (61 % down).
- Render: `node gfx/render_gfx.cjs gfx/frames 24 <t0> <t1>` in 3 parallel chunks; probe stills with `probe`.

## 7. Sound
- Music: Decoded = dark (noir/mystery/tense beds), What If may be lighter (RULES 128). From `brand/sfx-library/music/`, no bed reused within 3 topics (MUSIC-LOG.md); copy to `audio/music.mp3`. Owner-supplied songs go in the same file.
- Impacts + meme hits: `gfx/sfx_cues.py` (every hit tied to a spoken word). Meme sounds: `brand/sfx-library/memes/` (real meme sounds under open licences, credits in its CREDITS.md; CC BY ones are credited in the description). Voice-style memes land **after** the word they react to, never on it.
- `py make_video.py post <slug>` re-mixes the engine's own sound; `py gfx/compose.py out.mp4 <slug>_FINAL.mp4` lays graphics + sound layer on top and normalises to −14 LUFS.

## 8. Checks before shipping
- `brand/tools/listen.py <video> --script script.txt`: every script word heard (number formatting aside), −14 LUFS ±1, music ≥ 10 dB under voice, no dead air > 1 s.
- `inbox/town-story-engine/tools/flicker_scan.py <video>`: only motion, no set flicker (RULES 129).
- 1-fps contact sheet looked at: each line's action on screen, faces clear, graphics not over faces.

## 9. Render + ship
- Final: `py make_video.py final <slug>` (EEVEE 1080x1920; the owner dropped ray tracing 2026-11-29, `BM_CYCLES=1` stays available), then `compose.py`.
- Copy the deliverable to `videos/<date>-<slug>/video.mp4` (+ `socials.md`, `credits.md`); videos > 100 MB never go in git.
- Post with PostFast (PRODUCTION.md flow): upload → `create_posts` SCHEDULED for all 4 accounts with per-platform text, AI labels off, first comment → `approve_posts`. Log in SCHEDULE-NEW.md and MUSIC-LOG.md; add the topic to ideas.md.


## Cast + set sheet (RULES 138)
Before staging, write CAST-SETS.md in the clip folder: every person and place the script names, how they must look, and the character/set used. Build or re-dress anything that doesn't fit (uniforms, robes, grey hair for grandparents, rich places for rich people, real people's real hair/glasses). Check them in `py tools/cast_picture.py <names>` before the preview.


## Mute + listen tests (RULES 142-143, permanent)
- **Before voicing:** read the script as a listener only. Every "it", "that", comparison and number must make sense by ear alone ("eight times the field's money", not "eight times the field"; "if the field were all fives", not "in fives"). Anything that needs the picture to make sense gets rewritten.
- **After the final render:** `py brand/tools/mute_board.py <FINAL.mp4> <board.jpg>` → a reviewer who has NOT read the script retells the story from pictures alone; `py brand/tools/audio_board.py <clip> <listen.txt>` → a reviewer who has NOT seen the video retells it from sound alone. Fix every gap (one-scene re-renders with `story_render.py --segs`, sound-layer edits in gfx/sfx_cues.py), then schedule.
- Ambience: one steady bed per place; never switch beds inside the same place; name the files for what they sound like (stadium_crowd, not concert_crowd, at a stadium).


## Lighting + colour per scene (RULES 145)
Beat key `"look"` overrides the set's lighting: `day`, `golden` (golden hour, honey sky), `dusk` (sunset pink/purple), `night`, `neon` (magenta/cyan night, heavy bloom), `hall_night` (indoors after dark), `room`, `interior`, `hall`. Episode key `"grade"`: `vivid` / `warm` / `noir`. Plan contrast on purpose: hope/greed in warm golden light, the fall in cold night or prison light. Every episode has a "# RULES 145 upgrade" block in make_plan.py: looks per beat, extra extras, extra hero props.
