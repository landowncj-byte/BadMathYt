# RULES.md — every rule and correction the owner has given (Bad Math)

**Read this before writing a script, directing a build, or queuing a post.** Newest wording wins. STYLE.md / PRODUCTION.md explain the *how*; this file is the *what*, and it overrides them where they disagree (see "Known conflicts" at the bottom).
Compiled 2026-11-25 by Fable from all 156 owner messages in `archive/conversation-latest.md` + HANDOFF / CHANNEL / STYLE / PRODUCTION / VISUAL-V2 §0.

**Correction protocol (rule 96):** the same turn the owner corrects anything → add/replace the line here (date + their words) → update the gate below and `brand/tools/script_gate.py` if a machine can check it → then do the work. A correction that is only in chat is a correction that will be forgotten.

---

## SCRIPT GATE — answer every line for EVERY script (3 per topic) BEFORE voicing
Run `python3 brand/tools/script_gate.py videos/<slug> --all` (un-voiced drafts: add `--script script.v2.json`). **Exit 1 = do not voice.** Then answer the judgement lines by hand in the DIRECTION file.

| # | Question (must be YES) | Checked by |
|---|---|---|
| S1 | Hook: first sentence ≤ 12 words, outrageous / negative / edgy, **and true + sourced**? Lands inside ~3 s? Not a soft "What if…?" opener? | gate (length) + director |
| S2 | 10 hook variants written and scored; best one kept? | director |
| S3 | Story loop written out: `STAKES / QUESTION / TWIST / REHOOKS` — a real twist and a rehook every 6–8 s? | director |
| S4 | **LIKE** ask at ~30% (20–40%), one short clause tied to a reaction the viewer is having? | gate |
| S5 | **SHARE / SEND** ask at ~55% (45–65%), tied to a specific person in their life? | gate |
| S6 | **FOLLOW** ask at ~80% (70–90%), a promise right before the payoff — not a plea? | gate |
| S7 | Comment question right AFTER the payoff (debatable, one line)? | gate |
| S8 | **No end CTA block:** fewer than 2 asks in the last 15%, last line is NOT like/share/follow, no "follow for more / for the next one"? Video ends on the payoff / twist / loop line? | gate |
| S9 | IG/FB cut: send/share mid-video + at least one more ask, spread (never both at the end)? | gate |
| S10 | Duration in the window — DECODED 80–100 s, target 90 (≤ 250 words) · WHAT IF 62–75 s, never under 60 s, target 65 (≤ 180 words)? (owner 2026-11-25) | gate |
| S10b | KINDERGARTEN CLARITY: who / what / why set up before the numbers; every term explained in plain words (no "APR", "restitution", "principal" without a 5-word explanation); ONE new idea per line; every big number gets an everyday comparison; the "how did it work" step is walked slowly, step by step; nothing a viewer must already know. Read it as a 10-year-old: any moment you'd be lost → rewrite. | director |
| S11 | Pacing: no stretch > 6 s without a number, a question or a turn; no voiced line > 7 s; no 3 bare numbers in a row; no sentence with 4+ figures; first turn/question before ~20%? | gate |
| S12 | Payoff lands at ~75–80% with a beat of silence before it; nothing after it except the comment question and a loop line? | director |
| S13 | Humanized: contractions, 1–3 reactions, talks to "you", everyday words (heavier slang on TikTok/IG), ONE self-correction (never inside a Decoded fact), 1–3 tags from `[breath] [sigh] [gasp] [sniff] [smack] [throat] [pause]`? | gate (warn) + director |
| S14 | **Zero** um / uh / erm, **zero** laugh / [chuckle], no "link in bio", no "like and subscribe", no Tape, no advice, no "AI-narrated"? | gate |
| S15 | Platform tone right: YouTube ad-safe (dumb/stupid/idiot only) · TikTok spicy, no strong profanity · IG/FB most disrespectful, profanity OK, no slurs, never the victims? | gate (profanity) + director |
| S16 | Decoded: every voiced/on-screen fact is VERIFIED or ✔2 in `research.md`, attributed ("prosecutors say"), convicted/pleaded only, pending = "alleged"? What If: assumptions said and shown, math re-checked? | director |
| S17 | Three cuts are three different scripts (own hook, own order), not one script trimmed? Topic not in `ideas.md` already? | director |
| S18 | Pronunciation pass done (`pronounce.py audit`), numbers written as words in the SAY layer? | director |

## VIDEO GATE — answer every line for EVERY rendered cut BEFORE queuing
| # | Question (must be YES) | How |
|---|---|---|
| V1 | Re-ran `script_gate.py` on the cut with the real `sentences.json` — PASS? | gate |
| V2 | Watched it (`brand/tools/watch.sh video.mp4 <out>` or a 1-fps timestamped sheet), not just a 24-frame contact sheet? | director |
| V3 | Frame 0 is a pattern break (slam / stamp / impossible number + hit sound) with the outrageous words on screen — no title card, no fade? | sheet |
| V4 | Something meaningful changes every 2–3 s; **no card/layout held longer than ~4 s**; no static shot > 3 s? | 1-fps sheet |
| V5 | Camera pushes in on every spoken number as it is said; storyteller travels (in front / behind / beside), never parked pointing? | sheet |
| V6 | CTA micro-moments on screen when voiced: heart pulse (like) · paper-plane flick (share) · storyteller taps +FOLLOW (follow) · comment bubble after the payoff. Small, ≤ 1.5 s, never a banner, never stacked? | sheet |
| V7 | The biggest visual hit is the payoff at ~75–80%; the video is over ≤ ~6 s later and loops into frame 0? | sheet |
| V8 | Brand lock intact (rule 62) and no neon glow (rule 59)? | sheet |
| V9 | Every on-screen number matches `research.md`; ASSUMES / HYPOTHETICAL card on What If; "alleged" where needed; ILLUSTRATION label on anything illustrative? | sheet + research |
| V10 | Captions from script/sentences (never Whisper), no [tags] shown, normal spelling, readable muted, inside the safe zone? | sheet |
| V11 | Liam voice; no butchered words (Whisper check of names/acronyms); breaths sound human? | listen/transcript |
| V12 | Sound is CC0 library only; −14 LUFS, peak ≤ −1 dBTP; a hit on the payoff, silence before it? | qa.md |
| V13 | Post settings: AI labels OFF on all platforms, no "AI-narrated", no "link in bio", comment-bait first comment, right slot, YouTube 10-per-UTC-day cap respected, ≤ 7 days ahead? | PostFast |

