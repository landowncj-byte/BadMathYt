# Bad Math: hand everything to the PC, then diagnose and rebuild the recipe there

## Context
The owner halted video production (2026-11-29) because the videos are doing badly, and wants the whole workflow moved to the Windows PC (RTX 5070) with the tools to pick up exactly where the cloud left off. Decisions made by the owner in this session:
- The 37 posts already scheduled through Tue 12/1 keep publishing. Nothing new is built until the diagnosis is done.
- The follower game uses pretend money.
- The owner switched this session to Fable 5.2 themselves, which overrides the old "no Fable" rule here.

The cloud session's job is now small: package everything, write the handoff, and stop. The research, the new recipe and the pilots run on the PC.

## What the numbers say (86 published posts, 11/24 → 11/29)
- **Reach never broke out.** Median impressions per post: YouTube 45, Instagram 133, TikTok 187, Facebook 211.
- **Retention is far under the 50% goal.** The 65–90 s videos average 10–25 s watched (about 15–30%). Facebook averages 3–9 s.
- **Almost no engagement.** 1 share across all 86 posts; nearly every comment is our own first comment.
- **Best performers:** fake prince on IG (1,454 impressions, 32 s average, 24% skip), two buttons on IG (1,253, 18 s, 3 real comments), weight-vs-height on YouTube (996, 38 s).

## The two reference reels (read from the cloud; captions only, the video is behind Instagram's login)
1. **`DgND_hqBSWJ` — "the dopamine addiction loop"** (bruno.ai.made.easy). This becomes the permanent script structure:
   1. Stakes: a character to root for, something at risk, urgency.
   2. The big question: enough context that a question forms in the viewer's mind.
   3. The head fake: lead them to expect A, then snap to B.
   4. The re-hook: open the next loop the moment the last one closes.
   "Good stories run one loop. Great stories run loops one after another. Every loop starts with a hook."
