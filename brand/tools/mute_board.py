"""Mute storyboard (RULES 142): one frame per shot of a finished video, numbered, in order, as one image.

usage: py brand/tools/mute_board.py <video.mp4> <out.jpg> [--cols 6] [--thresh 0.28]
Finds the camera cuts with ffmpeg's scene score, takes a frame 0.45 s after each cut (plus the first frame), and tiles
them 360 px wide with the shot number and time in the corner. Hand the image to a reviewer who has NOT read the script:
"tell me the story you see". Anything they miss or get wrong is re-staged.
"""
import argparse, os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--cols", type=int, default=6); ap.add_argument("--thresh", type=float, default=0.28)
a = ap.parse_args()

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                           capture_output=True, text=True).stdout.strip())
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.video, "-vf", f"select='gt(scene,{a.thresh})',showinfo", "-an", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
cuts = [0.0] + [float(t) for t in re.findall(r"pts_time:([0-9.]+)", log)]
times, last = [], -9.0
for c in cuts:                                   # drop flicker "cuts" closer than 0.6 s to the last kept one
    if c - last >= 0.6 and c + 0.45 < dur:
        times.append(c + 0.45); last = c
tmp = tempfile.mkdtemp()
tiles = []
for i, t in enumerate(times):
    p = os.path.join(tmp, f"{i:03d}.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", a.video, "-frames:v", "1", "-vf", "scale=360:-1", p], check=True)
    im = Image.open(p).convert("RGB"); d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype("arialbd.ttf", 26)
    except OSError:
        f = ImageFont.load_default()
    d.rectangle((0, 0, 118, 36), fill=(0, 0, 0)); d.text((6, 4), f"{i + 1}  {t:4.1f}s", fill=(255, 255, 0), font=f)
    tiles.append(im)
w, h = tiles[0].size
rows = (len(tiles) + a.cols - 1) // a.cols
S = Image.new("RGB", (w * a.cols, h * rows), (20, 20, 20))
for i, im in enumerate(tiles):
    S.paste(im, ((i % a.cols) * w, (i // a.cols) * h))
S.save(a.out, quality=85)
print(f"{len(tiles)} shots -> {a.out}")
assert len(tiles) >= 3, "too few shots found: lower --thresh"
