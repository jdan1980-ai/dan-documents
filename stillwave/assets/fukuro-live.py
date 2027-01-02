"""FUKURO living pictures: 8 stills x 30 s as layered scenes. Depth parallax, mist between the trees, lantern light that
flickers, smoke, breathing, swaying ferns, blinking owl. Closed 240 s loop, no video model.
usage: live.py masks | look | clip K sec | seg K [title|end]"""
import sys,subprocess,numpy as np,cv2
D='/home/user/dan-documents/stillwave/assets/fukuro-frames/';W,H,FPS,HOLD,XF=1920,1080,24,30,3
SW,SH=2000,1125
TR=[(1150,0),(1630,0),(1660,400),(1850,750),(2000,900),(2000,1125)]
# poly: near layer; veg: (x,y,rx,ry,amp) swaying plants; br: (x,y,r,amp,period) breathing; eyes: (x,y,rx,ry)
S=[dict(f='1-main',gain=1.16,focus=(970,290),poly=[TR+[(750,1125),(750,960),(830,940),(880,870),(825,840),(830,795),(865,780),(865,670),(785,640),(800,612),(780,705),(752,650),(752,600),(800,450),(870,330),(885,240),(970,214),(1050,245),(1062,330),(1050,430),(1005,570),(1120,640),(1130,500),(1150,300)]],
     veg=[(700,830,170,80,5),(300,700,330,90,3),(1900,600,130,300,3)],br=[(1390,640,190,3.2,5.2),(950,470,110,2.4,3.1)],lamp=(830,1035,75,110,1.0),spill=420,mist=.62,near=.20,eyes=[(941,287,14,13),(1000,287,14,13)],blink=(9.5,21.2)),
   dict(f='2-path',gain=1.16,focus=(1330,560),poly=[[(1300,370),(1330,360),(1362,375),(1365,430),(1400,470),(1465,605),(1440,625),(1530,690),(1530,805),(1450,805),(1445,690),(1398,670),(1398,880),(1365,915),(1285,900),(1250,850),(1250,690),(1200,780),(1160,725),(1240,630),(1200,615),(1250,470),(1298,430)],[(340,0),(530,0),(540,600),(600,900),(250,930),(330,650)],[(845,0),(1065,0),(1080,480),(1190,750),(1050,800),(700,765),(810,560)]],
     veg=[(780,800,160,90,5),(1700,680,260,110,4),(1900,850,140,200,4),(420,930,120,60,3)],br=[],lamp=(1487,752,36,46,1.0),spill=300,swing=(1487,690),mist=.66,near=.24),
   dict(f='3-branch',gain=1.14,focus=(1190,300),poly=[[(1080,290),(1095,220),(1180,172),(1290,175),(1370,240),(1400,340),(1500,440),(1560,610),(1570,700),(1690,640),(1690,0),(2000,0),(2000,1125),(1700,1125),(1640,940),(1570,935),(1565,1050),(1400,1040),(1385,950),(1100,1020),(860,1125),(480,1125),(850,915),(650,832),(770,820),(920,850),(1060,800),(1165,800),(1180,740),(1105,560),(1112,430)]],
     veg=[(700,120,420,170,5),(880,520,200,160,5),(1550,180,170,170,4),(250,480,300,60,2.5)],br=[(1300,560,190,3.5,3.1)],lamp=None,mist=.70,near=.10,eyes=[(1141,316,18,18),(1234,300,26,20)],blink=(7.5,18.0)),
   dict(f='4-lantern-out',gain=1.14,focus=(1000,600),poly=[TR+[(760,1125),(760,850),(818,790),(818,752),(940,750),(1060,690),(1130,500),(1150,300)]],
     veg=[(690,830,160,80,5),(300,700,330,90,3),(1900,600,130,300,3)],br=[(1400,640,190,3.2,5.2)],lamp=(877,1008,55,70,.55),spill=170,smoke=(880,758),mist=.60,near=.20),
   dict(f='5-flight',gain=1.16,focus=(1170,560),cut=(880,120,870,620),poly=[],veg=[(300,960,330,110,4),(880,890,160,70,4),(1420,960,180,70,4)],br=[],lamp=None,mist=.74,near=.22,fly=True),
   dict(f='7-eyes',gain=1.06,focus=(1250,480),poly=[[(1000,80),(1250,45),(1500,80),(1700,230),(1830,560),(1870,780),(2000,870),(2000,1125),(770,1125),(790,900),(745,620),(790,350),(880,170)]],veg=[],br=[(1260,1000,420,5,3.1)],lamp=(1066,505,7,7,.9),spill=14,mist=.42,near=.0,eyes=[(1078,486,80,68),(1428,481,82,70)],blink=(6.5,15.0,15.9,24.5)),
   dict(f='6-together',gain=1.20,focus=(1350,450),poly=[[(1130,300),(1180,245),(1290,245),(1300,290),(1285,390),(1380,480),(1410,640),(1390,830),(1385,920),(1500,960),(1550,1125),(800,1125),(800,1060),(860,830),(930,760),(890,690),(930,600),(990,620),(1060,500),(1160,440)],[(1445,270),(1500,243),(1570,255),(1620,370),(1670,480),(1690,690),(1790,420),(1790,0),(2000,0),(2000,1125),(1550,1125),(1470,1050),(1470,830),(1412,780),(1450,750),(1450,660),(1405,635),(1440,585),(1480,570),(1440,420)]],
     veg=[(700,850,170,80,5),(250,700,300,90,3)],br=[(1230,680,190,3.2,5.2),(1560,470,110,2.4,3.1)],lamp=None,mist=.80,near=.30),
   dict(f='8-feather',gain=1.06,focus=(1230,530),poly=[[(1185,260),(1310,170),(1450,260),(1485,400),(1480,490),(1720,590),(1860,660),(1850,720),(1740,810),(1600,870),(1600,1125),(1005,1125),(1005,830),(770,790),(720,680),(840,645),(1140,505),(1140,430),(1215,390)]],
     veg=[(640,1070,160,60,5),(1800,920,160,120,4),(250,830,250,100,3)],br=[],lamp=None,mist=.80,near=.16,feather=(945,712))]
