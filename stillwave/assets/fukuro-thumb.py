from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import subprocess
W='/tmp/claude-0/s/844954364448/scratchpad/mus/'
im=Image.open('/home/user/dan-documents/stillwave/assets/fukuro-source.jpg').convert('RGB')
serif=subprocess.run(['fc-match','-f','%{file}','Liberation Serif'],capture_output=True,text=True).stdout
# crop closer on the owl and the man, keep the owl, both swords and the lantern
w=1640;h=922;x=190;y=165
c=im.crop((x,y,x+w,y+h)).resize((1920,1080),Image.LANCZOS)
c=ImageEnhance.Brightness(c).enhance(1.3);c=ImageEnhance.Contrast(c).enhance(1.06)
# quiet dark area on the left for the title
m=Image.new('L',(1920,1080));p=m.load()
g=[int(150*max(0,1-i/900)) for i in range(1920)]
m=Image.new('L',(1920,1));m.putdata(g);m=m.resize((1920,1080))
c=Image.composite(Image.new('RGB',c.size,(3,5,8)),c,m)
def txt(d,s,f,cx,y,sp=0):
    ws=[d.textlength(k,font=f) for k in s];t=sum(ws)+sp*(len(s)-1);q=cx-t/2
    for k,a in zip(s,ws): d.text((q,y),k,font=f,fill=(255,255,255));q+=a+sp
    return t
L=Image.new('RGBA',c.size,(0,0,0,0));d=ImageDraw.Draw(L)
cx=345
f=ImageFont.truetype(W+'YujiBoku-Regular.ttf',400)
for k,ch in enumerate('梟'):
    b=d.textbbox((0,0),ch,font=f);d.text((cx-(b[0]+b[2])/2,110+k*270-b[1]),ch,font=f,fill='white')
    print(ch,b)
print('name w',txt(d,'FUKURO',ImageFont.truetype(serif,112),cx,606,14))
d.line((cx-250,760,cx-24,760),fill='white',width=3);d.line((cx+24,760,cx+250,760),fill='white',width=3);d.ellipse((cx-8,752,cx+8,768),outline='white',width=3)
print('sub w',txt(d,'SAMURAI MEDITATION MUSIC',ImageFont.truetype(serif,36),cx,790,3))
sh=Image.new('RGBA',c.size,(0,0,0,0));sh.paste((0,0,0,230),mask=L.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(12))
c=c.convert('RGBA');c.alpha_composite(sh);c.alpha_composite(L);c=c.convert('RGB')
c.save(W+'fukuro-thumb.jpg',quality=92)
s=Image.new('RGB',(1500,980),(15,15,15));s.paste(c.resize((1500,844)),(0,0));s.paste(c.resize((168,94)),(20,865));s.save(W+'look.png')
