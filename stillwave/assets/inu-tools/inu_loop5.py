import sys,subprocess,numpy as np,cv2
D='/tmp/claude-0/-home-user-dan-documents/016c13d2-de4b-5d5e-ad9e-f611a16f8541/scratchpad/'
V,out,S,E,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
sys.argv=['x',V,__import__('os').environ['TRK']]
exec(open(D+'inu_stab3.py').read().split("if __name__")[0])
Ms,z=mats(S,E);print('zoom',round(z,3))
f=[cv2.cvtColor(cv2.warpAffine(fr[S+i],Ms[i],(W,H),flags=cv2.INTER_CUBIC),cv2.COLOR_RGB2BGR) for i in range(E-S+1)]
END=len(f)-1
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);dis.setFinestScale(0)
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
warp=lambda img,fl,t:cv2.remap(img,gx+t*fl[...,0],gy+t*fl[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
L=END+1-N
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-',
  '-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-g',str(L),'-keyint_min',str(L),'-sc_threshold','0',out],stdin=subprocess.PIPE)
for i in range(L):
    if i<N:
        A=f[END+1-N+i];B=f[i]
        ga=cv2.cvtColor(A,cv2.COLOR_BGR2GRAY);gb=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY)
        fab=dis.calc(ga,gb,None);fba=dis.calc(gb,ga,None)
        x=(i+1)/(N+1);w=x*x*(3-2*x)
        wa=warp(A,fba,w).astype(np.float32);wb=warp(B,fab,1-w).astype(np.float32)
        k=float(np.clip((w-0.4)/0.2,0,1))           # no double exposure: switch A->B over the middle 20% only
        o=((1-k)*wa+k*wb)
        ref=f[i] if k>0.5 else A
        lap=lambda x:cv2.Laplacian(cv2.cvtColor(np.clip(x,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)[280:1080,580:1260],cv2.CV_32F).var()
        g0=0.5*(lap(A)+lap(f[i]));g1=lap(o)
        amt=float(np.clip(np.sqrt(g0/max(g1,1e-3))-1,0,1.5))*1.3
        o=o+amt*(o-cv2.GaussianBlur(o,(0,0),1.2))
        o=np.clip(o,0,255).round().astype(np.uint8)
    else:o=f[i]
    enc.stdin.write(o.tobytes())
enc.stdin.close();enc.wait();print('unit frames',L,'sec',round(L/24,3))