yy,xx=np.mgrid[0:SH,0:SW].astype(np.float32)
OY,OX=np.mgrid[0:H,0:W].astype(np.float32)
_r=np.random.default_rng(7)
def tile(w,h,oc):
    a=np.zeros((h,w),np.float32)
    for n,g in oc:
        m=max(2,n*h//w);k=_r.random((m+2,n)).astype(np.float32);k=np.hstack([k,k[:,:1]])
        X,Y=np.meshgrid(np.linspace(0,n,w,endpoint=False,dtype=np.float32),np.linspace(0,m,h,dtype=np.float32))
        i,j=X.astype(int),np.minimum(Y.astype(int),m);u,v=X-i,Y-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
        a+=g*((k[j,i]*(1-u)+k[j,i+1]*u)*(1-v)+(k[j+1,i]*(1-u)+k[j+1,i+1]*u)*v)
    a-=a.min();return a/a.max()
T1=tile(960,270,((5,1),(11,.6),(23,.35),(47,.18)));T2=tile(960,270,((6,1),(13,.55),(29,.35),(61,.16)))
def scroll(t,sp,T):
    s=(T/240*sp*960)%960;i=int(s);u=s-i;r=np.roll(t,-i,1);return r*(1-u)+np.roll(r,-1,1)*u
def noise1(T,p=0.):   # flame: fast, uneven, periodic over 240 s
    q=2*np.pi*T/240;return .42*np.sin(q*173+p)+.30*np.sin(q*397+2+p*3)+.20*np.sin(q*811+p*5)+.28*np.sin(q*59+1+p)
e=lambda x:(lambda v:v*v*(3-2*v))(min(1,max(0,x)))
def load(k):
    s=S[k];o=cv2.imread(D+s['f']+'.jpg');o=cv2.resize(o,(SW,SH)) if o.shape[:2]!=(SH,SW) else o
    if s.get('cut'):
        m=np.full((SH//2,SW//2),cv2.GC_BGD,np.uint8);x,y,w,h=[v//2 for v in s['cut']];m[y:y+h,x:x+w]=cv2.GC_PR_BGD
        for a in([(1105,560),(1150,505),(1260,500),(1560,620),(1540,700),(1300,690),(1130,625)],[(1290,480),(1450,300),(1600,180),(1700,230),(1620,380),(1400,560)],[(905,290),(1000,250),(1160,350),(1270,480),(1120,480),(960,350)]): cv2.fillPoly(m,[np.int32(a)//2],cv2.GC_PR_FGD)
        for a in([(1130,580),(1200,530),(1400,600),(1500,650),(1300,660)],[(1320,480),(1450,340),(1580,260),(1420,520)],[(950,290),(1120,380),(1220,460),(1000,340)]): cv2.fillPoly(m,[np.int32(a)//2],cv2.GC_FGD)
        b=np.zeros((1,65));f=b.copy();cv2.grabCut(cv2.resize(cv2.convertScaleAbs(o,alpha=1.8,beta=10),(SW//2,SH//2),interpolation=cv2.INTER_AREA),m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
        m=((m==1)|(m==3)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
        M=cv2.resize(m*255,(SW,SH),interpolation=cv2.INTER_LINEAR);M=cv2.GaussianBlur(M,(0,0),1.6).astype(np.float32)/255
    else:
        M=np.zeros((SH,SW),np.uint8)
        for a in s['poly']: cv2.fillPoly(M,[np.int32(a)],255,cv2.LINE_AA)
        M=cv2.GaussianBlur(M,(0,0),2.2).astype(np.float32)/255
    i=o.astype(np.float32)*s['gain']
    # what is behind the near layer: only a thin rim is ever uncovered
    hole=cv2.resize(cv2.dilate((M>.25).astype(np.uint8),np.ones((3,3)))*255,(SW//2,SH//2),interpolation=cv2.INTER_NEAREST);sm=cv2.resize(np.clip(i,0,255).astype(np.uint8),(SW//2,SH//2),interpolation=cv2.INTER_AREA)
    fill=cv2.GaussianBlur(cv2.inpaint(sm,hole,4,cv2.INPAINT_TELEA),(0,0),1.2);h=cv2.GaussianBlur(cv2.resize(hole,(SW,SH)).astype(np.float32)/255,(0,0),1.5)[...,None]
    bg=i*(1-h)+cv2.resize(fill,(SW,SH),interpolation=cv2.INTER_CUBIC).astype(np.float32)*h
    lum=cv2.GaussianBlur(bg.mean(2),(0,0),14);lo,hi=np.percentile(lum,(25,92));far=np.clip((lum-lo)/(hi-lo),0,1)**.8      # bright gaps between the trunks are far away
    far=(.22+.78*far)*np.clip(1.25-np.abs(yy/SH-.5)*1.5,0,1)
    va=np.zeros((SH,SW),np.float32)
    for x,y,rx,ry,a in s['veg']: va=np.maximum(va,a*np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)*1.2))
    g=None
    if s['lamp']:
        x,y,rx,ry,a=s['lamp'];warm=np.clip((i[...,2]-i[...,0]*1.05)/40,0,1);r=s['spill']
        sp=np.exp(-((xx-x)**2+(yy-y)**2)/(2*r*r));g=((.25+.75*cv2.GaussianBlur(warm,(0,0),6))*sp).astype(np.float32)
        halo=np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.62)**2)).astype(np.float32);core=np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)*1.1).astype(np.float32);g=(g,halo,core)
    return dict(s=s,i=i,bg=bg,M=M,far=far.astype(np.float32),va=va,g=g)
C={}
def lids(c,i,t):
    s=c['s']
    cl=max([e(1-abs(t-b-.16)/.16) for b in s['blink']]+[0])
    if cl<=.01: return i
    i=i.copy()
    for x,y,rx,ry in s['eyes']:
        rx2,ry2=int(rx*1.05)+1,int(ry*1.08)+1;ya,yb,xa,xb=y-ry2,y+ry2,x-rx2,x+rx2;R=i[ya:yb,xa:xb];Y,X=np.mgrid[-ry2:ry2,-rx2:rx2].astype(np.float32)
        el=np.clip((1.06-np.sqrt((X/rx)**2+(Y/ry)**2))*ry/(2+ry*.14),0,1);edge=-ry+2.45*ry*cl+(X/rx)**2*ry*.3*(1-cl)
        lid=np.clip((edge-Y)/2+.5,0,1)*el;src=c['i'][ya-2*ry2-4:yb-2*ry2-4,xa:xb] if ry>40 else np.broadcast_to(c['i'][y-3*ry:y-2*ry,x-rx:x+rx].mean((0,1)),R.shape)
        k=R[el<.02].mean(0)/np.maximum(src.mean((0,1)),1);src=src*np.clip(k,.6,1.3);sh=(.80+.16*np.clip((Y+ry)/(2*ry),0,1));line=np.exp(-((Y-edge)/(1.0+ry*.05))**2)*el*.75
        o=R*(1-lid[...,None])+src*sh[...,None]*lid[...,None];i[ya:yb,xa:xb]=o*(1-line[...,None])
    return i
def warp(img,sc,f,dx,dy,ux,uy,b):   # output -> source map: scale about the focus, shift, plus a local field given in source px
    mx=(OX-dx)/b;my=(OY-dy)/b;mx=f[0]+(mx-f[0])/sc;my=f[1]+(my-f[1])/sc
    if ux is not None: mx=mx-ux;my=my-uy
    return cv2.remap(img,np.asarray(mx,np.float32),np.asarray(my,np.float32),cv2.INTER_LINEAR if img.ndim==2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
QY,QX=np.mgrid[0:H//4,0:W//4].astype(np.float32);QY=QY*4+1.5;QX=QX*4+1.5
up=lambda a:cv2.resize(np.asarray(a,np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
def half(a): return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
def shot(k,t):
    k%=8
    if k not in C:
        C[k]=load(k)
        for q in('va',): C[k]['hva']=cv2.resize(C[k][q],(W//4,H//4),interpolation=cv2.INTER_AREA);C[k]['hfar']=half(C[k]['far'])
    c=C[k];s=c['s'];T=k*HOLD+t;u=(t+XF)/(HOLD+XF);b=W/SW*1.03;f=s['focus'];q=2*np.pi*T
    px=np.sin(2*np.pi*u*.5-.8);ox=-(SW*b-W)/2;oy=-(SH*b-H)/2       # slow sideways camera move
    fly=s.get('fly')
    # far layer: plants sway
    a=c['hva'];ux=up(a*(.7*np.sin(q/4.8+QX/170+QY/90)+.45*np.sin(q/2.4+QX/70)));uy=up(a*.35*np.sin(q/3.75+QX/110))
    bdx=ox-7*px+(34*(u-.5) if fly else 0);bsc=1+.022*u
    B=warp(c['bg'],bsc,f,bdx,oy,ux,uy,b);far=c['hfar']
    # mist that travels between the trunks, behind the near layer
    n=np.clip(scroll(T1,2,T)*1.25+scroll(T2,-1,T)*.95-.60,0,1.15).astype(np.float32);m=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);m=np.clip(m,0,1)
    col=np.float32([142,128,108])*(1.0 if k!=7 else 1.12)
    al=(m*far*s['mist'])[...,None];B=B*(1-al)+col*al
    # near layer: breathing, feather, lantern swing, wings
    N=c['i'] if not s.get('eyes') else lids(c,c['i'],t);fx=np.zeros((H//4,W//4),np.float32);fy=fx.copy();X=QX/W*SW;Y=QY/H*SH
    for x,y,r,A,p in s['br']:
        d=np.exp(-((X-x)**2+(Y-y)**2)/(2*r*r));z=A*(.5-.5*np.cos(q/p+x));fx+=d*z*np.clip((X-x)/r,-1,1);fy+=d*z*(np.clip((Y-y)/r,-1,1)*.5-.55)
    if s.get('swing'):
        x,y=s['swing'];d=np.exp(-(((X-x)/48)**4))*np.clip((Y-y)/110,0,1)*(Y<830);sw=7*np.sin(q/2.5)+2.5*np.sin(q/1.6);fx+=d*sw
        d=np.exp(-(((X-1330)/150)**4+((Y-620)/330)**4));fy+=d*2.2*np.sin(q/1.25);fx+=d*1.8*np.sin(q/2.5+.6)
    if s.get('feather'):
        x,y=s['feather'];d=np.exp(-((((X-1260)*.79-(Y-520)*-.61)/330)**4+(((X-1260)*.61+(Y-520)*.79)/85)**4));l=np.clip((X-x)/500,0,1)**1.5;z=max(0,np.sin(q/12))**2;fy-=d*l*z*(5+4*np.sin(q/.9)+2*np.sin(q/.5))
    dx=dy=0
    if fly:
        dx=-26*(u-.5);dy=9*np.sin(q/5)+14*(u-.5);w=np.sin(q/3.2);fy+=np.clip((1230-X)/330,0,1)**1.6*22*w+np.clip((X-1330)/380,0,1)**1.6*26*w;fx+=-np.clip((X-1330)/380,0,1)**1.6*6*w
    fx=up(fx);fy=up(fy);nsc=1+.045*u;ndx=ox-17*px+dx;ndy=oy+dy
    F=warp(N,nsc,f,ndx,ndy,fx,fy,b);M=warp(c['M'],nsc,f,ndx,ndy,fx,fy,b)[...,None]
    o=B*(1-M)+F*M
    if c['g']:
        g,halo,core=c['g'];fl=noise1(T);x,y,rx,ry,pw=s['lamp'];jx,jy=3.5*noise1(T+50),2.5*noise1(T+90)
        G=warp(g,nsc,f,ndx,ndy,fx,fy,b);HA=warpq(halo,nsc,f,ndx,ndy,b);CO=warpq(core,nsc,f,ndx+jx*rx/40,ndy+jy*ry/40,b)
        L=1+.24*fl*pw;o=o*(1+G*(L-1)*1.05)[...,None]
        o+=HA[...,None]*np.float32([5,15,30])*pw*(.8+.5*fl)+CO[...,None]*np.float32([8,26,46])*pw*(.25+.55*fl)
    if s.get('smoke'):
        x,y=s['smoke'];sx=(x-f[0])*nsc+f[0];sy=(y-f[1])*nsc+f[1];sx=sx*b+ndx;sy=sy*b+ndy
        h=np.clip((sy-OY)/430,0,1.2);wv=(10+70*h)*h*(.6*np.sin(q/6-h*7)+.4*np.sin(q/3.4-h*13+1)) ;wd=5+46*h**1.3
        nz=cv2.resize(np.roll(T2,int((T/240*12*270)%270),0)[:,:480],(W,H));p=np.exp(-((OX-sx-wv)/wd)**2)+.6*np.exp(-((OX-sx+wv*.8-8*h)/(wd*.7))**2)
        a=(p*np.clip(h*14,0,1)*np.clip(1-h,0,1)**1.4*(.25+1.1*nz)*.42)[...,None];o=o*(1-a)+np.float32([175,168,158])*a
    if s['near']>0:   # low mist in front
        n2=np.clip(scroll(T2,3,T)*1.2+scroll(T1,1,T)*.8-.70,0,1)*np.clip((np.linspace(0,1,270)[:,None]-.52)/.35,0,1);a=(cv2.resize(n2.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)*s['near']*1.5)[...,None];a=np.clip(a,0,.5);o=o*(1-a)+col*.85*a
    return o
def warpq(img,sc,f,dx,dy,b):
    mx=f[0]+((QX-dx)/b-f[0])/sc;my=f[1]+((QY-dy)/b-f[1])/sc;return up(cv2.remap(img,np.asarray(mx,np.float32),np.asarray(my,np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
def title():
    o=cv2.imread('ov.png',cv2.IMREAD_UNCHANGED).astype(np.float32);a=o[...,3:]/255;return o[...,:3]*a,a
def frame(k,i,mode):
    t=i/FPS;f=shot(k,t)
    if t>HOLD-XF and mode!='end': a=e((t-HOLD+XF)/XF);f=f*(1-a)+shot(k+1,t-HOLD)*a
    if mode=='title':
        a=e((t-2.5)/3.5)*e((17-t)/4)
        if a>0: f=f*(1-TT[1]*a)+TT[0]*a
    if mode=='end': f=f*e((HOLD-1-t)/9)
    return np.clip(f+.5,0,255).astype(np.uint8)
def enc(out,crf=23): return subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf {crf} -threads 1 -x264-params keyint=720:min-keyint=720:scenecut=0:open-gop=0:aq-mode=3:bframes=3 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -video_track_timescale 12288 {out}'.split(),stdin=subprocess.PIPE)
if __name__=='__main__':
    c=sys.argv[1];cv2.setNumThreads(1 if c in('seg','clip') else 4)
    if c=='masks':
        r=[]
        for k in range(8):
            d=load(k);v=np.clip(d['i']*1.6,0,255);v[...,2]=np.clip(v[...,2]+70*d['M'],0,255);v[...,0]=np.clip(v[...,0]+70*(d['va']/5),0,255);r.append(cv2.resize(v.astype(np.uint8),(640,360),interpolation=cv2.INTER_AREA))
        r.append(r[0]);cv2.imwrite('look.png',np.vstack([np.hstack(r[j:j+3]) for j in(0,3,6)]))
    elif c=='look':
        import time;a=time.time();r=[frame(k,int(x*24),'') for k,x in zip((0,1,2,3,4,5,5,6,7),(12,12,12,12,12,12,6.66,12,12))];print((time.time()-a)/9)
        cv2.imwrite('look.png',np.vstack([np.hstack([cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in r[j:j+3]]) for j in(0,3,6)]));cv2.imwrite('blink.png',r[6])
    else:
        k=int(sys.argv[2]);mode=sys.argv[3] if c=='seg' and len(sys.argv)>3 else '';TT=title() if mode=='title' else None;p=enc(f'v2/s{k}{mode}.mp4')
        for i in range(HOLD*FPS): p.stdin.write(frame(k,i,mode).tobytes())
        p.stdin.close();sys.exit(p.wait())
