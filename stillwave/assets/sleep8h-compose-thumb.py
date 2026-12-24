#!/usr/bin/env python3
"""Thumbnail and intro frame for the 8-hour sleep compilation, from the MASAMUNE night still (rider, crescent).
Usage: python3 -I sleep8h-compose-thumb.py   -> sleep8h-thumb.jpg (1280x720), sleep8h-intro.jpg (1920x1080)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
src = Image.open(HERE / "masamune-2h-source-film.jpg").convert("RGB")
src.resize((1920, 1080), Image.LANCZOS).save(HERE / "sleep8h-intro.jpg", "JPEG", quality=93)

W, H = 1280, 720
img = src.resize((W, H), Image.LANCZOS).point(lambda v: int(255 * (v / 255) ** 0.78))     # readable on a phone
img = ImageEnhance.Contrast(img).enhance(1.08).convert("RGBA")
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rectangle((-100, -100, 560, H + 100), fill=(2, 3, 6, 150))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(90)))
d = ImageDraw.Draw(img)
WHITE, GOLD = (248, 246, 240), (236, 196, 120)

def line(text, size, y, fill, font=BOLD, width=500, x=50):
    f = ImageFont.truetype(font, size)
    while f.getlength(text) > width:
        size -= 2; f = ImageFont.truetype(font, size)
    d.text((x + 3, y + 3), text, font=f, fill=(0, 0, 0))
    d.text((x, y), text, font=f, fill=fill)

line("眠", 150, 40, WHITE, KANJI)
line("8 HOURS", 150, 215, WHITE)
line("SLEEP MUSIC", 80, 390, GOLD)
line("BLACK SCREEN", 72, 500, WHITE)
img.convert("RGB").save(HERE / "sleep8h-thumb.jpg", "JPEG", quality=92, optimize=True)
print("saved")
