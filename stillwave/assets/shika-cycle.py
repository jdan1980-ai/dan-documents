#!/usr/bin/env python3
"""SHIKA story cycle (16:9): the saru-cycle.py method on the picked storyboard stills: brightened and upscaled
here, low mist, falling snow, slow push-in, soft dissolves, seamless loop. No video model.
Usage: python3 -I shika-cycle.py ASSETS_DIR OUT.mp4 [hold_seconds=20] [width=1920]
"""
import sys, os, subprocess
import numpy as np, cv2
D, out = sys.argv[1], sys.argv[2]
HOLD = float(sys.argv[3]) if len(sys.argv) > 3 else 20.0
W = int(sys.argv[4]) if len(sys.argv) > 4 else 1920
FPS, XF, ZOOM = 24, 2.0, 0.035                  # dissolve seconds, push-in amount per shot
H = W * 9 // 16 // 2 * 2; S = W / 1000.0        # layouts measured on a 1000 x 562 preview

# file, push-in focus (x, y), steam: x0, x1, top (fully faded), peak, bottom (fades out by), strength
# frame number in the storyboard, push-in focus (x, y), mist strength (close-ups get less)
PICK = [(1, (480, 330), .18), (3, (560, 300), .08), (4, (620, 300), .22), (5, (660, 250), .20), (6, (700, 320), .24),
        (7, (660, 250), .14), (9, (540, 240), .04), (10, (620, 340), .24), (12, (640, 300), .20), (14, (520, 330), .20),
        (16, (500, 360), .22), (17, (540, 340), .18), (20, (500, 320), .18), (21, (500, 420), .10)]
SHOTS = [(f'shika-{n:02d}.jpg', f, (0, 1000, 170, 350, 470, k)) for n, f, k in PICK]
K = len(SHOTS); T = K * HOLD; N = int(round(T * FPS))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S

def mask(x0, x1, top, peak, bot, k):
    v = np.clip((yy - top) / (peak - top), 0, 1) ** 1.5 * np.clip((bot - yy) / max(1, bot - peak), 0, 1)
    h = np.clip((xx - x0) / 80, 0, 1) if x0 > 0 else 1.0
    h = h * (np.clip((x1 - xx) / 80, 0, 1) if x1 < 1000 else 1.0)
    return (v * h * k).astype(np.float32)
def grade(path):
    """1376 px storyboard frame -> delivery size, lifted shadows, a little less blue."""
    f = cv2.resize(cv2.imread(path), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    f = np.clip(f * 1.25 - cv2.GaussianBlur(f, (0, 0), 1.2) * 0.25, 0, 255)       # mild unsharp mask
    g = 0.70 if path.endswith('-21.jpg') else 0.80
    f = 255 * (f / 255) ** g
    return np.clip(f * np.array([0.96, 1.0, 1.035], np.float32), 0, 255).astype(np.float32)   # BGR
IMG = [grade(os.path.join(D, f)) for f, _, _ in SHOTS]
MSK = [mask(*m) for _, _, m in SHOTS]

def tile_noise(n, cutoff, seed):
    r = np.random.default_rng(seed)
    f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2
    z = np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * np.exp(-f / (2 * cutoff ** 2))))
    return ((z - z.min()) / (z.max() - z.min())).astype(np.float32)
def periodic_tex(n, cutoff, seed, tw, th):
    z = cv2.resize(np.tile(tile_noise(n, cutoff, seed), (3, 3)), (tw * 3, th * 3), interpolation=cv2.INTER_CUBIC)
    return np.ascontiguousarray(z[th:2 * th, tw:2 * tw])
TA = periodic_tex(512, 0.012, 1, W * 2, H * 3 // 2)
TB = periodic_tex(512, 0.03, 2, W, H)
RA, RB = max(1, round(T / 16)), max(2, round(T / 8))     # whole tile wraps per cycle (~same speed as SARU v1)
def shift(tex, dx, dy):
    return cv2.warpAffine(tex, np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def steam(p):
    a = shift(TA, 0, p * RA * TA.shape[0]); b = shift(TB, -p * (RB // 2) * TB.shape[1], p * RB * TB.shape[0])
    return np.clip((0.65 * a + 0.35 * b - 0.42) / 0.4, 0, 1)

rng = np.random.default_rng(7); LAY = []
for cnt, wr, rad, al, bl in ((300, 1, 0.7, 0.55, 0.4), (140, 2, 1.1, 0.7, 0.7), (35, 3, 1.9, 0.6, 1.4)):
    LAY.append(dict(x=rng.uniform(0, 1000, cnt), y=rng.uniform(0, 600, cnt), wr=max(1, round(wr * T / 16)), rad=rad, al=al, bl=bl,
                    sw=rng.uniform(4, 12, cnt) * rad, ph=rng.uniform(0, 2 * np.pi, cnt), sk=rng.integers(1, 3, cnt) * max(1, round(T / 16))))
def snow(p):
    acc = np.zeros((H, W), np.float32)
    for l in LAY:
        a = np.zeros((H, W), np.float32)
        y = (l['y'] + p * l['wr'] * 600) % 600 - 19
        x = (l['x'] + l['sw'] * np.sin(2 * np.pi * l['sk'] * p + l['ph'])) % 1000
        for xi, yi in zip(x * S, y * S):
            cv2.circle(a, (int(xi * 4), int(yi * 4)), max(1, int(l['rad'] * S * 4)), 1.0, -1, cv2.LINE_AA, 2)
        acc = np.maximum(acc, np.clip(cv2.GaussianBlur(a, (0, 0), l['bl'] * S) * l['al'], 0, 1))
    return acc

STEAM_RGB = np.array([222, 220, 216], np.float32); SNOW_RGB = np.array([248, 246, 244], np.float32)
def shot(k, t, st):
    """Shot k at cycle time t: steam in image space, then the slow push-in about its focus point."""
    k %= K; f = IMG[k]; m = (MSK[k] * st)[..., None]
    fr = f * (1 - m) + STEAM_RGB * m
    u = ((t - k * HOLD + XF / 2) % T) / (HOLD + XF)          # 0..1 over the shot's visible span
    s = 1 + ZOOM * u; fx, fy = SHOTS[k][1][0] * S, SHOTS[k][1][1] * S
    M = np.float32([[s, 0, fx * (1 - s)], [0, s, fy * (1 - s)]])
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-x264-params', 'keyint=240:ipratio=1.1',
                        '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in range(N):
    t = (i / FPS + XF / 2) % T; p = t / T; st = steam(p)   # start just after the 6->1 dissolve: file begins and ends on a clean shot 1
    k = int(t // HOLD); u = t - k * HOLD
    if u < XF / 2:   fr = cv2.addWeighted(shot(k - 1, t, st), 1 - smooth((u + XF / 2) / XF), shot(k, t, st), smooth((u + XF / 2) / XF), 0)
    elif u > HOLD - XF / 2:
        w = smooth((u - HOLD + XF / 2) / XF); fr = cv2.addWeighted(shot(k, t, st), 1 - w, shot(k + 1, t, st), w, 0)
    else:            fr = shot(k, t, st)
    sn = snow(p)[..., None]
    fr = fr * (1 - sn) + SNOW_RGB * sn
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    if i % 480 == 0: print('frame', i, '/', N, flush=True)
enc.stdin.close(); enc.wait(); print('saved', out, N, 'frames,', T, 's')
