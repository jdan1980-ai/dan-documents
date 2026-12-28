#!/usr/bin/env python3
"""MONK Short (1080x1920, 31 s): the 9:16 still alive in code (slow push-in, lantern flicker, valley mist),
captions synced to the first 26 s of the story narration, then an end line. No video model, no credits.
Usage: python3 -I monk-short.py ASSETS_DIR VOICE.mp3 OUT.mp4"""
import sys, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, VOICE, OUT = sys.argv[1:4]
W, H, FPS, T = 1080, 1920, 24, 31.0
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
CUES = [(0.0, 4.6, "Tonight, there is a story\nfrom the mountains of old Japan,", 60),
        (4.6, 9.6, "about a young Zen monk\nwho could not sleep.", 60),
        (11.0, 13.9, "He had tried everything he knew.", 60),
        (14.0, 19.2, "And then, in the middle of the night,\nan old man handed him a lantern,", 56),
        (19.2, 25.9, "gave him a very strange job,\nand told him that somebody else\nwas already doing it.", 60),
        (26.3, T + 1, "Who was it?\nThe full story for sleep\nis on our channel.", 66)]
CY = 1500

src = cv2.imread(os.path.join(D, 'monk-short-source.jpg'))
k = max(W / src.shape[1], H / src.shape[0])
base = cv2.resize(src, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
x0, y0 = (base.shape[1] - W) // 2, (base.shape[0] - H) // 2
base = base[y0:y0 + H, x0:x0 + W].astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
LX, LY = 675 * k - x0, 1335 * k - y0
glow = np.exp(-(((xx - LX) / 190) ** 2 + ((yy - LY) / 190) ** 2))[..., None]
# mist in the valley, left of the gate post
m = np.clip(1 - ((xx - 110) / 190) ** 2 - ((yy - 1110) / 120) ** 2, 0, 1)
rng = np.random.default_rng(7)
noise = cv2.resize(rng.random((24, 48)).astype(np.float32), (W * 2, H // 1), interpolation=cv2.INTER_CUBIC)

def cap(text, size):
    f = ImageFont.truetype(SERIF, size)
    a = Image.new('L', (W, H), 0); d = ImageDraw.Draw(a)
    d.multiline_text((W // 2, CY), text, font=f, fill=255, anchor='mm', align='center', spacing=16)
    bb = d.multiline_textbbox((W // 2, CY), text, font=f, anchor='mm', align='center', spacing=16)
    s = Image.new('L', (W, H), 0)
    ImageDraw.Draw(s).rounded_rectangle((bb[0] - 40, bb[1] - 30, bb[2] + 40, bb[3] + 30), 60, fill=150)
    s = np.asarray(s.filter(ImageFilter.GaussianBlur(34)), np.float32)[..., None] / 255
    return s, np.asarray(a, np.float32)[..., None] / 255
caps = [(a, b, cap(t, s)) for a, b, t, s in CUES]

ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-t', '25.9', '-i', VOICE, '-filter_complex', f'[1:a]afade=t=out:st=25.6:d=0.3,loudnorm=I=-15:TP=-1.5:LRA=7,apad[a]',
    '-map', '0:v', '-map', '[a]', '-t', str(T), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
    '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(T * FPS)):
    t = i / FPS
    fl = 0.07 * np.sin(2 * np.pi * 1.3 * t) + 0.05 * np.sin(2 * np.pi * 3.1 * t + 1) + 0.03 * np.sin(2 * np.pi * 5.7 * t)
    fr = base * (1 + glow * fl * 1.3)
    n = np.roll(noise, int(t * 14), axis=1)[:, :W]
    al = (m * np.clip(n - 0.25, 0, 1) * 0.55)[..., None]
    fr = fr * (1 - al) + np.array([150, 128, 112], np.float32) * al
    z = 1 + 0.09 * (t / T)
    M = np.float32([[z, 0, (1 - z) * W * 0.62], [0, z, (1 - z) * H * 0.66]])
    fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    for a, b, (s, txt) in caps:
        if a <= t < b:
            o = 1.0 if a == 0 and t < 1 else min(1.0, (t - a) / 0.5)
            o = min(o, (b - t) / 0.4)
            fr = fr * (1 - s * o * 0.6)
            fr = fr * (1 - txt * o) + np.array([225, 238, 245], np.float32) * txt * o
    fr *= min(1.0, max(0.0, (T - t) / 0.8))
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); sys.exit(ff.wait())
