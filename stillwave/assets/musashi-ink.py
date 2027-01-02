import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('/home/user/dan-documents/stillwave/assets/musashi-frames/brush.jpg').astype(np.float32);H,W=im.shape[:2]
def glyph(s,z,vert=True):
    f=ImageFont.truetype('YujiBoku-Regular.ttf',z);L=Image.new('L',(int(z*1.3),int(z*1.05*len(s)+z*.3)));d=ImageDraw.Draw(L)
    for i,c in enumerate(s):
        b=d.textbbox((0,0),c,font=f);d.text((L.width/2-(b[0]+b[2])/2,z*.15+i*z*1.05-b[1]+(z-(b[3]-b[1]))/2),c,font=f,fill=255)
    return np.asarray(L).astype(np.float32)/255
def put(im,g,quad):
    h,w=g.shape;M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad));m=cv2.warpPerspective(g,M,(W,H),flags=cv2.INTER_AREA)
    m=cv2.GaussianBlur(m,(0,0),.9);r=np.random.default_rng(3);n=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1.6);n/=n.std();n2=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),14);n2/=n2.std()
    m=np.clip(m*(1+.10*n)+0,0,1)*np.clip(.93+.05*n2,.75,1)          # fibres and uneven ink
    lum=im.mean(2);sheet=cv2.GaussianBlur(lum,(0,0),25)
    paper=np.clip((lum-95)/50,0,1)                                       # ink only on lit paper, never on hands or brush
    a=(m*paper)[...,None];return im*(1-a)+np.float32([26,24,24])*(.55+.45*(sheet/200))[...,None]*a
if __name__=="__main__":
  A=put(im,glyph('水',520),[(742,462),(985,462),(975,672),(722,672)])
  B=put(im,glyph('心を水になす',300),[(838,447),(925,447),(915,868),(818,868)])
  cv2.imwrite('ink-A.png',np.clip(A,0,255));cv2.imwrite('ink-B.png',np.clip(B,0,255))
  cv2.imwrite('ink.png',np.hstack([cv2.resize(np.clip(x,0,255).astype(np.uint8)[380:940,430:1560],(960,476),interpolation=cv2.INTER_AREA) for x in(A,B)]))