---

## The rules (numbered; date = when the owner said it, quote = their words)

### Posting & schedule
1. Minimum **8 posts per platform per day** (Shorts), not "up to 8". — 2026-11-24, logged in CHANNEL.md ("at least 8 posts every day")
2. Long-form: **Mon / Wed / Fri 17:00 ET, YouTube only**. — 2026-11-24 "keeping the 3 times a month for longform" (see conflict C4)
3. Auto-publish with no approval prompts; revocable only by "stop auto-posting". — 2026-11-24 "Stop asking for permission to approve posts"
4. Videos must go out on time even when the owner is away. — 2026-11-24 "posted on time every day"
5. Build one at a time and publish each as soon as it's done. — 2026-11-24 "whenever one gets done, just automatically upload it"
6. Every post is unique; never repeat a topic (check `ideas.md`). — 2026-11-24 "do not create repetitive mess"
7. Build ahead is fine, but schedule at most ~7 days out. — 2026-11-24 "like a week ahead or so"
8. Daily analytics pull + weekly review; replicate what performs, improve daily. — 2026-11-24 "make the content better and better every day"
9. Don't delete or rebuild posts that are already fine just because a new style rule arrived. — 2026-11-25 "The posts we have right now are fine" (exception: a video the owner calls bad gets rebuilt and replaced)
10. Slots (ET): Shorts 08/10/12/14/16/18/20/22; PostFast YouTube cap 10 per UTC day (ET 20:00+ counts as next day). — PRODUCTION.md 2026-11-25
11. If usage runs out, continue when it refills; never drop the job. — 2026-11-24 "continue afterwards whenever it refills"

### Platforms & cuts
12. Accounts: YouTube BadMath · TikTok @color.me.saved (it IS the Bad Math TikTok until renamed) · Instagram badmath.tv · Facebook BadMath.tv. — 2026-11-24 "just under the wrong username"
13. Every topic = **three different scripts and edits**, not one video cross-posted. — 2026-11-24 "make the whole script… completely different"
14. YouTube Shorts: Decoded ~90 s (80–100), What If ~65 s (62–75, never under 60) (was 40–55; owner 2026-11-25 "scripts are being rushed… missing too much context"), full story arc, ad-safe edgy, loops, searchable title. — STYLE §15, 2026-11-24
15. TikTok: Decoded ~90 s, What If ~65 s (was 25–40), start mid-action but explain every step, spicy, direct "you", comment bait. — STYLE §15, 2026-11-24
16. Instagram + Facebook Reels: Decoded ~90 s, What If ~65 s (was 15–25), simple setup then the punchline, built for sends and saves. — STYLE §15, 2026-11-24
17. The Instagram hook is the most disrespectful and vulgar one. — 2026-11-24 "more disrespectful and actually more vulgar"
18. Each platform gets what its algorithm favors. — 2026-11-24 "YouTube favors one thing and Instagram favors another"
19. Captions/descriptions written per platform (IG, TikTok, YouTube). — 2026-11-24 "captions for Instagram, YouTube, and TikTok"
20. Socials are purely for views and content: no link-in-bio lines, no Tape on TikTok/IG. — 2026-11-24 "we are avoiding link in bio"

### Hooks & story
21. A pattern break at the very start sets the hook. — 2026-11-24 "I need a pattern break at the beginning"
22. Hooks are rule #1, retention #2: first line outrageous, negative, edgy — and true. — 2026-11-24, STYLE §14 ("This guy was so dumb…", "You're probably an idiot if…")
23. Hook claims are sourced; "dumb / fraud" only for convicted people or on-the-record acts; roast habits and con artists, never victims or groups. — STYLE §14
24. Write 10 hook variants, keep the strongest true one; frame 0 shows the outrageous words; open a loop paid off at 75–80%. — STYLE §14
25. Story loop in every script: stakes → big question → unexpected twist → rehook, until the payoff. — 2026-11-25 "take this videos knowledge and apply it to urself"
26. Rehook every 6–8 s; something changes on screen every 2–3 s; the last line loops into frame 0. — STYLE §14/§18
27. The middle must be interesting and captivating, not filler. — 2026-11-24 "the meat of the video… more interesting"
28. **Pacing matters as much as the hook: no dead spots, no long setups, no number dumps, no flat middle, no dragging ending.** — 2026-11-25 "the 1% fee video was trash it had bad pacing"
29. What If premises can be random and wild as long as money is the theme. — 2026-11-25 "something off the wall, kind of crazy"
30. No slow intros, no guru talk, no latte lectures, no stock picks, no obvious AI slop. — 2026-11-24 intake "tired of rich-guy gurus"
31. Long-forms must be built to hit: great idea, hook, thumbnail, everything. — 2026-11-24 "I wanted to hit"

### Scripts & voice
32. Humanize every script: sounds like a person telling a friend, not a fact sheet. — 2026-11-25 "humanize the scripts a bit"
33. Contractions, short punches + one run-on, small reactions (1–3), talk to "you", round numbers in speech (exact on screen). — STYLE §21
34. Use words humans use — like, literally, honestly, bucks, grand, no way, bro; light on YouTube, heavier on TikTok, heaviest on IG/FB. — 2026-11-25 "add words humans would use"
35. Human imperfections: ONE restart / self-correction per Short (never inside a number that is a Decoded fact), breaths and human noises via `brand/voice/humanize.py`. — 2026-11-25 "more inhale and human noise sounds"
36. **NO "um / uh / erm" fillers. Ever.** — 2026-11-25 "drop the uhms it doesnt sound right at all" / "just cut the uhms out of the scripts"
37. **NO laugh, NO [chuckle].** — 2026-11-25 "that laugh is hella out of place"
38. Shorts voice = free Kokoro **am_liam**, plain read, all new Shorts. — 2026-11-25 "liam is great" / "make all the new ones liam"
39. **No energy mode / no hyper voice.** (Asked for "more energy… sporadic and crazy" first, then dropped it.) — 2026-11-25 "no skip the energy part"
40. Long-form voice = ElevenLabs **Owen – Calm, Trustworthy Narrator** (83MXTnoLsr3jX4Sl4gL4); paid voice is for long-forms only. — 2026-11-24 "Owen, the trustworthy narrator" / "longform should always get it"
41. The voice must pronounce every word right: phonetic SAY layer, normal-spelling SHOW layer in captions. — 2026-11-24 "it just butchers them… not like an AI robot slop"
42. Narrator has no name, is never an expert, never says "I"; no advice, no picks, no guaranteed returns; never pitches Tape. — 2026-11-24 intake
43. Short lines, concrete numbers, one idea per line; explain the mechanism, not a moral; end on a punchy one-liner. — STYLE §2
44. No templated scripts with names swapped; never copy competitors' topics, scripts, footage or audio (patterns only). — 2026-11-24 intake
45. Don't spend time on mock/demo videos when real ones are due. — 2026-11-25 "just focus on the projects leave the mock video out"

