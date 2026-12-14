"""TSURU loop builder: layered seamless loop from a push-in clip (walker away from camera + dancing cranes).
plate   = temporal median of all frames warped (ground homography) into the reference frame -> static, no flakes
samurai = cut from each frame, scale-locked (fitted height) with feet anchored; Ls-frame gait loop (seam S..S+Ls)
cranes  = frames warped into the reference frame, mask = difference from plate; ping-pong over Ls+1 frames
unit    = 2*Ls frames. Snow is added afterwards by tsuru_snow.py.
Usage: python3 -I tsuru_loop.py CLIP.mp4 WORKDIR OUT_UNIT.mp4 S Ls C0
"""
import sys, subprocess, numpy as np, cv2
V, WD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
S, LS, C0 = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
W, H = 1920, 1080
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); n = len(F)
Hh = np.load(WD + '/Hs.npy')                      # half-res frame j -> frame 0
Sc = np.diag([2., 2., 1.]); Hf = np.array([Sc @ h @ np.linalg.inv(Sc) for h in Hh])
REF = S
toref = [np.linalg.inv(Hf[REF]) @ Hf[j] for j in range(n)]

def samurai_mask(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    m = (g < 95).astype(np.uint8); m[:220] = 0; m[:, :760] = 0; m[:, 1160:] = 0
    k, lab, st, _ = cv2.connectedComponentsWithStats(m)
    j = 1 + int(np.argmax(st[1:, 4]))
    return (lab == j).astype(np.uint8), st[j]

# ---------- plate: median of warped frames, samurai and cranes excluded
CR = (1360, 360, 1760, 660)                       # crane rect in ref coords (x0,y0,x1,y1)
acc = []
for j in range(0, n, 4):
    w = cv2.warpPerspective(F[j], toref[j], (W, H)).astype(np.float32)
    valid = cv2.warpPerspective(np.full((H, W), 255, np.uint8), toref[j], (W, H)) > 250
    sm, _ = samurai_mask(F[j])
    sm = cv2.dilate(sm, np.ones((25, 25), np.uint8))
    smw = cv2.warpPerspective(sm * 255, toref[j], (W, H)) > 0
    bad = ~valid | smw
    w[bad] = np.nan; acc.append(w)
acc = np.array(acc)
plate = np.nanmedian(acc, axis=0)
miss = np.isnan(plate).any(-1)
plate = np.nan_to_num(plate, nan=0).clip(0, 255).astype(np.uint8)
plate = cv2.inpaint(plate, miss.astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA)
cx0, cy0, cx1, cy1 = CR
cv2.imwrite(WD + '/plate.jpg', plate, [cv2.IMWRITE_JPEG_QUALITY, 95])
P = plate.astype(np.float32)

# ---------- samurai track over the loop segment: fit height and feet position
NM = 8
seg = list(range(S, S + LS + NM))
hs, fb, fx = [], [], []
for j in seg:
    _, st = samurai_mask(F[j]); x, y, w_, h_, _ = st
    hs.append(h_); fb.append(y + h_); fx.append(x + w_ / 2)
t = np.arange(len(seg))
ph = np.polyfit(t, hs, 2); pb = np.polyfit(t, fb, 2); px = np.polyfit(t, fx, 1)
H0 = np.polyval(ph, 0); B0 = np.polyval(pb, 0); X0 = np.polyval(px, 0)
# feet anchor in ref coords = his frame-S position
def samurai_layer(j, k):
    img = F[j].astype(np.float32)
    s = H0 / np.polyval(ph, k); fy = np.polyval(pb, k); fxx = np.polyval(px, k)
    M = np.array([[s, 0, X0 - s * fxx], [0, s, B0 - s * fy]], np.float32)
    m, _ = samurai_mask(F[j])
    a = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.5)
    # broad shadow ratio below the feet (smoothed hard so footprints don't travel)
    g = cv2.cvtColor(F[j], cv2.COLOR_BGR2GRAY).astype(np.float32)
    ref = cv2.GaussianBlur(g, (0, 0), 60 / s) + 1          # all sizes in output pixels / s -> same shadow shape at every scale
    y0 = int(fy - 8 / s); hw = 90 / s
    band = np.zeros_like(g); band[y0:, int(fxx - hw):int(fxx + hw)] = 1
    band = cv2.GaussianBlur(band, (0, 0), 25 / s)
    rr = np.clip(cv2.GaussianBlur(g, (0, 0), 22 / s) / ref, 0.55, 1.0)
    r = 1 - band * (1 - rr)
    img_w = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LANCZOS4)
    a_w = cv2.warpAffine(a, M, (W, H))[..., None]
    r_w = cv2.warpAffine(r, M, (W, H), borderValue=1.0)[..., None]
    return img_w, a_w, r_w

