import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/user/dan-documents/stillwave/assets/fukuro-short/';G='../fonts/fontsource-eb-garamond-5.3.1/package/files/eb-garamond-latin-600-normal.woff'
i=Image.open(A+'eyes.jpg').convert('RGB');x,y,w=70,250,985;h=int(w*16/9);c=i.crop((x,y,x+w,min(2000,y+h)));c=c.resize((1080,1920),Image.LANCZOS)
c=Image.fromarray(np.clip(np.asarray(c).astype(np.float32)*1.38,0,255).astype(np.uint8)).convert('RGBA');L=Image.new('RGBA',c.size,(0,0,0,0));d=ImageDraw.Draw(L)
def row(t,yy,f): d.text((540-d.textlength(t,font=f)/2,yy),t,font=f,fill=(250,244,228,255))
row('IT FOLLOWED HIM',1330,ImageFont.truetype(G,112));row('ALL NIGHT',1450,ImageFont.truetype(G,150));row('梟',130,ImageFont.truetype('YujiBoku-Regular.ttf',230))
s=Image.new('RGBA',c.size,(0,0,0,0));s.paste((0,0,0,255),mask=L.split()[3]);s=s.filter(ImageFilter.GaussianBlur(26))
for _ in range(3): c.alpha_composite(s)
c.alpha_composite(L);c.convert('RGB').save('fukuro-short-cover.jpg',quality=92);c.convert('RGB').resize((450,800)).save('cv.png')
