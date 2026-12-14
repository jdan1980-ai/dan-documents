#!/usr/bin/env python3
"""INU Short — text layers (1080x1920 RGBA PNGs) over the vertical crop of the v8 loop.

Dark ink text on the snow (the scene is bright white, white text would vanish).
Cover block across the top band above the hat; legend lines in a left column
above the dog's head (x 50–370, y 480–950). Usage: inu-short-text.py OUTDIR
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
W, H = 1080, 1920
INK, SOFT = (24, 24, 28, 255), (58, 58, 66, 255)


def layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def wrap(text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def tracked(d, x, y, text, font, fill, track):
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += font.getlength(c) + track


# cover: 犬 left, INU + subtitle right of it, all above the hat (hat top ≈ y 450)
im, d = layer()
fk = ImageFont.truetype(KANJI, 250)
l, t, r, b = fk.getbbox("犬")
d.text((70 - l, 150 - t), "犬", font=fk, fill=INK)
tracked(d, 380, 190, "INU", ImageFont.truetype(SERIF, 104), INK, 22)
d.line((384, 322, 900, 322), fill=SOFT, width=2)
tracked(d, 384, 342, "SAMURAI MEDITATION MUSIC", ImageFont.truetype(SERIF, 29), SOFT, 3)
im.save(OUT / "cover.png")

# legend lines, left column
COL_X, COL_W, TOP = 52, 320, 500
f = ImageFont.truetype(SERIF, 46)
lines = {
    "l1": "The Akita comes from the snowy mountains of northern Japan.",
    "l2": "It is known for one thing above all: loyalty.",
    "l3": "Hachikō waited for his master at Shibuya Station for almost ten years.",
}
for k, text in lines.items():
    im, d = layer()
    y = TOP
    for ln in wrap(text, f, COL_W):
        d.text((COL_X, y), ln, font=f, fill=INK)
        y += 58
    im.save(OUT / f"{k}.png")

# 一心同体 vertical, ready-made, with the reading beside it
im, d = layer()
fk = ImageFont.truetype(KANJI, 96)
y = 470
for ch in "一心同体":
    l, t, r, b = fk.getbbox(ch)
    d.text((60 + (96 - (r - l)) / 2 - l, y - t + (96 - (b - t)) / 2), ch, font=fk, fill=INK)
    y += 112
fi = ImageFont.truetype(SERIFB, 40)
fs = ImageFont.truetype(SERIF, 38)
d.text((190, 520), "Isshin", font=fi, fill=INK)
d.text((190, 568), "dōtai", font=fi, fill=INK)
y = 650
for ln in ["one heart,", "one body"]:
    d.text((190, y), ln, font=fs, fill=SOFT); y += 50
im.save(OUT / "l4.png")

# end line
im, d = layer()
y = TOP
for ln, font in [("INU", ImageFont.truetype(SERIFB, 58)), ("2 hours of", f), ("samurai", f), ("meditation", f), ("music on the", f), ("channel", f)]:
    d.text((COL_X, y), ln, font=font, fill=INK); y += 70 if font.size == 58 else 56
im.save(OUT / "l5.png")
print("saved", OUT)
