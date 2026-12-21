#!/usr/bin/env python3
"""SARU Short (1080x1920, ~32 s): three vertical crops of the story stills, alive in code (steam over the water,
falling snow, slow push-in), 1-s dissolves, text with 1-s fades. Cover = frame 1 (猿 / SARU / SAMURAI MEDITATION MUSIC).
Usage: python3 -I saru-short.py ASSETS_DIR MUSIC.mp3 OUT.mp4
"""
import sys, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, MUS, OUT = sys.argv[1:4]
W, H, FPS = 1080, 1920, 24
KANJI = os.path.join(D, 'fonts', 'YujiBoku-Regular.ttf')
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
SERIFB = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'

# shot: file, crop x0 in the 2000-wide still, focus (x, y) in output px, steam (x0, x1, top, peak, bot, k) in 1000-coords, t0, t1
SHOTS = [('saru-cycle-6-leave.jpg', 1000, (540, 1300), (150, 1000, 280, 430, 520, 0.30), 0.0, 11.0),
         ('saru-cycle-4-mother.jpg', 840, (560, 900), (0, 1000, 90, 240, 330, 0.26), 11.0, 21.5),
         ('saru-cycle-3-rest.jpg', 1150, (600, 1000), (0, 660, 150, 350, 470, 0.38), 21.5, 32.0)]
T = SHOTS[-1][5]; N = int(T * FPS); XF = 1.0

def load(f, x0):
    im = cv2.imread(os.path.join(D, f)); h = im.shape[0]; cw = int(round(h * 9 / 16))
    return cv2.resize(im[:, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32), h / H, x0
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def mask(sc, x0, m):
    a, b, top, peak, bot, k = m
    X = (x0 + xx * sc) / 2; Y = yy * sc / 2          # output px -> 1000-wide layout coords
    v = np.clip((Y - top) / (peak - top), 0, 1) ** 1.5 * np.clip((bot - Y) / max(1, bot - peak), 0, 1)
    hz = (np.clip((X - a) / 80, 0, 1) if a > 0 else 1.0) * (np.clip((b - X) / 80, 0, 1) if b < 1000 else 1.0)
    return (v * hz * k).astype(np.float32)
IMG, MSK = [], []
for f, x0, _, m, _, _ in SHOTS:
    im, sc, x0 = load(f, x0); IMG.append(im); MSK.append(mask(sc, x0, m))

def tile_noise(n, cutoff, seed):
    r = np.random.default_rng(seed)
    fr = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2
    z = np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * np.exp(-fr / (2 * cutoff ** 2))))
    return ((z - z.min()) / (z.max() - z.min())).astype(np.float32)
TA = cv2.resize(np.tile(tile_noise(512, 0.012, 1), (2, 2)), (W * 3, H * 2), interpolation=cv2.INTER_CUBIC)
TB = cv2.resize(np.tile(tile_noise(512, 0.03, 2), (2, 2)), (W * 2, H * 2), interpolation=cv2.INTER_CUBIC)
def steam(t):
    a = cv2.warpAffine(TA, np.float32([[1, 0, 0], [0, 1, 60 * t]]), (W, H), borderMode=cv2.BORDER_WRAP)
    b = cv2.warpAffine(TB, np.float32([[1, 0, 25 * t], [0, 1, 120 * t]]), (W, H), borderMode=cv2.BORDER_WRAP)
    return np.clip((0.65 * a + 0.35 * b - 0.42) / 0.4, 0, 1)

rng = np.random.default_rng(7); LAY = []
for cnt, sp, rad, al, bl in ((260, 70, 2.2, 0.55, 0.8), (120, 140, 3.4, 0.7, 1.2), (30, 230, 6.0, 0.6, 2.4)):
    LAY.append((rng.uniform(0, W, cnt), rng.uniform(0, H, cnt), sp, rad, al, bl, rng.uniform(10, 30, cnt), rng.uniform(0, 6.3, cnt)))
def snow(t):
    acc = np.zeros((H, W), np.float32)
    for x0, y0, sp, rad, al, bl, sw, ph in LAY:
        a = np.zeros((H, W), np.float32)
        y = (y0 + sp * t) % (H + 40) - 20; x = (x0 + sw * np.sin(0.6 * t + ph)) % W
        for xi, yi in zip(x, y): cv2.circle(a, (int(xi * 4), int(yi * 4)), int(rad * 4), 1.0, -1, cv2.LINE_AA, 2)
        acc = np.maximum(acc, np.clip(cv2.GaussianBlur(a, (0, 0), bl) * al, 0, 1))
    return acc