2. **`DdXP2FTOhfj` — most-used sounds** (viewcci) for four video types: informational, challenge, motivation, deep. The actual song list is only in the video, so it is read on the PC.
3. On the PC, both reels get the full frame-by-frame pass with `video-gen-skills:reverse-any-video` and `breakdown` (the owner's logged-in browser or yt-dlp can fetch them).

## Step 1 — Handoff kit (the only work left in the cloud)
1. **Stop production in the cloud.** Disable the "Bad Math daily build" scheduled task (`trig_01AxWKDeui5AqNP2bAbWCAk4`) and the 6-hour check-up. Keep the comment sweep running in the cloud so comments still get answered. Skip the stale queued firings except one comment sweep.
2. **Put everything in the GitHub repo** (`landowncj-byte/BadMathYt`, already the single source of truth):
   - Commit and push the 33 uncommitted files (3 rendered week-2 topics included).
   - Save this week's raw analytics to `research/diagnosis-2026-11/analytics-2026-11-29.json` plus the summary table.
   - Copy this plan into the repo as `PLAN-RESET.md`.
   - Add the video-skills plugin zip (15 MB, from the 11/24 upload) under `tools/` so the PC has the same skills.
   - Run `python3 archive/export.py --raw` so the full conversation history is in `archive/`.
3. **Write `LOCAL-SETUP.md` and `setup.ps1`** (replacing `RENDER-ON-PC.md`):
   - Installs: Git, Node 22, ffmpeg, Python 3.12, yt-dlp; `npm install` and Chromium in `brand/engine-v2`; Python packages for voice alignment (faster-whisper, soundfile, numpy).
   - Fix the one cloud-only path: the voice script is called with `/root/tts/.venv/bin/python`; the guide gives the Windows equivalent.
   - GPU rendering: `BM2_GPU=1`, already supported in `brand/engine-v2/bm2.cjs`.
   - Connectors: PostFast and ElevenLabs must be connected in Claude Code on the PC; the guide lists the steps and the four account ids.
   - Tools the owner asked for (I have not read their code, so the guide says to review before installing):
     - graphify: `pip install graphifyy`, then `graphify install`.
     - Rust Token Killer: release binary from rtk-ai/rtk, then `rtk init -g`. Windows support is unconfirmed.
     - ponytail: `/plugin marketplace add DietrichGebert/ponytail`, then `/plugin install ponytail@ponytail`.
4. **Write `RESUME.md`:** one prompt the owner pastes into Claude Code on the PC. It tells the local session to read `HANDOFF.md`, `RULES.md`, `PLAN-RESET.md` and `research/diagnosis-2026-11/`, confirms production is halted, and starts Step 2.
5. **Update `RULES.md`** (117 onward) and `HANDOFF.md` §7:
   - Decoded needs a real licensed photo of the person in the opening seconds; no photo means a new topic.
   - Production halted until a pilot passes the retention gate.
   - Something new on screen every 3–5 s.
   - Scripts follow the four-step loop chain above.
   - Week-2 topics frozen. Disqualified by the photo rule: Antwerp, Great Train Robbery, Brink's, Hatton Garden, Wells Fargo, Tinder Swindler, World Cup.
6. **The Town Story Engine zip does not need uploading.** On the PC the owner drops it into the project folder (for example `inbox/`), and the local session reads it from disk, whatever its size.

## Step 2 — Diagnosis (on the PC)
Output: `research/diagnosis-2026-11/FINDINGS.md`, shown to the owner before any rebuild.
1. Our own videos: frame-by-frame comparison of the winners (fake prince, two buttons, weight-vs-height) against the worst six, with cut rate from ffmpeg scene detection.
2. Niche research: 100 videos per platform on YouTube, Instagram and TikTok (money stories, cons, what-ifs). Stats on all 300; deep frame-by-frame read of the top 10 and bottom 10 per platform.
3. Documentary references: how real crime documentaries and mystery channels script, pace and design; camera angles and character positioning.

## Step 3 — New recipe (on the PC)
- **Loop chain** (`brand/LOOP-CHAIN.md`) with a check in `brand/tools/script_gate.py`: every line sits inside an open loop, and a new loop opens before the last closes.
- **3–5 s rule:** a lint on `build/scene.js` fails any stretch over 5 s with no cut, move or new element.
- **Winner patterns** from fake prince and two buttons carried into the script and build briefs.
- **Documentary look for Decoded** in `brand/engine-v2`: sharp corners instead of rounded cards, case-file typography, evidence-board layouts. Face circles sized from each photo's face box; arrows drawn as real arrows with heads.
- **One cohesive voice:** one Owen take per cut, no splicing, and a check for jumps in level or tone before mixing (`brand/engine-v2/mix.py`).
- **Retention gate** (`brand/agents/retention-gate.md`): a separate reviewer whose only job is to find every moment a viewer could scroll. On a fail it sends the video back to the phase that owns the problem and re-checks until it passes. It cannot guarantee 50% retention; its predictions are compared with real analytics after each post and tuned.

## Step 4 — Pilots, shown to the owner before anything posts
1. Two-buttons remake: same hook and opening, new recipe, Owen voice, new look.
2. Mona Lisa thief, fully animated with the Town Story Engine: its animation, characters and scene system separated from its scripts and topics.
3. Iterate with the owner until repeatable; only then resume the schedule.

## Step 5 — Sound, and the follower game
- **Meme sounds skill** (`brand/skills/meme-sounds/`) built on `brand/MEMES.md` and `brand/memes/`.
- **Library growth:** extend `brand/sfx-library/add_music.py` (free-licence sources only) from 226 items to several hundred beds and effects, tagged by mood.
- **Popular songs** cannot be downloaded into our files (copyright claims and strikes). They stay in each platform's own music library, added in-app, guided by the list from the viewcci reel.
- **Follower game, "The Vault"** (`brand/FOLLOWER-GAME.md`): every follower adds pretend money to a shared vault; at milestones the audience votes in the comments on a keep-it-or-risk-it dilemma, and the vault can be lost. A weekly update video shows the state. Counts come from PostFast `get_follower_history`.

## Verification
- Step 1: `list_triggers` shows the daily build and check-up disabled; `git status` is clean and the push succeeded; `list_posts` still shows the scheduled posts; a fresh clone contains `RESUME.md`, `LOCAL-SETUP.md`, `setup.ps1`, `PLAN-RESET.md` and the analytics file.
- On the PC: `setup.ps1` finishes, `node brand/engine-v2/bm2.cjs check brand/engine-v2/demo-characters` compiles, and a 30-frame GPU test render matches a CPU frame.
- Later steps: the loop check and the 5 s lint fail on an old script and pass on the pilot; the retention gate ranks fake prince above a known flop; the owner approves both pilots.
