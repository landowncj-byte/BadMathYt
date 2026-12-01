# BAD MATH MASTER FILE (stand-alone handoff, written 2026-11-29)

Upload this one file to a new Claude Code session. It has no memory of earlier work. After reading this, it can keep running the Bad Math content machine exactly as it runs today.

Machine: the owner's Windows 11 PC (RTX 5070). Repo: `C:\Users\cjlan\repos\BadMathYt` (GitHub `landowncj-byte/BadMathYt`, private). Both PowerShell and Git Bash work. Python is `py` (system) or `.venv/Scripts/python` (repo venv). If a repo file disagrees with this file, RULES.md wins (newest rule wins).

---

## 1. What Bad Math is

- A faceless money channel about the math behind money cons and money "what ifs". Audience: US, ages 18-28. Goal: growth first, ads later. Platforms: YouTube (BadMath), TikTok, Instagram (badmath.tv), Facebook (BadMath.tv).
- Two series:
  - **DECODED**: true cons and scandals. Court-proven only (convicted, pleaded, or judged; pending = "alleged"). Every fact has a primary source or two independent ones. Every Decoded needs a real, free-licence photo of the person in the opening seconds (RULES 118). No photo = the topic is out. Music is dark: noir, heist, mystery.
  - **WHAT IF**: money hypotheticals ("a house paid in $1 bills", "all twelve days of Christmas"). The math is exact; assumptions are said and shown. Music is game-show, funk, quirky or upbeat (a Christmas bed for holidays).
- Format today ("pipeline v3"): acted 3D Roblox-style animated episodes made with the local **Town Story Engine** (Blender), narrated by the ElevenLabs voice "Owen". About 45-120 s each. One video per topic, posted to all 4 platforms with per-platform captions, first comment and hashtags.
- **Cadence (RULES 140): 3 Shorts a day on every platform at 11:00, 15:00 and 19:00 US Eastern (16:00Z, 20:00Z, 00:00Z), mixed Decoded and What If, plus 1 long-form a week on YouTube.** Never schedule more than 7 days ahead. If a day is short, move finished episodes in; do not leave slots empty.
- Everything is made and shipped from the owner's PC. Old-style (engine v2) videos were all cancelled on 2026-11-29; only v3 episodes ship now.

---

## 2. THE STANDARD: `toy_plane_airline` is the quality reference

