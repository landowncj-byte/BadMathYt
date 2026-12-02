# Animation tactics for the money What-If shorts

Scope note: the research window was short. Web sources below were read or searched; YouTube transcripts were NOT pulled. Frame counts are our adaptation (engine runs at **30 fps**; 24 fps equivalent in brackets) and are tuned by eye, not quoted from the sources. Where a source gave no number, it says so.

## 1. Impact frame
A 1-3 frame, stylised, usually monochrome frame dropped on the peak of a hit: high contrast, inverted or rough ink look, directional lines. Sources: "Smear frames"/impact-frame overview (arhfoundation.org/impact-frames-meaning) lists 1-3 frames; 80.lv, "Learn how to add accents to your animations with impact frames" (Pierrick Picaut; contrast, directionality, expressionism; gives no frame count).
- Use: the big reveal number landing, a pile slamming down, the bully's comeuppance, the slammed button.
- Ours: 2 frames at 30 fps (2 at 24). Frame A = mono negative + white rays; frame B = hard black/white threshold + black rays. Never more than 3: it must read as a flash, not a scene.

## 2. Hit-stop (freeze frames)
Both sides freeze for a few frames after contact; borrowed from fighting games and anime, it makes a blow feel heavy. Source: TV Tropes "Hit Stop" (search snippet; page itself blocked, so no durations verified).
- Use: the instant a heavy thing lands or a character is hit.
- Ours: hold the hit frame 4 frames (3 at 24). Total length is preserved by catching up: the next 6 frames play at 1.5x, never past the shot's last frame (cuts and audio sync unchanged).

## 3. Punch-in and shake
Scale the picture up on impact and settle back; camera shake adds the aftershock. Common in anime and games; no hard numbers in our sources, so values are ours.
- Use: any hit, number reveal, slam.
- Ours: 1.07x at the hit frame (up in 1-2 frames), ease back over 8 frames (24 fps: 2 up, 7 back). Stacks with the existing `shake` camera.

## 4. Squash and stretch
Gives weight and flexibility; keep volume constant. Source: Adobe, "Principles of animation"; Thomas and Johnston's twelve principles as summarised at bloopanimation.com/the-12-principles-of-animation/.
- Use: coins/boxes landing, a character straining under weight, a button pressed.
- Not done: Roblox R6 avatars are rigid and the renderer has no per-prop scale channel (moves/jump.py notes it); would need renderer changes.

## 5. Anticipation, overshoot, settle, follow-through
Anticipation prepares the audience and makes the main action readable (Adobe, same page). Overshoot and settle are part of follow-through (our reading; the searches did not confirm them separately).
- Use: 4-6 frames of small opposite move before a big action; props that land overshoot ~15% and settle in 5 frames.
- Already in the engine: the moves/ library keys anticipation, 15-27% overshoot and settle (see moves/act.py, fall.py, jump.py), and `build` props bounce on landing. Nothing new added.

## 6. Smear frames and speed lines
One in-between that elongates the subject along its arc, 1-2 frames, placed between strong keys and not on the impact pose; keep the silhouette readable. Sources: Prolific Studio, "Smear Frames: The One-Frame Cheat" (prolificstudio.co/blog/smear-frames/); Bloop Animation, "The Art of Smear Frames" (bloopanimation.com/the-art-of-smear-frames/).
- Ours: true smear needs drawn or rendered in-betweens; skipped. We add faint radial speed lines for 5 frames after the hit (fading), a cheap substitute.

## 7. Timing and spacing: twos vs ones
Anime is often drawn on twos (each drawing held 2 frames at 24 fps), so a one-frame effect is a deliberate break in rhythm (search summary, same impact-frame source). Use ones for the hit and the frames around it, twos for settle and idle. Ease in/out and moving holds (small drift on a held pose) keep held poses alive; our sources did not detail these, so this is working practice, not a cited claim.

## 8. Reactions and staging
Double takes and a held reaction after a hit sell the consequence: freeze on the hit, then the reaction pose one beat later. The engine already adds `shock`/reaction verbs and a `punch` shot on reactions.

## What the pipeline applies (plan key `"juice": true`)
Per impact (cues: shake flash, ground `impact` effect, SLAM/CRASH/BOOM-type sfx captions, thud/metal sfx, or the `{"do":"juice","at":"w3"}` marker for reveal numbers and comeuppance), at most one per 3 s: impact frames x2, hit-stop 4 fr, punch-in 7% with 8 fr ease, speed lines 5 fr. Default is off.

## Sources
- arhfoundation.org, "impact frames meaning" - https://www.arhfoundation.org/impact-frames-meaning
- 80.lv, "Learn how to add accents to your animations with impact frames" (Pierrick Picaut) - https://80.lv/articles/learn-how-to-add-accents-to-your-animations-with-impact-frames
- TV Tropes, "Hit Stop" - https://tvtropes.org/pmwiki/pmwiki.php/Main/HitStop
- Prolific Studio, "Smear Frames" - https://prolificstudio.co/blog/smear-frames/
- Bloop Animation, "The Art of Smear Frames" - https://www.bloopanimation.com/the-art-of-smear-frames/
- Bloop Animation, "The 12 Principles of Animation" - https://www.bloopanimation.com/the-12-principles-of-animation/
- Adobe, "Principles of animation" - https://www.adobe.com/creativecloud/animation/discover/principles-of-animation
- Wikipedia, "Smear frame" - https://en.wikipedia.org/wiki/Smear_frame
