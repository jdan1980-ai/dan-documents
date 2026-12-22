#!/usr/bin/env python3
"""SARU parallax test: original still + clean plate (subjects removed). The subject mask is the difference
of the two, so no cut-out tool is needed. A slow breathing push-in moves the foreground more than the far
valley; all subjects and the ground they touch share one scale, so nobody slides. Steam and snow as in
saru-animate.py. Seamless loop, no video model.
Usage: python3 -I saru-parallax.py ORIGINAL.jpg PLATE.jpg OUT.mp4 [seconds=16] [width=1920] [alpha.png]
"""
import sys, subprocess
import numpy as np, cv2
from scipy import ndimage
orig, plate, out = sys.argv[1:4]
T = float(sys.argv[4]) if len(sys.argv) > 4 else 16.0
W = int(sys.argv[5]) if len(sys.argv) > 5 else 1920
FPS = 24; N = int(round(T * FPS)); H = W * 9 // 16 // 2 * 2
load = lambda p: cv2.resize(cv2.imread(p), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
O, P = load(orig), load(plate)
S = W / 1000.0
rng = np.random.default_rng(7)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S

# subject alpha from |original - plate|
d = cv2.GaussianBlur(np.abs(O - P).max(axis=2), (0, 0), 1.2)
m = cv2.morphologyEx((d > 16).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
lab, n = ndimage.label(m)
size = ndimage.sum(m, lab, range(1, n + 1))
m = ndimage.binary_fill_holes(np.isin(lab, 1 + np.nonzero(size > 2500 * (W / 1920) ** 2)[0])).astype(np.uint8)
A = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.3)
if len(sys.argv) > 6:
    cv2.imwrite(sys.argv[6], (A * 255).astype(np.uint8))

# the plate has big concentric rings where the monkeys were: soften them vertically (they are flat arcs)
def ellipse(cx_, cy_, rx, ry):        # soft ellipse, coordinates on a 1000-wide preview
    return np.clip(1.6 - 1.6 * np.sqrt(((xx - cx_) / rx) ** 2 + ((yy - cy_) / ry) ** 2), 0, 1).astype(np.float32)
R = ellipse(425, 470, 150, 62)[..., None]
P = P * (1 - R) + cv2.GaussianBlur(P, (0, 0), sigmaX=2 * S, sigmaY=9 * S) * R

# living water: small rings travel out from each monkey's waterline plus a faint overall swell
WATER = np.zeros((H, W), np.float32)
cv2.fillPoly(WATER, [(np.array([(0, 412), (190, 394), (350, 382), (500, 379), (600, 388), (690, 402), (740, 418),
                                (680, 448), (640, 478), (560, 486), (515, 505), (495, 535), (505, 563), (0, 563)]) * S).astype(np.int32)], 1.0)
SAMURAI = A * (xx > 625)                                 # never wobble the samurai
WATER = cv2.GaussianBlur(WATER, (0, 0), 5 * S)
RINGS = []
for mx, my in ((355, 478), (458, 447), (545, 505)):      # monkeys: centre x, waterline y
    dx, dy = xx - mx, (yy - my) * 3.2
    r = np.sqrt(dx * dx + dy * dy)
    RINGS.append((r, np.exp(-r / 70) * np.clip((r - 30) / 20, 0, 1), dy / (r + 1e-3)))
BODY = np.zeros((H, W), np.float32)                      # monkey bodies above water must not wobble
for mx, my in ((355, 478), (458, 447), (545, 505)):
    BODY = np.maximum(BODY, ((np.abs(xx - mx) < 55) & (yy < my)).astype(np.float32))
def water(fr, a, k):
    p = k[1] / T
    off = 0.35 * np.sin(2 * np.pi * (yy / 9 + xx / 140 - 6 * p)) + 0.25 * np.sin(2 * np.pi * (yy / 15 - xx / 90 - 4 * p))
    for r, fall, direction in RINGS:
        off = off + 2.4 * fall * direction * np.sin(2 * np.pi * (r / 24 - 9 * p))
    w_ = warp(WATER, near, k[0]) * (1 - warp(BODY, near, k[0]) * np.clip(a * 2, 0, 1))
    w_ = w_ * (1 - np.clip(warp(cv2.dilate(SAMURAI, np.ones((15, 15), np.uint8)), near, k[0]), 0, 1))
    off = (off * w_ * S).astype(np.float32)
    return cv2.remap(fr, X.astype(np.float32), (Y + off).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# depth: how much each pixel grows at the top of the push-in
NEAR, FAR = 0.045, 0.008
def smooth(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
amp = np.maximum(FAR + (NEAR - FAR) * smooth(320, 430, yy), FAR + 0.014 * smooth(200, 460, np.abs(xx - 500)))
cx, cy = 500 * S, 330 * S
X, Y = xx * S, yy * S
def warp(img, a, k):
    s = 1 + a * k
    return cv2.remap(img, (cx + (X - cx) / s).astype(np.float32), (cy + (Y - cy) / s).astype(np.float32),
                     cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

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

STEAM_RGB = np.array([222, 220, 216], np.float32)
SNOW_RGB = np.array([248, 246, 244], np.float32)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                        '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
near = np.full((H, W), NEAR, np.float32)
for i in range(N):
    t = i / FPS
    k = 0.5 - 0.5 * np.cos(2 * np.pi * t / T)
    st = steam(t)[..., None]
    fr = warp(P, amp, k) * (1 - st) + STEAM_RGB * st
    a = warp(A, near, k)[..., None]
    a = np.clip(a, 0, 1)
    fg = warp(O, near, k) * (1 - 0.3 * st) + STEAM_RGB * 0.3 * st
    fr = fr * (1 - a) + fg * a
    fr = water(fr, a[..., 0], (k, t))
    sn = snow(t)[..., None]
    fr = fr * (1 - sn) + SNOW_RGB * sn
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('saved', out, N, 'frames')
