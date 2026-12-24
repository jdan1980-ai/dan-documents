"""Gentle falling snow over a loop unit, perfectly periodic (each flake wraps a whole number of times per unit).
Usage: python3 -I tsuru_snow.py UNIT.mp4 OUT_UNIT.mp4"""
import sys, subprocess, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); N = len(F)
rng = np.random.default_rng(11)
L = []   # count, y wraps per unit, radius, alpha, blur  (far -> near)
for cnt, wr, rad, al, bl in ((420, 1, 1.3, 150, 0.6), (220, 2, 2.2, 190, 0.9), (60, 3, 3.6, 170, 1.6)):
    L.append(dict(x=rng.uniform(0, W, cnt), y=rng.uniform(0, H + 40, cnt), wr=wr, rad=rad, al=al, bl=bl,
                  sw=rng.uniform(6, 22, cnt) * rad, ph=rng.uniform(0, 2 * np.pi, cnt), sk=rng.integers(1, 3, cnt)))
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in range(N):
    t = i / N
    o = F[i].astype(np.float32)
    for l in L:
        a = np.zeros((H, W), np.float32)
        y = (l['y'] + t * l['wr'] * (H + 40)) % (H + 40) - 20
        x = l['x'] + l['sw'] * np.sin(2 * np.pi * l['sk'] * t + l['ph'])
        for xx, yy in zip(x, y):
            cv2.circle(a, (int(xx * 4), int(yy * 4)), max(1, int(l['rad'] * 4)), 1.0, -1, cv2.LINE_AA, 2)
        a = cv2.GaussianBlur(a, (0, 0), l['bl']) * (l['al'] / 255.)
        a = np.clip(a, 0, 1)[..., None]
        o = o * (1 - a) + 250 * a
    enc.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('snow unit frames', N)
