"""Loop QA: per-region seam check on a loop unit (played twice). Flags any region whose seam step
is far above its own normal frame step, plus 'ghost' frames (local contrast drop = double exposure)."""
import sys,subprocess,numpy as np,cv2
src=sys.argv[1];NM=int(sys.argv[2]) if len(sys.argv)>2 else 8;W,H=1920,1080   # NM = morph frames at the start of the unit
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32);n=len(f)
seq=np.concatenate([f,f[:3]])
R={'samurai':(200,1040,1300,1720),'cranes':(500,880,600,1300),'ground_ring':(960,1080,1400,1900),'sky':(0,250,0,1920)}
ok=True
for k,(y0,y1,x0,x1) in R.items():
    s=np.array([np.abs(seq[i+1,y0:y1,x0:x1]-seq[i,y0:y1,x0:x1]).mean() for i in range(n+1)])
    med=np.median(s[:n]);seam=s[n-1];worst=s[:n].max()
    flag=seam>1.5*med+0.3 or worst>2.2*med+0.5
    ok&=not flag
    print(f'{k:12s} median {med:5.2f}  seam {seam:5.2f}  worst {worst:5.2f} @ {int(s[:n].argmax())}  {"FLAG" if flag else "ok"}')
# ghost check: sharpness (Laplacian var) per frame in each subject
for k in ('samurai','cranes'):
    y0,y1,x0,x1=R[k];sh=np.array([cv2.Laplacian(x[y0:y1,x0:x1],cv2.CV_32F).var() for x in f])
    lo=sh[:NM].min()/np.percentile(sh[NM:],10);flag=lo<0.9;ok&=not flag   # seam frames vs the softest real frames
    print(f'{k:12s} seam sharpness vs real frames {lo:.2f}  {"FLAG ghost/blur" if flag else "ok"}')
print('RESULT', 'PASS' if ok else 'FAIL')
