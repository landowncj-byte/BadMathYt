# Bad Math autopilot: Mon 2026-11-30 → Sun 2026-12-06

Owner, 2026-11-30: "fully plan this out … posting schedules … everything with this new engine … You have full permission to do whatever you need to do. I want this to run fully autopilot till Sunday … run full speed until we can get everything posted till Sunday."

Any session (this one, or a scheduled `badmath-autopilot` run) picks up from **§5 State** and does the next step in **§4 Loop**. Read first: RULES.md (167-176), WHATIF-TEMPLATE.md, ENGINE-OVERHAUL.md, research/sensbloxx-2026-11-30/BREAKDOWN.md + SCRIPTS.md, brand/mascot/TALLY.md, BADMATH-MASTER.md (tail). Touch `C:\Users\cjlan\repos\autopilot.lock` whenever you work, so two sessions don't collide (see §6).

## 1. What we make
A trap-choice money "What If" starring **Tally** (orange hoodie, coin backpack), built in the engine's new **live style** (characters acting, moving cameras, 3-4 s takes, cuts on the word), written in the SensBloxx script style (SCRIPTS.md formula), voiced by Titan (eleven_v4, voice f5KRUAmxOzuhrrp8V3zv, `generations_count: 1`), with in-world signs, a countdown clock, one-word captions, music ≥ 10 dB under the voice. Pilot = 90 s. Every video after = about 2 minutes. No "tell me in the comments"; end on the question + "BROKENOMICS!" + a warm callback.

## 2. Posting schedule (YouTube, TikTok, Facebook; Instagram too once it shows in PostFast list_accounts)
Slots are 11 AM / 3 PM / 7 PM ET = 16:00Z / 20:00Z / 00:00Z (next day). One video per slot, in this order. If a video isn't finished and checked 30 minutes before its slot, the slot is skipped and the order slides (never post an unchecked or old-style video; quality beats the slot).

| # | Slot (ET) | UTC | Video (clip name) | Idea (research/whatif-2026-11-30/COMPETITORS.md) |
|---|---|---|---|---|
| 1 | Tue 12/1 11 AM | 12-01 16:00 | **PILOT 90 s** everest_vs_giraffe_live | #2 Everest of pennies vs giraffe of $100s |
| 2 | Tue 12/1 7 PM | 12-02 00:00 | field_vs_court_live | our best: field of $1s vs court of $100s (2-min remake) |
| 3 | Wed 12/2 11 AM | 12-02 16:00 | billion_pennies_live | #25 a billion pennies vs $100 million |
| 4 | Wed 12/2 3 PM | 12-02 20:00 | pool_vs_minivan_live | #8 pool of $1s vs minivan of $100s |
| 5 | Wed 12/2 7 PM | 12-03 00:00 | penny_per_second_live | #9 $1M vs a penny for every second you've been alive |
| 6 | Thu 12/3 11 AM | 12-03 16:00 | earth_vs_empire_live | #1 $1s around the Earth vs $100s as tall as the Empire State |
| 7 | Thu 12/3 3 PM | 12-03 20:00 | quarters_vs_hundreds_live | #7 50 lb of quarters vs 1 lb of $100s |
| 8 | Thu 12/3 7 PM | 12-04 00:00 | ants_vs_billionaires_live | #23 every billionaire vs a penny per ant |
| 9 | Fri 12/4 11 AM | 12-04 16:00 | eiffel_vs_suitcase_live | #24 Eiffel Tower of $1s vs a carry-on of $100s |
| 10 | Fri 12/4 3 PM | 12-04 20:00 | bed_vs_sock_live | #28 king bed of $1s vs a sock of $100s |
| 11 | Fri 12/4 7 PM | 12-05 00:00 | moon_vs_steps_live | #10 $1 per mile to the Moon vs $1 per step in your life |
| 12 | Sat 12/5 11 AM | 12-05 16:00 | sticker_trap_live | #18 two 50%-off stickers vs one 80%-off |
| 13 | Sat 12/5 3 PM | 12-05 20:00 | heartbeat_vs_million_live | #30 $1M vs $1 per heartbeat this year |
| 14 | Sat 12/5 7 PM | 12-06 00:00 | liberty_vs_grocery_bag_live | #5 Statue of Liberty of $1s vs a grocery bag of $100s |
| 15 | Sun 12/6 11 AM | 12-06 16:00 | dump_truck_vs_lunchbox_live | #6 dump truck of pennies vs a lunchbox of $100s |
| 16 | Sun 12/6 3 PM | 12-06 20:00 | mansion_vs_minute_live | #21 $5M mansion vs $1 every minute for 10 years |
| 17 | Sun 12/6 7 PM | 12-07 00:00 | world_penny_live | #22 $50M vs a penny from everyone on Earth |
Spares if one fails checks: #27 nickels vs dimes jar, #12 $50K vs $1 per hair, #20 $50K vs $1, $2, $3… for a year. Skip brand-name ideas (#15 Minecraft, #16 Robux). Re-verify each idea's numbers with research/whatif-2026-11-30/calc.py before writing.

