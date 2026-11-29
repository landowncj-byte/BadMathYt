# Scene craft (from the Afterhour Theory study, 2026-11-29)

Reference: 4 Shorts by Afterhour Theory (27.7K subscribers, 119K–659K views each, 144–178 s), studied frame by frame in `research/reference-creator/` (scenes_a.jpg, scenes_b.jpg, openings.jpg, motion_end.jpg). Owner: "the way this creator does his scenes frame by frame, from the scale and size of the characters… down to the nitty gritty… pay more attention to how the scenes are done more than the timing."

Their cut rate (5.5–6.6 per 10 s) is already matched by ours (7.1 on Fake Prince). What we copy is **how each frame is built**.

## 1. Every shot has three depth layers
- **Foreground:** an object close to the lens, soft/blurred, at a frame edge (a podium, a railing, a desk corner, a crate, cups, a hand with a pen). In plan.json: a library prop placed 2–4 studs in front of the camera side (+y) of the subject and off to one side; plan props are never auto-hidden.
- **Middle:** the character (or the hero object).
- **Background:** a fully dressed, closed room or skyline: walls with texture, wall lettering, shelves, lamps, ceiling visible in low shots. Never an empty sky or bare floor behind a character.

## 2. The character sits on a third, the hero object takes the other side
- Head on the left or right third (`"side": -0.17` / `0.17` in a shot), not dead centre, except in symmetrical "power" shots.
- The other side of the frame holds **one hero object** that says the line: the plaque, the plate, the toy plane, the scoreboard, the cage. Hero objects are **scaled up for readability** (`"scale": 1.5–3`) — a globe bigger than the man, a plane model the size of his torso.

## 3. Shot-size mix (per minute of film)
| share | size | character height in frame | use |
|---|---|---|---|
| ~35 % | wide / aerial / establishing | 10–25 % | every new place opens on it; the set tells the story |
| ~35 % | medium | ~50 % | acting with a prop |
| ~20 % | close | face 40–60 % | names (RULES 127), reactions |
| ~10 % | insert | no character | the object that proves the line (screen, document, plate, toy plane, pork) |

## 4. Camera
- **Low hero close-ups:** `"height": "ground"` + `"fov": 75` — the head looms, the ceiling shows.
- **Establishing:** high and wide, pulling back or orbiting (`"style": "dense"` adds this automatically when the place changes).
- The camera never holds still (push / pull / orbit). Moves carry the eye from one space to the next.

## 5. Numbers and words live in the set
- Scoreboards, tickers, wall signs, nameplates, screens, labels: plan `"signs"` with `"style": "board"` (dark board, glowing digits — scoreboards, tickers, departure boards) or `"style": "wall"` (paper/painted signage: company names, door plates), with `"yaw"` to sit on any wall, `"bg"`/`"fg"` colours.
- Motion-graphic overlays shrink to: the real photo (Decoded rule 118), captions, a small name/place plate, and the few counts a set can't hold.

## 6. One palette per video
- Pick the episode's palette from its topic (brand colours, the con's world) and keep every set inside it; plan `"grade"`: `warm` (peach/cream/orange), `noir` (Decoded: darker, less candy), or `vivid` (default).
- Practical lights in frame (pendants, lamps, glowing screens) + soft bloom; background slightly soft.

## 7. Acting
- A face change on almost every line: smug, shock, sweat, star-eyes for money, sob. A prop in hand whenever the character speaks or does something (microphone, papers, phone, toy plane, cash).

## 8. Places
- A new place or a new angle on the place every 1–2 sentences; each place built for the topic (the airline office has the airline's name and planes on the walls, the bank has the bank's sign). Make missing sets (`render/setlib/`), dress them densely, and keep them in the library.

## 9. Ending
- The last scene is a symbolic set that holds the title question (their balance scale of money), loops to the first line.

## 10. Length
- Their acted Shorts run 2.5–3 minutes and do well; ours may run 75–120 s when the story is acted richly (owner's own 90 s norm). Keep every line earning its shot.