def shot(k, t, st):
    f, _, (fx, fy), _, t0, t1 = SHOTS[k]
    m = (MSK[k] * st)[..., None]; fr = IMG[k] * (1 - m) + np.array([222, 220, 216], np.float32) * m
    s = 1 + 0.04 * (t - t0 + XF) / (t1 - t0 + 2 * XF)
    return cv2.warpAffine(fr, np.float32([[s, 0, fx * (1 - s)], [0, s, fy * (1 - s)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

# ---- text layers (white with soft dark shadow), each (rgba, t_in, t_out); cover visible from frame 0 ----
def layer(draw_fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(im))
    a = np.asarray(im.split()[3]).astype(np.float32)
    sh = cv2.GaussianBlur(a, (0, 0), 9) * 0.85
    rgb = np.asarray(im.convert('RGB')).astype(np.float32)
    return rgb, a / 255, sh / 255
def wrap(text, font, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if font.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur]
def lines(text, size=52, y=230, x=70, width=940, fill=(250, 247, 240)):
    f = ImageFont.truetype(SERIF, size)
    def fn(d):
        yy_ = y
        for ln in wrap(text, f, width): d.text((x, yy_), ln, font=f, fill=fill); yy_ += int(size * 1.28)
    return fn
def cover(d):
    fk = ImageFont.truetype(KANJI, 250); l, t, r, b = fk.getbbox('猿')
    d.text(((W - (r - l)) / 2 - l, 70 - t), '猿', font=fk, fill=(250, 247, 240))
    fs = ImageFont.truetype(SERIF, 96); w = sum(fs.getlength(c) for c in 'SARU') + 3 * 24; x = (W - w) / 2
    for c in 'SARU': d.text((x, 320), c, font=fs, fill=(250, 247, 240)); x += fs.getlength(c) + 24
    d.line((240, 452, 500, 452), fill=(232, 222, 200), width=3); d.line((580, 452, 840, 452), fill=(232, 222, 200), width=3)
    d.ellipse((530, 442, 550, 462), outline=(232, 222, 200), width=3)
    f2 = ImageFont.truetype(SERIF, 38); s = 'SAMURAI MEDITATION MUSIC'
    w = sum(f2.getlength(c) for c in s) + 4 * (len(s) - 1); x = (W - w) / 2
    for c in s: d.text((x, 478), c, font=f2, fill=(232, 222, 200)); x += f2.getlength(c) + 4
def phrase(d):
    fk = ImageFont.truetype(KANJI, 120); y = 200
    for ch in '無事是貴人':
        l, t, r, b = fk.getbbox(ch); d.text((90 + (120 - (r - l)) / 2 - l, y - t), ch, font=fk, fill=(250, 247, 240)); y += 140
    d.text((260, 260), 'Buji kore kinin', font=ImageFont.truetype(SERIFB, 52), fill=(250, 247, 240))
    f = ImageFont.truetype(SERIF, 46); y = 340
    for ln in ['Free of all doing —', 'that is the', 'noble one.']: d.text((260, y), ln, font=f, fill=(232, 222, 200)); y += 60
TXT = [(layer(cover), -1, 2.8),
       (layer(lines('Snow monkeys live farther north than any other monkey on Earth.')), 3.4, 7.2),
       (layer(lines('In the mountains of Nagano they warm themselves in hot springs all winter.')), 7.6, 10.6),
       (layer(lines('A mother keeps her baby close in the steam.', y=200)), 12.0, 16.0),
       (layer(lines('A samurai on a long road stops here to rest.', y=200)), 16.6, 20.8),
       (layer(phrase), 22.4, 27.4),
       (layer(lines('SARU — 2 hours of samurai meditation music on the channel.', size=56, y=230)), 28.0, 33.0)]
SCRIM = (0.5 * np.clip(1 - yy / 980, 0, 1) ** 1.6).astype(np.float32)   # soft dark band behind the top text
def alpha(t, a, b):
    if a < 0: return 1.0 if t < b - 1 else max(0.0, b - t)
    return float(np.clip(min(t - a, b - t), 0, 1))

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-ss', '40', '-i', MUS, '-filter_complex', f'[1:a]loudnorm=I=-13.5:TP=-1.5,afade=t=in:d=1,afade=t=out:st={T - 2}:d=2[a]',
                        '-map', '0:v', '-map', '[a]', '-t', str(T), '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', OUT], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS; st = steam(t)
    k = max(j for j in range(len(SHOTS)) if SHOTS[j][4] <= t)
    fr = shot(k, t, st)
    if k + 1 < len(SHOTS) and t > SHOTS[k][5] - XF: pass
    if k > 0 and t < SHOTS[k][4] + XF:
        w = (t - SHOTS[k][4]) / XF; w = w * w * (3 - 2 * w)
        fr = shot(k - 1, t, st) * (1 - w) + fr * w
    sn = snow(t)[..., None]; fr = fr * (1 - sn) + np.array([248, 246, 244], np.float32) * sn
    ta = max(alpha(t, a_, b_) for _, a_, b_ in TXT)
    fr = fr * (1 - (SCRIM * ta)[..., None])
    for (rgb, a, sh), t_in, t_out in TXT:
        al = alpha(t, t_in, t_out)
        if al <= 0: continue
        fr = fr * (1 - (sh * al * 0.8)[..., None])
        fr = fr * (1 - (a * al)[..., None]) + rgb[..., ::-1] * (a * al)[..., None]
    if i == 0: cv2.imwrite(os.path.splitext(OUT)[0] + '-cover.jpg', np.clip(fr, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('saved', OUT, N, 'frames')
