"""FUKURO Short, 1080x1920, 30 fps. The pictures stay still; the mist drifts, the lantern light flickers and then goes out."""
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
_s=open('mist2.py').read();exec(_s[_s.index("def tile2"):_s.index("VAR=")])            # the same curling fog as in the long video
A='/home/user/dan-documents/stillwave/assets/fukuro-short/';W,H,FPS,XF=1080,1920,30,.9
G='../fonts/fontsource-eb-garamond-5.3.1/package/files/eb-garamond-latin-600-normal.woff'
# file, length, focus x,y (source px), zoom from,to, brightness, lamp (x,y,rx,ry), near shapes kept clear of mist, caption lines
S=[('eyes',4.0,(565,960),1.10,1.20,1.34,None,[[(180,1050),(290,780),(420,670),(700,660),(860,770),(960,980),(1030,1200),(1125,1250),(1125,2000),(330,2000),(210,1700),(200,1300)]],[(.0,['An owl followed him','all night.'])]),
('path',4.2,(640,1260),1.22,1.30,1.36,(773,1378,34,46),[[(600,1000),(655,1000),(700,1100),(750,1230),(740,1280),(806,1320),(806,1420),(740,1420),(740,1330),(690,1300),(690,1490),(650,1530),(585,1510),(555,1480),(555,1300),(500,1400),(465,1350),(520,1260),(505,1230),(550,1090),(600,1050)],[(190,0),(385,0),(375,1130),(480,1370),(0,1400),(140,1100)],[(880,0),(1000,0),(1060,1000),(1110,1180),(830,1240),(900,1050)]],[(.3,['He had one lantern.'])]),
('lantern-out',6.8,(620,1260),1.18,1.26,1.36,(425,1385,66,96),[[(605,0),(905,0),(930,900),(1060,1250),(1060,1440),(880,1600),(800,1680),(460,1620),(500,1480),(340,1500),(340,1260),(390,1240),(530,1190),(600,900)]],[(.3,['Then it went out.']),(3.4,['He didn’t light it again.'])]),
('flight',4.2,(700,1040),1.34,1.26,1.40,None,[[(405,900),(440,835),(520,870),(640,985),(700,1035),(770,950),(930,775),(1035,850),(1005,930),(860,1095),(800,1130),(908,1168),(880,1245),(700,1230),(560,1160),(555,1080),(600,1055),(480,985)],[(940,0),(1125,0),(1125,1550),(820,1520),(940,1250)]],[(.3,['So the owl came down.'])]),
('together',5.0,(735,1230),1.30,1.38,1.42,None,[[(630,960),(690,930),(730,950),(725,1020),(780,1090),(795,1290),(870,1400),(870,1500),(540,1520),(445,1480),(480,1290),(520,1230),(500,1190),(600,1070),(635,1040)],[(805,970),(850,935),(900,970),(945,1100),(945,1190),(965,1160),(910,1230),(930,1260),(910,1380),(910,1300),(995,1300),(990,1410),(910,1410),(820,1390),(820,1250),(790,1160),(830,1120)],[(1000,0),(1125,0),(1125,1290),(920,1240),(1000,1050)]],[(.3,['They sat there','until morning.'])]),
('feather',6.6,(725,1060),1.16,1.30,1.22,None,[[(665,900),(740,830),(815,880),(830,960),(850,1030),(1045,1110),(1040,1160),(900,1240),(965,1420),(860,1560),(880,1850),(600,1900),(600,1560),(485,1480),(565,1400),(565,1220),(405,1170),(415,1110),(640,1020)]],[(.3,['The owl left one feather.'])])]
S=[tuple(x) for x in S];T0=np.cumsum([0]+[s[1] for s in S]);DUR=float(T0[-1]);e=lambda v:(lambda x:x*x*(3-2*x))(min(1,max(0,v)))
q=4;QY,QX=np.mgrid[0:H//q,0:W//q].astype(np.float32);QX=QX*q+1.5;QY=QY*q+1.5;up=lambda a:cv2.resize(np.asarray(a,np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
def fogS(T):                                     # the long video's fog, on a tall frame and a little quicker
    w=1024/240*1.7;x,y=QX*.50,QY*.72;bx=smp(NB,x*.8+T*w,y*.7-T*w)-.5;by=smp(NB,x*.8-T*w+400,y*.7+T*w+300)-.5
    return smp(NA,x+T*w*2+bx*190,y+by*150)*.62+smp(NC,x*1.25+T*w*3+bx*260+500,y*1.2-T*w+by*210)*.38
def load(k):
    n,L,f,z0,z1,g,lp,pol,_=S[k];o=cv2.imread(A+n+'.jpg').astype(np.float32);h,w=o.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    M=np.zeros((h,w),np.uint8)
    for p in pol: cv2.fillPoly(M,[np.int32(p)],255,cv2.LINE_AA)
    M=cv2.GaussianBlur(M,(0,0),7).astype(np.float32)/255;lum=cv2.GaussianBlur(o.mean(2),(0,0),16);lo,hi=np.percentile(lum,(30,92));mk=(.25+.75*np.clip((lum-lo)/(hi-lo),0,1))*(1-M)
    i=o*g;amb=cv2.GaussianBlur(cv2.resize(i,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),30);gl=None
    if lp:
        x,y,rx,ry=lp;r=rx*4.2;warm=cv2.GaussianBlur(np.clip((o[...,2]-o[...,0]*1.05)/40,0,1),(0,0),5);d2=(xx-x)**2+(yy-y)**2
        gl=((.25+.75*warm)*np.exp(-d2/(2*r*r)),np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)*1.1),np.exp(-d2/(2*(r*.6)**2)))
    return dict(i=i,mk=mk.astype(np.float32),amb=amb,gl=gl)