# ---------- crane layer
RA = np.zeros((H, W), np.float32); RA[cy0 + 30:cy1 - 30, cx0 + 30:cx1 - 30] = 1
RA = cv2.GaussianBlur(RA, (0, 0), 14)[..., None]
def crane_layer(j):
    w = cv2.warpPerspective(F[j], toref[j], (W, H), flags=cv2.INTER_LANCZOS4)
    r = w[cy0:cy1, cx0:cx1]; w[cy0:cy1, cx0:cx1] = cv2.medianBlur(r, 3)   # drop the clip's own flakes (ping-pong would reverse them)
    return w.astype(np.float32), RA

N = 2 * LS
crane_seq = list(range(C0, C0 + LS + 1)) + list(range(C0 + LS - 1, C0, -1))   # ping-pong, length 2*LS
assert len(crane_seq) == N
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0)
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
warpf = lambda img, fl, t: cv2.remap(img, gx + t * fl[..., 0], gy + t * fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def sam_parts(k):
    sw, sa, sr = samurai_layer(S + k, k); return sa * sw + (1 - sa) * P, sa, sr   # figure over clean plate, alpha, shadow ratio
RCORR = samurai_layer(S, 0)[2] - samurai_layer(S + LS, LS)[2]   # shadow drift over the loop, spread evenly -> no jump at the seam
SAM = []
for k in range(LS):
    if k < NM:   # morph the figure tail (k+LS) into the head (k); shadow ratio cross-fades (broad, no ghost)
        A, aA, rA = sam_parts(k + LS); B, aB, rB = sam_parts(k)
        a8, b8 = A.clip(0, 255).astype(np.uint8), B.clip(0, 255).astype(np.uint8)
        ga, gb = cv2.cvtColor(a8, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b8, cv2.COLOR_BGR2GRAY)
        fab = dis.calc(ga, gb, None); fba = dis.calc(gb, ga, None)
        x = (k + 1) / (NM + 1); w = x * x * (3 - 2 * x)
        kk = float(np.clip((w - 0.4) / 0.2, 0, 1))
        M = (1 - kk) * warpf(A, fba, w) + kk * warpf(B, fab, 1 - w)
        am = ((1 - kk) * warpf(aA[..., 0], fba, w) + kk * warpf(aB[..., 0], fab, 1 - w))[..., None]
        r = rB
        box = np.maximum(aA[..., 0], aB[..., 0]); box = cv2.GaussianBlur(cv2.dilate(box, np.ones((41, 41), np.uint8)), (0, 0), 8)[..., None]
        M = box * M + (1 - box) * P; am = box * am   # resample only around the figure (no texture shimmer on the plate)
    else:
        M, am, r = sam_parts(k)
    r = r + (k / LS) * RCORR
    SAM.append((M + (1 - am) * P * (r - 1)).astype(np.float32))
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for i in range(N):
    o = SAM[i % LS]
    cw, ca = crane_layer(crane_seq[i]); o = ca * cw + (1 - ca) * o
    enc.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
print('unit frames', N, 'samurai H0', round(H0, 1), 'feet', round(X0), round(B0))