Folder: `C:\Users\cjlan\repos\BadMathYt\inbox\town-story-engine\bounce\clips\toy_plane_airline\` (the Lou Pearlman Decoded episode). Delivered copy: `videos\2026-11-30-toy-plane-airline\` (video.mp4, socials.md, CAST-SETS.md).

Owner (RULES 140, 147): "literally everything was perfect except the end scene and add cta at the end… now save that video as the standard" and "When I tell you that one is a quality video, that one is a quality video. So keep everything from how all the details and everything you did on that one, continue to do it." Before staging or approving any episode, open its `make_plan.py` and contact sheets (`sheet_*.jpg`) next to toy_plane's and match them. If your plan has fewer places, props, extras or looks, add more. The RULES 146 cartoon gags go ON TOP of this camera grammar and never replace it.

Open these four files and copy their structure for every new episode:
- `make_plan.py` (the staging: beats, shots, props, signs, looks)
- `gfx/episode.js` (the motion-graphics layer)
- `gfx/sfx_cues.py` (every sound hit on a spoken word, plus place ambience)
- `CAST-SETS.md` (who must look like what; which set for which place)

What makes it good, exactly:

**Script.** Grade 3 reading level. Sentence 1 is the hook: a person, a big dollar figure, stakes ("This man put together the Backstreet Boys and NSYNC. Then he took about three hundred million dollars, and he did it with a toy plane."). Short sentences, one idea each, every term said the way a kid would say it ("the government would protect it", not "FDIC insured"). Loop chain: stakes, big question, head fake, payoff, callback ending. Ends with ONE comment question in the narrator's voice ("Would you have trusted the toy plane? Tell me in the comments."). Narration is about 195 words per minute. Every sentence is acted by its own beat.

**Camera grammar (SCENE-CRAFT.md).**
- Shot sizes: about 35% wide/aerial (every new place opens on one), 35% medium (acting with a prop), 20% close (names, reactions), 10% insert (the object that proves the line: a plaque, a board, a toy plane, a pile of cash).
- Every shot has three depth layers: a foreground object, the character, a fully dressed closed-room background. No empty sky or bare floor behind a character.
- Character sits on a third (`side: -0.17` or `0.17`); the other side holds one hero object that says the line (scaled up 1.5-3x when needed).
- Low wide-lens hero close-ups on every name: `HERO = dict(height="ground", fov=75)` (the head looms, the ceiling shows).
- Establishing shots are high and wide (`height="high"`); the plan uses `style: "dense"` so each new place opens with a reveal.
- A new angle or event every 2-3 s. The camera never holds still (push, pull, orbit). Inside one place the camera swoops from shot to shot on a curve (about 0.7 s); a new place or moment is a clean cut.
- A "wow" shot: the hook is a 90s concert, the boy band mid-dance, the mogul sprints out front, cash crashes down, he lifts a toy plane.

**Places.** 19 beats, 19 different-feeling scenes: concert stage; rich airline office (big desk, wall lettering, gold plaque "PROTECTED BY THE GOVERNMENT"); retirees with brochures; photo studio with a toy plane held up to a printed sky; empty airport gate with a departures board and a REVENUE $0 sign; a fake accountant's office (cabinets, folders, nameplate COHEN & SIEGEL); a bank lobby with a CLOSED sign; Bali beach resort; the arrest; courtroom (boards SENTENCE: 25 YEARS and PAY BACK $1,000,000 = 1 MONTH OFF); prison cell (25 YEARS = 300 MONTHS on the wall); cash piled outside the bars; one lone cash strap on the floor; the death scene.

**Props and signs.** A real built prop for every noun the line says: `twenty_pile`, `hundred_tower`, `cash_brick`, `toy_plane`, `brochure`, `folder`, `duffel_bag`, `badge`, `gavel`, `soda`. Words and numbers live IN the set as signs: `board(...)` (dark board, glowing digits) and `wall(...)` (paper/painted signage), plus `frames` boxes so close-up shots can aim at a sign or prop (`S(t, "prop:plaque", 0.12, 0, height=5.2)`).

**Extras (RULES 139).** Every place is full of life: `life=[walkers, idle groups]`, `spots=[...]` (fans facing the stage), retirees filling a bank lobby, a studio crew, confused travellers at the gate. Extras are dressed for the place.

**Cast built to fit (RULES 138).** Lou: dark hair, glasses, black suit. Grandpa: grey hair, glasses, sweater. Police: navy uniform, cap, gold badge held up. Judge: black robe. Prison Lou in a jumpsuit; old grey Lou for the death. All written in `CAST-SETS.md` before staging.

**Lighting and grade (RULES 145).** Per-beat `look` and an episode `grade` (toy plane is `noir`). Warm golden for hope and greed, cold night or prison light for the fall. Contrast between scenes.

**Graphics (`gfx/episode.js`).** Only what props can't show: the real FBI booking photo in a paper card in the first seconds, a $0 to $300,000,000 counter that counts up, a "SAVINGS LEFT" fuse bar that drains until he vanishes (visible urgency), a name plate on the close-up (LOU PEARLMAN), a place plate (BALI, INDONESIA), a second mugshot with an ARRESTED · JUNE 2007 stamp, then the CTA comment bubble. Everything springs in, counts up or stamps; nothing static. All inside the safe zone.

**Sound (`gfx/sfx_cues.py`).** About 20 hits, each on a spoken word: whoosh on the photo, cash register on the counter, deep boom on "toy plane", bass sting on the name, rubber stamp on "protect it", a meme "bruh" after the toy plane reveal, wrong-buzzer on each "No planes. No workers.", record scratch on "did not exist", crickets on "ran away", camera shutter on the tourist, handcuff click on the arrest, gavel on "twenty-five years", cash register on "paid back", sad violin on "died in prison", pop + chime for the CTA bubble. Place ambience under the voice (concert crowd, office room, airport terminal, bank murmur, beach waves, courtroom murmur), 0.25 s fades at cuts. Prison and CTA have NO ambience: the silence is the point. Music bed `mystery_bed_2`, 18.5 dB under the voice.

**The death, shown literally (RULES 140).** "He died in prison" is acted: old grey Lou on his bunk, a "2016" calendar sign, his eyes close (face `sleep`), the toy plane slips from his hand to the floor, close-up on his face. Not an empty room.

**The CTA.** After the payoff, one comment question tied to the story, shown as an animated comment bubble ("@you · now / Would you have trusted the toy plane? / REPLY · ♥ LIKE") over the final scene. It pops on "would you have" and pulses on "tell me". Never "follow / like / subscribe", never a pitch.

---

## 3. ALL OWNER RULES, VERBATIM (RULES.md, rules 117-151)

**EVERY rule below applies to EVERY video, with no skipping.** Owner on rules 135-149 (inside rule 149): "Rules 135–149 apply to EVERY video from now on, with no skipping." In chat the owner said of them: "these are rules… don't start skipping out on them." Rules 1-116 live in `C:\Users\cjlan\repos\BadMathYt\RULES.md` and still hold unless a rule below replaces them (RULES.md also has the SCRIPT GATE and VIDEO GATE tables).

Newest-wins notes so the list reads cleanly:
- Rule 117 (production halt) was lifted by rule 131 for v3 episodes. Production is running.
- Rule 132's "1 Decoded + 1 What If per day" is replaced by rule 140's 3 Shorts a day + 1 long-form a week.
- Rule 133 (no ray tracing) is replaced by rule 148 (raytraced HD finals, every Blender tool).
- Rule 140's CTA (one comment question) replaces the older like/share/follow rules for v3.
- Correction protocol (rule 96): when the owner corrects anything, write it into RULES.md that same turn (date + their words), then do the work.

### Rules 117-151, copied exactly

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
141. MUSIC YOU CAN HEAR, MATCHED TO THE VIBE (owner 2026-11-29: "make sure there is background music that match the vibe of the video"). Every episode has a background bed chosen for its story: Decoded = noir / mystery / heist / tense (a spy story gets a sneaky caper bed, a vault or bribery story a heist bed, a death or verdict a dark bed); What If = game-show / funk / quirky / upbeat (sports = game-show, holidays = a Christmas bed). Never the engine's default synth. The bed sits 18.5 dB under the voice (story_render default; was 21–22 and too quiet to notice; 17 failed the 10 dB gap check on effect-heavy episodes) and listen.py must still show music+sfx >= 10 dB under the voice in the gaps. Log every pick in MUSIC-LOG.md; CC0 / properly licensed only.
142. THE MUTE TEST: PICTURES TELL THE STORY (owner 2026-11-29: "Make sure the scenes are so good that … a third grader can understand by just looking at the pictures alone. The scenes alone should tell the story. The narration is just a bonus … every single shot needs to be on target, needs to make sense."). With the sound off, a third grader must be able to follow the whole story from the shots alone. So: (1) every beat shows its idea as an action or object a kid recognises (a lie = the character in a spy costume whispering; a bribe = cash passing from hand to hand in one frame; fake forms = the form being filled in before the doctor arrives; "he died" = him dying), never a character just standing while the narration does the work; (2) every key number or word lives in the picture (signs, boards, screens, cards, counters) in big kid words; (3) "not_shown" waivers are only for true figures of speech, never for a story point; (4) every episode gets a MUTE STORYBOARD (one frame per shot, in order) and an independent reviewer who has NOT read the script writes the story they see; any beat they miss or get wrong is re-staged before the episode is scheduled. Log the reviewer's read next to the script in the clip's CAST-SETS.md.
143. THE LISTEN TEST: SOUND TELLS THE STORY TOO (owner 2026-11-29: "That is a rule from here on out [RULES 142]. Also make sure the sounds and the sound effects and the narration, everything there also can make someone understand the whole entire video without even watching it."). RULES 142 and 143 are permanent for every episode. With the screen off, a listener must understand the whole story: (1) nothing the story needs lives only on screen: every number, name, place and verdict on a card is also said; (2) every key event has a sound that means it (money = cash register / counter, arrest = handcuffs, sentence = gavel, escape = running steps / door, a reveal = sting), placed on the word, never a random or confusing sound; (3) each place sounds like itself (RULES 139); (4) the music fits the mood (RULES 141) and never hides a word. Test: brand/tools/audio_board.py writes a timed listening script (every word + every sound + every bed) and an independent reviewer who has NOT seen the video retells the story; any gap is fixed before scheduling. Both tests (mute + listen) are logged in the clip's CAST-SETS.md.
144. SAFE ZONE ON EVERY PLATFORM (owner 2026-11-29: "make sure everything fits within the Instagram, Facebook, and TikTok frame so that it isn't under captions or behind the likes or too high up on the screen … within that box that all the information … needs to sit in"). On the 1080x1920 frame everything the viewer needs stays inside **x 70–890, y 290–1240** (the strictest of TikTok / Reels / Shorts: top bar ~290 px, bottom caption/username area ~680 px, right button column ~190 px). Graphics: top band from y 290, low band ending at y 1060, burned word captions ~1080–1220 (the shared overlay place() clamps this automatically; no sources line on the video, sources go in the description). Scenes: faces, signs, boards, screens and hero props that carry the story are framed inside the box too (aim prop inserts so the text sits mid-frame). Check every final with `py brand/tools/safe_check.py <FINAL.mp4> <out.jpg>` (red = covered by app UI) before scheduling.
145. PEARLMAN-LEVEL EFFORT ON EVERY EPISODE (owner 2026-11-29: "I love the airplane one because it used a lot of assets and wasn't afraid to use lighting … put that same amount of effort you put into that plane video into every single video … Make the lighting beautiful, make the fidelity just awesome, make the camera positioning just awesome … experiment with different colors … don't be afraid to be a little bit over the top."). What Ifs get the same care as Decodeds. Every episode: (1) MANY assets: a new, fully dressed place every 1–2 lines, crowds/extras, hero props, money you can see; (2) LIGHTING as a storytelling tool: pick a look per scene (golden dusk, neon night, spotlights, cold prison light, warm office lamps) and a colour grade per episode; contrast between scenes (bright hope → dark consequence); (3) CAMERA variety: low hero angles, high wides, inserts on props, follow shots, reveals, at least one "wow" shot per episode (a big aerial, a crash-in, a dramatic push-in); (4) a little over the top is good: bold colours, big piles, dramatic reveals, as long as RULES 138 (accuracy), 142–144 (mute / listen / safe zone) hold. Before a final, compare the plan to toy_plane_airline: if it has fewer places, props, extras or looks, add more.
146. CARTOONISH SYMBOLISM, OVER THE TOP, EVERYWHERE (owner 2026-11-29: "always go over the top … if someone's in first place, put them on a pedestal … even if they weren't on a pedestal, put them on one … do cartoonishly symbolic things for everything. If … the doctor made fake papers, make a close-up of the papers and then make it say FAKE PAPERS real big on the paper … that is for everything, not just the What Ifs … Decode too … every graphic over the top … cartoonish … every script word is conveyed very heavily through the scene, through a lot of symbolism, setting placement, assets, lighting."). Every line gets a visual gag that states its meaning out loud: winners on a gold pedestal under a spotlight, fakes stamped FAKE in giant red letters, lies in spy costumes with a TOP SECRET folder, money raining or piling to the ceiling, giant price tags, a halo on the "honest" thing, a crown/throne for the boss, a tiny sad pile next to a mountain, an ESCAPE sign on the getaway, a CAUGHT stamp at the arrest. In-world words are HUGE (signs, stamps, tags, banners in kid words). Graphics are bold, bouncy and cartoonish. Over the top never means false: the facts stay exact (RULES 138) and everything still passes the mute / listen / safe-zone tests (142–144).

147. THE QUALITY REFERENCE IS COPIED EXACTLY (owner 2026-11-29: "When I tell you that one is a quality video, that one is a quality video. So keep everything from how all the details and everything you did on that one, continue to do it."). toy_plane_airline's camera style, shot mix, detail, props, lighting and graphics are the floor for every episode. Compare each plan and final to it before scheduling.
148. MOVIE QUALITY, EVERY TOOL IN BLENDER (owner 2026-11-29: "I want this whole thing to look like a high quality HD … grass to have movement … shaders … use every tool accessible to you in Blender. There is no reason we should hold back on anything."). Every final renders at full HD with high anti-aliasing (no jaggies or shimmer), raytraced light and shadows, real shaders (bump, roughness, emission and glass where it fits), grass and plants that sway in the wind, motion blur, depth of field, bloom and a colour grade. Never trade quality for render time.
149. EVERY WORD ACTED OUT, LIKE A MOVIE CUT SCENE (owner 2026-11-29: "I want every scene to follow exactly what's coming out of the person's mouth … if it says he showed them a fake picture of the plane, make a fake picture of the plane and show that to the camera, then show how he made it … every single step of the script described in scenes … if it costs a lot of cuts, a lot of movement, I don't care … every scene should feel like a movie cut scene … jumping in and just watching it happen, then jumping into something else, but all smooth camera movement like it's all one scene."). Each clause of the script gets its own shot showing exactly that action (the object made, held up, used; the process shown step by step). Inside a scene the camera glides smoothly from shot to shot (no hard cuts within a place); a hard cut only jumps to the next place or moment. Rules 135–149 apply to EVERY video from now on, with no skipping.
150. REAL CAMERA CURVES, FAST PACE (owner 2026-11-29: "use motion curves and swoops … that actually represent real camera movement in real life … very smooth, like a real life movie" and "keep the fast pace … still changing angle, something still happening every 2 to 3 seconds"; "What I really need from the videos is just a beautiful experience."). Camera moves ease in and out and travel on arcs (orbit, crane rise, dolly swoop around the subject), never straight-line snaps or jerky zoom punches. A new angle still arrives every 2–3 s: inside a place it swoops there (about 0.7 s, engine default `glide`); a new place or moment is a clean cut.
151. LOOK IT UP BEFORE YOU BUILD IT (owner 2026-11-29: "if you ever want to create something and you're not really sure how it looks … just do a Google search, look at it, get a couple references, and then make it … You're free to look around."). Before modelling a new set, prop or outfit you are NOT sure how it looks (owner: "only look things up if you don't already know what it looks like"), search the web for 2–3 reference images of the real thing (and of the real place / person's look, for Decoded), look at them, and match shape, proportions, colours and details. Note the reference links in the asset's code comment. Everything except the characters' blocky Roblox bodies is built with high fidelity and detail (rounded edges, real materials, small details); character outfits and accessories are detailed too.


---

## 4. The production pipeline, step by step

Paths: `REPO` = `C:\Users\cjlan\repos\BadMathYt`. `ENG` = `REPO\inbox\town-story-engine` (run `make_video.py` from here). A clip lives in `ENG\bounce\clips\<slug>\`. Slug = short snake_case name (`toy_plane_airline`). Use Git Bash style paths in the commands below.

### Step 0. Before you start
1. Read this file, then `RULES.md` (SCRIPT GATE and VIDEO GATE tables at the top), `PIPELINE-V3.md`, `SCENE-CRAFT.md`.
2. Open toy_plane_airline's `make_plan.py` side by side with your plan (RULES 147).
3. Keep 6+ vetted ideas ahead in `REPO/ideas-v3.md` (RULES 134).

### Step 1. Idea (vet it)
Score 0-2 on each: Hook (sentence 1 can name a person doing something AND a dollar figure, with stakes and urgency) · Acted (every beat can be shown with characters, sets, props) · True (every number has a primary source or two independent ones; Decoded: convicted/pleaded/judged only and a free-licence photo exists) · Fresh (not in `ideas.md`, not Madoff/Ponzi/Fyre/Theranos/FTX retellings, not penny-doubling) · Twist (a head fake) · Peg/share. Script only at 9+/12 and never with a 0 on Hook, Acted or True.

### Step 2. Research
Write `REPO/research/<date>/<slug>/research.md` (copy the layout of `research/2026-11-26/gignac-fake-prince/research.md`): sources, a "Safe to say" list (only these words go in the script), the photo (public-domain or CC, with its licence and URL; CC BY needs credit in the description). Also write `scenes.md` (what each beat looks like) and, for the next batch, `SHOTLIST.md` (one row per clause: script words, what we SEE, shot, look).

### Step 3. Script (grade 3 or lower, fact-checked)
- Save as `ENG/bounce/clips/<slug>/script.txt` (and a copy at `research/<date>/<slug>/script.txt`).
- 160-190 words for a 60 s episode; acted episodes may run 75-120 s when every line earns a shot (RULES 136). Hook first (person + money + stakes + deadline), loop chain, payoff, callback, then ONE comment-question CTA (RULES 140). Decoded opens on the person and the money, never on a date.
- Every sentence must work by ear alone ("eight times the field's money", not "eight times the field").
- Check:
```
cd /c/Users/cjlan/repos/BadMathYt
py brand/tools/readability.py inbox/town-story-engine/bounce/clips/<slug>/script.txt
```
Must print grade 3 or lower and no flagged hard word left unexplained (exit code 1 = fix it). Then fact-check every number against `research.md` ("Safe to say" only). Run the SCRIPT GATE questions in RULES.md that still apply (hook length, no um/uh, no "link in bio", etc.).

### Step 4. Voice (ElevenLabs Owen)
Use the ElevenLabs connector's speech tool (`creative_generate_speech`): `voice_id` = `83MXTnoLsr3jX4Sl4gL4` (Owen, "Calm, Trustworthy Narrator"), model `eleven_v4`, `generations_count: 1` (ONE take; never retry a generation, it charges again), the exact text of script.txt. Download the take to:
```
C:\Users\cjlan\repos\BadMathYt\inbox\town-story-engine\bounce\clips\<slug>\audio\vo_raw.mp3
```
(A recording at `audio/vo_raw.mp3` always wins.) Then tighten and align (target seconds = words / 3.25, about 195 wpm; keep any speed-up at 1.15 or less):
```
cd /c/Users/cjlan/repos/BadMathYt/inbox/town-story-engine
py make_video.py new <slug> --text "<script text>"      # first time only: makes the clip folder, script.txt, plan.json, story.py
py make_video.py voice <slug> --target <seconds>        # tightens pauses, word-aligns -> timings.json
```
Credits: ElevenLabs Pro, about 1,100-1,450 credits per Short voice; watch the balance (PLAN-CADENCE.md).

### Step 5. Cast + set sheet, then plan/staging
1. Write `CAST-SETS.md` in the clip folder (RULES 138): every person the script names and how they must look (age, job uniform, wealth, era, hair, glasses), every place and what it must look like. Cops wear police uniforms with badges, judges wear black robes, grandparents have grey hair, rich people live in rich places. Re-dress or build characters and sets that don't fit: `ENG/new_character.py`, `ENG/tools/recolor_outfit.py`, `ENG/tools/paint_outfit.py`, set builders in `ENG/bounce/render/setlib/`, props in `ENG/bounce/render/proplib*.py` + `ENG/bounce/core/propinfo.py`. Look up references before building anything you aren't sure of (RULES 151) and note the links in code comments. Check people with `py tools/cast_picture.py <names>`.
2. Write `make_plan.py` in the clip folder by copying toy_plane's. It is the single source of truth: it reads `plan.orig.json` (the auto plan that `new` wrote; the first run moves `plan.json` to `plan.orig.json`), merges consecutive sentences into beats, attaches staging to each beat, and writes `plan.json`. Run it from the clip folder: `py make_plan.py`.

The `plan.json` format (full docstring: `ENG/bounce/tools/plan_story.py`):
```
{ "style": "dense", "grade": "noir|warm|vivid", "glide": 0.7,
  "cast": {"lou": "lou", "s1": "senior_a"},                      role -> avatar name
  "beats": [ {
    "text": "exact script words, in order",
    "set": "airline_office",                                     built-in set or render/setlib/<name>
    "place": {"lou": [x, y, yaw]},                               studs; yaw 0 faces camera (+y)
    "do": [{"who":"lou","do":"hold","item":"brochure","at":"w1"}],   verbs: walk run carry fall jump pose point face turn hold sit stand lie sleep eat give photo nod shock wave hide show ... "at": "wN" = the N-th word of the beat, "wN+0.3", or seconds
    "props": [{"prop":"hundred_tower","name":"his cash","pos":[x,y,z],"yaw":-20, "path":[...]}],
    "signs": [{"text":"CLOSED","pos":[x,y,z],"size":0.7,"style":"board|wall","bg":"#7f1d1d","fg":"#fef2f2","name":"closed","show":0}],
    "frames": [{"name":"plaque","pos":[x,y,z],"size":[w,d,h]}],  aim boxes for prop close-ups
    "shots": [S("at", "who or prop:name or [list]", "wide|medium|close|<number>", az, side=, height=, fov=, follow=, glide=)],
    "life": [walkers, idle_groups], "spots": [[x,y,yaw]],        extras (RULES 139)
    "look": "day|golden|dusk|night|neon|hall_night|room|interior|hall",     per-beat lighting (RULES 145)
    "sfx": [["thud","w15",0.9]], "not_shown": {"word":"honest reason it is a figure of speech"} } ] }