C={}
def pic(k,t):
    if k not in C: C[k]=load(k)
    c=C[k];n,L,f,z0,z1,g,lp,_,_=S[k];u=(t+XF)/(L+XF);s=(z0+(z1-z0)*u)*W/1125;T=T0[k]+t;sh,sw=c['i'].shape[:2]
    tx=min(0,max(W*.5-f[0]*s,W-sw*s));ty=min(0,max(H*.56-f[1]*s,H-sh*s));M=np.float32([[s,0,tx],[0,s,ty]])
    w=lambda a:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR if a.ndim==2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);o=w(c['i'])
    a=np.clip((fogS(T+20)-.42)/.26,0,1);a=up(a*a*(3-2*a)*np.clip(1.2-abs(QY/H-.50)*1.5,0,1))*w(c['mk'])*(.55 if n=='eyes' else .92);a=a[...,None]
    l=up(c['amb'][...,0]) if 0 else cv2.warpAffine(cv2.resize(c['amb'],(sw,sh)),M,(W,H),borderMode=cv2.BORDER_REFLECT);gm=l.mean(2,keepdims=True);o=o*(1-a)+((l*.35+gm*.65)*np.float32([1.1,1,.9])*1.25+np.float32([50,46,39]))*a
    if c['gl']:
        gg,co,ha=[w(x.astype(np.float32))[...,None] for x in c['gl']];q_=2*np.pi*T;fl=.42*np.sin(q_*.72)+.30*np.sin(q_*1.65+2)+.20*np.sin(q_*3.4)+.28*np.sin(q_*.25+1)
        dim=e((t-.9)/2.6) if n=='lantern-out' else 0
        o=o*(1+gg*(.24*fl*(1-dim)-.62*dim))+(ha*np.float32([5,15,30])*(.6+.5*fl)+co*np.float32([8,28,50])*(.25+.55*fl))*(1-dim)
        if dim: y_=o.mean(2,keepdims=True);o=o+(y_*np.float32([1.10,1.0,.92])-o)*gg*.65*dim                                # the paper turns cold once the flame is gone
    y=QY[:,:1]/H;return o*up(np.repeat(1-.42*np.clip((.46-y)/.26,0,1),W//q,1))[...,None]                       # calmer top for the words
def words(rows,size=78,y0=392,step=98,jp=None):
    L=Image.new('L',(W,H));d=ImageDraw.Draw(L);f=ImageFont.truetype(G,size)
    for n,t in enumerate(rows): d.text((W/2-d.textlength(t,font=f)/2,y0+n*step),t,font=f,fill=255)
    if jp: f=ImageFont.truetype('YujiBoku-Regular.ttf',190);d.text((W/2-95,jp),'梟',font=f,fill=255)
    s=np.clip(np.asarray(L.filter(ImageFilter.GaussianBlur(20))).astype(np.float32)/255*1.7,0,.72)[...,None];return (np.asarray(L).astype(np.float32)/255)[...,None],s
def lay(f,w,a,col=(238,246,250)):
    if a<=0: return f
    f=f*(1-w[1]*a);return f*(1-w[0]*a)+np.float32(col)*w[0]*a
X={}
def frame(i):
    t=i/FPS;k=min(max(0,int(np.searchsorted(T0,t+1e-6,side='right'))-1),len(S)-1);u=t-T0[k];L=S[k][1];last=k==len(S)-1;f=pic(k,u)
    if not last and u>L-XF: a=e((u-L+XF)/XF);f=f*(1-a)+pic(k+1,u-L)*a
    cap=S[k][8]
    for n,(at,rows) in enumerate(cap):
        if (k,n) not in X: X[k,n]=words(rows)
        out=(cap[n+1][0]-.1) if n+1<len(cap) else L-.2
        f=lay(f,X[k,n],(1. if k==0 and u<1.5 else e((u-at)/.8))*(1. if last else e((out-u)/.8)))
    if last:
        if 'e' not in X: X['e']=words(['2 hours of FUKURO on the channel'],46,520)
        f=lay(f,X['e'],e((u-2.4)/1.2),(205,222,232))
    return np.clip(f+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='look':
        r=[cv2.resize(frame(int(x*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in(0,6.2,9.6,13.4,17,21.6,29.5)];cv2.imwrite('shlook.png',np.hstack(r))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);N=round(DUR*FPS);cv2.setNumThreads(1);p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 17 -threads 1 -x264-params keyint=60:open-gop=0:aq-mode=3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 sh/p{a}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(N*a//b,N*(a+1)//b): p.stdin.write(frame(i).tobytes())
        p.stdin.close();sys.exit(p.wait())
