#!/usr/bin/env python3
"""UMA (vertical 9:16 still) — code loop for the Short: the fog drifts slowly, the sunrise glow breathes,
the horse's breath steams from its nostrils every few seconds, a few motes float in the light.
Nothing is warped, so the samurai and the horse never move.
Usage: python3 uma-animate.py SRC.jpg OUT.mp4 [seconds=24]
"""
import sys, subprocess
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
T = float(sys.argv[3]) if len(sys.argv) > 3 else 24.0
FPS = 24; N = int(T * FPS); W, H = 1080, 1920
B = cv2.resize(cv2.imread(src), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
Yp, Xp = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(5)
def gauss(cx, cy, sx, sy=None):
    sy = sy or sx; return np.exp(-((Xp - cx) ** 2 / (2 * sx * sx) + (Yp - cy) ** 2 / (2 * sy * sy)))
# fog mask: bright, low-detail areas (not the dark figures, not the near ground)
lum = cv2.cvtColor(B.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
fogm = np.clip((lum - 140) / 50, 0, 1) * np.clip((1650 - Yp) / 300, 0, 1)
fogm = cv2.GaussianBlur(cv2.erode(fogm, np.ones((41, 41), np.uint8)), (0, 0), 25)
# periodic (tileable) noise, shifted one full period over T -> seamless loop
def pnoise(h, w, beta, seed):
    r = np.random.default_rng(seed)
    fy = np.fft.fftfreq(h)[:, None]; fx = np.fft.fftfreq(w)[None, :]
    f = np.sqrt(fy ** 2 + fx ** 2); f[0, 0] = 1
    spec = (r.normal(size=(h, w)) + 1j * r.normal(size=(h, w))) / f ** beta; spec[0, 0] = 0
    n = np.real(np.fft.ifft2(spec)); return (n - n.mean()) / n.std()
NZ = pnoise(96, 54, 1.6, 2)        # coarse fog structure (rows, cols)
FOG = np.array([232, 236, 240], np.float32)
# breath steam: puffs from the nostrils, drifting forward-down and fading
NOSE = (378, 1175); PUFF_P = 4.0
def steam(t):
    acc = np.zeros((H, W), np.float32)
    for k in (0, 1):
        u = ((t - k * PUFF_P) % PUFF_P) / PUFF_P if k == 0 else (((t + PUFF_P / 2) % PUFF_P) / PUFF_P)
        if k == 1: continue
        a = np.sin(np.pi * min(u / 0.6, 1.0)) if u < 0.6 else 0.0
        if a <= 0: continue
        cx = NOSE[0] - 30 * u; cy = NOSE[1] + 70 * u; r = 25 + 90 * u
        acc += a * gauss(cx, cy, r, r * 0.8)
    return acc
SUN = gauss(1000, 1250, 260, 360)
NM = 10; mx0 = rng.uniform(650, 1060, NM); my0 = rng.uniform(900, 1500, NM); mph = rng.uniform(0, 2 * np.pi, NM)
def motes(fr, t):
    for i in range(NM):
        x = mx0[i] + 25 * np.sin(2 * np.pi * t / T + mph[i]); y = my0[i] - 40 * np.sin(2 * np.pi * t / T + 2 * mph[i])
        a = max(0.0, np.sin(2 * np.pi * 2 * t / T + mph[i])) ** 2
        x0, x1, y0, y1 = int(x) - 10, int(x) + 10, int(y) - 10, int(y) + 10
        g = np.exp(-((Xp[y0:y1, x0:x1] - x) ** 2 + (Yp[y0:y1, x0:x1] - y) ** 2) / (2 * 2.2 ** 2)) * a
        fr[y0:y1, x0:x1] += g[..., None] * np.array([150, 200, 245], np.float32) * 0.6
    return fr
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS
    sh = int(round(NZ.shape[1] * t / T))
    n = cv2.resize(np.roll(NZ, sh, axis=1), (W, H), interpolation=cv2.INTER_CUBIC)
    fa = np.clip(0.10 * n, -0.12, 0.12) * fogm          # fog thickens / thins in drifting patches
    fr = B * (1 - fa[..., None]) + FOG * fa[..., None] if True else B
    fr = fr * (1 + 0.05 * np.sin(2 * np.pi * 2 * t / T) * SUN[..., None])
    s = np.clip(steam(t) * 0.38, 0, 0.45)[..., None]
    fr = fr * (1 - s) + s * FOG
    fr = motes(fr, t)
    ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print("saved", out)
