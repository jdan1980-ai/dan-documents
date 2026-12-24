#!/usr/bin/env python3
"""Thumbnail and intro frame for the 8-hour sleep compilation, from the KUMA night still (lantern path).
Usage: python3 -I sleep8h-compose-thumb.py   -> sleep8h-thumb.jpg (1280x720), sleep8h-intro.jpg (1920x1080)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
src = Image.open(HERE / "kuma-2h-source.jpg").convert("RGB")
src.resize((1920, 1080), Image.LANCZOS).save(HERE / "sleep8h-intro.jpg", "JPEG", quality=93)

W, H = 1280, 720
img = src.resize((W, H), Image.LANCZOS).point(lambda v: int(255 * (v / 255) ** 0.78))     # readable on a phone
img = ImageEnhance.Contrast(img).enhance(1.08).convert("RGBA")
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))                      # two dark columns, figures stay clear
for box in ((-100, -100, 400, H + 100), (W - 380, -100, W + 100, H + 100)):
    ImageDraw.Draw(sh).rectangle(box, fill=(2, 3, 6, 160))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(60)))
d = ImageDraw.Draw(img)
WHITE, GOLD = (248, 246, 240), (240, 198, 118)

def line(text, size, y, fill, cx, font=BOLD, width=380):
    f = ImageFont.truetype(font, size)
    while f.getlength(text) > width:
        size -= 2; f = ImageFont.truetype(font, size)
    x = cx - f.getlength(text) / 2
    d.text((x + 4, y + 4), text, font=f, fill=(0, 0, 0))
    d.text((x, y), text, font=f, fill=fill)

L, R = 225, W - 225
line("眠", 180, 90, WHITE, L, KANJI)
line("8", 230, 280, WHITE, L)
line("HOURS", 110, 520, WHITE, L)
line("SLEEP", 110, 110, GOLD, R)
line("MUSIC", 110, 225, GOLD, R)
line("BLACK", 96, 470, WHITE, R)
line("SCREEN", 96, 570, WHITE, R)
img.convert("RGB").save(HERE / "sleep8h-thumb.jpg", "JPEG", quality=92, optimize=True)
print("saved")