```
Helpers from toy_plane: `S = lambda at,on,size="medium",az=0,**k: dict(at=at,on=on,size=size,az=az,**k)`, `HERO = dict(height="ground", fov=75)`, `board(...)`, `wall(...)`.

Staging rules to apply to EVERY beat (all from the rules in section 3): one unique scene per sentence in the place where it really happens; each clause of the script gets its own shot showing exactly that action (make the object, hold it up, show how it was made); close-up on every name; the picture shows the idea as an action or object a kid knows (mute test); numbers/words live in giant signs in the set; extras and place life; per-beat look and a per-episode grade; at least one "wow" shot; cartoon symbolism (pedestal for first place, FAKE stamped huge on fakes, money rain, halo, throne, crown); the death/arrest/escape shown literally. `not_shown` waivers only for true figures of speech, never a story point. Cartoon props: `podium`, `fake_papers`, `spotlight_cone`, `halo`, `throne`, `trophy`, `big_arrow`, `basketball` (in `render/proplib_cartoon.py`).

### Step 6. Check (must be 0 problems), then preview
```
cd /c/Users/cjlan/repos/BadMathYt/inbox/town-story-engine
py make_video.py check <slug>        # fix EVERY problem it prints; target: 0 problems
py make_video.py preview <slug>      # quick low-res render + contact sheets (sheet_NN.jpg); LOOK at them
```
Look at the sheets at full size: faces clear, every object reads as what it is at phone size, no empty rooms, no flicker, no camera inside props, text inside the safe zone. Compare with toy_plane's sheets.

### Step 7. Graphics overlay (motion graphics)
1. Copy toy_plane's `gfx/` folder into the new clip (keep `fonts/`, `render_gfx.cjs`, `compose.py`, `build_overlay.py`). Replace `episode.js` with the new episode's elements and timeline; copy the fresh `timings.json` to `gfx/timings.json`; put the real photo in `gfx/img/`.
2. `episode.js` builds elements (pill with series + title, photo card, counters, fuse/urgency bar, name/place plates, stamps, CTA comment bubble) and a `window.seek(t)` timeline; cues come from words in the narration via `at("phrase")`. Use the shared helpers `place()` (clamps into the safe zone), `cardIn`, `stampIn`, `rise`, `spring` (damping 0.72 or more), `outExpo`, `money()`. Graphics must move (RULES 124). No sources line on the video (`hide(E.foot)`): sources go in the description.
3. Build and render:
```
cd /c/Users/cjlan/repos/BadMathYt/inbox/town-story-engine/bounce/clips/<slug>/gfx
py build_overlay.py          # (edit its fake_prince path only if you moved the shared head) writes overlay.html
node render_gfx.cjs frames 24 0 <T/3> & node render_gfx.cjs frames 24 <T/3> <2T/3> & node render_gfx.cjs frames 24 <2T/3> <T+0.1> & wait
```
(T = duration in `timings.json`. `render_queue2.sh` does the 3 chunks for you.)

### Step 8. Sounds (hits, ambience, music)
- `gfx/sfx_cues.py`: copy toy_plane's and rewrite `CUES` (time, sound file, gain dB; every hit on a spoken word via `at("phrase")`; voice-style meme sounds land AFTER the word they react to) and `AMB` (one steady ambience bed per place, named for what it sounds like, never switched inside one place; 0.25 s fades). Library: `REPO/brand/sfx-library/` (CC0; memes in `memes/`, credits in its CREDITS.md; CC BY sounds are credited in the description). Every key event has a sound that means it: money = cash register, arrest = handcuffs, sentence = gavel, escape = running steps/door, reveal = sting (RULES 143). Run `py gfx/sfx_cues.py` from the clip folder: it writes `gfx/sfx_layer.wav`.
- Music: a bed matched to the story (RULES 141) from `REPO/brand/sfx-library/music/` (Decoded: `noir_bed_*`, `mystery_bed_*`, `heist_bed_*`, `tense_bed_*`, `orchestral_bed_*`; What If: `gameshow_bed_*`, `funk_bed_*`, `quirky_bed_*`, `synth_bed_*`, `electronic_bed_*`, `acoustic_bed_*`, Christmas: `christmas_bed_1`). Never the engine's default synth. Not reused within the last 3 topics. Copy it to `audio/music.mp3` and log the pick in `REPO/MUSIC-LOG.md`. **The bed sits 18.5 dB under the voice** (story_render default; 17 failed the 10 dB gap check on effect-heavy episodes, 21-22 was too quiet). Music must never hide a word.
- Popular copyrighted songs are allowed by the owner if they fit, but you never download them from unlicensed sources: the owner supplies the file.

### Step 9. Final render (HD), compose
```
cd /c/Users/cjlan/repos/BadMathYt/inbox/town-story-engine
py make_video.py final <slug>         # 1080x1920, samples 64, quality "final": full-res raytracing + 4-step motion blur
cd bounce/clips/<slug>
cp out.mp4 final_eevee.mp4
py gfx/compose.py final_eevee.mp4 FINAL.mp4     # lays graphics + sfx layer on top, loudnorm to -14 LUFS, TP -1.5
```
Whole batch in one go (graphics frames + final + compose + contact sheet + flicker scan + listen):
```
bash /c/Users/cjlan/repos/render_queue2.sh pay_in_quarters fort_knox_books
```
That script writes `C:\Users\cjlan\repos\<slug>_final.log` (the number printed first is the traceback count; must be 0) and `C:\Users\cjlan\repos\<slug>_final.jpg` (1-fps contact sheet). If one scene is bad, re-render only it: `py bounce/tools/story_render.py <clip> --res 1080x1920 --samples 64 --quality final --segs <i,j>`, then `py make_video.py post <slug>` re-mixes the engine's sound before compose.

### Step 10. QA gates (all must pass before scheduling)
Run from `REPO`. Paths below use `$C = inbox/town-story-engine/bounce/clips/<slug>`.
```
# a. safe zone: red = covered by app UI; nothing the viewer needs may be red (RULES 144)
py brand/tools/safe_check.py $C/FINAL.mp4 $C/safe.jpg

