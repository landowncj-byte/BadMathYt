# What If template: rebuild Field vs Court, new topic (RULES 167-168)

Owner, 2026-11-30: "that pace, the camera angles, the scenes, the placement of the characters, analyze literally every single thing and recreate that, just with a different topic." Retention held above 50% until about 45 s. The only weak part was the ending CTA, where most viewers dropped.

The source to copy is `inbox/town-story-engine/bounce/clips/field_vs_court/` (make_plan.py, gfx/sfx_cues.py, gfx/episode.js). Every new What If starts as a copy of its make_plan.py. Swap the places, props, numbers and words; keep the beat skeleton, shot grammar, blocking and pace.

## 1. The numbers to hit
| | Field vs Court | Target |
|---|---|---|
| Length | 51.0 s, 161 words (3.2 words/s) | 42-48 s, 135-150 words. Cut the tail, not the middle. |
| Beats | 15 | 14-15 |
| Shots | 28, **1.82 s average**, from 1.7 s to 7.2 s per beat | 26-30. Fast beats get 1 shot; beats with a reveal get 2-3. |
| Places | 2: one famous place per option, alternating (field, court, field, field, field, court, court, court, field, court, field, field, field, court, court) | 2 places that ARE the two options, cutting back and forth |
| Cast | 2, the same all the way: **kid "you"** (jax, blue hoodie) + **top-hat host** (mayor) | the same two characters in every What If (series consistency) |
| Sound | ~20 hits, every one on a spoken word; gameshow music bed | ~20 hits; a catchy game-show / quirky bed; music ≥ 10 dB under the voice |

## 2. The beat skeleton (copy it 1:1)
| # | Time | Line in FvC | Job | Set | Shots (size, angle, height) | Action / blocking |
|---|---|---|---|---|---|---|
| 0 | 0.0-6.1 | "Someone offers you a football field of $1s, or a basketball court of $100s." | HOOK: both options in one sentence | Place A | medium two-shot az 0 → close on kid az 15 **ground hero** → close on host az -15 | A cash pile SLAMS down at 0.45 s (boom). Host "ta-da" grin; kid shock on "you"; host points across to option A. Kid left (x -2.5), host right (x +3), both facing camera, turned 20°. |
| 1 | 6.1-8.7 | "You have 24 seconds to pick. Easy, right?" | urgency + the "obvious" bait | Place B | **wide high** two-shot → medium kid az 15 → close kid ground hero | Host points at B; kid "think" pose, sus face, then grin + hands on hips on "easy". Clock starts. |
| 2 | 8.7-13.3 | "The field is 12x bigger. That's a lot of grass covered in cash." | why A LOOKS obvious | Place A | **wide high aerial** az 0 → wide high az 35 → medium high | Aerial over the WHOLE place carpeted edge to edge. Kid lies down in the cash, joy face (a "money angel"). |
| 3 | 13.3-16.7 | "But every bill is the same size, a hundred or a one." | THE FLIP FACT (at ~13 s) | Place A | medium az 15 → close az -10 | Kid holds up both bills side by side (two_bills prop), sus face. One clear prop = the whole idea. |
| 4 | 16.7-23.9 | "A field takes about half a million bills: about $518,000." | math for A | Place A | medium on host + money-counting machine az 10 → close kid ground hero | Host feeds a counting machine on the field; counted pile beside it; kid both arms up, joy. The number goes up on a BIG BOARD. |
| 5 | 23.9-26.8 | "Now the court. It only takes 42,000 bills." | B looks small | Place B | medium follow (kid walks in) → wide high az 30 | Kid walks onto B, sus face. |
| 6 | 26.8-30.1 | "But they're hundreds. That's $4.2 million." | math for B | Place B | low shot on three money towers (size 0.3, height 3) → close kid ground hero az 10 | Three $100 towers; kid shock. The big board shows B's total. |
| 7 | 30.1-31.8 | "More than 8 times the field." | THE PAYOFF | Place B | medium two-shot, high | Kid JUMPS, joy; host shocked in the back (z -30). A giant "8x MORE" stamp. |
| 8 | 31.8-35.2 | "And here's the kicker. The field's money weighs over half a ton." | physical twist, part 1 | Place A | medium kid az 15 → medium on pile + kid az -20 | Pile on a big scale; the readout says "1,141 LB"; kid strains, worried, then shock. |
| 9 | 35.2-39.0 | "The court's? About 90 lb. Carry it out in two bags." | physical twist, part 2 | Place B | close kid ground hero → medium two-shot follow | Kid and host each hold a duffel and walk off the court; kid grins. |
| 10 | 39.0-40.7 | "So when does the field win?" | re-ask (3rd turn) | Place A | medium az 20 side | Kid thinks, sus face. |
| 11 | 40.7-42.6 | "In fives, it still loses." | A tries again, still loses | Place A | medium two-shot | Kid facepalm, sad; host shrugs. Board: "$5s: $2,587,890, the court still wins". |
| 12 | 42.6-46.2 | "In tens, it finally wins, at $5.2 million." | A's break-even | Place A | medium az -15 → close ground hero | Kid jumps, joy. Board: "$10s: $5,175,780, now the field wins!" |
| 13 | 46.2-48.3 | "Anything smaller than a ten, take the court." | the verdict | Place B | medium az 10 side | Kid holds the duffel, points at B, smug. |
| 14 | 48.3-51.0 | "So, field or court? Tell me in the comments." | CTA, **where viewers dropped** | Place B | medium two-shot | Both look at the camera; the comment bubble. **Replaced: see §5.** |

