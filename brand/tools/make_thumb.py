"""Branded thumbnails for one finished video (same look on every post, so the page looks organised).

usage: py brand/tools/make_thumb.py <video.mp4 | clean frame .png> <time_s (ignored for a .png)> "<TITLE, 2-4 WORDS>" <out_dir>
writes <out_dir>/cover_9x16.jpg (1080x1920: TikTok / Reels cover) and <out_dir>/thumb_16x9.jpg (1280x720: YouTube)
Look: the hero frame, a dark gradient at the bottom, the title in heavy yellow caps with a thick black outline,
and a small "BAD MATH" tag. The title sits inside the app safe zone (x 70-890, y 290-1240) on the 9:16 cover.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "C:/Users/cjlan/repos/BadMathYt/inbox/town-story-engine/assets/fonts/Montserrat-900.ttf"
YEL, INK = (250, 204, 21), (10, 10, 12)


def frame(video, t):
    if video.lower().endswith((".png", ".jpg")):              # a clean render frame (no burned captions)
        return Image.open(video).convert("RGB")
    p = os.path.join(tempfile.mkdtemp(), "f.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", p], check=True)
    return Image.open(p).convert("RGB")


def fit_lines(d, words, font_path, max_w, size):
    while size > 30:
        f = ImageFont.truetype(font_path, size)
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if d.textlength(test, font=f) <= max_w:
                cur = test
            else:
                lines.append(cur); cur = w
        lines.append(cur)
        if len(lines) <= 3:
            return f, [l for l in lines if l]
        size -= 6
    return ImageFont.truetype(font_path, 30), words


def title(im, text, box, size):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    f, lines = fit_lines(d, text.upper().split(), FONT, x1 - x0, size)
    lh = int(f.size * 1.05)
    y = y1 - lh * len(lines)
    for l in lines:
        w = d.textlength(l, font=f)
        d.text(((x0 + x1 - w) / 2, y), l, font=f, fill=YEL, stroke_width=max(6, f.size // 9), stroke_fill=INK)
        y += lh


def tag(im, x, y, s):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, s)
    w = d.textlength("BAD MATH", font=f)
    d.rounded_rectangle((x, y, x + w + s, y + s * 1.5), radius=s // 3, fill=YEL)
    d.text((x + s / 2, y + s * 0.18), "BAD MATH", font=f, fill=INK)


def shade(im, start):
    g = Image.new("L", (1, im.height))
    for yy in range(im.height):
        g.putpixel((0, yy), int(max(0, (yy - start) / (im.height - start)) * 200) if yy > start else 0)
    im.paste(Image.new("RGB", im.size, INK), (0, 0), g.resize(im.size))


def main():
    video, t, text, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
    os.makedirs(out, exist_ok=True)
    fr = frame(video, t)
    v = fr.resize((1080, 1920))                                   # vertical cover
    shade(v, 980)
    title(v, text, (80, 960, 880, 1235), 120)
    tag(v, 80, 300, 46)
    v.save(os.path.join(out, "cover_9x16.jpg"), quality=92)
    h = fr.resize((1280, int(1280 * fr.height / fr.width))).crop((0, 0, 1280, 720)).filter(ImageFilter.GaussianBlur(18))
    hero = fr.resize((int(720 * fr.width / fr.height), 720))     # sharp vertical frame on the right, blurred fill behind
    h.paste(hero, (1280 - hero.width - 40, 0))
    title(h, text, (40, 120, 1280 - hero.width - 80, 680), 120)
    tag(h, 40, 36, 40)
    h.save(os.path.join(out, "thumb_16x9.jpg"), quality=92)
    print("thumbs ->", out)


if __name__ == "__main__":
    main()
