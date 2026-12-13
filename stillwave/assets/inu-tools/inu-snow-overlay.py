#!/usr/bin/env python3
"""INU — blizzard overlay on a looped walking clip (input = loop unit; overlay period must be a whole number of units): a blizzard over the snowfield, perfectly seamless.
Three layers of snow streaks (far / mid / near) blow left to right and wrap exactly once per loop,
a tileable drift of ground snow scrolls along the field, a faint haze breathes. Figures stay still.
Usage: python3 inu-animate.py STILL.jpg OUT.mp4 [seconds=60] [loop=10]
"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

still, out = sys.argv[1], sys.argv[2]
DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 60
T = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
W, H, FPS = 1920, 1080, 24
N = int(T * FPS)
rng = np.random.default_rng(5)

_raw = subprocess.run(["ffmpeg","-v","error","-stream_loop","-1","-i",still,"-frames:v",str(N),"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,check=True).stdout
VID = np.frombuffer(_raw, np.uint8).reshape(-1, 1080, 1920, 3); assert len(VID) == N, len(VID)
src = Image.fromarray(VID[0])
sw = round(src.width * H / src.height)
base = np.asarray(src.resize((sw, H), Image.LANCZOS), np.float32)
x0 = (sw - W) // 2
base = base[:, x0:x0 + W].copy()

# --- snow layers: each flake wraps an integer number of times per loop -> exact loop
PAD = 200
WW, HH = W + 2 * PAD, H + 2 * PAD
LAYERS = [  # count, wraps in x per loop, wraps in y per loop, length px, width px, alpha, blur
    (900, 2, 1, 9, 1.2, 190, 0.0),
    (420, 4, 3, 22, 2.0, 200, 0.7),
    (90, 7, 5, 48, 3.2, 170, 1.8),
]
flakes = [(rng.uniform(0, WW, c), rng.uniform(0, HH, c), rng.uniform(0.75, 1.0, c), L) for (c, *_) , L in zip(LAYERS, LAYERS)]

# --- ground drift: tileable noise scrolled along the field (bottom part of the frame)
def tile_noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    f = np.fft.fft2(r.standard_normal((h, w)))
    ky = np.fft.fftfreq(h)[:, None]; kx = np.fft.fftfreq(w)[None, :]
    f *= np.exp(-((kx * w / scale) ** 2 + (ky * h / (scale * 0.35)) ** 2))
    n = np.real(np.fft.ifft2(f)); return (n - n.min()) / (n.max() - n.min())
DRIFT = tile_noise(H, W, 5, 3)                       # tiles exactly in x
yy = np.linspace(0, 1, H)[:, None]
DRIFT_MASK = np.clip((yy - 0.28) / 0.25, 0, 1) * 0.07  # only on the field, stronger near the camera

def frame(n):
    t = n / N
    f = VID[n].astype(np.float32)
    shift = int(round(t * W)) % W                    # one full wrap per loop
    d = np.roll(DRIFT, shift, axis=1)
    f += (np.clip(d - 0.45, 0, 1) * 2 * DRIFT_MASK * 255)[..., None]   # white wisps of drifting snow, never grey
    img = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert("RGBA")
    for (count, kx, ky, L, lw, al, blur), (fx, fy, fa, _) in zip(LAYERS, flakes):
        lay = Image.new("RGBA", (W, H), (255, 255, 255, 0)); dr = ImageDraw.Draw(lay)
        x = (fx + t * kx * WW) % WW - PAD; y = (fy + t * ky * HH) % HH - PAD
        dx, dy = kx * WW, ky * HH; nrm = np.hypot(dx, dy); ux, uy = dx / nrm * L, dy / nrm * L
        for xi, yi, ai in zip(x, y, fa):
            dr.line((xi, yi, xi + ux, yi + uy), fill=(255, 255, 255, int(al * ai)), width=max(1, int(round(lw))))
        if blur: lay = lay.filter(ImageFilter.GaussianBlur(blur))
        img.alpha_composite(lay)
    return np.asarray(img.convert("RGB"))

unit = out.rsplit(".", 1)[0] + "-unit.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
                        "-g", str(N), "-keyint_min", str(N), "-sc_threshold", "0", unit], stdin=subprocess.PIPE)
for n in range(N):
    enc.stdin.write(frame(n).tobytes())
enc.stdin.close(); enc.wait()
reps = int(np.ceil(DUR / T))
lst = out + ".txt"; open(lst, "w").write("".join(f"file '{unit}'\n" for _ in range(reps)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-t", str(DUR),
                "-movflags", "+faststart", out], check=True)
print("saved", out, "unit", unit)