The spine in one line: the choice → "Easy, right?" → why A looks obvious → ONE flip fact → A's math → B's math → payoff multiple → a physical twist (weight/space/time) on both sides → "so when does A win?" → still loses, finally wins → verdict → the question.

## 3. Camera grammar (shot recipes in `make_plan.py` terms)
- `S(at, on, size, az, ...)`. Helper: `HERO = dict(height="ground", fov=75)`.
- **Ground hero close-up** (`"close"`, az ±10-15, `side=±0.17`, `**HERO`) on every big reaction. It is the most-used shot, about 7 times.
- **High wide aerial** (`"wide", height="high"`) whenever scale matters. It shows the WHOLE place carpeted in money, about 5 times, and only on place shots.
- **Medium two-shot** (az 0) for the host/kid exchanges at the start and end of the video.
- **Prop shot** (`["prop:x"], 0.3, height=3.0` or `[HOST, "prop:counter"]`) when a number is being proven.
- **Follow** (`follow=True`) on walks (into place B, walking out with the bags).
- Angles stay small (az -20 to +35); there are no back-of-head shots. Each beat with two or more shots moves wide → medium → close, or medium → close.
- Shots change on spoken words (`"w4"` = word 4), so every cut lands on a key word, snapped to the music beat (RULES 162).

## 4. Places, props and blocking
- Each option IS a famous place, built for real and carpeted edge to edge with the money prop. FvC used a grid of `dollar_carpet` / `hundred_carpet` tiles every 20 m across the whole field/court, and that carpet is in EVERY beat set there. Also add the place's sky/stands frame (`frames=[FIELD_AIR]`) for the aerial.
- Blocking: kid left (x -1.5 to -3), host right (x +3 to +5); the host is often behind at z -20/-30°, reacting. Solo beats put the kid at the centre (0, 1). Both always face the camera.
- One proof prop per math beat: a counting machine, money towers, a scale with a readout, duffel bags, two bills held up.
- Faces change on the key word: shock / sus / grin / joy / worried / smug / sad. Poses: ta-da, think, hips, both_arms_up, facepalm, shrug, point, jump, lie.
- **No overlays (RULES 154).** Everything FvC had as overlays now lives in the world:
  - The "WHAT IF" title becomes a banner/ribbon board at the place.
  - The 24-second TIME TO PICK clock becomes a real **shot clock / scoreboard** prop counting down from the "24 seconds" line.
  - Big money counters become **jumbotron / scoreboard** signs next to each option.
  - The "8x MORE" stamp becomes a giant stamp sign that slams in.
  - Weight cards become **scale readouts**.
  - The fives/tens comparison board becomes a jumbotron board.
