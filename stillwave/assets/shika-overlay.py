#!/usr/bin/env python3
"""SHIKA opening overlay (1920x1080, same layout as TSURU/SARU): 閑坐聴松風 lower-left on a soft dark scrim.
Usage: python3 -I shika-overlay.py OUT.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).parent
KANJI = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
W, H, CREAM = 1920, 1080, (245, 234, 208, 255)
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle((-300, 650, 850, H + 300), 220, fill=(6, 6, 8, 165))
img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(90)))
d = ImageDraw.Draw(img)
d.text((100, 720), "閑坐聴松風", font=ImageFont.truetype(KANJI, 104), fill=CREAM)
d.text((100, 868), "Kanza shōfū o kiku", font=ImageFont.truetype(BOLD, 54), fill=CREAM)
d.text((100, 942), "sit quietly and listen to the wind in the pines", font=ImageFont.truetype(BOLD, 34), fill=CREAM)
img.save(sys.argv[1])
