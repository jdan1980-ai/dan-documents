import sys,subprocess,numpy as np,cv2
src,out=sys.argv[1],sys.argv[2]
W,H=1920,1080
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3);n=len(f)
def mask(img):
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    m=(g<150)|((hsv[...,1]>40)&(hsv[...,0]<30))          # dark samurai / warm dog & hat
    m[:300]=False                                          # sky + mountains never masked
    m=m.astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    # keep only big blobs (figures), drop snow specks
    k,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,k):
        if st[i,4]>3000: keep[lab==i]=255
    # dog: white legs are invisible to the colour test -> take the warm body blob and fill its whole box down to the ground
    warm=((hsv[...,1]>40)&(hsv[...,0]<30)).astype(np.uint8);warm[:550]=0
    k2,lab2,st2,_=cv2.connectedComponentsWithStats(warm)
    if k2>1:
        j=1+int(np.argmax(st2[1:,4]));x,y,w,h,_=st2[j]
        keep[y:min(H,1075),max(0,x-25):min(W,x+w+25)]=255
    keep=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
    # extend down a bit for the soft shadows / snow kicked by the feet
    keep=np.maximum(keep,np.roll(keep,30,axis=0))
    return keep
M=[mask(x) for x in f]
union=np.max(M,axis=0)
plate=cv2.inpaint(f[0],cv2.dilate(union,np.ones((15,15),np.uint8)),9,cv2.INPAINT_TELEA)
cv2.imwrite(out.rsplit('.',1)[0]+'-plate.jpg',plate)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-',
  '-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-g',str(n),'-keyint_min',str(n),'-sc_threshold','0',out],stdin=subprocess.PIPE)
pf=plate.astype(np.float32)
for x,m in zip(f,M):
    a=cv2.GaussianBlur(m,(0,0),12).astype(np.float32)[...,None]/255
    o=(a*x.astype(np.float32)+(1-a)*pf).round().astype(np.uint8)
    enc.stdin.write(o.tobytes())
enc.stdin.close();enc.wait();print('frames',n,'union px',int((union>0).sum()))
