"""MUSASHI 3 h: 8 stills x 30 s, slow push-in/out, candle flicker, 3 s dissolves, seamless 240 s loop. No video model.
usage: cyc.py look | seg K [title|end]"""
import sys,subprocess,numpy as np,cv2
A='/home/user/dan-documents/stillwave/assets/';D=A+'musashi-frames/';W,H,FPS,HOLD,XF=1920,1080,24,30,3
# file, candle (x,y) and glow radius in source px, focus of the push, brightness, saturation, cool, zoom direction
S=[(A+'musashi-waterfall-source.jpg',(1787,890),330,(1290,300),1.06,1.0,0,1),
   (D+'outside.jpg',(987,720),150,(1000,640),1.10,.85,.03,1),
   (D+'side.jpg',(406,890),300,(900,300),.80,.72,.07,-1),
   (D+'swords.jpg',(1740,450),330,(760,640),.92,.95,.02,1),
   (D+'back.jpg',(463,860),300,(1010,420),.74,.62,.09,1),
   (D+'brush.jpg',(1517,240),380,(1060,600),.63,.92,.03,-1),
   (D+'left.jpg',(1778,905),300,(1440,420),.74,.62,.09,1),
   (D+'wide.jpg',(1388,995),190,(1180,640),.66,.58,.10,-1)]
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
    return cv2.warpAffine(i*(1+.05*fl*d),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
e=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def title():
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    L=Image.new('L',(W,H));d=ImageDraw.Draw(L);cx=385;f=ImageFont.truetype('YujiBoku-Regular.ttf',250)
    for n,ch in enumerate('武蔵'):
        b=d.textbbox((0,0),ch,font=f);d.text((cx-(b[0]+b[2])/2,150+n*235-b[1]),ch,font=f,fill=255)
    def tx(s,z,y,sp):
        f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',z);w=[d.textlength(c,font=f) for c in s];x=cx-(sum(w)+sp*(len(s)-1))/2
        for c,v in zip(s,w): d.text((x,y),c,font=f,fill=255);x+=v+sp
    tx('MUSASHI',92,650,12);d.line((cx-200,780,cx-20,780),fill=255,width=2);d.line((cx+20,780,cx+200,780),fill=255,width=2);d.ellipse((cx-7,773,cx+7,787),outline=255,width=2);tx('SAMURAI MEDITATION MUSIC',33,806,3)
    s=np.asarray(L.filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
    return (np.asarray(L).astype(np.float32)/255)[...,None],np.clip(s*1.3,0,.7)[...,None]
def frame(k,i,mode):
    t=i/FPS;f=shot(k,t)
    if t>HOLD-XF: 
        a=e((t-HOLD+XF)/XF);f=f*(1-a) if mode=='end' and 0 else f*(1-a)+shot(k+1,t-HOLD)*a
    if mode=='title':
        a=e((t-2.5)/3.5)*e((17-t)/4)
        if a>0: m,s=TT;f=f*(1-s*a);f=f*(1-m*a)+np.float32([232,240,245])*m*a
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
