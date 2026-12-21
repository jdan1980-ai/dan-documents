#!/usr/bin/env python3
"""SARU (16:9) — animate the still in code, no video model: zero jitter, mathematically seamless loop.
Motions: steam rising off the onsen water (two layers of tileable noise scrolled upward, a whole number of
tiles per loop, masked to the band just above the water); gentle falling snow at three depths (each flake
crosses the frame a whole number of times per loop). Monkeys, samurai, rocks and trees never move.
Usage: python3 -I saru-animate.py SRC.jpg OUT.mp4 [seconds=16] [width=1920]
"""
import sys, subprocess
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
T = float(sys.argv[3]) if len(sys.argv) > 3 else 16.0
W = int(sys.argv[4]) if len(sys.argv) > 4 else 1920
FPS = 24; N = int(round(T * FPS)); H = W * 9 // 16 // 2 * 2
B = cv2.resize(cv2.imread(src), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
S = W / 1000.0                                  # layout measured on a 1000-wide preview
rng = np.random.default_rng(7)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S

def tile_noise(n, cutoff, seed):
    """Periodic (tileable) smooth noise n x n in 0..1, built in the Fourier domain."""
    r = np.random.default_rng(seed)
    f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2
    spec = np.fft.fft2(r.standard_normal((n, n))) * np.exp(-f / (2 * cutoff ** 2))
    z = np.real(np.fft.ifft2(spec)); z = (z - z.min()) / (z.max() - z.min())
    return z.astype(np.float32)

# steam mask: strongest just above the water line (y~370), fading up to y~150, thin over the water;
# horizontally over the pool, fading out before the samurai's body (x>~640)
vert = np.clip((yy - 150) / 200, 0, 1) ** 1.5 * np.clip((470 - yy) / 100, 0, 1)
horiz = np.clip((660 - xx) / 120, 0, 1)
MASK = (vert * horiz).astype(np.float32)
def periodic_tex(n, cutoff, seed, tw, th):
    """Tileable noise resized to a tw x th tile that is still exactly periodic."""
    z = np.tile(tile_noise(n, cutoff, seed), (3, 3))
    z = cv2.resize(z, (tw * 3, th * 3), interpolation=cv2.INTER_CUBIC)
    return np.ascontiguousarray(z[th:2 * th, tw:2 * tw])
TA = periodic_tex(512, 0.012, 1, W * 2, H * 3 // 2)   # big slow billows, wider than tall
TB = periodic_tex(512, 0.03, 2, W, H)                 # finer wisps
def shift(tex, dx, dy):   # sub-pixel translate with wrap-around, cropped to the frame
    M = np.float32([[1, 0, -dx], [0, 1, -dy]])
    return cv2.warpAffine(tex, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def steam(t):
    p = t / T
    a = shift(TA, 0, p * TA.shape[0])                                                       # 1 tile up per loop
    b = shift(TB, -p * TB.shape[1], 2 * p * TB.shape[0])                                    # 2 tiles up, 1 sideways
    d = np.clip((0.65 * a + 0.35 * b - 0.42) / 0.4, 0, 1)
    return d * MASK * 0.38

# snow: count, vertical wraps per loop, radius px@1000w, alpha, blur  (far -> near)
LAY = []
for cnt, wr, rad, al, bl in ((300, 1, 0.7, 0.55, 0.4), (140, 2, 1.1, 0.7, 0.7), (35, 3, 1.9, 0.6, 1.4)):
    LAY.append(dict(x=rng.uniform(0, 1000, cnt), y=rng.uniform(0, 600, cnt), wr=wr, rad=rad, al=al, bl=bl,
                    sw=rng.uniform(4, 12, cnt) * rad, ph=rng.uniform(0, 2 * np.pi, cnt), sk=rng.integers(1, 3, cnt)))
def snow(t):
    p = t / T; acc = np.zeros((H, W), np.float32)
    for l in LAY:
        a = np.zeros((H, W), np.float32)
        y = (l['y'] + p * l['wr'] * 600) % 600 - 19
        x = (l['x'] + l['sw'] * np.sin(2 * np.pi * l['sk'] * p + l['ph'])) % 1000
        for xi, yi in zip(x * S, y * S):
            cv2.circle(a, (int(xi * 4), int(yi * 4)), max(1, int(l['rad'] * S * 4)), 1.0, -1, cv2.LINE_AA, 2)
        a = cv2.GaussianBlur(a, (0, 0), l['bl'] * S) * l['al']
        acc = np.maximum(acc, np.clip(a, 0, 1))
    return acc

STEAM_RGB = np.array([222, 220, 216], np.float32)   # BGR, cold grey-white
SNOW_RGB = np.array([248, 246, 244], np.float32)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                        '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-x264-params', f'keyint={N}:ipratio=1.1', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS
    s = steam(t)[..., None]
    fr = B * (1 - s) + STEAM_RGB * s
    sn = snow(t)[..., None]
    fr = fr * (1 - sn) + SNOW_RGB * sn
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('saved', out, N, 'frames')
