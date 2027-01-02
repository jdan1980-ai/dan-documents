import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/user/dan-documents/stillwave/assets/musashi-short/';W,H,FPS,XF=1080,1920,30,.9
G='../fonts/fontsource-eb-garamond-5.3.1/package/files/eb-garamond-latin-600-normal.woff'
# file, length s, candle, glow r, focus, brightness, saturation, cool, direction, lines
S=[('side',5.2,(186,1515),190,(560,1060),.80,.66,.07,1,['He fought more than','sixty duels.']),
   ('left',4.6,(1038,1455),190,(800,1080),.74,.58,.09,1,['He never lost one.']),
   ('back',6.4,(260,1365),190,(570,1150),.78,.56,.09,-1,['Then he put down his swords','and moved into a cave.']),
   ('brush',7.0,(960,965),260,(560,1180),.74,.85,.04,1,['He picked up a brush.','His advice was about water.']),
   ('wide',8.8,(790,1550),170,(570,1250),.70,.52,.10,-1,None)]
T0=np.cumsum([0]+[s[1] for s in S]);DUR=float(T0[-1]);e=lambda v:(lambda x:x*x*(3-2*x))(min(1,max(0,v)))
def load(k):
    n,L,c,r,p,b,s,cool,z,tx=S[k];b=b*(1.12 if n=='brush' else 1.34);i=cv2.imread(A+n+'.jpg').astype(np.float32)
    g=i.mean(2,keepdims=True);i=g+(i-g)*s;yy,xx=np.mgrid[0:i.shape[0],0:i.shape[1]].astype(np.float32)
    d=np.exp(-((xx-c[0])**2+(yy-c[1])**2)/(2*r*r))[...,None];y=yy[...,None]/i.shape[0]
    top=1-.36*np.clip((.52-y)/.34,0,1)                                  # calmer, darker top for the words
    o=255*(i/255)**1.06*b*top*np.float32([1+cool,1,1-cool]);k2=255*(i/255)*min(1,b+.2)*np.float32([.97,1,1.02]);o=np.clip(o*(1-d)+k2*d,0,255)
    ink=None
    if n=='brush':
        import ink as K
        gl=K.glyph('水',520);h,w=gl.shape;M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([(377,1130),(559,1130),(552,1288),(362,1288)]))
        m=cv2.GaussianBlur(cv2.warpPerspective(gl,M,(i.shape[1],i.shape[0]),flags=cv2.INTER_AREA),(0,0),.8);q=cv2.GaussianBlur(np.random.default_rng(3).standard_normal(m.shape).astype(np.float32),(0,0),1.4);m=np.clip(m*(1+.1*q/q.std()),0,1)*.94
        ink=(m*np.clip((cv2.imread(A+n+'.jpg').mean(2)-95)/50,0,1))[...,None].astype(np.float32)
    return o.astype(np.float32),d.astype(np.float32),ink
C={}
def pic(k,t):
    if k not in C: C[k]=load(k)
    o,d,ink=C[k];L=S[k][1];u=(t+XF)/(L+XF);u=u if S[k][8]>0 else 1-u;b=W/o.shape[1]*1.003;s=b*(1+.055*u);cx,cy=S[k][4];q=T0[k]+t
    fl=.5*np.sin(2.2*q+1)+.3*np.sin(3.6*q+2)+.2*np.sin(5.5*q);f=o*(1+.06*fl*d)
    if ink is not None: a=ink*e((t-1.7)/2.0);f=f*(1-a)+np.float32([20,18,18])*a
    M=np.float32([[s,0,min(0,max(cx*b-cx*s,W-o.shape[1]*s))],[0,s,min(0,max(cy*b-cy*s,H-o.shape[0]*s))]])
    return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def words(k):
    L=Image.new('L',(W,H));d=ImageDraw.Draw(L)
    def row(t,y,f): d.text((W/2-d.textlength(t,font=f)/2,y),t,font=f,fill=255)
    if S[k][9]:
        f=ImageFont.truetype(G,74)
        for n,t in enumerate(S[k][9]): row(t,400+n*96,f)
    else:
        f=ImageFont.truetype('YujiBoku-Regular.ttf',128);row('心を水になす',130,f);row('make your mind like water',300,ImageFont.truetype(G,66))
    s=np.clip(np.asarray(L.filter(ImageFilter.GaussianBlur(20))).astype(np.float32)/255*1.7,0,.72)[...,None];return (np.asarray(L).astype(np.float32)/255)[...,None],s
def end():
    L=Image.new('L',(W,H));d=ImageDraw.Draw(L);f=ImageFont.truetype(G,46);t='3 hours of MUSASHI on the channel';d.text((W/2-d.textlength(t,font=f)/2,392),t,font=f,fill=255)
    s=np.clip(np.asarray(L.filter(ImageFilter.GaussianBlur(16))).astype(np.float32)/255*1.6,0,.7)[...,None];return (np.asarray(L).astype(np.float32)/255)[...,None],s
X={}
def lay(f,w,a,col=(238,246,250)):
    if a<=0: return f
    f=f*(1-w[1]*a);return f*(1-w[0]*a)+np.float32(col)*w[0]*a
def frame(i):
    t=i/FPS;k=max(0,int(np.searchsorted(T0,t+1e-6))-1);k=min(k,4);u=t-T0[k];L=S[k][1];f=pic(k,u)
    if k<4 and u>L-XF: a=e((u-L+XF)/XF);f=f*(1-a)+pic(k+1,u-L)*a
    if k not in X: X[k]=words(k)
    a=1.0 if (k==0 and u<L-1.4) else e((u-.35)/.9)                      # words are there from the very first frame
    a*=e((L-.25-u)/.9) if k<4 else 1;f=lay(f,X[k],a)
    if k==4:
        if 'e' not in X: X['e']=end()
        f=lay(f,X['e'],e((u-3.6)/1.2),(205,222,232))
    f*=1 if t<DUR-.7 else 1-.0*t
    return np.clip(f+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='look':
        r=[cv2.resize(frame(int(x*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in(0,7.4,13,17.6,21.5,25.5,30.5)];cv2.imwrite('shlook.png',np.hstack(r[:7]))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);N=round(DUR*FPS);p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 17 -threads 1 -x264-params keyint=60:open-gop=0:aq-mode=3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 sh/p{a}.mp4'.split(),stdin=subprocess.PIPE);cv2.setNumThreads(1)
        for i in range(N*a//b,N*(a+1)//b): p.stdin.write(frame(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
