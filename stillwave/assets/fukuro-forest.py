"""FUKURO night forest: a long bed with no audible loop, woven from two short wind recordings (vidIQ library), and a far owl."""
s=open('../mus/mix.py').read().split("w=rd(F")[0];exec(s)
def bed(sec,seed):
    R=np.random.default_rng(seed);N=sec*sr;out=np.zeros((N,2),np.float32);n=2*sr;t=np.linspace(0,np.pi/2,n,dtype=np.float32);fi,fo=np.sin(t),np.cos(t)
    for src,cut,lev in((rd('sfx/wind1.wav','highpass=f=90,lowpass=f=4200'),.8,0.),(rd('sfx/snow.wav','highpass=f=110,lowpass=f=3200'),.3,-3.)):
        src=src[int(cut*sr):-int(cut*sr)];src=src/np.sqrt((src**2).mean())*10**(lev/20)
        for ch in(0,1):
            pos=-int(R.integers(0,3*sr))
            while pos<N:                                   # random pieces, sometimes reversed, each melts into the next
                L=int(min(len(src),R.uniform(5,6.8)*sr));a=int(R.integers(0,len(src)-L+1));g=src[a:a+L,int(R.integers(0,2))].copy()
                if R.random()<.5: g=g[::-1].copy()
                g[:n]*=fi;g[-n:]*=fo
                i=np.arange(pos,pos+L)%N;out[i,ch]+=g;pos+=L-n                # wraps, so the bed itself closes
    k=max(4,sec//17);p=R.uniform(-4.5,2.5,k);x=np.arange(N)/N*k;j=x.astype(int);u=x-j;u=u*u*(3-2*u);out*=(10**((p[j%k]*(1-u)+p[(j+1)%k]*u)/20))[:,None].astype(np.float32)   # slow gusts
    return out/np.sqrt((out**2).mean())
def owl():
    x=rd('sfx/owl2.wav','highpass=f=180,lowpass=f=1700')[:,0];R=np.random.default_rng(3);m=int(3.2*sr);T=np.arange(m)/sr
    n=2**int(np.ceil(np.log2(len(x)+m)));X=np.fft.rfft(x,n);o=[]
    for c in(0,1):
        ir=R.normal(size=m)*np.exp(-T*2.1);ir[:int(.03*sr)]=0;I=np.fft.rfft(ir/np.sqrt((ir**2).sum()),n);o.append(np.fft.irfft(X*I,n)[:len(x)+m])
    y=np.stack(o,1);y[:len(x)]+=.35*x[:,None];y*=np.float32([1.,.72]);return (y/abs(y).max()).astype(np.float32)
if __name__=='__main__':
    N=100*sr;mu=rd('v/prev.m4a')[15*sr:15*sr+N];f=np.ones(N,np.float32);f[:3*sr]=np.linspace(0,1,3*sr);f[-5*sr:]=np.linspace(1,0,5*sr)**2
    B=bed(100,11);wr('sfx/bed.wav',B*.05);b=B*.05*10**((-16-18-lu('sfx/bed.wav')[0])/20);O=owl()*10**(-27/20)
    for name,w in(('les-1-veter',0),('les-2-veter-i-sova',1)):
        y=mu+b
        if w:
            for at,g in((28,1.),(70,.8)): y[at*sr:at*sr+len(O)]+=O*g
        wr(name+'.mp3',y*f[:,None],'-af','alimiter=limit=0.84:level=0','-b:a','192k');print(name,lu(name+'.mp3'))
    wr('sfx/only.wav',b);print('forest alone',lu('sfx/only.wav'))
    z=np.zeros((len(O),2),np.float32)+O;wr('sfx/o.wav',z);print('owl',lu('sfx/o.wav'))
