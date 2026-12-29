#!/usr/bin/env python3
"""SHIKA Short (1080x1920, 32 s): five 9:16 stills, slow push-in, falling snow, 1-s dissolves, captions. No video model.
Usage: python3 -I shika-short.py ASSETS_DIR MUSIC.mp3 OUT.mp4"""
import sys, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, MUS, OUT = sys.argv[1:4]
W, H, FPS, XF, T = 1080, 1920, 24, 1.0, 32.0
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
KANJI = os.path.join(D, 'fonts', 'YujiBoku-Regular.ttf')
# file, start, end, push-in focus (x, y)
SHOTS = [('shika-short-1-eye.jpg', 0.0, 5.0, (600, 920)), ('shika-short-2-path.jpg', 5.0, 11.0, (545, 1470)),
         ('shika-short-3-stream.jpg', 11.0, 17.0, (540, 1040)), ('shika-short-4-river.jpg', 17.0, 23.5, (650, 1050)),
         ('shika-short-5-together.jpg', 23.5, T + XF, (560, 1300))]
TEXT = [(0.0, 4.6, 'A deer is watching.'), (5.6, 10.6, 'A samurai walks alone\nthrough the first snow.'),
        (11.6, 16.6, 'Across the stream,\nsomeone is waiting.'), (17.6, 23.0, 'He does not call.\nHe only sits still.'),
        (24.4, T + 1, 'And the deer came.')]
def load(f):
    im = cv2.imread(os.path.join(D, f)); return cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
IMG = [load(s[0]) for s in SHOTS]
def layer(draw, ty, blur=36):
    a = Image.new('L', (W, H), 0); bb = draw(ImageDraw.Draw(a))
    s = Image.new('L', (W, H), 0)
    ImageDraw.Draw(s).rounded_rectangle((bb[0] - 50, bb[1] - 36, bb[2] + 50, bb[3] + 36), 70, fill=165)
    s = s.filter(ImageFilter.GaussianBlur(blur))
    return (np.asarray(s, np.float32)[..., None] / 255, np.asarray(a, np.float32)[..., None] / 255)
def cap(text):
    f = ImageFont.truetype(SERIF, 66)
    def draw(d):
        d.multiline_text((W // 2, 330), text, font=f, fill=255, anchor='mm', align='center', spacing=18)
        return d.multiline_textbbox((W // 2, 330), text, font=f, anchor='mm', align='center', spacing=18)
    return layer(draw, 330)
def end_card():
    def draw(d):
        d.text((W // 2, 520), '閑坐聴松風', font=ImageFont.truetype(KANJI, 110), fill=255, anchor='mm')
        d.text((W // 2, 650), 'SHIKA · 3 hours on the channel', font=ImageFont.truetype(SERIF, 46), fill=255, anchor='mm')
        return (200, 450, W - 200, 690)
    return layer(draw, 520)
CAPS = [(a, b, cap(t)) for a, b, t in TEXT] + [(26.0, T + 1, end_card())]
def shot(k, t):
    _, a, b, (fx, fy) = SHOTS[k]
    z = 1 + 0.07 * max(0.0, min(1.0, (t - a + XF / 2) / (b - a + XF)))
    M = np.float32([[z, 0, (1 - z) * fx], [0, z, (1 - z) * fy]])
    return cv2.warpAffine(IMG[k], M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
rng = np.random.default_rng(3)
FLAKES = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(*r), rng.uniform(*v), rng.uniform(0, 6.3), o)
          for n, r, v, o in ((170, (1.2, 2.4), (45, 80), .55), (60, (2.6, 4.2), (90, 140), .45), (10, (6, 10), (170, 240), .30))
          for _ in range(n)]
def snow(t):
    s = np.zeros((H, W), np.float32)
    for x, y, r, v, p, o in FLAKES:
        cx = (x + 22 * np.sin(0.9 * t + p) + 8 * t) % W; cy = (y + v * t) % H
        cv2.circle(s, (int(cx * 16), int(cy * 16)), int(r * 16), float(o), -1, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(s, (0, 0), 1.1)[..., None]
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-t', str(T), '-i', MUS, '-filter_complex', f'[1:a]volume=2dB,afade=t=in:d=1,afade=t=out:st={T - 2}:d=2,alimiter=limit=0.89:level=false[a]',
    '-map', '0:v', '-map', '[a]', '-t', str(T), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M',
    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(T * FPS)):
    t = i / FPS
    k = max(j for j, s in enumerate(SHOTS) if t >= s[1] - XF / 2)
    fr = shot(k, t)
    a = (t - (SHOTS[k][1] - XF / 2)) / XF
    if k and a < 1:
        fr = shot(k - 1, t) * (1 - a) + fr * a
    sn = snow(t); fr = fr * (1 - sn) + 240 * sn
    for c0, c1, (s, txt) in CAPS:
        if c0 <= t < c1:
            o = 1.0 if c0 == 0 and t < 1 else min(1.0, (t - c0) / 0.6)
            o = min(o, (c1 - t) / 0.5)
            fr = fr * (1 - s * o * 0.75)
            fr = fr * (1 - txt * o) + np.array([225, 238, 245], np.float32) * txt * o
    fr *= min(1.0, max(0.0, (T - t) / 0.8))
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); sys.exit(ff.wait())
