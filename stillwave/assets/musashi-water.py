import numpy as np,re,sys
src=open('mix.py').read().split("w=rd(F")[0];exec(src)
def mx(v):
    q=np.pad(v,3,constant_values=-9);return np.max(np.lib.stride_tricks.sliding_window_view(q,7),1)
def det(x,seed=0,cal=None):
    """tonal ridges that may glide up to 3 bins per frame: returns [(sec,score,Hz)]"""
    n=2048;h=512;fr=np.fft.rfftfreq(n,1/sr);b=(fr>300)&(fr<5000)
    V=np.lib.stride_tricks.sliding_window_view(x,n)[::h]*np.hanning(n).astype(np.float32)
    S=np.abs(np.fft.rfft(V,axis=1)[:,b])**2;Q=np.log(S/np.median(S,0)+1e-6);Q=np.clip(Q,-2,4)
    L=16;D=np.zeros_like(Q);best=np.zeros_like(Q);hist=[]
    # dynamic programming with leak ~ 170 ms memory
    for i in range(len(Q)):
        p=mx(best[i-1]) if i else 0
        best[i]=.88*p+Q[i]
    m=best.max(1);return m,best.argmax(1),fr[b],h/sr
def run(name,x,T):
    m,a,f,dt=det(x);o={}
    for i in np.where(m>T)[0]: k=int(i*dt);o[k]=max(o.get(k,(0,0)),(round(float(m[i]),1),int(f[a[i]])))
    print(name,'max',round(float(m.max()),1),o);return o

T=float(np.load('T.npy'));w=np.load('w.npy');A=w[6*sr:int(60.5*sr)];B=w[int(99.5*sr):int(183.5*sr)];n=6*sr;t=np.linspace(0,np.pi/2,n)[:,None]
def xf(a,b): return a*np.cos(t)+b*np.sin(t)
L=np.concatenate([A[n:-n],xf(A[-n:],B[:n]),B[n:-n],xf(B[-n:],A[:n])]);wr('water-clean.wav',L);print('loop',len(L)/sr)
run('clean loop x2 seam',np.concatenate([L[-20*sr:],L]).mean(1),T)
e=20*np.log10(np.sqrt((L.mean(1)[:len(L)//4800*4800].reshape(-1,4800)**2).mean(1)));k=len(e)//50;print('level per 5 s dB',np.round([e[j*50:j*50+50].mean() for j in range(k)],1),'max step',round(abs(np.diff(e)).max(),1))
W=lu('water-clean.wav');M=lu('mus.wav');print(W,M)
m=rd('mus.wav')[:160*sr];x=np.tile(L,(2,1))[:len(m)];env=np.ones(len(m));env[:5*sr]=np.linspace(0,1,5*sr);env[-7*sr:]=np.linspace(1,0,7*sr)
y=m+x*env[:,None]*10**((M[0]-21-W[0])/20);y*=min(1,.84/abs(y).max());f='musashi-voda-5-bez-golosov.mp3';wr(f,y,'-c:a','libmp3lame','-b:a','256k');print(f,lu(f))
