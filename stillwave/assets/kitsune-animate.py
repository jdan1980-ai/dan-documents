#!/usr/bin/env python3
"""KITSUNE (vertical 9:16 still) — code loop for the Short: two lanterns flicker and their warm light trembles on
the gates and the stones, the light at the end of the tunnel breathes, the fox's fur glows softly, a few fireflies.
Nothing is warped, so the samurai, the fox and the gates never move.
Usage: python3 kitsune-animate.py SRC.jpg OUT.mp4 [seconds=24] [width=1080]
"""
import sys, subprocess
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
T = float(sys.argv[3]) if len(sys.argv) > 3 else 24.0
FPS = 24; N = int(T * FPS); ow = int(sys.argv[4]) if len(sys.argv) > 4 else 1080
B = np.clip(cv2.resize(cv2.imread(src).astype(np.float32), (ow, ow * 16 // 9 // 2 * 2), interpolation=cv2.INTER_LANCZOS4), 0, 255)
H, W = B.shape[:2]; S = W / 1080.0
rng = np.random.default_rng(31)
Yp, Xp = np.mgrid[0:H, 0:W].astype(np.float32); yy, xx = Yp / S, Xp / S
def gauss(cx, cy, sx, sy=None):
    sy = sy or sx; return np.exp(-((xx - cx) ** 2 / (2 * sx * sx) + (yy - cy) ** 2 / (2 * sy * sy)))
def pnoise(ks):
    ph = rng.uniform(0, 2 * np.pi, len(ks)); w = rng.uniform(0.5, 1, len(ks))
    return lambda t: sum(wi * np.sin(2 * np.pi * k * t / T + p) for k, p, wi in zip(ks, ph, w)) / sum(w)
L = [(127, 1327), (957, 1323)]
lamp = [gauss(x, y, 22, 28) + 0.5 * gauss(x, y, 160, 220) for x, y in L]
fl = [pnoise([5, 7, 11, 13]), pnoise([6, 9, 12, 15])]
end = gauss(540, 1330, 14) + 0.4 * gauss(540, 1330, 60)
b, g, r = B[..., 0], B[..., 1], B[..., 2]
fox = (np.clip((r - 150) / 60, 0, 1) * np.clip((r - b - 70) / 50, 0, 1) * (yy > 1380) * (xx > 700) * (xx < 1080)).astype(np.float32)
fox = cv2.GaussianBlur(fox, (0, 0), 3 * S)
NF = 14
fx0 = rng.uniform(150, 930, NF); fy0 = rng.uniform(1100, 1750, NF); fph = rng.uniform(0, 2 * np.pi, NF); fk = rng.integers(1, 3, NF)
def fireflies(fr, t):
    for i in range(NF):
        x = fx0[i] + 40 * np.sin(2 * np.pi * fk[i] * t / T + fph[i]); y = fy0[i] + 25 * np.cos(2 * np.pi * t / T + 2 * fph[i])
        a = max(0.0, np.sin(2 * np.pi * 2 * t / T + fph[i])) ** 2
        X, Y, R = x * S, y * S, int(14 * S)
        x0, x1, y0, y1 = max(int(X) - R, 0), min(int(X) + R, W), max(int(Y) - R, 0), min(int(Y) + R, H)
        g_ = np.exp(-((Xp[y0:y1, x0:x1] - X) ** 2 + (Yp[y0:y1, x0:x1] - Y) ** 2) / (2 * (3 * S) ** 2)) * a
        fr[y0:y1, x0:x1] += g_[..., None] * np.array([90, 210, 255], np.float32)
    return fr
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS; p = 0.5 + 0.5 * np.sin(2 * np.pi * 2 * t / T)
    gain = 1 + 0.10 * (fl[0](t) * lamp[0] + fl[1](t) * lamp[1]) + 0.06 * p * fox
    fr = B * gain[..., None] + (end * (0.15 + 0.25 * p))[..., None] * np.array([90, 190, 255], np.float32)
    fr = fireflies(fr, t)
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print("saved", out)
