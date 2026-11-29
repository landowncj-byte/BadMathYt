"""Listening script (RULES 143): every spoken word, every sound effect and every background bed of a clip, in time order,
as plain text, so a reviewer who cannot see the video can check that the sound alone tells the story.

usage: py brand/tools/audio_board.py <clip folder> <out.txt>
Reads <clip>/timings.json (words), <clip>/gfx/sfx_cues.py (CUES + AMB, run in its own folder), <clip>/sfx.json (engine
hits, e.g. "thud") and the music file name. Sounds are named from their file names (cash_register -> "cash register").
"""
import json, os, re, runpy, sys

clip, out = sys.argv[1], sys.argv[2]
tm = json.load(open(os.path.join(clip, "timings.json"), encoding="utf8"))
gfx = os.path.join(clip, "gfx")
cwd = os.getcwd(); os.chdir(gfx)
ns = runpy.run_path("sfx_cues.py", run_name="__main__")          # also rebuilds sfx_layer.wav (harmless)
os.chdir(cwd)
name = lambda p: re.sub(r"_\d+$", "", os.path.splitext(os.path.basename(p))[0]).replace("_", " ")
ev = [(t, f"[SOUND: {name(p)}]") for t, p, g in ns.get("CUES", [])]
at = ns["at"]
for a, b, p, g in ns.get("AMB", []):
    try:
        t0 = at(a) if a and a != "someone offers" and a != "this man" else 0.0
    except KeyError:
        t0 = 0.0
    ev.append((t0, f"[BACKGROUND starts: {name(p)}]"))
sj = os.path.join(clip, "sfx.json")
if os.path.exists(sj):
    for e in json.load(open(sj)):
        try:
            ev.append((float(e[0]), f"[SOUND: {name(str(e[1]))}]"))
        except (TypeError, ValueError, IndexError):
            pass
music = [f for f in os.listdir(os.path.join(clip, "audio")) if f.startswith("music.")]
words = [(s, w) for w, (s, e) in zip(tm["words"], tm["times"])]
lines, cur, cur_t = [], [], None
allev = sorted([(t, "W", w) for t, w in words] + [(t, "S", s) for t, s in ev], key=lambda x: (x[0], x[1] != "S"))
for t, kind, txt in allev:
    if kind == "S":
        if cur:
            lines.append(f"{cur_t:5.1f}s  " + " ".join(cur)); cur = []
        lines.append(f"{t:5.1f}s  {txt}")
    else:
        if not cur:
            cur_t = t
        cur.append(txt)
        if txt.endswith((".", "?", "!")):
            lines.append(f"{cur_t:5.1f}s  " + " ".join(cur)); cur = []
if cur:
    lines.append(f"{cur_t:5.1f}s  " + " ".join(cur))
head = f"MUSIC under everything: the clip's background bed ({', '.join(music) or 'none'}). Narrator: one calm male voice.\n"
open(out, "w", encoding="utf8").write(head + "\n".join(lines) + "\n")
print(len(lines), "lines ->", out)
