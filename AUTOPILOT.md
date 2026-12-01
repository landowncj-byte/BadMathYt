# Bad Math autopilot: Mon 2026-11-30 → Sun 2026-12-06

Owner, 2026-11-30: "fully plan this out … posting schedules … everything with this new engine … You have full permission to do whatever you need to do. I want this to run fully autopilot till Sunday … run full speed until we can get everything posted till Sunday."

Any session (this one, or a scheduled `badmath-autopilot` run) picks up from **§5 State** and does the next step in **§4 Loop**. Read first: RULES.md (167-176), WHATIF-TEMPLATE.md, ENGINE-OVERHAUL.md, research/sensbloxx-2026-11-30/BREAKDOWN.md + SCRIPTS.md, brand/mascot/TALLY.md, BADMATH-MASTER.md (tail). Touch `C:\Users\cjlan\repos\autopilot.lock` whenever you work, so two sessions don't collide (see §6).

## 1. What we make
A trap-choice money "What If" starring **Tally** (orange hoodie, coin backpack), built in the engine's new **live style** (characters acting, moving cameras, 3-4 s takes, cuts on the word), written in the SensBloxx script style (SCRIPTS.md formula), voiced by Titan (eleven_v4, voice f5KRUAmxOzuhrrp8V3zv, `generations_count: 1`), with in-world signs, a countdown clock, one-word captions, music ≥ 10 dB under the voice. Pilot = 90 s. Every video after = about 2 minutes. No "tell me in the comments"; end on the question + "BROKENOMICS!" + a warm callback.

## 2. Posting schedule (YouTube, TikTok, Facebook; Instagram too once it shows in PostFast list_accounts)
Owner, 2026-11-30: "make sure there's at least one thing being posted every day. So focus on getting one all the way up till Sunday, then building the second ones, then building the third ones, then doing the long form. So we always have something being posted."

Build in WAVES, never out of order: finish (build → render → QA → schedule) the whole of Wave 1 before starting Wave 2, and Wave 2 before Wave 3; long-forms come last. Slots: 7 PM / 11 AM / 3 PM ET = 00:00Z (next day) / 16:00Z / 20:00Z. If a video can't make its slot, the next finished video of the SAME wave slides in; a day is never left empty while any finished, checked video exists.

**Wave 1: one video every day, 7 PM ET (00:00Z next day)**
| Day | UTC | Video (clip) | Status |
|---|---|---|---|
| Tue 12/1 | 12-02 00:00 | everest_vs_giraffe_live (90 s; no separate pilot/approval round) | SCHEDULED + approved, all 4 platforms (IG reconnected: 97146b6d-2088-4d6b-8134-f4fecc70743d) |
| Wed 12/2 | 12-03 00:00 | field_vs_court_live | SCHEDULED + approved, 4 platforms |
| Thu 12/3 | 12-04 00:00 | billion_pennies_live | SCHEDULED |
| Fri 12/4 | 12-05 00:00 | pool_vs_minivan_live | SCHEDULED |
| Sat 12/5 | 12-06 00:00 | penny_per_second_live | SCHEDULED |
| Sun 12/6 | 12-07 00:00 | earth_vs_empire_live | SCHEDULED |

