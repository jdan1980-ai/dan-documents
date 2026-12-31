import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import short as s
def mk(k,crop,col,out,dy):
    n=s.S[k][0];C=list(s.S[k]);o,d,_=s.load(k);x,y,w=crop;h=int(w*16/9)
    i=cv2.resize(np.clip(o*1.12,0,255)[y:y+h,x:x+w],(1080,1920),interpolation=cv2.INTER_LANCZOS4);im=Image.fromarray(np.clip(i,0,255).astype(np.uint8)[...,::-1]).convert('RGBA')
    L=Image.new('RGBA',im.size,(0,0,0,0));q=ImageDraw.Draw(L);f1=ImageFont.truetype('YujiBoku-Regular.ttf',210);f2=ImageFont.truetype(s.G,132);f3=ImageFont.truetype(s.G,92)
    def row(t,yy,f): q.text((540-q.textlength(t,font=f)/2,yy),t,font=f,fill=(250,244,228,255))
    row('武蔵',dy,f1);row('60+ DUELS',dy+250,f2);row('never lost one',dy+400,f3)
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((0,0,0,255),mask=L.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(26));
    for _ in range(3): im.alpha_composite(sh)
    im.alpha_composite(L);im.convert('RGB').save(out,quality=92);return im.convert('RGB')
a=mk(0,(110,560,790),0,'sh/cov1.jpg',230);b=mk(4,(200,700,730),0,'sh/cov2.jpg',150)
c=mk(1,(395,560,730),0,'sh/cov3.jpg',200)
w=Image.new('RGB',(1640,960));[w.paste(z.resize((540,960)),(k*550,0)) for k,z in enumerate((a,b,c))];w.save('sh/covs.png')
