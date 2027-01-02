s=open('mix.py').read().split("w=rd(F")[0];exec(s)
import glob
D=32.0;best=[]
for f in ['bank/kane-16690%s.mp3'%i for i in '94 99 91 96 93 95 90'.split()]:
    x=rd(f);m=x.mean(1);h=sr//20;r=20*np.log10(np.sqrt((m[:len(m)//h*h].reshape(-1,h)**2).mean(1))+1e-5)
    for i in range(20,len(r)-int(D*20)-20):
        on=r[i:i+4].mean()-r[i-12:i-1].mean()
        if on>7 and r[i-6:i].max()<r[i:i+6].max()-6:
            w=r[i:i+int(D*20)];best.append((float(on-1.2*w.std()+.3*(np.percentile(w,30)+30)),f,i/20,round(float(on),1),round(float(w.std()),1)))
best.sort(reverse=True);print(best[:5])
_,f,t,*_=best[0];x=rd(f)[int((t-.08)*sr):][:int(D*sr)].copy();g=lu(f)[0];x*=10**((-16-g)/20)
L=rd('water-clean.wav');wl=lu('water-clean.wav')[0];y=x+L[20*sr:20*sr+len(x)]*10**((-16-17-wl)/20)
n=int(.04*sr);y[:n]*=np.linspace(0,1,n)[:,None];n=int(1.6*sr);y[-n:]*=(np.cos(np.linspace(0,np.pi/2,n))**1.2)[:,None]
wr('sh/a.wav',y);v=lu('sh/a.wav');y*=10**((-15.5-v[0])/20);y=np.clip(np.tanh(y/.9)*.9,-.86,.86);wr('sh/a.wav',y);print(f,t,lu('sh/a.wav'))
