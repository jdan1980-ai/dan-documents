#!/usr/bin/env python3
"""MASAMUNE legend Short — 30 s, 1080x1920, on the user's 9:16 still animated in code.
  0-2.5   COVER: 政宗 / MASAMUNE / THE ONE-EYED DRAGON (fixed cover layout, kanji top y≈560)
  2.5-30  LEGEND: five text beats in a left column over the dark valley (Shorts safe zone),
          each fades in ~1 s and out ~1 s; 独眼竜 appears whole (no brush writing).
Life in the still: every fire flickers with its own rhythm and its light pool breathes,
sparks rise from the near fire, stars twinkle, the moon glows softly; slow push-in.
The rider does not move.
Usage: python3 masamune-short-motion.py STILL.jpg MUSIC.mp3 OUT.mp4 [music start s=40] [KANJI_FONT]
"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

still, music, out = sys.argv[1], sys.argv[2], sys.argv[3]
MUSIC_AT = float(sys.argv[4]) if len(sys.argv) > 4 else 40
KANJI = sys.argv[5] if len(sys.argv) > 5 else "stillwave/assets/fonts/YujiBoku-Regular.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
W, H, FPS, DUR = 1080, 1920, 30, 30.0
CREAM, WHITE = (238, 230, 214), (250, 247, 240)
rng = np.random.default_rng(11)

def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)

# ---------- base frame ----------
src = Image.open(still).convert("RGB")
sh = round(src.height * W / src.width)
img = src.resize((W, sh), Image.LANCZOS)
oy = (sh - H) // 2
base = np.asarray(img, np.float32)[oy:oy + H].copy()
lum = base.mean(-1)

# moon mask (the crescent only), for its soft glow; the faint dark disc is left as it is
mx0, mx1, my0, my1 = 440, 900, 90, 430
sky = np.median(base[my0:my1, 40:400], axis=1)                 # per-row sky colour
reg = base[my0:my1, mx0:mx1]
w = np.clip((reg.mean(-1)[..., None] - 60) / 90, 0, 1)
MOON = np.zeros((H, W), np.float32); MOON[my0:my1, mx0:mx1] = w[..., 0]
MOON = np.asarray(Image.fromarray((MOON * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), np.float32) / 255

# fires: flame pixels + one light pool per fire
r, g, b = base[..., 0], base[..., 1], base[..., 2]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
flame = (r > 190) & (g > 100) & (b < 160) & (r - b > 80) & (YY > 600) & (XX > 590)
FLAME = np.asarray(Image.fromarray((flame * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
FIRES = [(612, 680, 14), (627, 695, 16), (640, 713, 20), (670, 749, 28), (736, 812, 55), (956, 1005, 150)]
near = np.argmin([(XX - x) ** 2 + (YY - y) ** 2 for x, y, _ in FIRES], axis=0)
POOLS = [np.exp(-((XX - x) ** 2 + ((YY - y - s * 0.8) / 1.3) ** 2) / (2 * s * s)) for x, y, s in FIRES]
WARM = np.array([255, 150, 60], np.float32)
PH = [(rng.uniform(0, 6.3, 3), rng.uniform([1.3, 3.1, 6.7], [1.9, 4.3, 9.1])) for _ in FIRES]
def flick(i, t):
    p, f = PH[i]
    return 0.55 * np.sin(2 * np.pi * f[0] * t + p[0]) + 0.3 * np.sin(2 * np.pi * f[1] * t + p[1]) + 0.15 * np.sin(2 * np.pi * f[2] * t + p[2])

# stars: small bright points in the sky away from the moon
st = (lum > 45) & (YY < 650) & ~((XX > mx0 - 20) & (XX < mx1 + 20) & (YY < my1 + 20)) & (XX < 1060)
sy, sx = np.nonzero(st)
keep = rng.permutation(len(sy))[:200]
STARS = [(int(sx[k]), int(sy[k]), rng.uniform(0.4, 1.2), rng.uniform(0, 6.3)) for k in keep]

# sparks from the near fire
SPARKS = []
def sparks_step(t, dt):
    for _ in range(rng.poisson(9 * dt)):
        SPARKS.append([956 + rng.normal(0, 18), 990 + rng.normal(0, 8), rng.normal(0, 12), -rng.uniform(60, 130),
                       t, rng.uniform(1.2, 2.4), rng.uniform(1.4, 2.8)])
    for s in SPARKS:
        s[0] += (s[2] + 14 * np.sin(3 * t + s[4] * 5)) * dt; s[1] += s[3] * dt
    SPARKS[:] = [s for s in SPARKS if t - s[4] < s[5]]

# ---------- text layers ----------
def shadowed(layer, blur=8, k=0.85):
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda p: int(p * k))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.paste((0, 0, 0, 255), (0, 0), a)
    out.alpha_composite(layer); return out

def tracked(d, text, font, cx, y, fill, track):
    wdt = sum(font.getlength(c) for c in text) + track * (len(text) - 1); x = cx - wdt / 2
    for c in text: d.text((x, y), c, font=font, fill=fill); x += font.getlength(c) + track

def cover_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(scrim).rounded_rectangle((90, 520, 990, 1030), 60, fill=(3, 4, 8, 150))
    L.alpha_composite(scrim.filter(ImageFilter.GaussianBlur(50)))
    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    fk = ImageFont.truetype(KANJI, 270); l, t, rr, bb = fk.getbbox("政宗")
    d.text((W / 2 - (l + rr) / 2, 560 - t), "政宗", font=fk, fill=WHITE)
    tracked(d, "MASAMUNE", ImageFont.truetype(SERIF, 88), W / 2, 852, WHITE, 14)
    d.line((W / 2 - 170, 962, W / 2 - 22, 962), fill=CREAM, width=2); d.line((W / 2 + 22, 962, W / 2 + 170, 962), fill=CREAM, width=2)
    d.ellipse((W / 2 - 6, 956, W / 2 + 6, 968), outline=CREAM, width=2)
    tracked(d, "THE ONE-EYED DRAGON", ImageFont.truetype(SERIF, 36), W / 2, 975 - 12, CREAM, 4)
    L.alpha_composite(shadowed(T, 10)); return L

COL_X, COL_W = 70, 390
def column_layer(lines, size=52, top=None):
    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    f = ImageFont.truetype(SERIF, size); lh = int(size * 1.32)
    y0 = top if top is not None else int(1010 - lh * len(lines) / 2)
    for i, ln in enumerate(lines): d.text((COL_X, y0 + i * lh), ln, font=f, fill=CREAM)
    return shadowed(T, 9, 0.95)

def kanji_layer():
    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    fk = ImageFont.truetype(KANJI, 150)
    for i, ch in enumerate("独眼竜"):
        l, t, rr, bb = fk.getbbox(ch); d.text((COL_X + 95 - (l + rr) / 2, 700 + i * 168 - t), ch, font=fk, fill=WHITE)
    return shadowed(T, 10, 0.9)
def gloss_layer():
    T = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(T)
    d.text((COL_X, 1225), "Dokuganryū", font=ImageFont.truetype(SERIF_B, 50), fill=WHITE)
    d.text((COL_X, 1290), "the One-Eyed", font=ImageFont.truetype(SERIF, 42), fill=CREAM)
    d.text((COL_X, 1340), "Dragon", font=ImageFont.truetype(SERIF, 42), fill=CREAM)
    return shadowed(T, 9, 0.95)

# (layer, start, end, fade-in, fade-out)
BEATS = [
    (cover_layer(), 0.0, 2.5, 0.0, 1.0),
    (column_layer(["As a boy,", "smallpox took", "his right eye."]), 2.5, 7.5, 1.0, 1.0),
    (column_layer(["Legend says", "he had the eye", "cut out —", "so no enemy", "could ever", "seize it."]), 7.5, 13.5, 1.0, 1.0),
    (kanji_layer(), 13.5, 18.5, 1.2, 1.0),
    (gloss_layer(), 14.0, 18.5, 1.0, 1.0),
    (column_layer(["He ruled", "the north", "in black armour,", "under a", "golden moon."]), 18.5, 24.0, 1.0, 1.0),
    (column_layer(["Yet he asked", "every portrait", "to show him", "with two eyes."]), 24.0, 29.5, 1.0, 1.5),
]
BEATS = [(np.asarray(L, np.float32), s, e, fi, fo) for L, s, e, fi, fo in BEATS]
def alpha_at(t, s, e, fi, fo):
    if t < s or t >= e: return 0.0
    a = 1.0 if fi == 0 else ease((t - s) / fi)
    return a * (1.0 if t < e - fo else ease((e - t) / fo))

# ---------- render ----------
af = (f"[1:a]atrim=start={MUSIC_AT},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,"
      f"afade=t=out:st={DUR - 2.5:.2f}:d=2.5,loudnorm=I=-14:TP=-1.5[a]")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", music, "-filter_complex", af, "-map", "0:v", "-map", "[a]", "-t", str(DUR),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
N = int(DUR * FPS)
for n in range(N):
    t = n / FPS
    f = base.copy()
    for i in range(len(FIRES)):
        k = flick(i, t)
        sel = (near == i)
        f += (FLAME * sel * (0.22 * k))[..., None] * base
        f += (POOLS[i] * (0.055 * k))[..., None] * WARM
    f += (MOON * 0.035 * np.sin(2 * np.pi * t / 6.0))[..., None] * np.array([255, 210, 140], np.float32)
    for x, y, a, p in STARS:
        f[y, x] *= 1 + 0.45 * a * np.sin(2 * np.pi * (0.35 + 0.25 * a) * t + p)
    frame = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    sparks_step(t, 1 / FPS)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x, y, vx, vy, t0, life, sz in SPARKS:
        u = (t - t0) / life; al = int(255 * (1 - u) ** 1.5 * min(1, u * 8))
        d.ellipse((x - sz * 2.2, y - sz * 2.2, x + sz * 2.2, y + sz * 2.2), fill=(255, 140, 50, al // 5))
        d.ellipse((x - sz, y - sz, x + sz, y + sz), fill=(255, 205, 120, al))
    frame = frame.convert("RGBA"); frame.alpha_composite(ov)
    z = 1.0 + 0.045 * ease(t / DUR)                                   # slow push-in on the rider
    cw, ch = W / z, H / z
    x0 = min(max(540 - cw / 2, 0.0), W - cw); y0 = min(max(880 - ch * 0.4583, 0.0), H - ch)
    frame = frame.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    a = np.asarray(frame, np.float32)[..., :3]
    for L, s, e, fi, fo in BEATS:
        al = alpha_at(t, s, e, fi, fo)
        if al > 0:
            m = L[..., 3:4] / 255 * al
            a = a * (1 - m) + L[..., :3] * m
    enc.stdin.write(np.clip(a, 0, 255).astype(np.uint8).tobytes())
    if n == 0: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out.rsplit(".", 1)[0] + "-cover.jpg", quality=93)
enc.stdin.close(); enc.wait(); print("saved", out)
