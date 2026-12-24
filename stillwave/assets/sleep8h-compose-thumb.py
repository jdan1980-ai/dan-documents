#!/usr/bin/env python3
"""Thumbnail and intro frame for the 8-hour sleep compilation, from the winter night farmhouse still.
Usage: python3 -I sleep8h-compose-thumb.py   -> sleep8h-thumb.jpg (1280x720), sleep8h-intro.jpg (1920x1080)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
src = Image.open(HERE / "sleep8h-source.jpg").convert("RGB")
src.resize((1920, 1080), Image.LANCZOS).save(HERE / "sleep8h-intro.jpg", "JPEG", quality=93)

W, H = 1280, 720
img = src.resize((W, H), Image.LANCZOS).point(lambda v: int(255 * (v / 255) ** 0.82))     # readable on a phone
img = ImageEnhance.Contrast(img).enhance(1.08).convert("RGBA")
d = ImageDraw.Draw(img)                                          # text sits in the calm upper-left sky
WHITE, GOLD = (248, 246, 240), (255, 196, 108)

def line(text, size, x, y, fill, font=BOLD):
    f = ImageFont.truetype(font, size)
    d.text((x + 4, y + 4), text, font=f, fill=(0, 0, 0))
    d.text((x, y), text, font=f, fill=fill)
    return f.getlength(text)

line("8 HOURS", 150, 50, 40, WHITE)
line("SLEEP MUSIC", 88, 54, 205, GOLD)
line("BLACK SCREEN", 66, 56, 315, WHITE)
line("眠", 150, 1090, 34, WHITE, KANJI)
img.convert("RGB").save(HERE / "sleep8h-thumb.jpg", "JPEG", quality=92, optimize=True)
print("saved")
