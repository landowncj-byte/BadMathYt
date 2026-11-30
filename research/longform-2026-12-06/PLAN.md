# Long-form plan, week of 2026-12-06: "Fakers and Frauds" compilation + new connecting narration

Status: PLAN ONLY. Nothing voiced, built or rendered. Facts come only from research/2026-11-26/gignac-fake-prince, research/2026-11-30/lou-pearlman-fake-airline and research/2026-12-01/{epa-fake-spy, eric-conn-honest-abe, fat-leonard-navy-feast} (their "Safe to say" lines and the finished Short scripts). Cadence: RULES 140 (1 long-form a week). Quality/look: RULES 135-150, PIPELINE-V3.md, reference episode `inbox/town-story-engine/bounce/clips/toy_plane_airline`.

## 1. Theme
**"The fake looked real. The catch looked small."** Five cons (an airline, a prince, a spy job, a pile of doctor notes, a bribery feast). Each fell apart on one small, almost boring clue: a toy-sized plane and a tourist, a pork dinner, phone calls from home, notes written before the doctors saw anyone, moving trucks and an airport. Two of them (Eric Conn, Leonard Francis) also cut off an ankle tracker and ran, which gives a built-in "same move, different ending" bridge. Mood is Decoded: dark/noir/caper beds (RULES 141), a different bed per chapter, never the same as the last three posts (RULES 115).

Why this is the cheap strong option: all five Shorts are finished acted v3 episodes (near-zero new animation), each is already one complete loop (RULES 114), and the CTA is the standard comment question (RULES 140).

Title-collision check: the 12-01 long-form is "Fakes That Fooled the Experts" (Mona Lisa, van Meegeren, diaries, wine) and 12-04 is the heists one. This theme shares no case with either. Avoid the words "Fooled the Experts".

## 2. Title options (thumbnail: five evidence objects in a row on one table: toy plane, pork cloche, phone, doctor-note stack, ankle tracker; small real photos of Pearlman / Beale / Conn / Francis in paper cards, from brand/photos)
1. **A Toy Plane, a Pork Dinner and a Pizza Hut: 5 Big Liars Caught by Tiny Clues** (recommended; same "odd objects" pattern as the heists title)
2. **5 Frauds, 5 Tiny Clues: How a Fake Prince, a Fake Spy and a Fake Airline Got Caught**
3. **He Faked an Airline, a Prince, a Spy Job and a Pile of Doctor Notes**

## 3. Runtime and format
Target **about 7:45 plus a 12 s end card, roughly 8:00** (inside the 6-10 min goal). Reused Short footage about 4:38 (after trimming CTAs) plus about 3:07 of new material. New narration is 442 words, Owen voice (83MXTnoLsr3jX4Sl4gL4, eleven_v4, one take per block, as in the two earlier long-forms), about 2.6 words per second.

Format work the Shorts need (flag to the builder):
- The Shorts are 1080x1920 vertical; the long-form is 1920x1080. Cheapest honest option: show each Short as a "case-file monitor" (vertical clip centred in a paper case-file / desk TV frame, blurred colour fill at the sides). Never stretch or crop the clip. The quality option is re-rendering the five episodes in 16:9 (five full renders); not planned.
- `epa_fake_spy/final_eevee.mp4` is only 540x960 (the others are 1080x1920). Re-render it at 1080x1920 first.
- Each Short ends with its own CTA ("Would you have ...? Tell me in the comments.", about 3-5 s). Cut those tails from the four that have one (Pearlman, Beale, Conn, Francis); the prince Short has none. Cut audio and picture at the sentence break, 6-frame fade. The only CTA in the long-form is the final one.
- Earlier long-forms wove like/send/subscribe asks into the middle. RULES 140 says never follow/like/subscribe for v3, so this one has none, only the closing comment question as an animated comment bubble.
- Confirm the Shorts' narrator matches Owen; re-voice only the new blocks, never the Shorts.

