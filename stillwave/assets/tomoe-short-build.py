#!/usr/bin/env python3
"""TOMOE Short — 'Samurai Legends' Short from 4 stills (no Flow), 26 s, 1080x1920, 30 fps.
  0-2    COVER: frame 1, 巴 / TOMOE / THE WOMAN SAMURAI as one centred block (cover layout standard)
  2-7    frame 1 slow push-in      "They said she was worth / a thousand warriors."
  7-13   frame 2 (gallop) drift    "She rode into battle / beside her lord."
  13-19  frame 3 (after the battle) "When the war ended, / she put down her bow."
  19-26  frame 4 (the nun)         "She chose stillness."  + "Full 2 hours on the channel"
A quote stays on screen the whole time: "A warrior worth a thousand." (Tale of the Heike: 一人当千の兵者).
Soft ink-bleed transitions (1.4 s), jitter-free crops (PIL resize with a float box), warm flicker on the campfires
(frame 1) and the candle (frame 4), slow gold dust. Text inside the Shorts safe zone (x 60-880, y 150-1450).
Usage: python3 tomoe-short-build.py MUSIC.mp3 OUT.mp4 [music start s=40]
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).parent
music, out = sys.argv[1], sys.argv[2]
MUSIC_AT = float(sys.argv[3]) if len(sys.argv) > 3 else 40
W, H, FPS, DUR = 1080, 1920, 30, 26.0
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
BRUSH = str(HERE / "fonts" / "YujiBoku-Regular.ttf")
WHITE, CREAM, GOLD, RED = (250, 247, 240), (232, 222, 200), (236, 178, 80), (226, 72, 62)
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
SRC = [Image.open(HERE / f"tomoe-fr{i}.jpg").convert("RGB") for i in (1, 2, 3, 4)]
def crop(img, z, cx, cy):
    """window of 1/z of the source around (cx, cy) in 0..1 coordinates, resized to 1080x1920 (float box: no jitter)"""
    sw, sh = img.size; ww, hh = sw / z, sh / z
    x0 = min(max(cx * sw - ww / 2, 0), sw - ww); y0 = min(max(cy * sh - hh / 2, 0), sh - hh)
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + ww, y0 + hh))
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def glow(fr, pts, t, k):
    F = np.asarray(fr, np.float32)
    for i, (x, y, s) in enumerate(pts):
        f = 0.5 + 0.5 * np.sin(t * (7.1 + i) + i * 1.7) * np.sin(t * (3.3 + 0.7 * i))
        F += (np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (2 * s * s)) * k * (0.6 + 0.4 * f))[..., None] * np.array([255, 170, 70], np.float32)
    return Image.fromarray(np.clip(F, 0, 255).astype(np.uint8))
# shots: (start, end, frame index, zoom from, zoom to, cx from, cx to, cy from, cy to)
SHOTS = [(0.0, 7.4, 0, 1.00, 1.10, 0.50, 0.46, 0.55, 0.62),
         (7.0, 13.4, 1, 1.12, 1.02, 0.52, 0.48, 0.55, 0.50),
         (13.0, 19.4, 2, 1.02, 1.12, 0.48, 0.44, 0.62, 0.68),
         (19.0, 26.0, 3, 1.12, 1.00, 0.50, 0.50, 0.62, 0.55)]
def shot(k, t):
    s0, s1, fi, z0, z1, x0, x1, y0, y1 = SHOTS[k]; u = ease((t - s0) / (s1 - s0))
    fr = crop(SRC[fi], z0 + (z1 - z0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
    if fi == 0: fr = glow(fr, [(110, 1868, 22), (230, 1872, 18), (300, 1870, 16)], t, 0.35)
    if fi == 3: fr = glow(fr, [(805, 1405, 26)], t, 0.55)
    return fr
NOISE = None
def fbm(seed=3):
    r = np.random.default_rng(seed); acc = np.zeros((H, W), np.float32); amp = 1.0
    for o in range(5):
        g = r.random((4 * 2 ** o, 3 * 2 ** o)).astype(np.float32)
        acc += amp * np.asarray(Image.fromarray(g).resize((W, H), Image.BICUBIC)); amp *= 0.5
    return (acc - acc.mean()) / acc.std()
NOISE = fbm()
def ink_mix(a, b, u, seed):
    d = np.hypot(XX - seed[0], YY - seed[1]) + 230 * NOISE; R = -500 + 3100 * ease(u)
    m = np.clip((R - d) / 260, 0, 1)[..., None]; rim = np.exp(-((R - d - 130) / 170) ** 2)[..., None]
    mix = np.asarray(a, np.float32) * (1 - m) + np.asarray(b, np.float32) * m
    return Image.fromarray(np.clip(mix * (1 - 0.35 * rim), 0, 255).astype(np.uint8))
# text
def lines_layer(lines, font, y, color, t_in, t_out, cx=470, step=0.2, band=True):
    def f(t):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        a_out = 1 - ease((t - t_out) / 0.6) if t_out else 1.0
        if band:
            ba = ease((t - t_in + 0.2) / 0.6) * a_out; b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(b).rectangle((0, y - 70, W, y + len(lines) * int(font.size * 1.25) + 50), fill=(0, 0, 0, int(120 * ba)))
            lay.alpha_composite(b.filter(ImageFilter.GaussianBlur(60)))
        d = ImageDraw.Draw(lay)
        for i, ln in enumerate(lines):
            u = ease((t - t_in - i * step) / 0.5) * a_out
            if u <= 0: continue
            x = cx - font.getlength(ln) / 2; yy = y + i * int(font.size * 1.25) + 20 * (1 - u)
            d.text((x + 2, yy + 3), ln, font=font, fill=(0, 0, 0, int(170 * u))); d.text((x, yy), ln, font=font, fill=color + (int(255 * u),))
        return lay
    return f
f_line = ImageFont.truetype(SERIF, 76); f_cta = ImageFont.truetype(SERIF_R, 46)
TXT = [lines_layer(["They said she was worth", "a thousand warriors."], f_line, 1180, WHITE, 2.6, 6.8),
       lines_layer(["She rode into battle", "beside her lord."], f_line, 1180, WHITE, 7.9, 12.8),
       lines_layer(["When the war ended,", "she put down her bow."], f_line, 1180, WHITE, 13.9, 18.8),
       lines_layer(["She chose stillness."], f_line, 1180, WHITE, 19.9, None),
       lines_layer(["Full 2 hours on the channel"], f_cta, 1300, CREAM, 21.4, None, band=False)]
# the quote that stays the whole Short (top, inside the safe zone), key words in red
fq = ImageFont.truetype(SERIF, 62)
def quote_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(b).rectangle((0, 140, W, 350), fill=(0, 0, 0, 190))
    lay.alpha_composite(b.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(lay); parts = [("“A warrior worth ", WHITE), ("a thousand", RED), (".”", WHITE)]
    tw = sum(fq.getlength(p) for p, _ in parts); x = 470 - tw / 2; y = 215
    for p, c in parts:
        d.text((x + 2, y + 3), p, font=fq, fill=(0, 0, 0, 180)); d.text((x, y), p, font=fq, fill=c + (255,)); x += fq.getlength(p)
    return lay
QUOTE = quote_layer()
# cover block (cover layout standard: kanji top at y≈560, block ends by y≈1000)
def cover_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s).ellipse((140, 470, 940, 1080), fill=(0, 0, 0, 120))
    lay.alpha_composite(s.filter(ImageFilter.GaussianBlur(90)))
    fk = ImageFont.truetype(BRUSH, 270); m = Image.new("L", (W, H), 0); l, tp, r, bt = fk.getbbox("巴")
    ImageDraw.Draw(m).text((540 - (l + r) / 2, 560 - tp), "巴", font=fk, fill=255)
    lay.paste((236, 190, 110, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(20)).point(lambda p: int(p * 0.5)))
    lay.paste(WHITE + (255,), (0, 0), m)
    d = ImageDraw.Draw(lay)
    for txt, f, y, col in (("T O M O E", ImageFont.truetype(SERIF, 88), 865, WHITE), ("THE WOMAN SAMURAI", ImageFont.truetype(SERIF_R, 36), 975, CREAM)):
        x = 540 - f.getlength(txt) / 2; d.text((x + 2, y + 3), txt, font=f, fill=(0, 0, 0, 170)); d.text((x, y), txt, font=f, fill=col + (255,))
    return lay
COVER = cover_layer()
rng = np.random.default_rng(5); NM = 40
mx, my, mv, ms, mp = rng.uniform(0, W, NM), rng.uniform(0, H, NM), rng.uniform(15, 45, NM), rng.uniform(1.5, 4.0, NM), rng.uniform(0, 6.28, NM)
def dust(fr, t):
    lay = Image.new("RGB", (W, H), 0); d = ImageDraw.Draw(lay)
    for i in range(NM):
        x = (mx[i] + 25 * np.sin(t * 0.5 + mp[i])) % W; y = (my[i] - mv[i] * t) % H; b = 0.5 + 0.5 * np.sin(t * 2 + mp[i] * 3); r = ms[i]
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(c * (0.3 + 0.5 * b)) for c in GOLD))
    return Image.fromarray(np.clip(np.asarray(fr, np.int16) + np.asarray(lay.filter(ImageFilter.GaussianBlur(1.5)), np.int16) * 0.7, 0, 255).astype(np.uint8))
SEEDS = [(540, 700), (540, 1100), (540, 900)]
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-ss", str(MUSIC_AT), "-t", f"{DUR:.2f}", "-i", music,
    "-filter_complex", f"[1:a]afade=t=in:d=0.4,afade=t=out:st={DUR-2.5:.2f}:d=2.5,loudnorm=I=-14:TP=-1.5[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS
    k = max(j for j in range(4) if t >= SHOTS[j][0])
    fr = shot(k, t)
    if k > 0 and t < SHOTS[k][0] + 1.4:
        fr = ink_mix(shot(k - 1, t), fr, (t - SHOTS[k][0]) / 1.4, SEEDS[k - 1])
    fr = dust(fr, t).convert("RGBA")
    if t < 2.4:
        c = COVER.copy(); a = 1 - ease((t - 1.8) / 0.6); c.putalpha(c.getchannel("A").point(lambda p: int(p * a))); fr.alpha_composite(c)
    fr.alpha_composite(QUOTE)
    for L in TXT: fr.alpha_composite(L(t))
    ff.stdin.write(fr.convert("RGB").tobytes())
ff.stdin.close(); ff.wait(); print("saved", out)
