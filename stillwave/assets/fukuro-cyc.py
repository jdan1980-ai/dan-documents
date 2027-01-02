"""FUKURO 2 h: 8 stills x 30 s, slow push-in/out, lantern flicker, drifting mist, 3 s dissolves, seamless 240 s loop. No video model.
usage: cyc.py look | seg K [title|end]"""
import sys,subprocess,numpy as np,cv2
A='/home/user/dan-documents/stillwave/assets/';D=A+'fukuro-frames/';W,H,FPS,HOLD,XF=1920,1080,24,30,3
# file, candle (x,y) and glow radius in source px, focus of the push, brightness, saturation, cool, zoom direction
S=[(D+'1-main.jpg',(830,1050),270,(970,290),1.16,1.0,0,1),
   (D+'2-path.jpg',(1487,755),240,(1330,560),1.14,1.0,0,1),
   (D+'3-branch.jpg',(-9999,0),100,(1190,300),1.12,1.0,0,-1),
   (D+'4-lantern-out.jpg',(877,1010),130,(1000,600),1.12,1.0,0,1),
   (D+'5-flight.jpg',(-9999,0),100,(1170,560),1.16,1.0,0,1),
   (D+'7-eyes.jpg',(1066,505),14,(1250,480),1.06,1.0,0,1),
   (D+'6-together.jpg',(-9999,0),100,(1350,450),1.20,1.0,0,-1),
   (D+'8-feather.jpg',(-9999,0),100,(1230,530),1.06,1.0,0,1)]
MIST=(.10,.13,.10,.12,.14,.0,.20,.16)            # strength of the drifting mist for each shot
_r=np.random.default_rng(7)
def _tile(w=960,h=270):                          # smooth noise that wraps horizontally
    a=np.zeros((h,w),np.float32)
    for n,g in((4,1),(8,.6),(16,.35)):
        k=_r.random((n//2+2,n)).astype(np.float32);k=np.hstack([k,k[:,:1]])
        X=np.linspace(0,n,w,endpoint=False,dtype=np.float32);Y=np.linspace(0,n//2+1,h,dtype=np.float32);X,Y=np.meshgrid(X,Y)
        x0=X.astype(int);y0=np.minimum(Y.astype(int),n//2);u=X-x0;v=Y-y0;u=u*u*(3-2*u);v=v*v*(3-2*v)
        a+=g*((k[y0,x0]*(1-u)+k[y0,x0+1]*u)*(1-v)+(k[y0+1,x0]*(1-u)+k[y0+1,x0+1]*u)*v)
    a-=a.min();return a/a.max()
T1,T2=_tile(),_tile();_y=np.linspace(0,1,270,dtype=np.float32)[:,None];BAND=np.exp(-((_y-.55)/.28)**2)
def mist(f,a,T):                                 # two layers drift by whole tiles per 240 s loop, so the loop closes
    if a<=0: return f
    def lay(t,sp):
        s=(T/240*sp*960)%960;i=int(s);u=s-i;r=np.roll(t,-i,1);return r*(1-u)+np.roll(r,-1,1)*u
    m=np.clip(lay(T1,2)*lay(T2,-1)*2.2-.35,0,1)*BAND
    m=cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*a
    return f+(np.float32([150,138,122])-f*.6)*m
def load(k):
    f,c,r,p,b,s,cool,z=S[k];i=cv2.imread(f).astype(np.float32);h,w=i.shape[:2];w2=int(round(h*16/9));x0=max(0,(w-w2)//2);i=i[:,x0:x0+min(w,w2)]
    g=i.mean(2,keepdims=True);i=(g+(i-g)*s)
    yy,xx=np.mgrid[0:i.shape[0],0:i.shape[1]].astype(np.float32);d=np.exp(-(((xx-(c[0]-x0))**2+(yy-c[1])**2)/(2*r*r)))[...,None]
    n=255*(i/255)**(1.0+.12*(b<.9))*b*np.float32([1+cool,1,1-cool])            # night: darker, cooler
    keep=255*(i/255)*min(1.0,b+.22)*np.float32([.97,1,1.02])                      # candlelight stays warm
    i=n*(1-d)+keep*d
    return np.clip(i,0,255).astype(np.float32),d.astype(np.float32),(p[0]-x0,p[1]),z
C={}
def shot(k,t):      # t: seconds since the start of this shot's hold, may be negative while it fades in
    k%=8
    if k not in C: C[k]=load(k)
    i,d,p,z=C[k];u=(t+XF)/(HOLD+XF);u=u if z>0 else 1-u;b=W/i.shape[1]*1.004;s=b*(1+.045*u);T=k*HOLD+t
    q=2*np.pi*T/240;fl=.5*np.sin(q*83+1)+.3*np.sin(q*137+2)+.2*np.sin(q*211)       # periodic over the loop
    cx,cy=p;M=np.float32([[s,0,cx*b-cx*s],[0,s,cy*b-cy*s]])
    # keep the frame inside the picture
    M[0,2]=min(0,max(M[0,2],W-i.shape[1]*s));M[1,2]=min(0,max(M[1,2],H-i.shape[0]*s))
    return mist(cv2.warpAffine(i*(1+.07*fl*d),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),MIST[k],T)
e=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def title():
    o=cv2.imread('ov.png',cv2.IMREAD_UNCHANGED).astype(np.float32);a=o[...,3:]/255;return o[...,:3]*a,a
def frame(k,i,mode):
    t=i/FPS;f=shot(k,t)
    if t>HOLD-XF: 
        a=e((t-HOLD+XF)/XF);f=f*(1-a) if mode=='end' and 0 else f*(1-a)+shot(k+1,t-HOLD)*a
    if mode=='title':
        a=e((t-2.5)/3.5)*e((17-t)/4)
        if a>0: f=f*(1-TT[1]*a)+TT[0]*a
    if mode=='end': f=shot(k,t)*e((HOLD-1-t)/9)
    return np.clip(f+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='look':
        TT=title();r=[frame(0,8*24,'title')]+[frame(k,14*24,'') for k in range(8)]
        r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in r];cv2.imwrite('look.png',np.vstack([np.hstack(r[j:j+3]) for j in(0,3,6)]))
        print([round(float(x.mean())) for x in r])
    else:
        k=int(sys.argv[2]);mode=sys.argv[3] if len(sys.argv)>3 else '';TT=title() if mode=='title' else None
        p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 25 -threads 1 -x264-params keyint=720:min-keyint=720:scenecut=0:open-gop=0:aq-mode=3:bframes=3 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -video_track_timescale 12288 v/s{k}{mode}.mp4'.split(),stdin=subprocess.PIPE)
        cv2.setNumThreads(1)
        for i in range(HOLD*FPS): p.stdin.write(frame(k,i,mode).tobytes())
        p.stdin.close();sys.exit(p.wait())
