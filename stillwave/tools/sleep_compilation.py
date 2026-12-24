#!/usr/bin/env python3
"""8-hour sleep compilation from the Musicful bank: the 74 tracks that passed the 2026-11 technical check,
each gain-matched to -15.5 LUFS, themes interleaved, 4 s equal-power crossfades; the second pass is reshuffled.
Streams track by track (low memory). Usage: python3 -I sleep_compilation.py BANK_DIR OUT_DIR [hours=8]
BANK_DIR = the music-bank folder of branch claude/music-bank-2026-11. Output: SLEEP_8h_partN.mp3 (1 h each)."""
import sys, os, subprocess, random, re
import numpy as np
BANK, OUT = sys.argv[1], sys.argv[2]
HOURS = float(sys.argv[3]) if len(sys.argv) > 3 else 8.0
SR, XF, TARGET = 44100, 4.0, -15.5
BAD = {1635864, 1635836, 1635837, 1635843, 1635807, 1635790, 1635793, 1635797, 1635776, 1635777, 1635781,
       1635784, 1635785, 1635816, 1635817, 1635822, 1635823, 1635767, 1635771, 1635870, 1635871, 1635874}
themes = {d: sorted(f'{BANK}/{d}/{f}' for f in os.listdir(f'{BANK}/{d}') if f.endswith('.mp3') and int(f[:-4]) not in BAD)
          for d in sorted(os.listdir(BANK)) if os.path.isdir(f'{BANK}/{d}')}

def order(seed):
    r = random.Random(seed); pool = {k: r.sample(v, len(v)) for k, v in themes.items() if v}; out = []; last = None
    while any(pool.values()):
        ks = [k for k in pool if pool[k] and k != last] or [k for k in pool if pool[k]]
        top = max(len(pool[k]) for k in ks); k = r.choice([k for k in ks if len(pool[k]) >= top - 1])
        out.append(pool[k].pop()); last = k
    return out

def load(p):
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', 'highpass=f=70', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2)
    loud = np.nonzero(np.abs(a).max(1) > 0.003)[0]                      # trim silent head and tail
    return a[loud[0]:loud[-1] + 1] * 10 ** ((TARGET - lufs) / 20)

os.makedirs(OUT, exist_ok=True)
total = int(HOURS * 3600 * SR); n = int(XF * SR)
up = np.sin(np.linspace(0, np.pi / 2, n, dtype=np.float32))[:, None]; down = up[::-1]
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-',
                        '-af', f'alimiter=limit=0.89:level=false,afade=t=in:d=8,afade=t=out:st={HOURS * 3600 - 20}:d=20',
                        '-c:a', 'libmp3lame', '-b:a', '192k', '-f', 'segment', '-segment_time', '3600', '-reset_timestamps', '1',
                        '-segment_start_number', '1', f'{OUT}/SLEEP_8h_part%d.mp3'], stdin=subprocess.PIPE)
written, tail, seed, playlist = 0, None, 1, []
def put(x):
    global written
    x = x[:total - written]; enc.stdin.write(np.ascontiguousarray(x, np.float32).tobytes()); written += len(x)
while written < total:
    for p in order(seed):
        a = load(p)
        playlist.append((written / SR, os.path.relpath(p, BANK)))
        if tail is not None:
            a = a.copy(); a[:n] = a[:n] * up + tail * down
        put(a[:-n]); tail = a[-n:]
        if written >= total: break
    seed += 1; print('pass done, hours', round(written / SR / 3600, 2), flush=True)
enc.stdin.close(); enc.wait()
open(f'{OUT}/playlist.txt', 'w').write(''.join(f'{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d} {f}\n' for t, f in playlist))
print('tracks in pool', sum(map(len, themes.values())), 'plays', len(playlist))
