"""MUSASHI opening overlay (1920x1080, same layout as SHIKA/TSURU/SARU): 心を水になす, from the Water scroll of the Book of Five Rings"""
import sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H,C=1920,1080,(245,234,208,255);B='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
img=Image.new('RGBA',(W,H),(0,0,0,0));sh=img.copy();ImageDraw.Draw(sh).rounded_rectangle((-300,560,800,H+300),220,fill=(6,6,8,165));img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(90)))
d=ImageDraw.Draw(img)
for y,t,f,z in((610,'心を水になす','YujiBoku-Regular.ttf',104),(758,'Kokoro o mizu ni nasu',B,54),(832,'make your mind like water',B,34)):
    f=ImageFont.truetype(f,z);d.text((100,y),t,font=f,fill=C);print(d.textbbox((100,y),t,font=f))
img.save(sys.argv[1])
