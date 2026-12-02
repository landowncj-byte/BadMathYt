# Build brief for one Bad Math Short (staging only, no final render)

Engine: C:\Users\cjlan\repos\BadMathYt\inbox\town-story-engine. It's local only: never commit or push it. Windows; use `py`. Blender 5.3 is at "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe".

Your clip folder is `bounce/clips/<clip>/`. It already has script.txt (clean words), script_voice.txt, timings.json, audio/vo_raw.mp3 (Titan) and audio/music.mp3. The planned beats and sets are in C:\Users\cjlan\repos\BadMathYt\research\2026-12-08\<story>\scenes.md.

## Mandatory standards
Read C:\Users\cjlan\repos\BadMathYt\RULES.md (the current rules, above all 142–176) and WHATIF-TEMPLATE.md, and follow them:
- Every episode is a trap-choice What If (rule 167). No real people. The money is the heart. Real numbers with sources.
- Live animation, never posed stills (rule 173): characters keep acting with their bodies; big, readable reactions and faces.
- Every clause is acted out on screen.
- Fewer, longer, moving shots (rule 158: about 2.5–3.5 s, one action per shot, camera moving with it); cuts land on the spoken word (rule 162). A new place is a clean cut.
- NO motion graphics (rule 154). Every number and word that matters is an in-world sign, board, screen or price tag.
- Hyper-detailed scenes; satisfying build-ups and one focal point per shot (rule 170); neat, centred, non-overlapping layout (rule 171). Any light adult innuendo in the script stays a wink only (rule 157).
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
3. Sound: gfx/sfx_cues.py with meme sounds from brand/sfx-library/memes (huh, bruh, oof, wow, metal_pipe, dun_dun_dun, sad_violin, augh, fbi_open_up), plus impacts and money sounds, each on the word it reacts to (rule 162).
   - Template: copy gfx/sfx_cues.py and gfx/compose.py from bounce/clips/mock15/gfx/.
   - Replace the CUES list, keep AMB = [], and copy timings.json into gfx/.
   - Run `py sfx_cues.py`.
4. One low-res look test of 2 beats: `cd bounce && py tools/story_render.py clips/<clip> --res 540x960 --samples 8 --segs 0,1`. LOOK at the frames and fix them. Don't run a final render.
5. Write C:\Users\cjlan\repos\BadMathYt\videos\<story>\socials.md in the format of videos/2026-12-01-pay-in-quarters/socials.md.
   - Descriptions say "Not financial advice."
   - No swears in titles.

Never touch core/anim.py, tools/plan_story.py, camera/shots.py, render/blender_render.py, render/sets.py, render/wind_grass.py, render/detail_pass.py or other clips.

Report in under 120 words: the check result, the shot count and anything unresolved.

## Retired 2026-11-30 (RULES 167, 175)
The fiction-story brief and REBUILD mode (rule 165 fiction rewrites) are retired: no new fiction episodes are built. Their text is in git history.

## WHAT IF mode (RULES 167-168, 2026-11-30) — the default for all new episodes
Read WHATIF-TEMPLATE.md first. Start by copying clips/field_vs_court/make_plan.py into the new clip and keep its 15-beat skeleton, shot recipes (S(...), HERO), blocking, cast (Tally, the mascot, as the kid: rule 176; + host "mayor") and blocking; pace and length now follow rules 158 and 176 (longer moving takes, about 2 minutes, 90 s pilot); swap only the two places, the money props, the numbers (as in-world boards/scoreboards/scale readouts, never overlays) and the words. Build the shot clock and jumbotron/scoreboard boards in-world. Ending: question line ≤ 2 s, then BROKENOMICS!, then a last shot matching shot 0 (loop). Copy gfx/sfx_cues.py from field_vs_court and re-cue its ~20 hits to the new words. Finish with a contact sheet next to FvC's.

## Celebrity parody cameos (RULES 180, 2026-12-01)
New builds (not already-built or already-voiced-and-building clips, unless it is nearly free) add 1-3 parody celebrity side characters with pun names (e.g. LeBron Fames) built as NEW characters (new_character.py; never edit existing ones): blocky cartoon with their signature look (jersey/number, hair colour, outfit, prop) and a name sign or jersey text with the pun name. They act in the story next to Tally (a kid in the line who picks wrong, the host, a fan). No photos, no real voices, nothing degrading. Prefer celebrities trending this week; list them in the clip's format.md.

## Comparison shots (RULES 182, 2026-12-01)
Every "A is as tall/big/heavy as B" line gets a dedicated shot of the two things side by side at true relative scale, centred, both fully in frame and in focus, nothing in front (characters step out). Build the missing landmark/object asset if needed. Every number board sits in the central safe area, big and held ≥ 1.5 s. Look at these shots specifically in the preview contact sheet.

## Motivated camera (RULES 187, 2026-12-01)
Every camera move needs a motive written in SHOTLIST.md: REVEAL (what new info), FOLLOW (which action), or PUSH (onto what). The subject stays fully framed, readable and unblocked through the whole move, and the end frame is at least as clear as the start. No moving from a good view to a worse one. The camera is always moving, and every move states its one message ("this push says: look how small the stack is"); shots may run longer so the message lands. No messageless drift.

## Storyboard, idea gate, adult tone, drone camera (RULES 193-196, 2026-12-02)
- Write STORYBOARD.md before make_plan.py: per shot the ONE message, the subject, the shot size/angle chosen for it, the emotion on faces (no default smiles), what changed. Read research/STORYBOARD-CRAFT.md first.
- format.md starts with the idea gate: EMOTIONAL / FINANCIAL / LITERAL / WHY WATCH. Fail one → drop the idea.
- Adult audience 18-35: adult money stakes, dry humor, Tally as a young adult; no kid whimsy.
- Clear shot always: nothing between camera and subject at any frame (occlusion check), drone-smooth moves, subject in the central third and in focus. Move the camera or delete the blocker.
- New props/sets/characters: generate a reference image first (image model), save it in the clip folder, build to match it.

## Concept art per shot (RULES 204)
After STORYBOARD.md and before make_plan.py: generate one concept image per shot (series style) into clips/<clip>/concept/shot_NN.png + CONCEPT-PAGES.jpg, then stage every shot to match its image. Note per shot what matches and what the engine can't do.

## Frame at the right scale (RULES 192, 2026-12-01)
Every comparison or zoom shot is framed so the larger compared thing just fills the frame (80-90%), with the reference object beside it at true scale. Never zoom out past it (an Empire State stack is not shown from orbit) and push in until a small thing fills the frame (apple-thin = apple-scale shot). Write each shot's target scale in SHOTLIST.md ("frame = 381 m tall") and check it on the preview sheet.

## Act out the consequence (RULES 188, 2026-12-01)
Every weight/size/time/effort consequence line becomes a 2-5 s acted mini-scene with Tally (or the kid who picked wrong) physically suffering it: straining at the bag that won't budge, the truck sagging as he shoves the pile on, knees buckling, the cart breaking, then the easy contrast (the winning option lifted in one hand). Numbers stay on in-world signs beside the action; a scale can appear, never instead of the struggle.
