"""Static-camera loop: whole frame, seam pair (A0 -> B0) found by tsuru search; the NM frames before B0 are morphed
from the matching tail frames (DIS flow both ways, switch in the middle 20% -> no double exposure), then sharpened back.
Usage: python3 -I tsuru_loop_static.py CLIP.mp4 OUT.mp4 B0 A0 NM      (unit = A0-B0 frames, starts at B0-NM)"""
import sys, subprocess, numpy as np, cv2
V, OUT, B0, A0, NM = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
W, H = 1920, 1080
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
SM = [tuple(map(int, x.split(':'))) for x in sys.argv[6:]]   # optional P0:P1 windows: re-interpolate (generator re-render glitch)
_dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
_gx, _gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
for p0, p1 in SM:
    a, b = F[p0].astype(np.float32), F[p1].astype(np.float32)
    ga, gb = cv2.cvtColor(F[p0], cv2.COLOR_BGR2GRAY), cv2.cvtColor(F[p1], cv2.COLOR_BGR2GRAY)
    fab = _dis.calc(ga, gb, None); fba = _dis.calc(gb, ga, None)
    for t in range(p0 + 1, p1):
        w = (t - p0) / (p1 - p0)
        wa = cv2.remap(a, _gx + w * fba[..., 0], _gy + w * fba[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        wb = cv2.remap(b, _gx + (1 - w) * fab[..., 0], _gy + (1 - w) * fab[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        F[t] = np.clip((1 - w) * wa + w * wb, 0, 255).astype(np.uint8)
L = A0 - B0; start = B0 - NM
# flow-compensated temporal smoothing (1-2-1) over the used range: kills the generator's per-frame detail shimmer
if True:
    G = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in F]
    lo, hi = max(1, start), min(len(F) - 2, start + L + NM)
    out = {}
    for t in range(lo, hi + 1):
        acc = 2 * F[t].astype(np.float32)
        for nb in (t - 1, t + 1):
            fl = _dis.calc(G[t], G[nb], None)
            acc += cv2.remap(F[nb].astype(np.float32), _gx + fl[..., 0], _gy + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        out[t] = np.clip(acc / 4, 0, 255).astype(np.uint8)
    for t, v in out.items(): F[t] = v
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0)
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
warp = lambda img, fl, t: cv2.remap(img, gx + t * fl[..., 0], gy + t * fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
lap = lambda x: cv2.Laplacian(cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), cv2.CV_32F).var()
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for u in range(L):
    if u < NM:
        A = F[start + u + L].astype(np.float32); B = F[start + u].astype(np.float32)
        ga = cv2.cvtColor(F[start + u + L], cv2.COLOR_BGR2GRAY); gb = cv2.cvtColor(F[start + u], cv2.COLOR_BGR2GRAY)
        fab = dis.calc(ga, gb, None); fba = dis.calc(gb, ga, None)
        x = (u + 1) / (NM + 1); w = x * x * (3 - 2 * x)
        k = float(np.clip((w - 0.4) / 0.2, 0, 1))
        o = (1 - k) * warp(A, fba, w) + k * warp(B, fab, 1 - w)
        g0 = 0.5 * (lap(A) + lap(B)); g1 = lap(o)
        amt = float(np.clip(np.sqrt(g0 / max(g1, 1e-3)) - 1, 0, 1.5)) * 1.3
        o = o + amt * (o - cv2.GaussianBlur(o, (0, 0), 1.2))
    else:
        o = F[start + u].astype(np.float32)
    enc.stdin.write(np.clip(o, 0, 255).round().astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('unit frames', L, 'sec', round(L / 24, 3))
