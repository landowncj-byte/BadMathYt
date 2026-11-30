# Build brief for one Bad Math Short (staging only, no final render)

Engine: C:\Users\cjlan\repos\BadMathYt\inbox\town-story-engine. It's local only: never commit or push it. Windows; use `py`. Blender 5.3 is at "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe".

Your clip folder is `bounce/clips/<clip>/`. It already has script.txt (clean words), script_voice.txt, timings.json, audio/vo_raw.mp3 (Titan) and audio/music.mp3. The planned beats and sets are in C:\Users\cjlan\repos\BadMathYt\research\2026-12-08\<story>\scenes.md.

## Mandatory standards
Read C:\Users\cjlan\repos\BadMathYt\RULES.md rules 135–166 and follow them:
- FICTION with invented names only, no real people. The money is the heart of the story. What Ifs use real numbers with sources.
- Unhinged, funny acting: huge reactions and faces.
- Every clause is acted out on screen.
- Shots last 1–2 s, varied, back to back (rule 158). The engine swoops between shots inside a place; a new place is a clean cut.
- NO motion graphics (rule 154). Every number and word that matters is an in-world sign, board, screen or price tag.
- Hyper-detailed scenes. The light adult innuendo in the script stays a wink only (rule 157).
- Safe zone: x 70–890, y 290–1240.
- Avoid wide shots where a small subject leaves the bottom half of the frame empty. Use 3/4 angles and closer framing.
- When a character stands on a prop, frame the character, not the prop. To raise an actor onto a podium, use the place 4th value -2.2 and plan "belly": false.
- No real logos or brand badges.

## Reuse first
Use existing sets, props and characters wherever possible:
- sets: render/setlib/
- props: BUILDERS in render/proplib*.py
- characters: assets/avatars_classic/

Build only what is truly missing, in a NEW file bounce/render/proplib_<clip>.py:
- Register it with 2 lines appended at the very END of render/proplib.py.
- Append propinfo entries to core/propinfo.py.
- ALWAYS start appended text with a newline, then verify from bounce/:
  `py -c "import ast;ast.parse(open('core/propinfo.py',encoding='utf-8').read());ast.parse(open('render/proplib.py',encoding='utf-8').read())"`

Characters: make them with new_character.py. Never re-run another clip's costume script. NEVER run tools/cast_picture.py: it overwrites the shared lineup images.

## Steps
1. Write SHOTLIST.md.
2. Write make_plan.py, then run `py make_plan.py` and `py make_video.py check <clip>`. The check must report 0 problems.
3. Sound: gfx/sfx_cues.py with meme sounds from brand/sfx-library/memes (huh, bruh, oof, wow, metal_pipe, dun_dun_dun, sad_violin, augh, fbi_open_up), plus impacts and money sounds, each on the word it reacts to, landing on a music beat where possible (rule 162: read audio/beats.json).
   - Template: copy gfx/sfx_cues.py and gfx/compose.py from bounce/clips/mock15/gfx/.
   - Replace the CUES list, keep AMB = [], and copy timings.json into gfx/.
   - Run `py sfx_cues.py`.
4. One low-res look test of 2 beats: `cd bounce && py tools/story_render.py clips/<clip> --res 540x960 --samples 8 --segs 0,1`. LOOK at the frames and fix them. Don't run a final render.
5. Write C:\Users\cjlan\repos\BadMathYt\videos\<story>\socials.md in the format of videos/2026-12-01-pay-in-quarters/socials.md.
   - Fiction descriptions say "Fictional story. Any resemblance is coincidence. Not financial advice."
   - No swears in titles.

Never touch core/anim.py, tools/plan_story.py, camera/shots.py, render/blender_render.py, render/sets.py, render/wind_grass.py, render/detail_pass.py or other clips.

Report in under 120 words: the check result, the shot count and anything unresolved.

## REBUILD mode (rule 165 rewrites, 2026-11-30)
If the clip folder already has make_plan.py and SHOTLIST.md from an earlier version, this is a REBUILD:
- The new script.txt / timings.json replace the old ones. Old word indexes ("wN") are now WRONG.
- Keep and reuse the clip's existing props, sets, characters and sfx sounds. Rewrite SHOTLIST.md and make_plan.py for the new words with a clear visual storyline: each spine step (hook question, setup, escalating numbers, twist, payoff, viewer choice) gets an unmistakable picture, and every number is an in-world sign.
- Rewrite gfx/sfx_cues.py CUES for the new words; copy the new timings.json into gfx/.
- Delete segs/*/frames before the look test.

## WHAT IF mode (RULES 167-168, 2026-11-30) — the default for all new episodes
Read WHATIF-TEMPLATE.md first. Start by copying clips/field_vs_court/make_plan.py into the new clip and keep its 15-beat skeleton, shot recipes (S(...), HERO), blocking, cast (kid "jax" + host "mayor") and pace; swap only the two places, the money props, the numbers (as in-world boards/scoreboards/scale readouts, never overlays) and the words. Build the shot clock and jumbotron/scoreboard boards in-world. Ending: question line ≤ 2 s, then BROKENOMICS!, then a last shot matching shot 0 (loop). Copy gfx/sfx_cues.py from field_vs_court and re-cue its ~20 hits to the new words. Finish with a contact sheet next to FvC's.