Frequency (owner 2026-11-30: "If you have to change posting frequency, just get it done. Just figure it out."): the session decides. Start at 1 a day until the pilot passes the live checks (DETAILS.md: SensBloxx posts every ~2.6 days and quality beats volume), then ramp to 2-3 a day as the pipeline proves it can hold the bar; if renders or builds can't keep up, drop to 2 a day (11 AM + 7 PM ET) or 1, keep the order, and note it in §5. Never fill a slot with an unchecked or old-style video.

Capacity: a 2-minute video at 24 fps ≈ 2,880 frames ≈ 1.6-2.8 h of render on this PC, one at a time; builds take 30-60 min of agent time. 3 a day fits if the render queue never sits idle. Keep at most 3 agents (agent-budget memory); one writes scripts ahead, two build. All subagents run on Sonnet (building, scripts, review) or Haiku (mechanical jobs); never the main model (owner 2026-11-30: lower credit usage, same quality). The main session judges quality itself.

## 3. Today (Mon 11/30), in order
1. Engine pilot-minimum build finishes (agent; proof clip research/sensbloxx-2026-11-30/live_test.mp4). Look at its contact sheet. If the live style works, continue; if not, fix the worst problem first (one more agent pass).
2. Tally finishes (brand/mascot/tally_sheet.png). Look at it; fix if off-model. Send the sheet to the owner (SendUserFile) but don't wait for approval.
3. Script analysis finishes (SCRIPTS.md with the 90 s pilot script). Check its facts against calc.py; save to research/live-2026-12/everest_vs_giraffe_live/; voice with Titan (one take); `R=live-2026-12 bash C:/Users/cjlan/repos/voice_setup.sh <clip> <url>`.
4. Build the pilot in live style (agent, WHAT IF mode + ENGINE-OVERHAUL.md action-beat spec; reuse the everest_peak / savanna sets and props from clips/everest_vs_giraffe; cast Tally as "kid"; host = the top-hat mayor re-dressed, or Baron Von Broke if built). `make_video.py check` to 0 problems including the motion gate.
5. Render (restart the worker: `cd /c/Users/cjlan/repos && bash render_daemon.sh` in the background; add the clip to render_list.txt). Kill stray Blender first (render-orphans memory).
6. QA (§4.6), ship (`bash /c/Users/cjlan/repos/ship_next.sh`), schedule into slot 1, approve.
7. While the pilot renders: write and voice scripts 2-5, start builds 2 and 3.

