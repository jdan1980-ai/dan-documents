#!/usr/bin/env python3
"""Covers (1080x1920) for the SHIKA and 8-hour Shorts. Usage: python3 -I short-covers.py ASSETS_DIR OUT_DIR"""
import sys, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageFilter
D, OUT = sys.argv[1:3]
W, H = 1080, 1920
KANJI = os.path.join(D, 'fonts', 'YujiBoku-Regular.ttf')
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
BOLD = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
WHITE, GOLD = (250, 247, 240, 255), (242, 200, 120, 255)

def cover(src, out, lines, scrim):
    img = Image.open(os.path.join(D, src)).convert('RGB').resize((W, H), Image.LANCZOS)
    img = ImageEnhance.Contrast(img.point(lambda v: int(255 * (v / 255) ** 0.86))).enhance(1.08).convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, scrim[0], W - 40, scrim[1]), 160, fill=(3, 4, 8, 150))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(img)
    for text, font, size, y, color in lines:
        d.text((W // 2, y), text, font=ImageFont.truetype(font, size), fill=color, anchor='mm')
    img.convert('RGB').save(os.path.join(OUT, out), quality=93)

cover('shika-short-1-eye.jpg', 'shika-short-cover.jpg',
      [('鹿', KANJI, 250, 250, WHITE), ('SHIKA', SERIF, 140, 460, WHITE),
       ('SAMURAI MEDITATION MUSIC', SERIF, 52, 580, GOLD)], (80, 660))
cover('sleep8h-short-source.jpg', 'sleep8h-short-cover.jpg',
      [("CAN'T SLEEP?", BOLD, 138, 430, WHITE), ('8 HOURS', BOLD, 120, 610, GOLD),
       ('BLACK SCREEN', SERIF, 84, 740, WHITE)], (320, 820))
