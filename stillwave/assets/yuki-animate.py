#!/usr/bin/env python3
"""YUKI (vertical 9:16) — animate the still frame without Flow (seamless loop).
Motions: a blizzard drawn in code — three depths of snow driven by the wind from left to right (near flakes big,
soft and fast, far flakes small and slow), each flake crosses the frame a whole number of times per loop;
soft gusts brighten a band of blowing snow near the ground; the gate lantern flickers; the moon glows.
Nothing is warped, so the samurai, the gate and the trees never move.
Usage: python3 yuki-animate.py SRC.jpg OUT.mp4 [seconds=24] [width=1080]
"""
import sys, subprocess
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
T = float(sys.argv[3]) if len(sys.argv) > 3 else 24.0
FPS = 24; N = int(T * FPS)
ow = int(sys.argv[4]) if len(sys.argv) > 4 else 1080
B = np.clip(cv2.resize(cv2.imread(src).astype(np.float32), (ow, ow * 16 // 9 // 2 * 2), interpolation=cv2.INTER_LANCZOS4), 0, 255)
H, W = B.shape[:2]; S = W / 1080.0
rng = np.random.default_rng(21)
Yp, Xp = np.mgrid[0:H, 0:W].astype(np.float32); yy, xx = Yp / S, Xp / S
def gauss(cx, cy, sx, sy=None):
    sy = sy or sx; return np.exp(-((xx - cx) ** 2 / (2 * sx * sx) + (yy - cy) ** 2 / (2 * sy * sy)))
def pnoise(ks):
    ph = rng.uniform(0, 2 * np.pi, len(ks)); w = rng.uniform(0.5, 1, len(ks))
    return lambda t: sum(wi * np.sin(2 * np.pi * k * t / T + p) for k, p, wi in zip(ks, ph, w)) / sum(w)
lamp = gauss(845, 1157, 70, 90); moon = gauss(709, 406, 110)
flick = pnoise([5, 7, 11, 13])
ground = np.clip((yy - 1250) / 150, 0, 1) * np.clip((1750 - yy) / 200, 0, 1)
# snow layers: (count, kx crossings per loop, ky, radius range, alpha range, blur)
LAYERS = [(260, 3, 2, (1.0, 1.8), (0.35, 0.7), 0.0), (160, 4, 2, (1.8, 2.8), (0.45, 0.8), 0.6), (60, 6, 3, (3.0, 5.0), (0.30, 0.55), 2.0)]
flakes = []
for n, kx, ky, rr, aa, bl in LAYERS:
    flakes.append((rng.uniform(0, 1080, n), rng.uniform(0, 1920, n), rng.uniform(*rr, n), rng.uniform(*aa, n),
                   rng.uniform(0, 2 * np.pi, n), kx, ky, bl))
def snow(t):
    out_ = np.zeros((H, W), np.float32)
    for x0, y0, r, a, ph, kx, ky, bl in flakes:
        lay = np.zeros((H, W), np.float32)
        x = (x0 + 1080 * kx * t / T + 14 * np.sin(2 * np.pi * 3 * t / T + ph)) % 1080
        y = (y0 + 1920 * ky * t / T) % 1920
        for xi, yi, ri, ai in zip(x * S, y * S, r * S, a):
            # short streak along the wind direction
            cv2.line(lay, (int(xi - 2.5 * ri), int(yi - 1.2 * ri)), (int(xi + 2.5 * ri), int(yi + 1.2 * ri)), float(ai), max(1, int(round(ri))), cv2.LINE_AA)
        if bl: lay = cv2.GaussianBlur(lay, (0, 0), bl * S)
        out_ = np.maximum(out_, lay)
    return out_
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS
    gust = 0.5 + 0.5 * np.sin(2 * np.pi * 2 * t / T)
    band = ground * np.clip(np.sin((xx - 1080 * 2 * t / T) / 140 * 2 * np.pi / 6) * 0.5 + 0.5, 0, 1) * gust
    fr = B * (1 + 0.12 * flick(t) * lamp + 0.05 * gust * moon)[..., None]
    fr = fr + (band * 28)[..., None]
    sn = snow(t)
    fr = fr * (1 - sn[..., None]) + sn[..., None] * np.array([250, 245, 240], np.float32)
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print("saved", out)