## 4. The loop, per video
1. **Script**: SensBloxx formula from SCRIPTS.md (world rule → three examples → "but here's the weird part" = the flip fact → Tally's greed → planted line → trigger ~35% → everyone picks the obvious one and loses → payoff math → physical twist → when the obvious one would win → warm callback → the question → "BROKENOMICS!"). About 2 minutes at their pace. Exact numbers from calc.py, said by ear, exact twins on signs. Grade 3-4 words; no strong swears in the first 7 s. Save to research/live-2026-12/<clip>/script.txt + script_voice.txt + format.md.
2. **Voice**: Titan, eleven_v4, one take; voice_setup.sh; copy a music bed to audio/music.mp3 (brand/sfx-library/music; cinematic/quirky bed).
3. **Build**: one agent per clip, live style, action beats, Tally + host, sets/props reused first; in-world clock, boards, build-ups; sfx in every pause; check = 0 problems + motion gate; look test of 3 segments.
4. **Render**: append to C:\Users\cjlan\repos\render_list.txt; the worker renders in order.
5. **Ship**: ship_next.sh (music-level gate, thumbnails via titles.txt: add `clip|whatif-<slug>|THUMB TITLE` first, uploads). Socials in videos/whatif-<slug>/socials.md (title = the question).
6. **QA before scheduling** (never skip): a contact sheet (fps=0.5, tile 7xN) looked at frame by frame: Tally on-model; characters acting in every shot; no clipping/overlap; text centred and inside the safe zone; the story readable muted; ending within ~2 s of the question; music ≥ 10 dB under (the shipper prints BALANCE). Fix and re-render the bad segments if needed.
7. **Schedule**: PostFast upload_from_url (video, cover, thumb) → create_posts (YouTube with youtubeThumbnailKey + youtubeTitle, Short, AI flags false; TikTok + Facebook Reel with coverImageKey; Instagram Reel if connected) at the slot time → approve_posts (standing owner authorization). Log the IDs in SCHEDULE-NEW.md and the state below; commit and push docs.
8. Every ~3 h the performance review task appends learnings; fold real ones into RULES.md (rule 175 hygiene).

## 5. State (update after every step)
- 2026-11-30 20:15Z: plan written. Running: engine pilot-minimum build, Tally build, SensBloxx script analysis. Render worker stopped. Nothing scheduled except Fort Knox (published/11-30 20:00Z).
- 2026-11-30 20:55Z: Tally built (cast key `tally`, face `greedy`; brand/mascot/TALLY.md + sheets sent to owner). Scheduled task badmath-autopilot created (hourly). Still running: engine pilot-minimum build, script analysis.
- 2026-11-30 ~22:00Z: SCRIPTS.md done (SensBloxx writing formula). Pilot script research/live-2026-12/everest_vs_giraffe_live voiced (Titan, 89.4 s, music in). Running: engine pilot-minimum build (restarted), faces/details audit DETAILS.md (restarted), scripts 2-5 (field_vs_court_live, billion_pennies_live, pool_vs_minivan_live, penny_per_second_live). Owner: no other-model tools; keep going as is.
- 2026-11-30 ~22:40Z: DETAILS.md done (faces + unnoticed details + 40-row gap table); RULES 178 holds the targets; master loudness now -11 LUFS (compose_nogfx). Titles from now: 3-5 words, Title Case, rule/warning style, no emoji. Running: engine live build (got the new camera-motion/caption/act targets), 16 new face decals (Sonnet). Scripts 2-5 voicing: see research/live-2026-12/PENDING_VOICES.md.
- 2026-11-30 ~23:00Z: 16 new faces done (deadpan, look_left/right/up/down, listen, content, skeptic, hollow, noface, googly, laugh, gag, awe, squeeze, smirk_side; brand/mascot/faces_all.png). Scripts 2-5 voiced + music: field_vs_court_live 122.9 s, billion_pennies_live 116.2 s, pool_vs_minivan_live 114.4 s, penny_per_second_live 111.8 s. Pilot voiced 89.4 s. All waiting on the engine live build.
- 2026-11-30 ~23:30Z: ENGINE LIVE STYLE DONE (pilot minimum): STORY_PIPELINE.md 'Live style'; live_test passes; ~0.7 s/frame at final quality; old clips unchanged. Pilot build agent (Sonnet) running on everest_vs_giraffe_live.
- Next action: when the pilot build reports: final render, QA, schedule. Meanwhile start builds of field_vs_court_live / billion_pennies_live (Sonnet, copy the pilot's patterns).
- (old) when the engine build reports, build the pilot (§3 step 4); voice scripts 2-5 as they land.

## 6. Collision rule for scheduled runs
At the start: if `C:\Users\cjlan\repos\autopilot.lock` was modified less than 40 minutes ago, another session is working: write nothing, stop. Otherwise touch it, do the next step(s) from §5, touch it again every ~20 minutes while working, and update §5 before stopping.