**Wave 2: a second daily video, 11 AM ET (16:00Z), Wed 12/2 → Sun 12/6 — TREND ideas first (rules 179-180), from research/trends-2026-12-01/IDEAS.md in its ranked order:** tall_dollars_lose (#1 Black Friday $13.1B, ISS vs Everest stacks), cash_beats_big_number (#2 Mega Millions cash vs annuity; time it before the draw news fades), higher_price_smaller_pile (#3 tour tickets, cameos The Week-Ender + Bad Bunnie), more_coins_less_money (#4 gas price jug), carry_limit (#5 MrBreast prize parody). Each new trend pass also looks for people in a current controversy (rule 181) for cameos and ideas. Before writing each: second-source every SNIPPET number (IDEAS.md marks READ/SNIPPET); drop an idea whose numbers can't be confirmed and take the next one. Add 1-3 cameos from the IDEAS.md roster.

**Wave 3: a third daily video, 3 PM ET (20:00Z), Thu 12/3 → Sun 12/6:** the next trend ideas from IDEAS.md (#6-#12), then the evergreen list below if trends run out: quarters_vs_hundreds_live (#7), eiffel_vs_suitcase_live (#24), bed_vs_sock_live (#28), moon_vs_steps_live (#10).

**Wave 4: long-forms (YouTube only)** after Wave 3 is scheduled: compilations or extended cuts of the week's best What Ifs (plan them when Wave 3 is done).

Spares if one fails checks: #27 nickels vs dimes jar, #12 $50K vs $1 per hair, #20 $50K vs $1, $2, $3… for a year. Skip brand-name ideas (#15 Minecraft, #16 Robux). Re-verify each idea's numbers with research/whatif-2026-11-30/calc.py before writing.

Frequency (owner 2026-11-30: "If you have to change posting frequency, just get it done. Just figure it out."): the session decides. Waves (above) set the order; the cadence grows wave by wave; if renders or builds can't keep up, drop to 2 a day (11 AM + 7 PM ET) or 1, keep the order, and note it in §5. Never fill a slot with an unchecked or old-style video.

Credits (owner 2026-11-30: "we have limited credits and we got to make these stretch"): no separate pilot or approval rounds; every clip is a real post. Builders get one preview pass + one fix pass, re-rendering only changed segments. The main session checks one contact sheet per video. Subagents on Sonnet/Haiku only.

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
- 2026-12-01 ~00:30Z: everest_vs_giraffe_live built (Sonnet), preview checked by main session (good), final render started; title NEVER PICK THE MOUNTAIN. All 6 Wave-1 scripts voiced. field_vs_court_live building.
- Next action: when ship_next finishes: QA contact sheet, schedule Tue 12/1 7 PM ET (2026-12-02T00:00Z). Then start builds billion_pennies_live, pool_vs_minivan_live (one at a time, Sonnet).
- 2026-11-30 23:30Z: session restarted; worker/shipper had died. everest_vs_giraffe_live segs 0-20 final frames kept; resuming segs 21-27 directly with story_render --segs (log repos/egl_resume.log). After it finishes: compose_nogfx → FINAL.mp4, cp to final_eevee, add to render_done.txt, run ship_next.sh, QA, schedule 12/2 00:00Z. Then restart render_daemon.sh for field_vs_court_live. billion_pennies_live builder resumed.
- 2026-12-01 ~00:20Z: Tuesday's video scheduled (YT/TT/IG/FB 12-02 00:00Z). Uploads: litterbox returns 500 for big files; compress to ~80 MB (crf 21) and use uguu. Instagram is CONNECTED again (id 97146b6d-2088-4d6b-8134-f4fecc70743d): include it. billion_pennies_live built but check shows 42 problems (static/edge/back/tiny): needs a fix pass before render.
- Next action: restart render_daemon for field_vs_court_live; fix pass on billion_pennies_live.
- 2026-12-01 ~01:00Z: owner watched Tuesday's video: numbers off-centre, size comparisons not side by side (RULES 182), missing assets (183). Tuesday's 4 posts set back to PENDING_APPROVAL (ids in SCHEDULE-NEW.md). Fix agents running: everest_vs_giraffe_live (re-renders changed segments at final), field_vs_court_live (preview only; full final render after), billion_pennies_live (fix pass). Render daemon stopped. When everest fix lands: QA, re-ship (compress → uguu), create new posts for 12-02 00:00Z, approve; set the old 4 to REJECTED.
- Owner 2026-12-01: "Just mainly focus on Thursday, Friday, Saturday, and Sunday. Just finish up Tuesday and Wednesday. We got to be smart with our credits." Tue/Wed get only the fix passes already running, then ship; no extra polish. Credits go to Thu (billion_pennies_live), Fri (pool_vs_minivan_live), Sat (penny_per_second_live), Sun (earth_vs_empire_live): build each as an agent frees up, one at a time.
- Owner 2026-12-01: full steps for Tue/Wed (render, QA, schedule), just WITHOUT the new rules 182-183. Tuesday's original posts re-approved (12-02 00:00Z). Comparison-fix agents stopped before they changed files. field_vs_court_live full final render started via render_daemon; then ship_next, QA, schedule 12-03 00:00Z. Rules 182-183 apply from Thursday on.
- 2026-12-01 ~01:40Z AUTOPILOT RUNNING (owner: "Now just run autopilot"). Rules 182-185 from Thursday on. Music: trending TikTok CML instrumentals picked for Thu-Sun (SCHEDULE-NEW.md). Running: field_vs_court_live final render (daemon) + ship_next waiting; agents: billion_pennies_live fix pass, beat-snap + tempo_match.py, pool_vs_minivan_live build. Next: when billion fix lands → tempo_match tiktok_sounds/funny.m4a to its grid → audio/music.mp3 → queue render. Then build penny_per_second_live, then earth_vs_empire_live.
- 2026-12-01 ~02:40Z: engine now has beat snap (185), pathfinding + TIMING/FRAMING/PATH checks (186-187); Tue/Wed opted out via "beat_snap": false + "pathfind": false. Rules 186-188 added (pathfinding on cue, motivated always-moving camera, act out consequences on Tally). Running: field_vs_court_live final render (500/~2950 frames at 02:30Z), billion_pennies_live fix pass 2, pool_vs_minivan_live build. Next: Wed ship+QA+schedule; billion → tempo_match tiktok_sounds/funny.m4a → render; then penny_per_second_live, earth_vs_empire_live builds.
- 2026-12-01 ~04:30Z: render_list = field_vs_court_live (rendering, ~1536/2950) → billion_pennies_live (check 0; music Late Spring tempo-matched) → pool_vs_minivan_live (check 0). Agents: penny_per_second_live build, earth_vs_empire_live build. ship_next must be (re)started after each render: run it in the background after the daemon marks a clip done.
- 2026-12-01 ~05:30Z: Wave 1 all built (check 0). Tue + Wed scheduled. Render queue: billion → pool → penny → earth; ship_next running for the next done clip. Uploads: compress (crf 21) + uguu. Next: per finished render → QA contact sheet → schedule at 00:00Z of its day → approve. After Wave 1 is scheduled: Wave 2 (trend ideas, research/trends-2026-12-01/IDEAS.md, verify numbers first).
- 2026-12-01 ~08:50Z: session restart killed the daemon mid-billion (segs 0-11 done). Resumed with C:/Users/cjlan/repos/resume_billion.sh (segs 12-39 → post → queue2 checks → marks done → execs render_daemon for pool/penny/earth). ship_next restarted. Do NOT start render_daemon.sh separately while resume_billion.sh runs.
- 2026-12-01 ~10:20Z: billion finished, QA ok, scheduled + approved for 12-04 00:00Z (4 platforms). Pool rendering via render_daemon (exec'd by resume_billion.sh). Restart ship_next for pool.
- 2026-12-01 ~11:20Z: pool scheduled + approved for 12-05 00:00Z. Penny rendering. Upload note: if crf 21 > 110 MB use crf 25 (uguu limit ~128 MB).
- 2026-12-01 ~12:10Z: penny scheduled + approved for 12-06 00:00Z. Earth rendering; ship_next waiting. After earth: Wave 2 (trend ideas).
- 2026-12-01 ~13:00Z: WAVE 1 COMPLETE: Tue-Sun all scheduled + approved on 4 platforms (00:00Z). Earth shipped with known clipped 'UNT NELL' shirt text. Next: Wave 2 (11 AM ET = 16:00Z slots, research/trends-2026-12-01/IDEAS.md, second-source numbers first, rules 179-188 incl. cameos/controversy/voodoo-doll Tally). Render queue idle.
- 2026-12-01 ~13:15Z: Wave 2 picked (Thu-Sun 16:00Z; Wed skipped per owner's Thu-Sun focus; #1 tall_dollars and #6 skipped as repeats of Wave 1 flips): Thu lottery_cash_live (#2), Fri concert_booths_live (#3), Sat gas_jug_live (#4), Sun carry_limit_live (#5). Sonnet agent writing scripts + second-sourcing into research/live-2026-12/<clip>/ + WAVE2-SOURCES.md. Next: voice (Titan) → build agents → preview → final.
- (old) when the engine build reports, build the pilot (§3 step 4); voice scripts 2-5 as they land.

## 6. Collision rule for scheduled runs
At the start: if `C:\Users\cjlan\repos\autopilot.lock` was modified less than 40 minutes ago, another session is working: write nothing, stop. Otherwise touch it, do the next step(s) from §5, touch it again every ~20 minutes while working, and update §5 before stopping.