## 4. Outline with timestamps (approximate; real times come from the voice alignment)
| Time | Section | Existing Short reused | New scenes |
|---|---|---|---|
| 0:00-0:36 | **Cold open**: five evidence props on a detective table, one lights up per clue | none (NEW narration N0) | yes (6.1) |
| 0:36-1:36 | **Ch.1 The toy plane**: Lou Pearlman | `toy_plane_airline` (research/2026-11-30/lou-pearlman-fake-airline), trimmed to end on "He died in prison." | none, monitor frame + chapter card |
| 1:36-1:56 | **Bridge 1**: toy to costume | none (N1) | 1 bridge scene (6.2) |
| 1:56-2:52 | **Ch.2 The pork dinner**: the fake prince | `fake_prince` (research/2026-11-26/gignac-fake-prince), full 56 s | none |
| 2:52-3:12 | **Bridge 2**: prince to spy | none (N2) | 1 bridge scene |
| 3:12-4:06 | **Ch.3 The spy who was home**: John Beale | `epa_fake_spy` (research/2026-12-01/epa-fake-spy), CTA trimmed | none (needs 1080p re-render) |
| 4:06-4:27 | **Bridge 3**: lied about where, lied on paper | none (N3) | 1 bridge scene |
| 4:27-5:21 | **Ch.4 Honest Abe and the notes**: Eric Conn | `eric_conn` (research/2026-12-01/eric-conn-honest-abe), CTA trimmed | none |
| 5:21-5:43 | **Bridge 4**: the ankle tracker (6 months vs 2 weeks) | none (N4) | 1 bridge scene |
| 5:43-6:37 | **Ch.5 Steak, cigars and an airport**: Leonard Francis | `fat_leonard` (research/2026-12-01/fat-leonard-navy-feast), CTA trimmed | none |
| 6:37-7:45 | **Closing: the evidence board** + comment-question CTA | none (N5) | yes (6.3) |
| 7:45-7:57 | End card (WATCH NEXT slots, no subscribe ask) | template from the heists long-form | reuse |

## 5. New narration, full script (kid-simple; each block is one Owen take)
Checked with brand/tools/readability.py: every block grade 3 or lower (N0 0.0, N1 1.6, N2 1.8, N3 2.3, N4 1.6, N5 1.9). Only flagged words are "government", "Honduras", "Venezuela", all already used in the Shorts.

**N0 · Cold open (87 words, about 34 s)**
Five men told five big lies. And each one left a small clue. A toy plane. A plate of pork. A phone call. A note that was written too soon. A moving truck. These men took millions of dollars from grandmas, from banks, and from the government. So how did a toy, a dinner, and a phone beat them? Stay to the end. You will see the clue each man missed. Here is the first man. He made the Backstreet Boys. And his airline was a toy.

**N1 · Bridge 1, Pearlman to the prince (46 words, about 18 s)**
Lou Pearlman used a picture to fake an airline. The next man did not need a picture. He used a car, some badges, and a very good costume. He wanted people to think he was a prince. Here is the prince who was not a prince.

**N2 · Bridge 2, the prince to the spy (46 words, about 18 s)**
That prince was caught by one dinner. The next man did not pretend to be a prince. He pretended to be a spy. For years, people believed him. And the government paid him almost nine hundred thousand dollars. Here is the spy who was at home.

**N3 · Bridge 3, the spy to the lawyer (48 words, about 18 s)**
John Beale lied about where he was. The next man lied on paper. He was a lawyer. Outside his office stood a giant statue of Honest Abe. It was nineteen feet tall. But the real story was on his papers. Here is the lawyer and his Honest Abe.

**N4 · Bridge 4, the ankle tracker (53 words, about 20 s)**
Did you notice what Eric Conn did? He cut off his ankle tracker and ran. He ran for about six months. Now meet the last man. Years later, he did the very same thing. But he only ran for about two weeks. And his lie was told with steak, cigars, and Navy ships.

**N5 · Closing and CTA (162 words, about 62 s plus a 6 s hold on the comment bubble)**
Now let's put all five side by side. Lou Pearlman said he had an airline. The plane in his pictures was a toy-sized model. A tourist in Bali knew his face. The fake prince had fake plates and fake badges. But one pork dinner gave him away. John Beale said he was a spy. But his calls came from home. Eric Conn had doctor notes that were written before the doctors saw anyone. Then he cut his tracker, and a Pizza Hut in Honduras ended his run. Leonard Francis paid in steak and cigars. Then he cut his tracker too. And an airport in Venezuela ended his. Their sentences were not the same. Eric Conn got the longest, twenty-seven years. The big lie needed a big show. But one small question can pop a big lie. Which fake would have fooled you? The toy plane, the prince, the spy, the doctor notes, or the steak? Tell me in the comments.

