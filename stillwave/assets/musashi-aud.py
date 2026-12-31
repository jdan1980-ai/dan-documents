import subprocess,numpy as np,json
s=open('mix.py').read().split("w=rd(F")[0];exec(s)
ids='94 99 91 96 93 95 90'.split();n=3*sr;TOT=10800*sr
with ThreadPoolExecutor(3) as p:
    fs=['bank/kane-16690%s.mp3'%i for i in ids];X=list(p.map(rd,fs));G=list(p.map(lu,fs))
X=[x*10**((-16-g[0])/20) for x,g in zip(X,G)]
# trim digital silence at the ends so the joins breathe but never gap
def tr(x):
    r=np.sqrt((x.mean(1)[:len(x)//4800*4800].reshape(-1,4800)**2).mean(1));i=np.where(r>10**(-60/20))[0];return x[i[0]*4800:(i[-1]+1)*4800]
X=[tr(x) for x in X];t=np.linspace(0,np.pi/2,n,dtype=np.float32)[:,None];c,q=np.cos(t),np.sin(t)
cyc=[];st=[];pos=0
for k,x in enumerate(X):                       # one closed cycle: every join, also last -> first, is a 3 s equal-power crossfade
    y=x[:-n].copy();prev=X[k-1][-n:];y[:n]=y[:n]*q+prev*c;st.append(pos/sr);cyc.append(y);pos+=len(y)
C=np.concatenate(cyc);json.dump(dict(cycle=len(C)/sr,starts=st,ids=ids),open('w/tracks.json','w'));print('cycle',len(C)/sr,[round(a) for a in st])
L=rd('water-clean.wav');g=10**((-16-21-lu('water-clean.wav')[0])/20);L=L*g
first=X[0][:n]*q                               # the very first entry has no previous track under it
p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f f32le -ar {sr} -ac 2 -i - -af alimiter=limit=0.84:level=0 -c:a aac -b:a 160k w/audio.m4a'.split(),stdin=subprocess.PIPE)
lead=6*sr;B=30*sr
for a in range(0,TOT,B):
    i=np.arange(a,min(a+B,TOT));y=L[i%len(L)].copy();m=i>=lead;z=C[(i[m]-lead)%len(C)].copy()
    j=np.where(i[m]-lead<n)[0]
    if len(j): z[j]=first[i[m][j]-lead]
    y[m]+=z;f=np.minimum(1,(i/sr)/5)
    fo=np.clip((TOT-i)/sr/20,0,1);y*=(np.minimum(f,fo*fo*(3-2*fo)))[:,None];p.stdin.write(y.astype(np.float32).tobytes())
p.stdin.close();print('rc',p.wait())
