#!/usr/bin/env python3
"""8-hour video Short (1080x1920, 32 s): starry farmhouse, twinkling stars, chimney smoke, window flicker, slow
push-in, then the picture goes dark and only the window stays. No video model.
Usage: python3 -I sleep8h-short.py ASSETS_DIR MUSIC.mp3 OUT.mp4"""
import sys, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, MUS, OUT = sys.argv[1:4]
W, H, FPS, T = 1080, 1920, 24, 32.0
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
TEXT = [(0.0, 5.0, "Can't sleep?"), (5.8, 11.8, 'A quiet winter night\nin old Japan.'),
        (12.6, 18.6, 'Watch the warm window\nfor a moment.'), (19.4, 25.0, 'Now close your eyes.'),
        (26.4, T + 1, '8 hours of Japanese sleep music\nBlack screen · on our channel')]
src = cv2.imread(os.path.join(D, 'sleep8h-short-source.jpg'))
base = cv2.resize(src, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
k = W / src.shape[1]
WX, WY = 660 * k, 1487 * k                                   # the lit window
halo = np.exp(-(((xx - WX) / 150) ** 2 + ((yy - WY - 30) / 130) ** 2))[..., None]
keep = np.clip(np.exp(-(((xx - WX) / 62) ** 4 + ((yy - WY) / 50) ** 4)) + 0.45 * halo[..., 0], 0, 1)[..., None]
# stars: the bright points already in the sky
g = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
st = np.clip((g - cv2.GaussianBlur(g, (0, 0), 3) - 18) / 60, 0, 1)
st[int(H * 0.50):] = 0
st = cv2.GaussianBlur(st, (0, 0), 0.8)
rng = np.random.default_rng(5)
ph = cv2.resize(rng.uniform(0, 6.283, (96, 54)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
# chimney smoke above the roof ridge
SX, SY = 590 * k, 1120 * k
sm = np.clip(1 - ((xx - SX + (SY - yy) * 0.04) / (28 + (SY - yy) * 0.12).clip(10)) ** 2, 0, 1)
sm *= np.clip((SY - yy) / 40, 0, 1) * np.clip(1 - (SY - yy) / (330 * k), 0, 1)
noise = cv2.resize(rng.random((40, 16)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)

def cap(text):
    f = ImageFont.truetype(SERIF, 62)
    a = Image.new('L', (W, H), 0); d = ImageDraw.Draw(a)
    d.multiline_text((W // 2, 520), text, font=f, fill=255, anchor='mm', align='center', spacing=18)
    bb = d.multiline_textbbox((W // 2, 520), text, font=f, anchor='mm', align='center', spacing=18)
    s = Image.new('L', (W, H), 0)
    ImageDraw.Draw(s).rounded_rectangle((bb[0] - 40, bb[1] - 30, bb[2] + 40, bb[3] + 30), 70, fill=130)
    s = s.filter(ImageFilter.GaussianBlur(40))
    return (np.asarray(s, np.float32)[..., None] / 255, np.asarray(a, np.float32)[..., None] / 255)
CAPS = [(a, b, cap(t)) for a, b, t in TEXT]

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-ss', '20', '-t', str(T), '-i', MUS, '-filter_complex', f'[1:a]loudnorm=I=-16:TP=-1.5:LRA=8,afade=t=in:d=2,afade=t=out:st={T - 3}:d=3[a]',
    '-map', '0:v', '-map', '[a]', '-t', str(T), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
    '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(T * FPS)):
    t = i / FPS
    fl = 0.06 * np.sin(2 * np.pi * 1.1 * t) + 0.04 * np.sin(2 * np.pi * 2.7 * t + 1)
    fr = base * (1 + halo * fl * 1.4)
    fr = fr + (st * np.sin(2.1 * t + ph) * 55)[..., None]
    n = np.roll(noise, -int(t * 38), axis=0)
    al = (sm * np.clip(n - 0.3, 0, 1) * 0.7)[..., None]
    fr = fr * (1 - al) + np.array([165, 150, 140], np.float32) * al
    dark = np.clip((t - 21.0) / 5.0, 0, 1) * 0.94               # the night goes black, the window stays
    fr = fr * (1 - dark * (1 - keep * np.clip(1 - (t - 27) / 4.0, 0, 1)))
    z = 1 + 0.10 * (t / T)
    M = np.float32([[z, 0, (1 - z) * WX], [0, z, (1 - z) * WY]])
    fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    for a, b, (s, txt) in CAPS:
        if a <= t < b:
            o = 1.0 if a == 0 and t < 1 else min(1.0, (t - a) / 0.8)
            o = min(o, (b - t) / 0.6)
            fr = fr * (1 - s * o * 0.6)
            fr = fr * (1 - txt * o) + np.array([228, 238, 245], np.float32) * txt * o
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); sys.exit(ff.wait())