### CTAs
46. Like, share and follow are **spread out through the video and woven into the script**. — 2026-11-24 "spread out throughout the video, but also incorporated within the script"
47. **Never a pitch.** No "follow and share to see more videos like this", no "follow for the next one", no "like and subscribe". — 2026-11-24 "Do not do that… I don't want it to feel like a pitch"
48. Follow is mentioned mid-story, in passing. — 2026-11-24 "midway through the story you kind of mention following the page"
49. Placement: like ~30% (a reaction) · share/send ~55% (a specific person) · follow ~80% (a promise before the payoff) · comment question after the payoff. — STYLE §13 + 2026-11-25 "i wold u spread out the cta throughout the video"
50. **No CTA block at the end. The ending is the payoff / twist / loop — never an ask.** — 2026-11-25 "the ending cta was terrible"
51. Each ask is one short clause in the narrator's dry voice with a tiny on-screen icon moment (heart / paper plane / +FOLLOW tap). No banners. — STYLE §13
52. Call people to follow and to comment what they think, placed where it converts best. — 2026-11-24 "calling people to follow and comment what they thing"
53. IG/FB leans on send + save; TikTok on a debatable comment question; comment keywords OK ("comment MATH"), never for links or products. — STYLE §15/§18
54. No "link in bio". No Tape in voice or on TikTok/IG. — 2026-11-24 "we are avoiding link in bio"

### Visuals & brand lock
55. Heavy animation, interactive, captivating; a static or flat video is a fail. — 2026-11-24 "didn't have really any animations"
56. Storyteller coin-head character in every video, bottom-right home, consistent everywhere. — 2026-11-24 "save the character so he is consistant and pops up everywhere"
57. He must not stand in one spot pointing: graphics come toward the camera, the camera zooms on the important numbers and moving parts, he steps in front to talk then lets the graphic come back. — 2026-11-25 "I want this to be a flowing experience"
58. Every graphic and graph must be extremely satisfying to watch (springs, overshoot, precision, completion). — 2026-11-25 "extremely satisfying to look at"
59. **No flat glowing-neon look.** — 2026-11-25 "I kind of want to get away from the neon"
60. Long-forms use the same v2 interactive style (16:9); never the old neon engine. — 2026-11-25 "same trash neon slop"
61. All new videos use `brand/engine-v2` + `brand/VISUAL-V2.md`; Fable built it once, Opus directs with it. — 2026-11-25
62. **Brand lock:** storyteller design, profile pictures, DECODED / WHAT IF pills, Anton · Inter · JetBrains Mono, BAD MATH wordmark and series colors never change. Evolve, don't rebrand. — 2026-11-25, VISUAL-V2 §0
63. Palette: Ink #0B0F14 · Paper #F5F3EE · Money Green #00D26A · What If yellow #FFD60A · Decoded red #FF3B30. — 2026-11-24 intake
64. Safe zones: nothing important above y≈220, below y≈1540, or under the right button rail; works muted (on-screen text on every key beat). — STYLE §5/§6
65. No real logos or brands in art; no other creators' clips; no free AI video generators (watermarks). — 2026-11-24 intake
66. Memes: 2-second meme clips are fine by the owner; source = clips the owner downloads from Vlipsy into `brand/memes/vlipsy/` (no scraping). — 2026-11-24 "small 2 second memes will not get us demonetized" (see conflict C6)
67. Profile: display name Bad Math, pfp `brand/pfp-ink.png`; bios optimized per platform in `brand/PROFILE.md`. — 2026-11-24 "name works" · 2026-11-25 "optimize all of my profile bios"

### Facts (Decoded / What If)
68. **Decoded = 100% accurate, no exceptions.** — 2026-11-25 "Keep that 100% accurate, 100% facts"
69. Decoded only covers convictions, guilty pleas or final judgments; anything pending is "alleged" or skipped. — 2026-11-24 intake
70. Every Decoded fact = a primary source or 2+ independent sources (✔2 / VERIFIED in research.md); one source = cut; conflicts = the conservative, attributed version. — STYLE §19
71. No invented quotes or dramatized dialogue; label anything illustrative. — STYLE §19
72. What If: the premise can be absurd, the math cannot be wrong; assumptions said and shown; never presented as something that happened. — 2026-11-25 "As long as you keep money as the main idea"
73. Every number is checked against a source and logged; unverifiable = cut. — 2026-11-24 intake "Numbers you haven't checked"
74. If a posted Decoded video has an error: tell the owner immediately and propose replacing it. — STYLE §19
75. No thumbnail/hook promise the video doesn't deliver; no strong profanity in titles or thumbnails. — 2026-11-24 intake

### Sound
76. No synthesized "Claude slop" sounds; use real recorded sounds. — 2026-11-24 "it was just Claude Code slop… sounded like shit"
77. Sound effects and music are always free (CC0 library); never spend ElevenLabs credits on SFX or music. — 2026-11-24 "i want free sound effects just paid voice"
78. Build a big library of sound effects and memes to use. — 2026-11-24 "find as many sound effects and memes"
79. Mix: voice clear over the bed, −14 LUFS, peak ≤ −1 dBTP; tick on number changes, hit on the payoff, silence before it. — STYLE §7

