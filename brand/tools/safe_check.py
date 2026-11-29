"""Safe-zone check (RULES 144): frames of a finished 1080x1920 video with the platforms' UI zones shaded, so you can see
that nothing important sits under the TikTok / Reels / Shorts top bar, bottom caption area or right-hand buttons.

usage: py brand/tools/safe_check.py <video.mp4> <out.jpg> [t1 t2 ...]   (default: 12 evenly spaced frames)
Red = covered by app UI (top 290 px, bottom 680 px, right 190 px). Green box = safe (x 70..890, y 290..1240).
"""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw

video, out = sys.argv[1], sys.argv[2]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                           capture_output=True, text=True).stdout.strip())
ts = [float(t) for t in sys.argv[3:]] or [dur * (i + 0.5) / 12 for i in range(12)]
tmp = tempfile.mkdtemp(); tiles = []
for i, t in enumerate(ts):
    p = os.path.join(tmp, f"{i}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", p], check=True)
    im = Image.open(p).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    W, H = im.size
    for box in ((0, 0, W, 290), (0, 1240, W, H), (890, 290, W, 1240)):
        d.rectangle(box, fill=(255, 0, 0, 70))
    d.rectangle((70, 290, 890, 1240), outline=(0, 255, 0, 255), width=5)
    im = Image.alpha_composite(im, ov).convert("RGB").resize((W // 3, H // 3))
    ImageDraw.Draw(im).text((8, 8), f"{t:.1f}s", fill=(255, 255, 0))
    tiles.append(im)
cols = 6; w, h = tiles[0].size; rows = (len(tiles) + cols - 1) // cols
S = Image.new("RGB", (w * cols, h * rows))
for i, im in enumerate(tiles):
    S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save(out, quality=85); print(len(tiles), "frames ->", out)
