"""FUKURO opening overlay (1920x1080, same layout as MUSASHI/SHIKA/SARU): 一鳥不鳴山更幽, a line by Wang Anshi (11th c.) used as a Zen phrase"""
import sys
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H,C=1920,1080,(245,234,208,255);B='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
img=Image.new('RGBA',(W,H),(0,0,0,0));sh=img.copy();ImageDraw.Draw(sh).rounded_rectangle((-300,560,800,H+300),220,fill=(6,6,8,165));img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(90)))
d=ImageDraw.Draw(img)
for y,t,f,z in((628,'一鳥不鳴山更幽','YujiBoku-Regular.ttf',84),(748,'Itchō nakazu, yama sara ni yū',B,42),(812,'not one bird calls, and the mountain is quieter still',B,27)):
    f=ImageFont.truetype(f,z);d.text((100,y),t,font=f,fill=C);print(d.textbbox((100,y),t,font=f))
img.save(sys.argv[1])
