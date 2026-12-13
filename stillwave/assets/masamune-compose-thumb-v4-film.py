#!/usr/bin/env python3
"""MASAMUNE thumbnail v4 "film look" (new realistic still, 2026-12-13) — same layout as BUSHIDO / DOJO / MUSHIN II / KATANA v2.

White brush 政宗, tracked serif "MASAMUNE", thin rules with a small circle,
"SAMURAI MEDITATION MUSIC" over a dark scrim on the left (dark valley side).
Source: frame 0 of the Flow loop (the rider and the crescent moon).
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).parent
SRC, OUT = HERE / "masamune-2h-source-film.jpg", HERE / "masamune-2h-thumb-v4-film.jpg"
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
W, H = 1280, 720
GAMMA = float(__import__("os").environ.get("GAMMA", "0.65"))
WHITE, CREAM = (250, 247, 240, 255), (232, 222, 200, 255)

img = Image.open(SRC).convert("RGB").resize((W, H), Image.LANCZOS)  # slight zoom: whole horse and moon in frame
# v3 "bright": lift shadows and mid-tones so the scene reads in a dark feed (v2 was too dark: KUMA 34/255)
_a = (np.asarray(img, np.float32) / 255) ** GAMMA
img = Image.fromarray((np.clip(_a, 0, 1) * 255).astype(np.uint8))
img = ImageEnhance.Contrast(img).enhance(1.08)
img = ImageEnhance.Color(img).enhance(1.0)

# glowing eyes (positions of the 1920 frame scaled to 1280)
a = np.asarray(img).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
k = W / 1920
glow = np.zeros((H, W), np.float32)
for ex, ey in []:
    ex, ey = ex * k, ey * k
    for s, w in [(4, 1.0), (10, 0.5), (24, 0.2)]:
        glow += w * np.exp(-((xx - ex) ** 2 + (yy - ey) ** 2) / (2 * s * s))
a += glow[..., None] * np.array([240, 150, 45], np.float32) * 0.7
bg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rectangle((-100, -100, 430, H + 100), fill=(4, 3, 2, 175))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(70)))
d = ImageDraw.Draw(bg)
CX = 215

def centered(text, font, y, fill, track=0):
    w = sum(font.getlength(c) for c in text) + track * (len(text) - 1)
    x = CX - w / 2
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += font.getlength(c) + track

fk = ImageFont.truetype(KANJI, 180)
l, t, r, b = fk.getbbox("政宗")
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).text((CX - (l + r) / 2, 110 - t), "政宗", font=fk, fill=255)
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow.paste((0, 0, 0, 255), (0, 0), mask.filter(ImageFilter.GaussianBlur(10)).point(lambda p: int(p * 0.8)))
bg.alpha_composite(shadow)
bg.alpha_composite(Image.composite(Image.new("RGBA", (W, H), WHITE), Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask))
d = ImageDraw.Draw(bg)

centered("MASAMUNE", ImageFont.truetype(SERIF, 54), 358, WHITE, track=12)
d.line((CX - 150, 453, CX - 30, 453), fill=CREAM, width=2)
d.line((CX + 30, 453, CX + 150, 453), fill=CREAM, width=2)
d.ellipse((CX - 5, 448, CX + 5, 458), outline=CREAM, width=2)
centered("SAMURAI MEDITATION MUSIC", ImageFont.truetype(SERIF, 21), 475, CREAM, track=3)

bg.convert("RGB").save(OUT, "JPEG", quality=92, optimize=True, progressive=True)
print("saved", OUT)