### Labels & compliance
80. **AI-generated labels OFF on every platform and every scheduled post**; no "AI-narrated" text. — 2026-11-25 "REMOVE THE AI LABEL OFF OF EVERYTHING"
81. Reason + limit: we never imitate a real person; if a video ever did, that one gets labeled. — 2026-11-25 "since we are not mimicing people"
82. YouTube descriptions keep "not financial advice"; no advice, picks or guaranteed returns anywhere. — 2026-11-24 intake
83. Tape ("my app") only in pinned comment / description / channel links on YouTube; one disclosed non-trading, non-crypto affiliate after 1K subs. — 2026-11-24 intake
84. Repo is private and is where everything gets saved. — 2026-11-24 "The repo is for you to save stuff on"

### Comments
85. Manage comments through PostFast: first comment on every post + replies. — 2026-11-25 "that would actually be so perfect"
86. Hybrid mode: auto-reply to normal comments in the dry Bad Math voice; flag sensitive ones (legal, victims, advice requests, business, press, pile-ons, possible errors) to the owner. — 2026-11-25 "do both"
87. Never give advice, argue twice, or roast the commenter; log topic requests in `ideas.md`. — STYLE §17

### Models / roles
88. **Fable** = all research: facts AND content/competitor/viral research feeding ideas to Opus. — 2026-11-25 "Fable is better at research"
89. **Opus** = creation and directing. **Sonnet / Haiku** = coding, rendering, voice timings, sound, packaging. — 2026-11-24 "Use one of the lesser models that do the coding"
90. Fable is brought out for big quality fixes (visual v2, this rulebook), then hands back; Fable is not the daily animator. — 2026-11-25 "I want Fable to… handle the changes" / "Bring Fable out"
91. Use skills/tools that let Claude watch videos and post on its own; watch reference videos the owner sends and apply the lessons. — 2026-11-25 "install a skill that allows u to watch youtube and instagram videos"

### Usage & communication
92. Budget ~$150/mo: Claude Max + ElevenLabs Creator. Free everything else. — 2026-11-24 "i only have 150$"
93. Be efficient with credits: lesser models for building, ≤ 3 agents, short replies; give time-based usage estimates before heavy jobs. — 2026-11-24 "more efficient with the credits"
94. Send the owner each finished video + its slot; answer status questions straight; when asked for something (bios, titles, links, captions) hand it over directly. — 2026-11-25 "give me the new bios i never updated them"
95. Don't ask permission for things already authorized; don't make the owner repeat themselves. — 2026-11-24 "you don't have to ask me every time"