# b. flicker (RULES 129): only motion, no one-frame blips
py inbox/town-story-engine/tools/flicker_scan.py $C/FINAL.mp4

# c. sound + pace: every script word heard, -14 LUFS +/-1, music+sfx >= 10 dB under voice in gaps, no dead air > 1 s
HF_HUB_DISABLE_SYMLINKS_WARNING=1 .venv/Scripts/python brand/tools/listen.py $C/FINAL.mp4 --script $C/script.txt

# d. MUTE TEST (RULES 142): one numbered frame per shot
py brand/tools/mute_board.py $C/FINAL.mp4 $C/mute_board.jpg

# e. LISTEN TEST (RULES 143): every word + every sound + every bed as plain text
py brand/tools/audio_board.py $C $C/listen.txt
```
- **Mute test:** give `mute_board.jpg` to a separate reviewer sub-agent that has NOT read the script (a cheaper model is fine): "tell me the story you see". Any beat they miss or get wrong is re-staged.
- **Listen test:** give `listen.txt` to another reviewer that has NOT seen the video: "retell the story". Any gap is fixed in `gfx/sfx_cues.py` or the script.
- Log both reviewers' reads in the clip's `CAST-SETS.md`.
- Also look at the 1-fps contact sheet yourself: each line's action on screen, faces clear, graphics not over faces, graphics inside x 70-890, y 290-1240.
- Retention gate (RULES 121): a reviewer looks for any moment a viewer could scroll (no new thing for more than 3-5 s) and sends it back to the phase that owns the problem. Goal: 50% or more still watching at the end.
- Compare plan and final to toy_plane_airline (RULES 145, 147). Fewer places, props, extras or looks = add more.

### Step 11. Package the deliverable and `socials.md`
```
mkdir -p /c/Users/cjlan/repos/BadMathYt/videos/<YYYY-MM-DD>-<slug>
cp <clip>/FINAL.mp4 videos/<YYYY-MM-DD>-<slug>/video.mp4
cp <clip>/CAST-SETS.md videos/<YYYY-MM-DD>-<slug>/
```
Write `videos/<date>-<slug>/socials.md` (copy `videos/2026-11-30-toy-plane-airline/socials.md`) with one block per platform:
- **YouTube:** Title (a hook that is true, with the odd detail) · Description (a short factual summary, the "Safe to say" facts only, then `Sources:`, `Photo:` with licence, "Scenes are illustrations", `Sounds:` credits for any CC BY sound, "Not financial advice.", hashtags `#shorts #truecrime #scam #badmath` + topic tags) · First comment (the story question, e.g. "Would you have trusted the toy plane? YES or NO 👇").
- **TikTok:** one punchy line + emoji + facts + hashtags incl. `#fyp #badmath`; first comment.
- **Instagram Reel:** hook line, one fact line, a "Send this to your friend who…" line, 5 hashtags; first comment.
- **Facebook Reel:** one or two sentences + 3 hashtags; first comment.
Never "link in bio", never "AI-narrated", no financial advice, no picks. Videos over 100 MB never go in git (mp4 stays local; docs and light videos are committed).

### Step 12. PostFast scheduling
Account IDs (re-check each is `CONNECTED` with `list_accounts` first; a DISABLED account will not publish):

| Platform | Account | ID |
|---|---|---|
| YouTube | BadMath | `7615365c-4085-4841-ae0b-7af4c8c441de` |
| TikTok | @color.me.saved (the Bad Math TikTok) | `095075de-53fe-407f-9d08-4b5f47ed8390` |
| Instagram | badmath.tv (REEL) | `e82d5470-85a1-4f8a-a8e7-9cc7a186bda4` |
| Facebook | BadMath.tv (REEL) | `d999359b-223e-4dfc-a6a1-bf0e120086e5` |

NOTE: older repo docs (LOCAL-SETUP.md, HANDOFF.md, PRODUCTION.md) list Instagram as `1beb5c7d-4c01-4abf-a91f-0880aa3dee7e`. The owner gave `e82d5470-85a1-4f8a-a8e7-9cc7a186bda4` as the current ID. Use the owner's ID; if PostFast rejects it, call `list_accounts` and use whichever Instagram account is CONNECTED, then fix the old docs.

The flow, every time:
1. Upload the file to a temp host (uguu.se works; litterbox and tmpfiles refuse uploads from here):
```
curl -F "files[]=@C:/Users/cjlan/repos/BadMathYt/videos/<date>-<slug>/video.mp4" https://uguu.se/upload
```
Take `files[0].url` from the JSON (valid about 3 hours, max 128 MB).
2. PostFast `upload_from_url` with that URL, once; it returns a media `key` (type VIDEO). Use the key for every platform.
3. Pick the slot: next free of 11:00 / 15:00 / 19:00 ET (16:00Z, 20:00Z, 00:00Z; ET is UTC-5 in winter). Call `list_posts` first to see taken slots (all four accounts share the same slot per topic). Never more than 7 days ahead. YouTube allows at most 10 posts per UTC day (error `platformRateLimit.youtube`); count them with `list_posts` before adding.
4. `create_posts` with `status: "SCHEDULED"` and `scheduledAt` (ISO-8601, future) on every post:
   - **YouTube gets its OWN call** (it needs `youtubeTitle`): `socialMediaId` = YouTube ID, `content` = the description, `youtubeTitle`, `youtubeIsShort: true`, `youtubeMadeForKids: false`, `youtubeContainsSyntheticMedia: false`, `youtubeLanguage: "en"`, `youtubePrivacy: "PUBLIC"`, `firstComment`.
   - **TikTok, Instagram and Facebook** (one call, three posts, each with its own caption text and `firstComment`): TikTok `tiktokIsAigc: false`; Instagram `instagramPublishType: "REEL"`, `instagramIsAiGenerated: false`; Facebook `facebookContentType: "REEL"`. Do NOT set an API TikTok song (`tiktokMusicSoundId`): the API plays it 50/50 over the narration.
   - AI labels stay OFF on every platform (owner rule). Set `mediaItems[].type` = `VIDEO` with the key from step 2.
5. `approve_posts` on all the returned post ids (status becomes APPROVED; nothing publishes before that). The owner's standing authorization (2026-11-24) is to publish finished, QA-passed videos without asking each time. If the connector or the owner says to wait, leave posts PENDING_APPROVAL and ask.
6. Log the post ids and slot in `SCHEDULE-NEW.md` (table: topic, slot, YT/TT/IG/FB ids, status), the music pick in `MUSIC-LOG.md`, the topic in `ideas-v3.md` and `ideas.md`. Commit and push (see section 7).

Never show the owner scripts or drafts for approval; only report finished, queued videos (HANDOFF rule).

---

## 5. Engine upgrades (latest, 2026-11-29)

All live in `inbox/town-story-engine/bounce/` and apply automatically to every render.
- **HD finals:** `make_video.py final` renders 1080x1920 at **64 samples**, quality `final`, with **full-resolution raytracing** and **4-step motion blur** (previews: 540x960, 8 samples, fast, 2-step blur). RULES 148: never trade quality for render time.
- **`render/wind_grass.py`:** real 3-blade grass tufts on every grass/lawn surface within ~34 studs of where the camera looks, swaying in a travelling noise wind (Geometry Nodes, driven by scene time). Found by ray casts straight down, so roads, sidewalks and props over a lawn get none.
- **`render/detail_pass.py`:** high-fidelity pass run after the set, props and actors exist: bevelled, light-catching edges on every set and prop mesh (bevel by angle + weighted normals); micro bump, roughness breakup, subtle colour variation and crevice darkening on every Principled material; fine fabric weave + soft sheen + sharp texture filtering on character clothing, a little subsurface on skin. Materials flagged `no_haze` (glows, screens) are skipped.
- **Curved swoop glides (`core/anim.py` `cam_sample`):** inside a place, a cut whose camera has `glide` seconds eases from the previous camera on a curve instead of snapping. Plan key `"glide"` (episode-wide or per shot) in `plan.json`, **default 0.7 s**. A new place or moment is still a hard cut. (RULES 149, 150.)
- **`render/proplib_cartoon.py` (cartoon kit, RULES 146):** `podium` (gold 1st-place pedestal with a big "1"), `fake_papers` (a fan of documents with FAKE stamped huge in red), `spotlight_cone`, `halo`, `throne`, `trophy`, `big_arrow`, `basketball`. For any other giant word use a plan `sign` with `style: "board"` next to the prop.
- **Safe zone: x 70-890, y 290-1240** on the 1080x1920 frame (RULES 144). The overlay's `place()` clamps graphics into it automatically. Scene faces, signs and hero props must be framed inside it too.
- Also: bounce `look` presets (`day golden dusk night neon hall_night room interior hall`), `grade` presets (`vivid warm noir`), per-place ambience beds, `flicker_scan.py`, `style: "dense"` (establishing reveals), and `story_render.py --segs` for one-scene re-renders.

---

## 6. Where everything lives (folder map)

