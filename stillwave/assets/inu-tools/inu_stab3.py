import sys,subprocess,numpy as np,cv2
V,trk=sys.argv[1],sys.argv[2]
W,H=1920,1080
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3);n=len(fr)
T=np.load(trk);cxs,tops,bots=T['cxs'],T['tops'],T['bots'];h=bots-tops
def mats(s,e):
    href=h[s:e+1].max();VX,VY=960.0,float(__import__('os').environ.get('VY','320'))
    out=[]
    for i in range(s,e+1):
        k=href/h[i]
        out.append(np.array([[k,0,VX-k*VX],[0,k,VY-k*VY]],np.float32))
    return out,1.0
if __name__=='__main__':
    best=[]
    small=lambda f:cv2.resize(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),(240,135),interpolation=cv2.INTER_AREA).astype(np.float32)
    for s in range(0,130,6):
      for e in range(s+96,n,4):
        Ms,z=mats(s,e)
        if z>1.15: continue
        a=small(cv2.warpAffine(fr[s],Ms[0],(W,H),flags=cv2.INTER_LINEAR));b=small(cv2.warpAffine(fr[e],Ms[-1],(W,H)))
        best.append((float(np.abs(a-b).mean()),s,e,round(z,3)))
    best.sort();print(best[:10])