- HD look (RULES 148): sunny, bright, crowded stands, wind in the grass, bloom, DOF on the hero close-ups.

## 5. The ending fix (where viewers dropped)
In FvC the last 5 s were a slow verdict, then "So, field or court? Tell me in the comments." on a static two-shot. That is where viewers left. New rule:
- The verdict and the question merge into ONE fast line (≤ 2 s): "Under a ten? Take the court. Field or court?" Never say "tell me in the comments"; the first comment and the caption ask it instead.
- The final shot is a fast hero close-up of the kid turning to camera, with both places' boards visible. Then "BROKENOMICS!" (≤ 0.8 s, RULES 160), then cut straight back to the hook's look (the same place and framing as shot 0), so the loop replays seamlessly.
- The video ends within 1 s of the question. No outro, no lingering two-shot, no CTA bubble.
- Total target is 42-48 s, which removes the 5-7 s tail that lost people.

## 5b. Stakes, urgency and the dopamine loop (RULES 169: owner's story-loop reel, STYLE.md §18)
The countdown is a big part of why FvC held. Every What If runs the story loop on top of the beat skeleton:
1. **STAKES in the first ~5 s.** Someone to root for: the kid, which is "you". Something at risk: you only get ONE; pick wrong and you walk away with the loser's pile, or with nothing. A clock: the in-world shot clock / scoreboard starts counting down on the urgency line ("You have 24 seconds to pick") and is visible in most shots until the question; it hits 0 with a buzzer right on the final question. Make the stakes concrete and a bit absurd: the host holds the briefcase or the keys, the loser's pile gets bulldozed or burned, and so on.
2. **THE BIG QUESTION.** It is the choice itself, said as a question, by 7 s ("Easy, right?").
3. **INFORMATION AS REWARDS.** Each beat pays out ONE new fact (a hit of dopamine: a number slams onto a board, a sound hit, a reaction close-up), and every answer ends on a NEW open question, a REHOOK, every 5-8 s: "But every bill is the same size…", "Now the court.", "And here's the kicker.", "So when does the field win?". Never two facts in a row without a reaction shot, and never a fact without a new question after it.
4. **THE TWIST.** The obvious answer flips (the trap choice), and then a second, physical twist (weight, space, time) makes the winner even better.
5. **THE PAYOFF, then the loop.** The verdict and the question land as the clock hits 0, then BROKENOMICS!, then cut to the hook frame.
Write the loop map on the shot list before building: `STAKES: … / CLOCK: starts w#, buzzer w# / QUESTION: … / FACTS+REHOOKS: beat → fact → next question … / TWIST 1: … / TWIST 2: … / PAYOFF: …`. A script with a gap of more than 8 s without a new question, or without stakes in the first 5 s, fails.

## 6. Script rules (on top of RULES 165-167)
- Use exactly two options in one hook sentence, with both named and both money amounts or denominations stated.
- Use "Easy, right?" (or a twin) by 9 s; the flip fact by 13-14 s; the payoff multiple by about 30 s; the physical twist by about 32-38 s; "So when does [A] win?" by about 39 s.
- Re-ask the choice about 3 times (6 s, 39 s, end).
- Say every number by ear ("five hundred eighteen thousand dollars"), rounded, and show its exact twin on a board.
- Voice: Titan, one consistent confident energy, no whispering; the `[shouting]` tag only on the payoff multiple. No strong swears in the first 7 s or in titles.
- Keep the sentences kid-simple (grade 3-4).

