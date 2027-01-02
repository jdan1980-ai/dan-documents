"""FUKURO 2 h sound: seven tracks in a closed cycle, night wind under them, a far owl 11 times in quiet places of the music."""
import json
s=open('forest.py').read().split("if __name__")[0];exec(s)
ids='136 135 133 138 141 140 139'.split();n=3*sr;TOT=7200*sr
with ThreadPoolExecutor(2) as p:
    fs=['bank/1669%s.mp3'%i for i in ids];X=list(p.map(rd,fs));G=list(p.map(lu,fs))
def tr(x):
    r=np.sqrt((x.mean(1)[:len(x)//4800*4800].reshape(-1,4800)**2).mean(1));i=np.where(r>10**(-60/20))[0];return x[i[0]*4800:(i[-1]+1)*4800]
X=[tr(x*np.float32(10**((-16-g[0])/20))) for x,g in zip(X,G)];t=np.linspace(0,np.pi/2,n,dtype=np.float32)[:,None];c,q=np.cos(t),np.sin(t)
cyc=[];st=[];pos=0
for k,x in enumerate(X):
    y=x[:-n].copy();y[:n]=y[:n]*q+X[k-1][-n:]*c;st.append(pos/sr);cyc.append(y);pos+=len(y)
first=X[0][:n]*q;del X;C=np.concatenate(cyc);del cyc;cy=len(C)/sr
B=bed(683,11);wr('sfx/bedL.wav',B[:120*sr]*.05);g=.05*10**((-16-18-lu('sfx/bedL.wav')[0])/20);B*=np.float32(g)
O=owl();lead=4*sr
# the music in the owl's own band, every 0.1 s over one cycle
wr('sfx/cy.wav',C);m=rd('sfx/cy.wav','highpass=f=450,lowpass=f=1100');h=sr//10;e=lambda x:np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,len(x),h))/h);em=e(m);del m
wr('sfx/t2.wav',O);eo=e(rd('sfx/t2.wav','highpass=f=450,lowpass=f=1100'));v=np.argsort(-eo)[:12];lev=eo[v].mean();GO=10**((20*np.log10(np.median(em))-2.5-20*np.log10(lev))/20)
want=[75,11*60,22*60,32*60,43*60,54*60,64*60,75*60,86*60,97*60,108*60];H=[]
for w in want:                                   # the quietest place within +-50 s
    a=[(em[(np.int64((x-4)*10)+v)%len(em)].mean(),x) for x in np.arange(w-50 if w>100 else w-20,w+50,.5)];l,x=min(a);H.append((float(x),20*np.log10(lev*GO/l)))
print('cycle',round(cy),'starts',[round(x) for x in st]);print('owl',[(f'{int(x//3600)}:{int(x%3600//60):02d}:{int(x%60):02d}',round(d,1)) for x,d in H])
json.dump(dict(cycle=cy,starts=st,ids=ids,owl=[x for x,_ in H]),open('tracks.json','w'))
p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f f32le -ar {sr} -ac 2 -i - -af alimiter=limit=0.84:level=0 -c:a aac -b:a 192k -movflags +faststart fukuro-3-zvuk-2chasa.m4a'.split(),stdin=subprocess.PIPE)
S=30*sr
for a in range(0,TOT,S):
    b=min(a+S,TOT);i=np.arange(a,b);y=B[i%len(B)].copy();k=i>=lead;z=C[(i[k]-lead)%len(C)].copy();j=np.where(i[k]-lead<n)[0]
    if len(j): z[j]=first[i[k][j]-lead]
    y[k]+=z
    for x,_ in H:
        o=int(x*sr);lo,hi=max(a,o),min(b,o+len(O))
        if lo<hi: y[lo-a:hi-a]+=O[lo-o:hi-o]*np.float32(GO)
    fo=np.clip((TOT-i)/sr/20,0,1);y*=np.minimum(np.minimum(1,i/sr/4),fo*fo*(3-2*fo)).astype(np.float32)[:,None];p.stdin.write(y.tobytes())
p.stdin.close();print('rc',p.wait())