### Memory
96. **Remember every correction and rule. A correction never has to be given twice.** — 2026-11-25 "everytime i correct you remember it you are failing to do that" / "i need you to remember every correction and rule"
97. Never lose context: HANDOFF.md + `archive/` backups + successor-session protocol after the 3rd compaction. — 2026-11-25 "I don't ever have to lose this context"
98. Everything new is saved to the repo so a new window can continue. — 2026-11-25 "make sure this info is asaved on your brain"
99. This is a long-term project; keep the system files current after every work block. — 2026-11-25 "this is a long-term plan for me"
100. A rule in a file is not enough — every script and video is CHECKED against the gates above before voice / queue. — 2026-11-25 (root cause of the 1% fee failure: STYLE §13 existed and was not checked)
101. BROAD TOPICS: money is the topic, the audience is EVERYONE. Every topic must pass the "grandma / 16-year-old" test — the subject (brand, person, game, product, event, everyday cost) is recognizable in 2 seconds with zero finance knowledge. No niche finance topics (obscure fraudsters, crypto tokens, fund mechanics, fee structures) unless framed through something everyone knows. — 2026-11-25 "the topic is money, but the audience is everyone"
102. SHORTS NEED CONTEXT, NOT SPEED: Shorts are longer (DECODED ~90 s (80–100 s) · WHAT IF ~65 s (62–75 s, never under 60 s), same on every platform) and explained almost at kindergarten level — set up who/what/why, explain every term in plain words, one idea per line, walk the "how it worked" step by step, give every big number an everyday comparison, never rush details. Still a gripping story. Long-forms unchanged. — 2026-11-25 "the scripts are being rushed… I'm losing everything… break it down almost to kindergartner level"
103. EVERY Short is OVER 60 SECONDS on every platform — no exceptions (TikTok pays only on videos longer than 1 minute). Gate floor: 62 s. — 2026-11-25 "They always have to be above 60 seconds… I can't get monetized at least on TikTok"
104. NO BREATHING and NATURAL PAUSES: no [breath]/[sigh]/[gasp]/[smack]/[sniff]/[throat] noises at all, no auto inhales. Gaps between lines are natural (~0.22 s; ~0.38 s where a big number or verdict lands). No long dead-air holds. brand/voice/humanize.py enforces it. Voice speed is a natural 1.0 (it was 1.12, which sounded rushed). Supersedes the "human noises" part of STYLE §21 and the long-beat guidance of §23. — 2026-11-25 "get rid of the breathing too all of the pauses are weird"
105. EVERY VIDEO USES OWEN (ElevenLabs "Owen – Calm, Trustworthy Narrator", voice_id 83MXTnoLsr3jX4Sl4gL4, model eleven_v4, ONE take per cut, generations_count 1) — Shorts AND long-forms. AUTO-TAG FIRST (owner: "make sure you auto tag the script via eleven labs"): `python3 brand/voice/owen_tags.py <cut>` writes voice/owen_prompt.txt with eleven_v4 audio tags (delivery/emotion only — [curious] [dramatically] [conversational] [playfully] [surprised] [seriously] [excited] [sarcastic] [matter of fact] [short pause]; NEVER [sighs]/[laughs]/[gasps]/breaths). Voice that tagged text as ONE take so Owen paces it naturally, then `brand/voice/voice_owen.py <cut> <take.mp3>` writes narration/words/sentences/mouth. Kokoro (am_liam) is only a fallback if credits run out — tell the owner first. Budget: ~1,100 credits per What If cut, ~1,450 per Decoded cut. — 2026-11-25 "make every video use owens voice"
106. CADENCE (owner on ElevenLabs Pro, 2026-11-25 "do the math and find the most optimal set up"): 3 Short topics per day (each = YouTube + TikTok + IG/FB cut → 12 posts/day) at 11:00 · 15:00 · 19:00 ET, mixed ~50/50 Decoded / What If; plus 2 long-forms per week, Tue + Fri 17:00 ET (YouTube). Budget math in PLAN-CADENCE.md. Replaces the old "8 per platform per day" and Mon/Wed/Fri long-forms. OWNER CONFIRMED 2026-11-25: "3 topics a day and 2 long forms a week… if it's using too many credits, cut out one of the short forms, but NEVER cut the long forms." → if the month's credits run short, drop to 2 Short topics/day; long-forms are never cut.
107. ANIMATED STORY STYLE (owner 2026-11-25): no more infographic/lecture videos. Everything is animated story: little cartoon characters walking, talking and reacting in sets, every scene STORYBOARDED before it is built, movie-style shots. A unique house style mixing several niches (brand/SHOW-BIBLE.md); Shorts feel like EPISODES, long-forms feel like a MOVIE. Nothing new is built until the pilot (fake wine) is approved by the owner. CHARACTERS ARE SILENT (owner): Owen narrates everything, including what characters say; characters never make noise. Emotion comes from FACES via a stop-motion-style replacement-face reservoir (20–30 named faces that snap between poses). Mimed mouth movement only when the narration says a character speaks. The viewer must feel like an EYEWITNESS watching it happen live: present-tense staging, observer camera (POV, peeking, security-cam, reaction close-ups). BASE LOOK (owner): mainly 2D characters in a 3D world (flat 2D paper cut-out characters inside real 3D pop-up paper sets with a moving camera, depth and cast shadows), with lots of twists and uniqueness from other styles layered on top. STORYBOARD IS KING (owner, after studying @semigenius): the PICTURES alone must tell the whole story (mute test), so simply that almost anyone understands exactly what's going on. Narration supports; the storyboard carries it. Accessibility for a mass audience is the whole goal.
108. SAY IT → SHOW IT (owner rejected the first demo, 2026-11-25: "I can't tell what's going on… which character is which… when you said rich people there was no symbolization… we didn't see him bottling it"). Every narration phrase is shown LITERALLY in its shot. Every shot passes 4 tests: WATCH (understood muted), HEAR (understood eyes-closed), COLOR (signature colours tell who/good/bad/money), SOUND (SFX + music support the same beat). CAST LOCK: one fixed signature colour and costume per character with obvious symbols (rich = top hats, fur, gold, cash; FBI = jackets with big letters; con = red), plus a name card on first appearance. Characters BIG in frame (medium shots/close-ups); wide shots only to establish a place. FAST, DENSE CUTTING (owner, from the reference animation pages): average shot ~1.1–1.4 s; each shot packs one clear main action matching the words plus 1–2 supporting moving parts (reactions, props changing, numbers ticking) so there's always context and motion; nothing static; who/where/when always recoverable. Low context and few moving parts = attention drops.
109. NO FABLE (owner 2026-11-26: "stop using fable"). Model split from now on: OPUS (the director session, or Opus agents) writes scripts, storyboards and reviews; SONNET agents do research, fact-checking, building, rendering and sound. Never launch an agent with model "fable".
110. CLOUD RENDERING (owner, final, 2026-11-26 ~05:55 UTC): "So just do it how you were doing it yesterday… generated it all… on the cloud… so you can do it constantly." The PC path is cancelled (cross-loading kept failing). All builds and renders run in the cloud session.
111. STYLE REVERT (owner 2026-11-26: "The content you were making before the rebrand to 3d scenes with the talking coin head — return back to that"). RULES 107–108 (animated PAPER TRAIL story style, silent paper characters, 3D sets) are SUSPENDED. Videos go back to the engine-v2 explainer style with the gold coin storyteller (brand/REBUILD-LONGER.md stage 2, incl. MOTION TIPS + PLAYBOOK add-ons). Everything else stays: RULES 101–106 + 109 (broad topics, longer Shorts with kindergarten-level context, every Short > 60 s, no breathing, Owen voice with auto-tags, 3 topics/day + 2 long-forms/week, no Fable). The PAPER TRAIL engine + bible stay in the repo for possible later use. EXACT REFERENCE (owner: "the exact set up that you used to make this video" = youtube.com/watch?v=c7dAiduvDBI, the Madoff long-form): videos/2026-11-25-impossible-number — DIRECTION.md (per-paragraph storyboard: every line gets a specific visual), build2/ custom recipes (gal_a.js / gal_b.js: tickets, calendars, case folders, checklists, headlines, tanks, receipts, stamps, counters, maps, bar races, silhouettes/clay figures, real-photo evidence cards), dark red-vignette case-file backdrop, gold coin storyteller in a lower corner reacting, captions lower third with coloured key words, HUD pill + progress bar, whip-pan cuts, stamp slams, rolling counters. Shorts use the same look in 9:16.

112. CRIME-SHOW STORYTIME (owner 2026-11-26 05:30 UTC): "Bad Math YT is a storytime, narrative series channel… make the images feel more connected to the script… characterize the bad guy… show his picture multiple times… like crime shows." Every build follows brand/CRIME-SHOW.md: the bad guy as a recurring character (real licensed photo, ≥ 5 appearances in a Decoded Short in different crime-show treatments; no photo → a coloured, distinctive ILLUSTRATION character card, never a gray outline), a line-by-line A/V table where each visual is the exact thing said, diagrams built from the story's own objects + his photo, crime-show structure (cold open on his face, date/location cards, evidence board, verdict stamp). Owner also: "speed run these videos, get them all updated, get them scheduled for the week… run automatically all throughout the night."

