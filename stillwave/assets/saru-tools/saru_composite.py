# Composite loop: monkeys+water (lower-left) from clip1 (calm monkeys), everything else from clip2 (no breath).
import sys,subprocess,numpy as np,cv2
c1f,c2f,out,L,i1,i2,X=sys.argv[1],sys.argv[2],sys.argv[3],*map(int,sys.argv[4:8])
N=L+X
POP,S2=127,12   # Flow segment pop between frames 127 and 128 in both clips: dissolve-splice it out
def load(f):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(-1,1080,1920,3)
    A=a[POP+1-S2:POP+1].astype(np.float32);B=a[POP+1:POP+1+S2].astype(np.float32)
    w=((np.arange(S2)+1)/(S2+1))[:,None,None,None];w=w*w*(3-2*w)
    mid=np.clip(A*(1-w)+B*w+0.5,0,255).astype(np.uint8)
    return np.concatenate([a[:POP+1-S2],mid,a[POP+1+S2:]])
a1=load(c1f)[i1:i1+N];a2=load(c2f)[i2:i2+N];assert len(a1)==N and len(a2)==N,(len(a1),len(a2))
# mask = 1 where clip1 is used: lower-left box (monkeys + water), feathered
m=np.zeros((1080,1920),np.float32)
pts=np.array([[0,700],[560,660],[1000,640],[1255,640],[1255,1080],[0,1080]],np.int32)
cv2.fillPoly(m,[pts],1.0)
m=cv2.GaussianBlur(m,(0,0),28)[...,None]
cv2.imwrite(out+'.mask.png',(m[...,0]*255).astype(np.uint8))
def comp(k): return a1[k].astype(np.float32)*m+a2[k].astype(np.float32)*(1-m)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for k in range(L):
    f=comp(k+X)
    if k>=L-X:
        w=(k-(L-X)+1)/X; w=w*w*(3-2*w)
        f=f*(1-w)+comp(k-L+X)*w
    enc.stdin.write(np.clip(f+0.5,0,255).astype(np.uint8).tobytes())
enc.stdin.close();enc.wait()
