#!/usr/bin/env python3
"""TSURU Short — text layers (1080x1920 RGBA PNGs) over the 3.75x slow-motion 9:16 clip.

White text with a soft dark shadow in the sky above the samurai's hat
(hat top ≈ y 620 at the start, ≈ 820 at the end): text lives in y 170–560, centred.
Legend: Tsuru no ongaeshi (the crane's return of a favour). Usage: tsuru-short-text.py OUTDIR
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
W, H, CX = 1080, 1920, 540
WHITE, CREAM = (252, 250, 244, 255), (236, 228, 210, 255)


def finish(mask_draw_fn, name):
    """Draw white glyphs + a soft dark shadow from the same mask."""
    mask = Image.new("L", (W, H), 0)
    fills = mask_draw_fn(ImageDraw.Draw(mask))
    shadow = mask.filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(min(255, p * 1.6) * 0.55))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft dark scrim behind the whole block: the big snowflakes cross the text
    l, t, r, b = mask.getbbox()
    scrim = Image.new("L", (W, H), 0)
    ImageDraw.Draw(scrim).rounded_rectangle((l - 70, t - 60, r + 70, b + 60), radius=60, fill=120)
    im.paste((12, 18, 32, 255), (0, 0), scrim.filter(ImageFilter.GaussianBlur(45)))
    im.alpha_composite(Image.composite(Image.new("RGBA", (W, H), (10, 14, 24, 255)), Image.new("RGBA", (W, H), (0, 0, 0, 0)), shadow))
    col = Image.new("RGBA", (W, H), WHITE)
    im.alpha_composite(Image.composite(col, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask))
    im.save(OUT / f"{name}.png")


def wrap(text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def centred_block(d, lines, font, y, step):
    for ln in lines:
        d.text((CX - font.getlength(ln) / 2, y), ln, font=font, fill=255)
        y += step


def tracked(d, text, font, y, track):
    w = sum(font.getlength(c) for c in text) + track * (len(text) - 1)
    x = CX - w / 2
    for c in text:
        d.text((x, y), c, font=font, fill=255); x += font.getlength(c) + track


def cover(d):
    fk = ImageFont.truetype(KANJI, 240)
    l, t, r, b = fk.getbbox("鶴")
    d.text((CX - (l + r) / 2, 170 - t), "鶴", font=fk, fill=255)
    tracked(d, "TSURU", ImageFont.truetype(SERIF, 84), 430, 18)
    tracked(d, "SAMURAI MEDITATION MUSIC", ImageFont.truetype(SERIF, 34), 535, 3)
finish(cover, "cover")

f = ImageFont.truetype(SERIF, 62)
legend = {
    "l1": "An old Japanese tale: a poor man frees a crane caught in a trap.",
    "l2": "That winter, a young woman knocks at his door and weaves cloth of wonder.",
    "l3": "She asks only one thing: never watch her at the loom.",
    "l4": "He looks. At the loom stands a crane, weaving with her own feathers.",
}
for k, text in legend.items():
    lines = wrap(text, f, 900)
    finish(lambda d, lines=lines: centred_block(d, lines, f, 200, 78), k)


def wisdom(d):
    fk = ImageFont.truetype(KANJI, 120)
    t = "鶴は千年"
    l, tt, r, b = fk.getbbox(t)
    d.text((CX - (l + r) / 2, 190 - tt), t, font=fk, fill=255)
    fi = ImageFont.truetype(SERIFI, 56)
    ln = "Tsuru wa sennen"
    d.text((CX - fi.getlength(ln) / 2, 360), ln, font=fi, fill=255)
    fs = ImageFont.truetype(SERIF, 54)
    ln = "the crane lives a thousand years"
    d.text((CX - fs.getlength(ln) / 2, 436), ln, font=fs, fill=255)
finish(wisdom, "l5")


def end(d):
    tracked(d, "TSURU", ImageFont.truetype(SERIF, 76), 230, 16)
    centred_block(d, ["2 hours of samurai", "meditation music", "on the channel"], f, 340, 78)
finish(end, "l6")
print("saved", OUT)
