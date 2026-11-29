"""Pace stats for a video: cuts, visual-change rate, static stretches, word rate.

usage: python pace.py <video.mp4> [<video.mp4> ...] --out <dir>
For each video writes <dir>/<label>/: open.png (first 6 s at 2 fps), sheet.png (1 frame/s), stats.json.
A "cut" is a frame-to-frame change above CUT (whole-picture change); a "change" is any 0.25 s window
whose picture differs from the one before by more than MOVE (moves, pops, new elements, camera).
"""
import json, subprocess, sys, os
import numpy as np

CUT, MOVE, W, H, FPS = 0.30, 0.012, 72, 128, 8


def frames(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
           "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32) / 255


def stats(path):
    f = frames(path)
    dur = len(f) / FPS
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))           # per-frame change
    # cut = big change concentrated in one frame (not a slow move)
    cuts = [(i + 1) / FPS for i in range(len(d)) if d[i] > CUT * 0.35 and d[i] > 3 * np.median(d[max(0, i - 8):i + 8] + 1e-4)]
    # merge cuts closer than 0.3 s
    merged = []
    for c in cuts:
        if not merged or c - merged[-1] > 0.3:
            merged.append(c)
    # 0.25 s windows: is anything changing?
    step = FPS // 4
    win = [np.abs(f[i + step] - f[i]).mean() for i in range(0, len(f) - step, step)]
    active = [w > MOVE for w in win]
    longest, run, worst_at = 0.0, 0, 0.0
    for i, a in enumerate(active):
        run = 0 if a else run + 1
        if run * 0.25 > longest:
            longest, worst_at = run * 0.25, (i - run + 1) * 0.25
    gaps = np.diff([0] + merged + [dur])
    return {
        "file": path, "duration_s": round(dur, 2), "cuts": len(merged),
        "cuts_per_10s": round(len(merged) / dur * 10, 2),
        "longest_no_cut_s": round(float(gaps.max()), 2),
        "first_cut_s": merged[0] if merged else None,
        "pct_time_moving": round(100 * sum(active) / max(1, len(active)), 1),
        "longest_static_s": longest, "longest_static_at_s": worst_at,
        "first3s_change": round(float(np.mean(win[:12])), 4) if win else 0,
        "cut_times": [round(c, 2) for c in merged],
    }


def sheets(path, out):
    os.makedirs(out, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "6", "-i", path, "-vf",
                    "fps=2,scale=180:-1,tile=6x2", "-frames:v", "1", f"{out}/open.png"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf",
                    "fps=1,scale=120:-1,tile=10x10", "-frames:v", "1", f"{out}/sheet.png"], check=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    out = args[args.index("--out") + 1]
    vids = [a for a in args if a.endswith(".mp4")]
    rows = []
    for v in vids:
        label = v.replace("\\", "/").split("videos/")[-1].replace("/video.mp4", "").replace("/", "__")
        s = stats(v); s["label"] = label
        sheets(v, f"{out}/{label}")
        json.dump(s, open(f"{out}/{label}/stats.json", "w"), indent=1)
        rows.append(s)
        print(f"{label:55s} {s['duration_s']:6.1f}s cuts/10s {s['cuts_per_10s']:5.2f} "
              f"longest-no-cut {s['longest_no_cut_s']:5.1f}s moving {s['pct_time_moving']:5.1f}% "
              f"static {s['longest_static_s']:.2f}s@{s['longest_static_at_s']:.1f} open {s['first3s_change']}")
    json.dump(rows, open(f"{out}/all.json", "w"), indent=1)