`REPO` = `C:\Users\cjlan\repos\BadMathYt`
| Path | What |
|---|---|
| `RULES.md` | every owner rule (1-151), SCRIPT GATE, VIDEO GATE. The boss file. |
| `PIPELINE-V3.md` | the v3 recipe. `SCENE-CRAFT.md` camera/scene craft. `STYLE.md`, `CHANNEL.md` older creative + decision log. |
| `HANDOFF.md`, `PRODUCTION.md` | older long-term memory and runbook (some parts superseded; this file and RULES win). |
| `SCHEDULE-NEW.md` | every scheduled post id by topic and slot. `MUSIC-LOG.md` music bed per topic. |
| `LOCAL-SETUP.md` | PC setup and connectors. `PLAN-CADENCE.md` credit math. `ideas-v3.md` vetted ideas. `ideas.md` every topic ever used. |
| `research/<date>/<slug>/` | `research.md`, `script.txt`, `scenes.md`, `SHOTLIST.md`. `research/diagnosis-2026-11/FINDINGS.md` why old videos flopped. |
| `research/longform-2026-12-06/PLAN.md` | the long-form plan. |
| `videos/<date>-<slug>/` | deliverables: `video.mp4`, `socials.md`, `CAST-SETS.md`. |
| `brand/tools/` | `readability.py` `listen.py` `mute_board.py` `audio_board.py` `safe_check.py` `script_gate.py` `stock.py` (free photos) `watch.sh`. |
| `brand/sfx-library/` | CC0 sounds: `music/` `ambience/` `memes/` `impacts/` `money/` `objects/` `transitions/` `comedy/` `ui_pop/`; CREDITS.md. |
| `brand/photos/` | licensed real photos used in overlays. |
| `C:\Users\cjlan\repos\render_queue2.sh` | finals queue script. Logs/contact sheets land in `C:\Users\cjlan\repos\`. |
| `inbox/town-story-engine/` (GIT-IGNORED, never pushed) | the engine. `make_video.py`, `CLAUDE.md`, `CHARACTERS.md`, `new_character.py`, `tools/` (cast_picture, recolor_outfit, paint_outfit, flicker_scan). |
| `inbox/town-story-engine/bounce/` | `STORY_PIPELINE.md` (all staging rules, sets, verbs, props), `render/` (sets, setlib, proplib, proplib_cartoon, wind_grass, detail_pass, blender_render), `core/` (anim, setinfo, propinfo), `tools/plan_story.py` (plan.json format), `clips/<slug>/` (every episode). |
| `inbox/town-story-engine/assets/` | 33 bundled characters (`cast_lineup.jpg`), models, textures, fonts. Made so far: lou (+prison/old), grandpa, judge, police, seniors. |
| Claude memory | `C:\Users\cjlan\.claude\projects\C--Users-cjlan\memory\` (3 Bad Math notes mirroring this file). |

A clip folder holds: `script.txt`, `audio/` (vo_raw.mp3, music.mp3), `timings.json`, `make_plan.py`, `plan.json`, `plan.orig.json`, `CAST-SETS.md`, `gfx/` (episode.js, overlay.html, sfx_cues.py, frames/, compose.py), `segs/`, `out.mp4`, `final_eevee.mp4`, `FINAL.mp4`, `sheet_NN.jpg`, `listen/`, `flicker/`.

Audio assets used so far (MUSIC-LOG.md): fake prince `noir_bed_2`; toy plane `mystery_bed_2`; field vs court `gameshow_bed_1`; pay in quarters `funk_bed_3`; fort knox `heist_bed_1`; epa fake spy `heist_bed_2`; twelve days `christmas_bed_1`; eric conn `noir_bed_2`; fat leonard `heist_bed_3`.

---

## 7. Hard constraints and how the owner likes to work

**Hard constraints**
- **The engine stays local and is never pushed.** `inbox/` is git-ignored. Do not copy it into the repo or upload it. Owner: "Just handle everything locally… create everything here, and then just ship it out."
- **Real licensed photos only** (public domain or CC, clean, free). No stock-site watermarks. **No logos or watermarks on our videos, ever**, and no real brand logos in art. Decoded needs a real photo of the person in the opening seconds. CC BY photos and sounds get credit in the description.
- **AI labels OFF** on every platform (YouTube synthetic media false, TikTok AIGC false, Instagram AI false). No "AI-narrated" anywhere.
- **Never paste secrets** (API keys, tokens, passwords, cookies) into chat, files or commits. Keys live in `inbox/town-story-engine/keys.env` only; never print it.
- **Keep the owner's info private.** Do not put their name, email or details in outside requests, search queries or public posts. The channel is faceless.
- **Commit and push docs and videos after each block of work.** From `REPO`: `git add` the docs, research, `videos/<date>-<slug>/` (video files under 100 MB), `SCHEDULE-NEW.md`, `MUSIC-LOG.md`, `ideas*.md`; commit with a plain message; `git push`. Never `git add inbox/`. Videos over 100 MB stay local. Commit messages end with the co-author line the system gives you.
- No financial advice or picks. No "link in bio". No "follow / like / subscribe" CTAs. Facts exact: "alleged" where unproven, convicted/pleaded only for Decoded, never mock victims, never caricature a nationality or religion, never name a real officer or boss that research says to leave out.
- Never schedule more than 7 days ahead; YouTube max 10 posts per UTC day.
- Scheduled-task and connector notes: PostFast connector (`mcp.postfa.st`) and ElevenLabs connector must be connected in Claude Code.

**How the owner likes to work**
- Lots of parallel agents: fan out research, scripting, set building, rendering and QA at the same time.
- Cheaper models for simple jobs (Haiku/Sonnet for voice timings, captions, packaging, blind reviewers, simple building); the strongest model for directing and scripts. Keep an eye on usage; give time estimates before heavy jobs.
- After every step, send a short update in plain words (what is done, what is next). Do the work yourself; ask the owner only for things you cannot do (a sign-in, an approval, a song file).
- The owner wants "a beautiful experience", a fast pace, lots of detail, a little over the top, and every rule followed with no skipping. They want the machine to run without being asked each time.
- Say what you cannot hear: you cannot hear audio; use `listen.py` and the blind reviewers, and ask the owner to listen when it matters.

---

## 8. Current state and next steps (as of 2026-11-29)

**Already made and scheduled (v3, all four platforms):**
- fake prince v3 (Decoded pilot), Sun 11/29 23:00Z.
- toy plane airline (Pearlman, the standard), 00:00Z Mon 11/30. Post ids in `SCHEDULE-NEW.md`.
- field vs court (What If, $1 bills on a football field vs $100s on a basketball court), 02:00Z Mon 11/30.
- Old-style posts were cancelled; only posts that already published stay live. The scheduling table `SCHEDULE-NEW.md` is the truth; always `list_posts` before adding.

**Being restaged right now, line by line (RULES 149: every word acted out, cut-scene style).** Six queued episodes: `pay_in_quarters`, `fort_knox_books`, `epa_fake_spy`, `eric_conn`, `twelve_days`, `fat_leonard` (folders in `inbox/town-story-engine/bounce/clips/`). The first three already have an older FINAL.mp4 render and are being redone to the newer standard (HD, glides, detail, wind grass, every clause acted). The last three have a plan and voice but no final yet. For each: finish `make_plan.py` to the toy_plane standard, `check` = 0 problems, graphics overlay, sfx cues, final, QA gates (section 4, step 10), `socials.md`, PostFast. Scripts and research are in `research/2026-12-01/<slug>/` (pay-in-quarters, fort-knox-books, epa-fake-spy, eric-conn-honest-abe, twelve-days-real-bill, fat-leonard-navy-feast).

**Next, in this order:**
1. **The 5 episodes that have shot lists** in `research/2026-12-01/*/SHOTLIST.md`: `house-in-the-fridge` (What If), `nikola-downhill-truck` (Decoded; photo CC BY-SA 4.0, credit required; keep the pardon neutral), `ohtani-wait-deal` (What If; recheck the MLB labor deal status; no team logos), `trevi-fountain-coins` (What If), `whitney-wall-street-hero` (Decoded; only the safe dollar figures). Each shot list is one row per clause (script words, what we see, shot, look). Turn each into a `make_plan.py`, then run the whole pipeline.
2. **The 8 fact-checked scripts in `research/2026-12-02/`**: `aa-battery-house`, `alaska-two-cents`, `alves-reis-real-money`, `bakker-lifetime-hotel`, `gift-card-drawer`, `gym-paying-not-to-go` (post the last week of December or first week of January), `helmsley-little-people`, `shkreli-not-the-pill`. They need: grade-3 check, shot lists in the SHOTLIST.md format, CAST-SETS.md, then voice and build. Recheck any "from memory" numbers and any price that moves (gold, batteries, gift-card 10-K) the day you voice.
3. **The long-form** in `research/longform-2026-12-06/PLAN.md`: "Fakers and Frauds" compilation (about 8:00), built from five finished Decoded Shorts (fake prince, Pearlman, Beale, Conn, Francis) in "case-file monitor" frames at 1920x1080 plus about 442 words of new Owen narration; cut each Short's own CTA, keep one final CTA, no follow/like/subscribe asks. Re-render `epa_fake_spy` at 1080x1920 first (its old file is 540x960). Recommended title: "A Toy Plane, a Pork Dinner and a Pizza Hut: 5 Big Liars Caught by Tiny Clues". Different music bed per chapter (RULES 141, MUSIC-LOG).
4. Keep `ideas-v3.md` at 6+ vetted ideas ahead; research more Decoded ideas that have a free photo (Cassie Chadwick is a candidate).
5. Keep three Shorts a day filled at 11:00 / 15:00 / 19:00 ET and one long-form a week.

**First thing to do in a new session:** read this file, open `RULES.md` and `SCHEDULE-NEW.md`, run `list_accounts` and `list_posts` on PostFast to see what is already scheduled, open the toy_plane `make_plan.py`, then send the owner a one-paragraph plain-words update and start on the six restaged episodes with parallel agents.
151. LOOK IT UP BEFORE YOU BUILD IT (owner 2026-11-29: "if you ever want to create something and you're not really sure how it looks … just do a Google search, look at it, get a couple references, and then make it … You're free to look around."). Before modelling a new set, prop or outfit you are NOT sure how it looks (owner: "only look things up if you don't already know what it looks like"), search the web for 2–3 reference images of the real thing (and of the real place / person's look, for Decoded), look at them, and match shape, proportions, colours and details. Note the reference links in the asset's code comment. Everything except the characters' blocky Roblox bodies is built with high fidelity and detail (rounded edges, real materials, small details); character outfits and accessories are detailed too.
152. CADENCE UPDATE (owner 2026-11-29: "get everything you need to get done until next sunday … 3 shorts everyday 2 longforms a week go"). 3 Shorts every day (11 AM, 3 PM, 7 PM ET) + 2 long-forms every week, always scheduled at least through the coming Sunday. Supersedes the 1-long-form part of RULES 140.
153. EVERY VIDEO HAS MATCHING BACKGROUND MUSIC (owner 2026-11-29: "Make sure every single video has background music … matching background music to the theme of the video"). Each episode gets its own bed chosen by mood (Decoded crime: noir / mystery / heist / tense; history: orchestral; sports or workout: upbeat; tech: synth / electronic; holiday: Christmas; quirky money What Ifs: game show / quirky / funk / lo-fi), CC0 or open-licence only, logged in MUSIC-LOG.md, placed at clips/<slug>/audio/music.mp3 and mixed at 18.5 dB under the voice (audible; listen.py BALANCE ≥ 10 dB). The finals queue refuses any episode without a music file, and nothing is scheduled without music heard in the final.
154. NO MOTION GRAPHICS: THE SCENES TELL THE WHOLE STORY (owner 2026-11-29: "For the rest of the content, just skip the motion graphics … I want the scene to mainly tell the whole story … Go fully just detailed scenes, fully hyper detailed scenes."). No overlay graphics layer (no counters, cards, stamps, pills or comment bubbles on top of the video). Every number, name, label and stamp the viewer needs lives IN the 3D world: giant signs, boards, price tags, papers, screens, banners, stamped props (RULES 146). The Decoded real photo appears in-world (a framed photo, a newspaper front page, a TV screen or a mugshot board with the licensed image as its texture). The comment question is asked by the narrator and shown in-world (a character holding a big sign, a chalkboard). Sound effects and music stay. Supersedes the graphics parts of earlier rules.

---
## CURRENT STATE — 2026-11-30 ~02:00 UTC (resume from here)

**Cadence goal:** 3 Shorts/day (16:00Z, 20:00Z, 00:00Z = 11 AM / 3 PM / 7 PM ET) + 2 long-forms/week, scheduled through Sun Dec 6 (RULES 152).

**Already scheduled on PostFast:** Fake Prince (published 11/29), Pearlman 11/30 00:00Z, Field vs Court 11/30 02:00Z, Pay in Quarters 11/30 16:00Z (all 4 platforms; IDs in SCHEDULE-NEW.md).

**Render line (bash /c/Users/cjlan/repos/render_queue2.sh <clips…>, outputs bounce/clips/<c>/FINAL.mp4, log ../<c>_final.log):**
- Running: pay_in_quarters, fort_knox_books, epa_fake_spy, eric_conn, twelve_days, fat_leonard, house_fridge, gift_card_drawer, gym_not_going, ohtani_wait_deal, trevi_coins.
- Queued after that: whitney_hero, then nikola_truck + alaska_two_cents.
- HD ≈ 2 s/frame ≈ 40 min/episode. If a render crawls, kill orphan Blender processes (memory: render-orphans).
- The current run was started before RULES 154. Its FINAL.mp4 files may contain the old graphics overlay. Re-make them without graphics: `py bounce/tools/compose_nogfx.py bounce/clips/<c> bounce/clips/<c>/final_eevee.mp4 bounce/clips/<c>/FINAL.mp4` (seconds, no re-render).

**Being built by agents (they finish with a staged clip, 0 check problems, socials.md):** alves_reis, bakker_hotel, aa_battery_house.

**Not started yet:**
- helmsley_little_people and shkreli_pill: voiced, timed and with music. Photos are in gfx/img/. Build them like house_fridge/alaska_two_cents, with NO graphics and the photo in-world.
- The 2nd long-form of the week. The first is planned in research/longform-2026-12-06/PLAN.md.

**Must do before scheduling each episode:**
1. **No-graphics pass (RULES 154):** episodes staged before rule 154 (the 6 restaged ones, house_fridge, gift_card_drawer, gym_not_going, ohtani_wait_deal, trevi_coins, whitney_hero, nikola_truck) may have had numbers only in gfx/episode.js. Move every such number or name into in-world signs (plan "signs", style board/wall). The Decoded real photo goes in-world as a sign with "image" (style tv/paper/frame: see nikola_truck beat 3). Re-render only the changed segments with `py bounce/tools/story_render.py clips/<c> --res 1080x1920 --samples 64 --quality final --segs a,b`, then re-run the queue's compose step.
2. **QA:** safe_check, mute_board + blind reviewer, audio_board + blind listener, listen.py (music audible, ≥10 dB under voice).
3. **Schedule:** upload to uguu.se → PostFast upload_from_url → create_posts (YT own call; TT/IG/FB REEL, AI flags false) → approve. Account IDs are in section 4. The socials text is in videos/<date-slug>/socials.md.

**Slot plan (fill in posting order):** Mon 11/30 PIQ, Fort Knox, EPA spy → Tue Eric Conn, Twelve Days, Fat Leonard → Wed fridge, gift card, gym → Thu Ohtani, Trevi, Whitney → Fri Nikola, Alaska, Reis → Sat Bakker, batteries, Helmsley → Sun Shkreli + 2 more.
155. RIDE WHAT'S ALREADY WORKING (owner 2026-11-29: "every single time it comes to time for video creation, I want you to look at … the same topics in our niche … random money topics or what ifs or anything money adjacent … find what's trending … a popular question being asked … put your own small little twist on it … We want to do what's already working and just put our twist on it."). Before every new batch of scripts, research what is trending right now: top-performing recent Shorts/TikToks/Reels in money, What If, personal finance and money true-crime; questions people are asking (search suggestions, Reddit, comment sections, news); viral formats. For each pick, mirror the proven topic, question, hook and structure closely, then add ONE Bad Math twist (a surprising comparison, a scale gag, a reveal). Write our own words: never copy another creator's script, footage or audio verbatim (reused-content and copyright strikes kill reach), and every fact is re-verified (RULES 138). Log the source video or post (link, views) next to each idea in ideas-v3.md.
156. AGGRESSIVE, CUSSING, HIGH-ENERGY VOICE (owner 2026-11-30: "a ton of voice fluctuation … aggressive language … imagine a fifth grader cussing … very engaging … 'what the fuck is he talking about' … 'yeah, this guy fucking did this, boom, boom, boom … and guess what? He did this too' … still use our scripts, but … almost vulgar."). Scripts keep our facts and story but are told like an outraged kid who can't believe it: short punchy sentences, "boom", "and guess what?", "this dude really…", rhetorical questions, real cussing (damn, hell, shit, fuck) where it lands as a punch. Voice it on ElevenLabs eleven_v4 with inline audio tags for big swings: [shouting], [excited], [whispering], [laughs], [disbelief], [sarcastic], a quiet line before a loud reveal. LOTS of tone variation (owner 2026-11-30: "a lot of tone variation"): no two sentences in a row in the same tone; switch between hype, whisper, sarcasm, disbelief, laughing, deadpan and fury at least every 1–2 sentences, with an audio tag on almost every sentence. YouTube safety: no strong swears (fuck/shit) in the first 7 seconds or in titles/thumbnails (limited-ads rule); the first line can say damn/hell. Still kid-simple words (grade ≤ 3 apart from the cussing), facts exact, the comment-question ending kept. Applies to every script voiced from now on.

### Update 2026-11-30 ~02:35 UTC
- **Staged and in the render line:** all of the original 19 (helmsley queued; shkreli is still being built).
- **Sunday's 2 extra Shorts:** costco_hot_dog and penny_costs_more. These are the first in the RULES 156 voice. Voiced and timed; builders running.
- **Next week's 8 remaining scripts:** research/2026-12-07/* (fact-checked, script_voice.txt is tagged). Still to voice: cyber-monday-per-second (re-check Adobe's actual total first), mega-millions, black-friday-sale-math, black-friday-1869-gold-panic, dane-cook-pasta-sauce, holmes-one-drop, sbf-paid-back-still-prison, madoff-biggest-number.
- **Long-forms this week:** research/longform-2026-12-06/PLAN.md ("5 liars, tiny clues", Decoded) and research/longform-2026-12-03/PLAN.md ("Money Is HEAVY", What If). Both need their Shorts rendered first, then a 16:9 studio set with an in-world TV (no overlays).
- **Framing lesson from Pay in Quarters' mute check:** wide prop shots in vertical frames leave the bottom half as empty ground. Use 3/4 angles and closer framing.
- Upload host: uguu.se was down 11/30 → ship.sh uses litterbox.catbox.moe (72h). One command per finished clip: bash /c/Users/cjlan/repos/ship.sh <clip> <videos-folder>
157. MADE-UP STORIES, NOT REAL PEOPLE (owner 2026-11-30: "abandon the decoding, like real stories … make up fake stories that are just kind of vaguely based on real ones … expand and over exaggerate everything and make it just some crazy bullshit … way more attention grabbing"). From the next batch on, story episodes are FICTION: invented characters with invented names, invented towns/companies, plots inspired by a real scam or money idea and then escalated into absurd, over-the-top chaos (each beat crazier than the last). Hard limits: never use a real person's name, face, photo or recognisable likeness, and never present invented events as real (no defamation or misinformation); the descriptions say "Fictional story. Any resemblance is coincidence." Money math inside the story can stay real or be clearly part of the joke. Real-person Decoded episodes already built this week still ship as they are; the research/2026-12-07 Decoded scripts (Holmes, SBF, Madoff, Dane Cook, Gould) get rewritten as fiction with new names before voicing. RULES 118 (real photo card) and 138 (exact facts) now apply only to What If math, not to fiction. TONE (owner 2026-11-30: "go into like psycho madness … sometimes a freaky route, like something that'll make people giggle and laugh"): unhinged, chaotic, cringe-funny escalation (marrying the money pile, bathing in coins, confessing the plan to a goldfish, an escape on a stolen ice-cream truck), weird and giggly. Light adult innuendo is OK (owner 2026-11-30: "adult jokes, like innuendos that only older ages will kind of get"): Shrek/Pixar-level double meanings in the wording or a look, only between adult characters, never involving any kid character, nothing explicit (no nudity, no sex acts, no crude body content on screen), at most one or two winks per video; no gore. It must stay within YouTube/TikTok/IG ad-friendly limits. MONEY IS ALWAYS THE HEART (owner 2026-11-30): every story is about money somehow (a scam, fortune, debt, insane purchase, heist, bet or price), with the craziness built around the money and a money twist or the money math as the payoff.

### PIVOT 2026-11-30 ~03:00 UTC (owner: "Ones that haven't been uploaded yet, redo all of them. Abandon the ideas.")
- **Kept (already scheduled):** Pearlman (11/30 00:00Z), Field vs Court (11/30 02:00Z), Pay in Quarters (11/30 16:00Z), Fort Knox (11/30 20:00Z). Fake Prince is published.
- **ABANDONED (built, never posted):** epa_fake_spy, eric_conn, twelve_days, fat_leonard, house_fridge, gift_card_drawer, gym_not_going, ohtani_wait_deal, trevi_coins, whitney_hero, nikola_truck, alaska_two_cents, alves_reis, bakker_hotel, aa_battery_house, helmsley_little_people, shkreli_pill, costco_hot_dog, penny_costs_more, plus both long-form plans. Their sets, props and characters stay in the engine for reuse.
- **NEW batch:** 19 scripts in research/2026-12-08/ (RULES 155–157: fiction, unhinged, cussing voice), written to reuse existing sets.
- **Pipeline for each:** voice script_voice.txt (Owen, eleven_v4, 1 take) → clips/<slug>/audio/vo_raw.mp3 + script.txt → `make_video.py voice <slug> --target words/3.25` → build agent (no graphics, music.mp3) → render_queue2.sh → `bash /c/Users/cjlan/repos/ship.sh <clip> <folder>` → PostFast.
- **Empty slots:** from 12/1 00:00Z (Mon 7 PM ET) through Sunday.
- **Voiced 11/30 ~03:10Z (download not done yet):** ElevenLabs flow/generation ids: goldfish-coin YjuUaPbB7zOb77RGJPo1 / u4Ga6bZQPR6trtgIRkWs; prince-of-snackistan DONE (clips/prince_of_snackistan voiced+timed, music caper_loop_1); millionaire-mindset-chad PC9ecAPjqrHBpudqizB5 / fIpDTvmGx0qhM9DpR7vr. Fetch each with creative_get_generations → full_res_url → clips/<slug_underscored>/audio/vo_raw.mp3, then copy script.txt and script_voice.txt, then `make_video.py voice`. The other 16 scripts in research/2026-12-08 are not voiced yet. Re-check sources first: text-scam $470M, Mega Millions cash, the slugger deal value.
158. FASTER CUTS: A NEW SHOT EVERY 1–2 SECONDS (owner 2026-11-30: "a little bit more faster … back to back to back … variations between 1 to 2 seconds"). Supersedes the 2–3 s pace in rules 149/150: every shot lasts 1–2 s (vary it, never a steady rhythm), with a new angle, subject or action each time. Swoops inside a place are short (engine default glide 0.45 s), so a cut can follow almost immediately.
159. A DERANGED NARRATOR (owner 2026-11-30: "I want the voice to almost sound like a crazy motherfucker … crazy as shit narrating this … he's a deranged motherfucker"). The narrator sounds unhinged: manic energy, sudden screams, creepy whispers, maniacal cackles mid-sentence, talking to himself, wild pace changes. Use tags like [manic], [unhinged], [maniacal laugh], [screaming], [creepy whisper], [cackling], [muttering to himself] on top of rule 156. TODO after the 11/30 reset: design 2–3 "deranged narrator" voices with creative_design_voice, A/B them against Owen + tags on one script, keep the craziest one that stays clear, and record its voice_id here and in BADMATH-MASTER.md. Never re-voice anything already voiced (owner 2026-11-30: "dont revoice stuff"); the new voice applies only to scripts voiced after it is chosen.
160. SIGN-OFF SLOGAN (owner 2026-11-30: "find an off the wall slogan u say every video"). Every new script ends, right after "Tell me in the comments.", with: "[maniacal laugh] [screaming] BROKENOMICS!" (owner: "crazier" … "and 1 word") Same words every time, so it becomes the catchphrase. It applies to scripts voiced from now on (no re-voicing).
- **mock15 (11/30):** trophy prop fixed (cup widens upward), plan fixed (Gary raised onto the podium with place 4th value -2.2 and belly false; wider cash shot). gfx/sfx_cues.py is copied from aa_battery_house but still has leftover lines from that clip below CUES (KeyError 'a big pack'): delete them, then py sfx_cues.py, make_video.py final mock15, tools/compose_nogfx.py, and send the clip to the owner.
161. VOICE = TITAN (owner 2026-11-30, after an A/B against Owen on the same wacky line: "titan"). From now on every new script is voiced with ElevenLabs "Titan – Young, Dramatic, Epic Storyteller", voice_id f5KRUAmxOzuhrrp8V3zv, model eleven_v4, 1 take, with the rule 156/159 tags. Supersedes Owen for new scripts. Takes already voiced in Owen are kept (no re-voicing).
- **Titan takes voiced 11/30 (fetch with creative_get_generations):** two_dollar_parcel q81BwWNuKjAkTYmwLMN1/BVuLdt2BiRydnkZ4fyey; mayor_scratchers bTYvZIF1Zvq93KterDth/Q3pcZ0SAfgBQRI6lRQKg; hot_dog_forever jsqpmveOHQtTpQgDgy2t/pTKfSWvDuCrdJmnIW0v8; penny_heist i9sQvUWdFgSOoUieaVxD/R0zNISg1gxhiZ9hJvU1W; doorbuster w5Zo8abSTydk3GjFY4Bf/nabKGmVUaIW1UDK4qdzA; pie_club IVSp1vPh77183TEVr4oT/ON4Kt9Poqc7QxEeirEmM. Builders running: prince_of_snackistan, goldfish_coin, millionaire_chad.
- **More Titan takes 11/30:** cupid_capital o2qj4yvpUItsBFOPLF7x/1IC7TBK2o8EXjKZmXzqZ; save_the_goose 40nVOAa0lYFM7iXu1WEQ/i5WVvFKmPwcbzhPSEtYA; selling_statue OLJLHJjEXUehXNBu7KPo/ez06iqjybU33jNFtUd1v; cyber_week GdeDyRIDAbsAphBBZjZd/hklobyYdXvnfYVkTwVTm; fake_deal O5kEIksJeiV98Y7y77tJ/wPtsgNhJixRD5sV4Mnhz. **Voiced and timed, ready to build:** two_dollar_parcel, mayor_scratchers, hot_dog_forever, penny_heist, doorbuster, pie_club.
162. CATCHY MUSIC, EVERYTHING ON THE BEAT (owner 2026-11-30: "make sure the music has catchy elements … always a catchy song that fits the vibe … on beat with the cuts … all the cuts … all the zooms. Everything is on beat because that adds cohesiveness"). Pick tracks with a clear beat and a hook (funk, hip-hop, upbeat, game-show, caper, quirky, lo-fi with drums, electronic); no beatless ambient, acoustic or drone beds. The engine snaps every cut between places, every shot change, swoop and word-cued action to the nearest beat of clips/<clip>/audio/music.mp3 (within 0.22 s; tools/plan_story.py _snap, beat grid cached in audio/beats.json by librosa). Meme hits and impacts in sfx_cues.py also land on beats where they can.
163. FORMAT FIRST: STEAL WHAT'S VIRAL, THEN ADD OUR TWIST (owner 2026-11-30: "continuing to use extreme amount of research and finding outliers doing extremely well, and maybe even in other niches or other topics or video formats … find viral formats and then go for the business … If you do not have a viral format or a viral thing that you're grabbing from, it's not a good idea, unless it's something that you really think will be good."). Every batch starts with outlier research: Shorts/TikToks/Reels performing 5x+ their channel's normal views, in ANY niche (comedy skits, animation, storytime, "what if", POV, ranking, satisfying, reaction, AI-story, cartoon formats), plus trending sounds and hook structures. For each idea record: the source video (link), its views vs. the channel's median (the outlier ratio), the FORMAT being copied (hook shape, pacing, structure, recurring gag), and our twist (money story, Bad Math voice, BROKENOMICS). No source format = no video, unless it is a truly exceptional idea, flagged as such. Ideas are logged in ideas-v3.md with the outlier link and ratio. Never copy footage, audio or script text; copy the format.
164. BRANDED THUMBNAILS ON EVERY POST (owner 2026-11-30: "add little thumbnails to every video … little real thumbnails and little short thumbnails so it looks organized on our page"). Every video gets two thumbnails in one consistent style, made by brand/tools/make_thumb.py from a clean render frame (no burned captions): cover_9x16.jpg (1080x1920) set as the cover on TikTok / IG Reels / FB Reels (mediaItems[].coverImageKey) and thumb_16x9.jpg (1280x720) set as the YouTube thumbnail (controls.youtubeThumbnailKey). Style: hero frame, bottom dark gradient, a 2–4 word title in heavy yellow caps with a thick black outline, inside the safe zone, plus a small yellow "BAD MATH" tag. ship.sh makes and uploads them automatically: bash ship.sh <clip> <folder> "<TITLE>".
- Slots used: 12/1 00:00Z Prince. Next free: 12/1 16:00Z, 20:00Z, 12/2 00:00Z… The render worker (render_daemon.sh, list render_list.txt) renders queued clips; ship with ship.sh <clip> <folder> "TITLE". IG disconnected again 11/30 ~07:30Z.
- **Titan takes for the 12-09 batch:** vending_machine I5LaQeqWXPYeqh2cORJi/6npzDCplZYLcBUFCsFgA; trio_swan jYCzyGQedPpHGcnrVaqF/z4cOO9YXYEnmAJhKvLPH; duck_doc obT9OT7sFqKD4gQQV67s/QFyJMxTlVz3T2u2nzBMZ; declined_glow_up 9RMAkHmSCDFIhbGbm2hW/FdciCO0BnCOyYEULZkMz; yes_but_penthouse cwj1QwTMz38u7CBB7Fff/S3UYhkyUPSYEU7z6QJDj. Render worker list: render_list.txt; ship_next.sh ships finished clips (titles.txt).
- **Next free slot:** 12/4 16:00Z, then 20:00Z, 12/5 00:00Z (3/day: 16:00Z, 20:00Z, 00:00Z).
- **All 24 new-style episodes staged and queued (11/30 ~08:40Z).** render_list.txt is the render order; shipped.txt lists what has been posted; ship_next.sh ships the next finished clip, then post it via PostFast into the next free slot (16:00Z/20:00Z/00:00Z). IG is disconnected, so YT/TT/FB only until it is reconnected.
163. FORMAT FIRST: STEAL WHAT'S VIRAL, THEN ADD OUR TWIST (owner 2026-11-30: "continuing to use extreme amount of research and finding outliers doing extremely well, and maybe even in other niches or other topics or video formats … find viral formats and then go for the business … If you do not have a viral format or a viral thing that you're grabbing from, it's not a good idea, unless it's something that you really think will be good."). Every batch starts with outlier research: Shorts/TikToks/Reels performing 5x+ their channel's normal views, in ANY niche (comedy skits, animation, storytime, "what if", POV, ranking, satisfying, reaction, AI-story, cartoon formats), plus trending sounds and hook structures. For each idea record: the source video (link), its views vs. the channel's median (the outlier ratio), the FORMAT being copied (hook shape, pacing, structure, recurring gag), and our twist (money story, Bad Math voice, BROKENOMICS). No source format = no video, unless it is a truly exceptional idea, flagged as such. Ideas are logged in ideas-v3.md with the outlier link and ratio. Never copy footage, audio or script text; copy the format.
164. BRANDED THUMBNAILS ON EVERY POST (owner 2026-11-30: "add little thumbnails to every video … little real thumbnails and little short thumbnails so it looks organized on our page"). Every video gets two thumbnails in one consistent style, made by brand/tools/make_thumb.py from a clean render frame (no burned captions): cover_9x16.jpg (1080x1920) set as the cover on TikTok / IG Reels / FB Reels (mediaItems[].coverImageKey) and thumb_16x9.jpg (1280x720) set as the YouTube thumbnail (controls.youtubeThumbnailKey). Style: hero frame, bottom dark gradient, a 2–4 word title in heavy yellow caps with a thick black outline, inside the safe zone, plus a small yellow "BAD MATH" tag. ship.sh makes and uploads them automatically: bash ship.sh <clip> <folder> "<TITLE>".
165. CLEAR STORYLINE + CONSISTENT VOICE (owner 2026-11-30: "fix all the whispering and make the voices more consistent … fix the stories so they actually have a clear storyline … it's a little too wacky … the dollar bills, the size of a football field versus a basketball field. That had enough structure, but crazy enough that people interacted with it. It is our best performing video yet … take a little bit more inspiration from those"). The Field vs Court episode is the structure model:
- Every script follows one clear spine: (1) the hook is ONE simple question or choice in the first line; (2) setup in plain words: who, what, the rules of the bet or story; (3) the numbers escalate step by step, each step a clear "so…" that a kid can follow; (4) a twist that flips the expectation; (5) the payoff answer; (6) the viewer's choice ("Which would you pick? Tell me in the comments.").
- One main character and one main idea per video. Gags support the story and never replace it; at most one absurd image per section.
- VOICE: no [whispering] at all. One consistent, confident, high-energy narrator: allowed tags are [excited], [sarcastic], [disbelief], [laughs] (sparingly) and [shouting] only on the big reveal. Cussing stays as punctuation, not every line. This supersedes the whisper / extreme tone-swing parts of rules 156 and 159.
- **Rule 165 re-voice takes (Titan):** prince rm06txvkpb6Y5eDi8rM0/7aEBMK8MQEVnCFvO0l25; chad yhip7XCM7vuH2jrYMNka/LJYzvdIYQg4uzsAy8OD0; goldfish BGIf3s3qw3T3FBGpY96O/zKYS2jvY8X6hfEh28g0p; mayor wDMJ4RzTLLViS4LEaYOc/uK9m45vZHSDDYBfg5h1T; parcel ltklXY9d8sWAznQexT40/x3DCgq0peELj3VVZjq09; hotdog yyKnKgn7JzTJK11RgoaJ/L915v3kBo0XHiE1I6FbC. Set up each with bash /c/Users/cjlan/repos/voice_setup.sh <clip> <url>.
- **Rule 165 takes, batch 2:** penny SKcui0vzYt5OjU1t5c5k/NUaSdXQRMHvvdOsGbJL7; pie yoSS3IC9CzOwCMEqND1k/XQVld9iCKZHwleW46omi; doorbuster arOuN1nVbapj9suuxxHO/Xdc7rUB3OMvtWjG4opkP; statue yvNo0mkeZi8sndRKQU0R/QBGzygw2Fu4x0DN0Fozr; cupid 6GQM6Jy7utfjM5kV7Dav/RzovlF2j8RsaI5s6QgYN; goose YulcnTegRhzUHYY56r7j/ByOx2PZ5lkL5PYjW3YYJ. Rebuilding (agents): prince, chad, goldfish.
166. WELL-BUILT STORIES, KID-SIMPLE WORDS (owner 2026-11-30: "I want the stories to be well thought out and kind of complex, but still simple enough that a fourth or third grader can understand."). Each story has layers, not just a list of gags: (1) a character with a clear goal and stakes; (2) a plan with money math that builds; (3) a mid-story twist that changes the plan; (4) consequences that follow logically from earlier choices; (5) a final payoff that ties back to a detail planted early (a setup → payoff the viewer can spot on rewatch). Words and sentences stay grade 3–4 (short sentences, everyday words, numbers said simply). Builds on rule 165's spine.

## 2026-11-30 state (rebuild)
- All 24 rule-165/166 scripts voiced (Titan, eleven_v4). Last 12 takes: vending xQGPnNzahhB2bYSu5A2z, duck_doc 2gtYAyUykGgEXA7xpwt3, heist N28iwpSbkj1VjzdLqsP6, declined ybjQAk1thtQRXHYRoPOp, billion Wr9CVd1izyLZ55GPdLkU, swan 8kiAjd5fPRF8aTSNh5b3, cyber 5U6OZXAOBTzACwn3qf6z, fake_deal yyBvEhNysymyzxUoo8uG, penthouse hYwMk5UkxvHEgCwMxn4l, broke_billionaire 3bSW74Lge3MPkHwGdYLN, quarter_pool XnzOEboA6ZFWQK5pDWt4, tiny_debts ydDeaRfIAGgfFk6FcjBN.
- NOTE: always pass generations_count 1 (default made 2 takes each on the last 6).
- Rebuilt + queued: prince_of_snackistan, goldfish_coin, millionaire_chad. Building: mayor_scratchers, two_dollar_parcel, hot_dog_forever.
- Free post slots start 12/1 00:00Z (16/20/00Z daily). Instagram disconnected.
- Next free slot: 2026-12-01 16:00Z
- Next free slot: 2026-12-01 20:00Z
- All 24 rebuilds staged and in render_list.txt (2026-11-30 14:20Z). Renders ~40 min each; ship_next + schedule each into next free slot.
- Next free slot: 2026-12-02 00:00Z
- Next free slot: 2026-12-02 16:00Z
- Next free slot: 2026-12-02 20:00Z
- Next free slot: 2026-12-03 00:00Z
- Next free slot: 2026-12-03 16:00Z
- selling_statue shipped (video at videos/selling-the-statue/video.mp4) but HELD unscheduled: story episode; owner's What-If-only call (RULES 167) pending on story fillers.
- 2026-11-30 17:15Z: owner cancelled all non-What-If content (RULES 167). 21 story posts deleted; the 13 unrendered story clips removed from render_list.txt (backup old_run/render_list.before_cancel.txt). Rendered story videos stay on disk, unposted. Queue now: count_a_billion, quarter_pool, heist_ranking, cyber_week (What Ifs). Next free slot: 2026-12-01 00:00Z. New What Ifs = trap-choice format.
- 2026-11-30 ~18:00Z: 6 trap-choice What Ifs voiced (Titan): everest_vs_giraffe, earth_vs_empire, pool_vs_minivan, eiffel_vs_suitcase, billion_pennies, quarters_vs_hundreds (research/whatif-2026-11-30). Builders running on everest, pool, quarters (WHAT IF mode, WHATIF-TEMPLATE.md). Queue next: earth, eiffel, billion.
- count_a_billion shipped 18:xxZ but HELD (old format; contact sheet shows clipped half-sign shots like '000 SECON' and empty frames; below the FvC bar, RULES 167). Older What Ifs quarter_pool/heist_ranking/cyber_week stay at the back of the render queue.
- Owner 2026-11-30: keep quarter_pool/heist_ranking/cyber_week (old-format What Ifs) + count_a_billion as BACKUPS: post only when a slot would otherwise be empty; template What Ifs always go first.
- 2026-11-30 RULES 171: sets.py _sign now centres text/sizes panels (engine, local). pool/everest/earth pulled from render_list for a layout-polish pass (agent re-adds each when clean).
- Owner 2026-11-30: the 6 posed-style template What Ifs (quarters, pool, everest, earth, billion_pennies, eiffel) are NOT to post; when research/sensbloxx-2026-11-30/BREAKDOWN.md arrives, stop their renders and rebuild them as live action (RULES 172-173).
- 2026-11-30 ~19:30Z: SensBloxx breakdown landed (research/sensbloxx-2026-11-30/BREAKDOWN.md). Render daemon + shipper STOPPED and Blender killed per owner; posed What Ifs not posted (quarters_vs_hundreds finished rendering, unposted). Next: owner picks mascot + 5 decisions, then engine overhaul (RULES 174).
- 2026-11-30 ~20:00Z: ENGINE-OVERHAUL.md written (gap list + plan). Agents running: engine pilot-minimum build (style live, motion gate, cam vocabulary, fly hook, verbs, build helper; backups in inbox/town-story-engine/_backup_2026-11-30), Tally character (brand/mascot/), SensBloxx script analysis (research/sensbloxx-2026-11-30/SCRIPTS.md). Pilot: 90 s Everest vs Giraffe starring Tally.

- Auto-review 2026-12-01 15:10 UTC: Field vs Court still the outlier (11–27x median); non-choice What Ifs/Decoded ~200–1,900 impressions. Added RULES 191: caption's first line (and YT title) is the A-or-B question. Details in ANALYTICS.md.