### Fact check of the new lines (nothing new; all from the folders above)
| Line | Source and grade |
|---|---|
| Pearlman "made the Backstreet Boys"; airline was a toy; plane in pictures a toy-sized model | lou-pearlman research beat 1; plane model is ✔2, so say "toy-sized model", not "held by a friend" |
| "A tourist in Bali knew his face" | Pearlman beat 7, ✔2 for "a tourist recognised him" |
| Prince: car, badges, costume; fake plates and badges; one pork dinner | gignac research: fake plates and Diplomatic Security badges ✔2, "ordered pork at dinner" ✔2. Say "pork", never the dish. No religion or nationality jokes; the joke is on him |
| Beale: spy, "almost nine hundred thousand dollars", "for years", "calls came from home" | epa-fake-spy: $886,186 ✔2; spy claim about 2000-2013; the phone detail is ✔1, so the narration keeps the Short's own wording. Never name his boss; never say the CIA was involved |
| Conn: lawyer, Honest Abe statue, nineteen feet, notes written before the doctors saw anyone | eric-conn research: 19-foot seated Lincoln ✔2; forms fabricated before claimants were examined (SSA OIG, primary). Never mock his clients; the notes were fake, not the people |
| Conn cut his tracker, ran about six months, Pizza Hut in Honduras | June 2 2017 cut; about 6 months; La Ceiba Pizza Hut (✔2) |
| Conn "twenty-seven years", "the longest" | 12 + 15 = 27 (SSA OIG ✔2). Longest of these five: 27 > 25 (Pearlman) > over 18 (prince) > 15 (Francis) > 32 months (Beale) |
| Francis: steak, cigars, Navy ships, cut tracker "years later", "about two weeks", airport in Venezuela | fat-leonard research: Kobe beef and cigars ✔2, ships steered to his ports ✔2, cut Sept 4 2022, about 16 days to the Caracas airport ✔2; June 2017 to Sept 2022 is "years later". Do not name the flight's destination, where the monitor ended up, or any officer |
| Cold open "millions of dollars from grandmas, banks and the government" | group claim: Pearlman about $300M (retirees, banks), prince more than $8M, Conn more than $550M promised by the government, Francis at least $35M from the Navy. Beale is $886K, so the line says "millions" for the group and no per-man figure or sum is voiced |

Do-not-say carried over: no dollar totals added across cases; no hotel or victim names in the prince case; never "Conn stole $550 million" (benefits promised); no officer names; prince sentence only "more than eighteen years" (in the Short); Pearlman: no victim count, no "$103 million returned".

## 6. New scenes needed (all reuse existing engine sets and cast; Pearlman-level lighting per RULES 145, real camera curves per 150, symbolism per 146)
1. **Cold-open table (N0)**: noir detective desk, five evidence props in a row (toy plane, silver cloche, desk phone, stack of "doctor notes", ankle tracker). Slow dolly past them, one spotlight per line, a cartoon FAKE stamp or red circle on each. The last shot pushes into the toy plane and cuts to the Pearlman clip. About 36 s, 4-5 cuts.
2. **Four bridge scenes (N1-N4)**, 18-22 s each, 3-4 cuts, props that match the words: (a) toy plane slides off the desk while a fake diplomatic plate and a badge slide on; (b) the pork cloche closes, a spy hat lands on an empty office chair, a phone rings; (c) a hand drops a doctor note and a 19-foot Lincoln silhouette rises in the window; (d) an ankle tracker cut in two beside a stopwatch, counters "6 MONTHS" vs "2 WEEKS" counting up (RULES 124).
3. **Closing evidence board (N5)**: five photo cards (Pearlman, the prince from brand/photos/anthony-gignac, Beale, Conn, Francis; each small, credit on card plus footnote per the research photo notes) pinned with red string, the clue object under each; a stamp slams on each matching line; sentence bars fill at "Their sentences were not the same" with Conn's bar longest ("27 YEARS"). Last 6 s: the animated comment bubble with the question over a wide shot of the table.
4. **Furniture**: one reusable "case-file monitor" frame for the vertical Shorts and five "CASE #" chapter cards.

## 7. CTA
The only CTA is at the end (RULES 140, Owen voice, animated comment bubble): "Which fake would have fooled you? The toy plane, the prince, the spy, the doctor notes, or the steak? Tell me in the comments." The pinned first comment repeats the question. No follow/like/subscribe, no Part 2.

## 8. Build checklist (for the builder, not done here)
1. Re-render `epa_fake_spy` at 1080x1920; trim the CTA tails; export the five clips with audio.
2. Put N0-N5 in a new paragraphs.json, voice with Owen, align (copy videos/2026-12-04-heists-longform/voice-owen/build_owen.py), take real chapter times and update section 4.
3. Build the four bridge scenes, the cold open, the evidence board and the monitor frame; run the mute test (RULES 142) and listen test (RULES 143) on the full cut.
4. Beds (RULES 115/141, log in MUSIC-LOG.md): cold open and closing noir/mystery; Pearlman heist; prince caper; Beale sneaky caper; Conn tense heist; Francis dark.
5. Write videos/2026-12-06-fakers-longform/{README,DIRECTION,socials}.md; upload with chapter timestamps from the alignment.

## 9. Risks
- Vertical clips inside 16:9 can feel like a lazy compilation. The monitor frame, bridges and evidence board are what make it a new video; if retention matters most, re-render the five episodes in 16:9 (five long renders).
- Beale's phone-record detail is single-source (✔1); the plan keeps the Short's wording. Open the DC USAO release before voicing anything more specific.
- RULES 118 photos: brand/photos has folders for anthony-gignac, eric-conn, john-beale, leonard-francis and lou-pearlman. The licence of the prince photo was not rechecked here.