- RULES 189 (2026-12-01): the lesson that flips the pick comes from a rotating source (bad or good past experience as a flashback, friend, rival, stranger, pet, teacher, himself; family at most 1 in 4; log it in research/LESSON-LOG.md). Every script gives Tally a personal want (what the money is FOR, who it helps), what he'd lose, and one low moment where we worry for him before the turn; the ending pays off the want. Vary the crisis kids, pivot line and ending habit between videos.
- RULES 190: Tally is always rooted for; about half the videos add a clear bad guy (selfish money goal, shown mean/sneaky early, comeuppance when the math flips), the rest have none. The bad guy is a real bully (mocks Tally, laughs at his struggle, snatches/knocks over his stuff, cheats), ideally a parody cameo; cartoon-level cruelty only, no slurs or identity jokes, and he loses big. Mix it up; log it in research/LESSON-LOG.md.
- RULES 191: end every new script with one rotated interactive hook: a comment vote that decides Part 2 (we really make it; log in research/VOTES.md), a cliffhanger Part 2 sign, the recurring TALLY'S JAR counter / returning bully, or guess-the-number. First comment mirrors it as a one-tap vote.
- RULES 192: frame every comparison/zoom at the scale of the larger compared thing (it just fills the frame, reference object beside it at true scale); building-tall = building-scale shot, apple-thin = apple-scale shot; zooms stop at that scale. Write the target scale per shot in SHOTLIST.md.

## 7. Ship check
A contact sheet next to FvC (`videos/2026-11-30-field-vs-court/video.mp4`) with fps=0.7, tile 7x5. Same density of money on screen, same mix of aerials and hero close-ups, same two characters, boards readable, an ending under 2 s after the question.

## 8. Satisfying visuals and eye control (RULES 170)
- **Stacks build one by one.** Build a stack as N bill/coin props (or one prop with an animated grow), each dropping in with a staggered `path` ([t, x, y, z, ...] keyframes like FvC's cash drop) and a tiny bounce. Fast at first, then accelerate on the music beat, then a final *thunk* when it reaches the top, with a sound tick per item early on (thinned out as it speeds up). Hold the shot until it finishes (3-5 s is fine).
- **Carpets roll out.** The money carpet spreads across the place tile by tile in a wave (stagger each tile's drop by its distance from the start corner) while the camera cranes up to show the whole place.
- **Scale reveals** are a slow eased pull-out / crane-up (use a long glide and a `high` / aerial end framing) to the WHOLE place or landmark, with the money glowing (emission on the bill material, a soft green for $1s, gold/green for $100s) so it reads at phone size.
- **Highlight what matters:** emission/glow and a key light on the focus object (the stack, the scale readout, the board number); the rest darker. DOF stays on (auto by shot size) and the focus is on the subject; the background is blurred. One focal point per shot.
- Write `SATISFY:` on each beat in SHOTLIST.md (what the satisfying motion is), and check it on the contact sheet.

## 9. Neat layout + word-synced camera (RULES 171)
- Signs: use plan `signs` (now auto-centred and auto-sized by the engine). Custom boards in proplib: put the text at the exact panel centre (sets_school.text centres itself), size the panel from the text, same padding on all sides, and use a consistent font size per board family.
- Placement pass per beat: list every prop/board/character position, check bounding boxes don't intersect (stamp vs clock vs board vs heads), everything rests on the ground/table (z = surface), boards aligned to a shared height/baseline and facing the camera. Leave margins.
- Shot pass per beat: for each shot write which spoken word it lands on and what it shows; the shot must show that word's object/number/face. Reaction close-ups are front-on (|az| ≤ 25), with the face filling the upper-middle of the frame.
- Ship gate: a 1080x1920 frame from the middle of EVERY shot (contact sheet at full res), checked for centred text, no clipping or overlap, readable faces, and the subject matching the word.

## 10. Live animation (RULES 173) — overrides the "pose" habits in §2-§3
Field vs Court's beat ORDER and story loop stay, but its staging was mostly posed characters and camera angles. From now on each beat is an ACTION performed on screen: write `ACTION:` per beat (who does what, start → end, in one continuous move), give every character a moving verb in every shot (walk/run/carry/push/climb/throw/stack/drive/fall/chase/give/hug/high_five/fly/loop…; reactions happen while moving), move props with `path`, and shoot it with moving cameras (`follow=True`, tracking glides, push-ins, crane-ups) in fewer, longer takes. A pose-only shot fails review. Final details follow research/sensbloxx-2026-11-30/BREAKDOWN.md (RULES 172).

- RULES 203 (permanent, all scripts): write the script as a continuous chain of open questions; every answer opens the next one; never ~10 s with no open question; list the chain at the top of format.md; each question opens/closes visually on the same words (201).