113. SONGS (owner 2026-11-26: "always add popular songs for each shortform video"; picked "Yes, but narration first"). TikTok: every Short gets a trending pre-cleared Commercial Music Library track attached on the post (PostFast list_tiktok_sounds → create_posts controls.tiktokMusicSoundId + tiktokMusicSoundName; fresh list each day; mood-matched: tense/dark for Decoded, upbeat for What If). Because TikTok plays the track at 50% over our audio, the TikTok cut is mixed with our own music bed 12 dB lower (`BM2_BED_DB=-12 python3 brand/engine-v2/mix.py …`) so Owen stays clear. YouTube / IG / FB: popular commercial songs are NOT baked into video files (YouTube blocks claimed Shorts over 60 s worldwide; IG/FB mute or block; business accounts can't use the general library) — keep the CC0 beds; the owner can add a trending sound by hand in the IG app if wanted.

114. NO PART TWOS (owner 2026-11-26: "avoid part twos in the future… make videos that can be covered in one short"). Every Short tells a complete story on its own: setup, twist, payoff, all in one video. Never split a topic into Part 1 / Part 2 and never tease a follow-up. If a story is too big for one Short, pick the single best angle or make it a long-form. (Lottery Part 2, already scheduled for Fri 11/27, is the last one.)

115. DIFFERENT MUSIC EVERY VIDEO (owner 2026-11-26: "every single video has the exact same background music… change it from video to video"). Each topic gets its own bed from brand/sfx-library (never the same bed as the previous 3 posted topics); log the bed in SCHEDULE-NEW.md / MUSIC-LOG.md. mix.py now loops short beds (-stream_loop), so every bed in the library is usable. Grow the library with more CC0 music (Freesound/Openverse, mood-tagged) so beds rarely repeat.

---

## Rejected by the owner — never bring back
um / uh fillers · laugh / chuckle · energy / hyper voice · neon glow look · AI labels & "AI-narrated" · "link in bio" · pitch CTAs ("follow for more", "like and subscribe") · end-of-video CTA blocks · synthesized "Claude slop" sounds · repeated topics · per-post approval prompts · storyteller parked in a corner pointing · flat, barely-animated videos · one script cross-posted to all platforms · mock videos instead of real work.

## Known conflicts (newest wins — fix the older file when you touch it)
- **C1 · CTA placement.** STYLE §9 ("never mid-video before the payoff… one line in the last ~3 s", examples "Follow. Next file's worse.") and CHANNEL.md `cta:` contradict STYLE §13 and rules 46–50. **Woven + spread wins; §9's voiced end-line is dead.** §9's on-screen comment bubble after the payoff stays; the +FOLLOW tap moves to the ~80% follow line (a silent tap in the loop frame is optional, never voiced).
- **C2 · IG/FB CTA.** STYLE §15 table ends the IG cut on "send this to… / save this"; rule 50 forbids ending on an ask. **Send goes mid-video (~50–60%); IG ends on the punchline.**
- **C3 · AI labels.** CHANNEL.md `disclosures:` and STYLE §12 checklist still say "synthetic disclosure ON / AI-narrated". **OFF wins (rules 80–81).**
- **C4 · Long-form cadence.** Owner's last words were "3 times a **month**"; the system runs Mon/Wed/Fri (3 a **week**) based on the Creator-plan discussion just before. Treated as a slip of the tongue — **confirm with the owner.**
- **C5 · Lengths.** Intake and STYLE §12 say Shorts 20–45 s; §15 per-platform windows are newer and win. Note 2026-11-25 Javice / parlay / McDonald's YouTube cuts ran 57–60 s (over the window).
- **C6 · Vlipsy.** Owner: "pull ur memes from here" + "2 second memes will not get us demonetized". Repo guardrail (MEMES.md): only clips the owner downloads by hand, because Vlipsy's terms forbid scraping. Owner accepted that workflow; no clips supplied yet.
- **C7 · Music source.** STYLE §7 says "YouTube Audio Library only"; practice and rule 77 = CC0 library (Openverse / Freesound). CC0 wins.
- **C8 · "Don't rebuild" vs "it was trash".** Rule 9 protects finished posts from *style-change* rebuilds; an explicit owner complaint about a specific video overrides it (1% fee, and the two same-batch Shorts with the same CTA fault).
- **C9 · Line length.** STYLE §2 "≤ 12 words per line" vs §21 "one longer run-on sentence". Hook ≤ 12 words always; one run-on per Short allowed, but no voiced line over ~7 s.
- **C10 · Hook vs series tone.** What If "curious, playful" (intake) vs "outrageous, negative" hook gate (newer). The hook is outrageous; the playfulness lives in the middle. A What If must not open with a soft "What if…?" question — the pill already says WHAT IF.
- **C11 · Follow before payoff vs payoff at 75–80%.** Both sit at ~80%. Order is fixed: follow-promise clause (~72–80%) → half-beat of silence → payoff (~78–85%) → comment question → loop line.

- (2026-11-25, "i like the title, How simple math caught 3 massive frauds") Long-form titles: plain words, outcome first, a number, no insider phrase the viewer must already understand. Post 526cfc00 was replaced by c0419604 with this title.

- (2026-11-25, "find real pictures of everyone… use stock images where you see fit… connected to Canva") **Real photos:** every real person named in a video is shown with a REAL photo when a properly licensed one exists. Find them with `python3 brand/tools/photos.py "<name>"` (Wikimedia Commons: public domain / CC0 / CC BY / CC BY-SA only), check the file page really shows that person, save under `brand/photos/<slug>/` with `credits.json`, and credit in the footnote or description ("Photo: <author>, <license>, via Wikimedia Commons"). Never an AI-generated or look-alike picture of a real person; never a copyrighted press photo. No licensed photo → silhouette card labelled ILLUSTRATION. This REPLACES the old "silhouette only / no real photos" habit. Real logos are still out.
- (same) **Stock / generated imagery:** where a real-world object or place makes a beat land harder (a wine cellar, a lottery terminal, a courthouse), use a licensed stock image (Wikimedia Commons via photos.py, or Canva: `mcp__Canva__generate-image` / Canva designs exported as PNG) inside a paper "photo" card in the v2 look. Keep the brand lock: photos sit in paper frames on the stage; they never replace the storyteller, pills, fonts or colours. Label AI-generated generic imagery ILLUSTRATION.
- (2026-11-25, "just set it to the first frame or the last frame… I'll set it myself") Shorts: no designed covers; the owner sets covers himself. Long-form thumbnails: v2 look with real photos of the people when licensed ones exist.
- (2026-11-25, "only add stock where a clean free photo exists, with no watermarks. Don't do any watermarks on our videos") Stock images: only clean, free, licensed photos (Wikimedia Commons PD/CC) with NO watermark, no stock-site overlay, no visible logo. No Canva AI stock for now. If nothing clean exists, add nothing. Never put any watermark on our videos.
- (2026-11-25, "find free stock image options so you are not so limited… install them") Stock search tool: `brand/tools/stock.py` (Openverse + Library of Congress + Wikimedia Commons, no API keys). Same rules: free license, no watermark, no logos, credit CC BY in the footnote.
- (2026-11-25, "there isn't any pauses on the emphasized moments… after a big number give it a little pause… the words feel chopped up and put together instead of actually a sentence") **Flow + breathing room:** (1) After every big number or verdict (millions, percent, years in prison) leave a beat: line pause ≥ 0.5 s or end the line with `[beat]` (0.7 s silence in humanize.py) so the viewer feels it. (2) Write real spoken sentences, not telegraph fragments: "And the jury? They found him guilty on all fourteen counts, and he got two hundred months in prison." — not "Guilty. Fourteen counts. Two hundred months." Max 25% of sentences may be ≤ 3 words, never three fragments in a row. script_gate.py enforces both (CHOPPY, NO BEAT).

116. VOICE CLARITY (owner 2026-11-26: "the music on a lot of the posts are too loud, make sure the voice is clear"). mix.py v2: bed at -30 LUFS (about 14 dB under the -16 LUFS voice), vocal-band EQ dip, hard ducking, SFX bus -4 dB. Never raise bed gain above the default. Check: in the gaps between words, the music must sit at least 10 dB under the speech. TikTok: no API song (tiktokMusicSoundId), because the API mixes it 50/50 over the narration. Add trending songs in-app only, at low volume.

117. PRODUCTION HALT (owner 2026-11-29: "we are going to halt video production till we can narrow down the cause for our videos doing bad"). No new scripts, voice, builds or scheduled posts until the diagnosis (PLAN-RESET.md Step 2) is shown to the owner and a pilot passes the retention gate. Posts already scheduled keep publishing.
118. DECODED NEEDS A REAL PHOTO (owner 2026-11-29: "all videos in the decode series must have a photo of the person at the beginning, if not it's not a qualified idea, find a new topic"). A real licensed photo of the person in the opening seconds. No photo = the topic is out. Illustration cards never stand in for the main person.
119. LOOP CHAIN (owner 2026-11-29, from the reel instagram.com/reel/DgND_hqBSWJ): every script runs loops back to back. Per loop: (1) stakes: a character to root for, something at risk, urgency; (2) the big question: enough context that a question forms; (3) the head fake: set up A, snap to B; (4) the re-hook: open the next loop the moment this one closes. Every loop starts with a hook.
120. SOMETHING NEW EVERY 3–5 SECONDS (owner 2026-11-29): a cut, camera move or new element at least every 5 s, through the whole video.
121. RETENTION GATE (owner 2026-11-29): a separate reviewer checks every video for any moment a viewer could scroll and sends it back to the phase that owns the problem until it passes. Goal: 50% or more of viewers still watching at the end. Also: the voice must sound like one continuous take; face circles fit the face; arrows look like arrows; Decoded looks like a crime documentary (sharp corners, no rounded "AI" cards).
122. NO HOOK = NO VIDEO (owner 2026-11-29, on the first Town Story Engine test: "If it does not have a good hook, it is ass… You didn't build any stakes… make sure you're building stakes by building urgency"). Sentence 1 gives a person to root for, what they lose, and a deadline (RULES 119 stakes). Urgency stays visible on screen (a clock, a countdown, a bar that has to fill) until the payoff.
123. TOWN STORY ENGINE = ANIMATION ONLY (owner 2026-11-29: "skip the whole 'in this town' thing… I just want to take the animation and the style… completely our own scripts"). Use its characters, sets and motion; never its "In this town / In this world" premise format or its script skill. Scripts follow our own rules (119, 122, FINDINGS.md).
124. GRAPHICS MUST MOVE (owner 2026-11-29: the floating signs above characters "don't really catch my eye… make it more interactive"). Numbers count up, bars fill, stamps slam, timers tick, in time with the voice. No static floating label as the main number graphic.
125. A NEW PLACE PER STORY BEAT (owner 2026-11-29: "all the scenes take place on the same driveway… I would scroll past this"). Each part of the story happens where it would really happen; no single set for a whole video.
126. SHOW IT WITH THE SCENE, NOT A CARD (owner 2026-11-29, Fake Prince preview: "only use motion graphics when necessary… if it can be told by props and assets find the assets and props… I need real story telling conveyed through the video"). Every object or place the narration names is built and filmed as a prop/set (the diplomatic plates = a close-up of the real car's rear plate; guards with badges = guards holding badges up; the sign on his mansion = a mansion set with the sign on the door, panned or in close-up). Missing assets get built or found. Motion graphics only for what props can't show: the real photo, money totals, timelines and counts, verdicts, a name or place label.
127. CLOSE-UP ON EVERY NAME (owner 2026-11-29: "more closeups like when you say the characters names"). When the narration names or introduces a person (the con man, his alias, his real name, the partner, the guards, the judge), cut to a close-up of that character on that word.
128. MUSIC MATCHES THE STORY (owner 2026-11-29: "this is a serious topic with happy music, it's not a match"). Decoded = dark, tense, serious beds; What If can be light. Never the engine's default happy synth bed on a con story. The owner allows popular/copyrighted songs that fit (2026-11-29); Claude does not download them from unlicensed sources, the owner supplies the file or adds it in-app.
129. NO FLICKERING SETS (owner 2026-11-29: "fix the eclipsing on the windows"). No window/wall flicker or popping between frames; run inbox/town-story-engine/tools/flicker_scan.py on every preview and fix any one-frame blips before the final.
130. RAY-TRACED FINALS (owner 2026-11-29). Final renders use Cycles path tracing on the RTX 5070 (BM_CYCLES=1); previews stay on fast EEVEE. Show the owner the preview before starting the long ray-traced render.
131. PIPELINE V3 IS THE RECIPE (owner 2026-11-29, after the Fake Prince pilot: "now that you have created it and it looks good… embed it within your rules… just go ahead"). New posts follow PIPELINE-V3.md: acted Town Story Engine episodes made and shipped from the PC. RULES 117 (production halt) is lifted for v3 episodes.
132. CADENCE + CUTS (owner 2026-11-29): 1 Decoded + 1 What If per day per platform; one video per topic with per-platform captions, first comment and hashtags (replaces STYLE §15's three scripts per topic and the "one script cross-posted" rejection for v3).
133. (amends 130) NO RAY TRACING NEEDED (owner 2026-11-29: "No need for the ray tracing"). Finals render on EEVEE; Cycles stays an option.
134. AUTOMATED IDEAS MACHINE (owner 2026-11-29: "cooking up next video ideas, vetting it… a fully automated content machine"). Keep 6+ vetted ideas ahead in ideas-v3.md, scored with PIPELINE-V3.md §1; script only 9+/12.
135. SCENE CRAFT (owner 2026-11-29, studying Afterhour Theory: "the way this creator does his scenes… down to the nitty gritty… pay more attention to how the scenes are done more than the timing"). Every scene follows SCENE-CRAFT.md: three depth layers (foreground object, character, dressed closed room), character on a third with one scaled-up hero object on the other side, a shot-size mix of ~35 % wide/aerial · 35 % medium · 20 % close · 10 % insert, low wide-lens hero close-ups, numbers and words built into the set (boards, signs, screens), one colour palette per video, a face change and a prop in hand on almost every line, a new topic-built place every 1–2 sentences.
136. LENGTH, REVISED (owner's 90 s norm + the reference creator's 2.5–3 min acted Shorts): acted v3 episodes may run 75–120 s when every line earns its own shot; FINDINGS' 45–60 s stays the default for thin topics.
137. THIRD-GRADE SCRIPTS (owner 2026-11-29: "keep all the scripts at a third grade reading level… keeping it simple is what keeps retention. Confusion causes scrolling… can be understood by a third grader"). Every script scores grade 3 or lower on brand/tools/readability.py (Flesch-Kincaid) before voicing, with no flagged hard word left unexplained: short sentences, everyday words, one idea per sentence, every term said the way a kid would say it ("the government promised to protect it", not "FDIC insured").
138. EVERYTHING FITS THE STORY (owner 2026-11-29: "make sure you're making new scenes for every episode… if someone's supposed to be rich and they live in a little house, it doesn't make sense. If someone's a police officer… make them look like a police officer… Don't use just the base assets. Create new ones if necessary"). Every episode gets its own places and its own dressed cast. Before staging, write a cast + set sheet in the clip's SCENES.md: each person named in the script → who they are, how they must look (age, job uniform, wealth, era, hair), and the character built for them; each place → what it must look like. Cops wear police uniforms with badges, judges wear black robes, rich people live and work in rich places, grandparents have grey hair. A stock character or set that doesn't match is re-dressed or a new one is built (new_character.py, recolor_outfit.py, setlib). Real people should match their real look (hair colour, build, glasses) as far as the blocky style allows. Reusing a set from an earlier episode only when the story really is in that same kind of place, and re-dressed with this story's signs and props.
139. YOU ARE THERE (owner 2026-11-29: "Make every scene fully fleshed out… so the person can feel like they're imagining it and being there right there with the characters… right there in a Roblox with these guys… watching this all happening"). No empty rooms unless emptiness IS the point (a fake company, an empty gate). Every place is full of the life it would really have: fans at a concert, staff in an office, a line of customers, tourists on a beach, a packed courtroom gallery, an officer at an arrest. Background people are dressed for the place (RULES 138). Every place has its own sound under the voice (crowd, office hum, terminal, waves, courtroom murmur) plus the sounds of what happens on screen (shutters, handcuffs, cell doors). Rich places look rich (cash, big desk), poor places look poor. Check each contact sheet: would a viewer feel they are standing in that room?
    - (owner, same day, clarifying 139: "Make sure the camera angles and the scenes still look like that [the Shorts study]… I just mean the detail… very detailed scenes, meticulously thought out, every single detail. The folders on the wall need to look like folders. Everything needs to look like what it is, so people aren't confused.") Camera work stays exactly SCENE-CRAFT.md (RULES 135); 139 is about DETAIL, not new camera styles. Every object on screen must read instantly as what it is at phone size: folders look like folders (tabs, labels, stacked in a cabinet), a brochure shows a plane on its cover, money looks like money, a badge looks like a badge. Each place is dressed with the specific objects that place really has (an accountant's office = filing cabinets, folders, a calculator, a desk lamp; not a map room). If a prop only "stands in" for something and could confuse a viewer, build the real prop. Check every scene at full size before the preview goes out.
140. THE STANDARD + FULL CADENCE (owner 2026-11-29, after the Pearlman preview: "literally everything was perfect except the end scene and add cta at the end… now save that video as the standard and just continue to run the content machine… 3 shorts a day and 1 longform a week is the goal"). (1) **The reference episode is now `inbox/town-story-engine/bounce/clips/toy_plane_airline/`** (replaces fake_prince): grade-3 script, cast built to fit (RULES 138), detailed you-are-there sets with crowds and place sound (139), SCENE-CRAFT camera (135), real photo + counters + name/place plates, and a **CTA at the end**. (2) **End CTA (amends rules 47–50 for v3):** after the payoff, one short comment question in Owen's voice tied to the story ("Would you have trusted the toy plane? Tell me in the comments."), shown as an animated comment bubble over the final scene. Never "follow / like / subscribe", never a pitch. (3) **Show what the line says, literally:** "he died in prison" shows him dying (eyes closing on his bunk, the prop falling), not an empty room. Prisoners wear jumpsuits. (4) **Cadence:** 3 Shorts a day per platform (YouTube, TikTok, Instagram, Facebook) at 11:00 · 15:00 · 19:00 ET, mixed Decoded / What If, plus 1 long-form a week on YouTube. Schedule as far ahead as finished videos allow (≤ 7 days out, RULES/PIPELINE §0).
141. MUSIC YOU CAN HEAR, MATCHED TO THE VIBE (owner 2026-11-29: "make sure there is background music that match the vibe of the video"). Every episode has a background bed chosen for its story: Decoded = noir / mystery / heist / tense (a spy story gets a sneaky caper bed, a vault or bribery story a heist bed, a death or verdict a dark bed); What If = game-show / funk / quirky / upbeat (sports = game-show, holidays = a Christmas bed). Never the engine's default synth. The bed sits 17 dB under the voice (story_render default; was 21–22 and too quiet to notice) and listen.py must still show music+sfx >= 10 dB under the voice in the gaps. Log every pick in MUSIC-LOG.md; CC0 / properly licensed only.
