s=open('forest.py').read().split("if __name__")[0];exec(s)
D=30.8;best=[]
for i_ in '136 135 133 138 141 140 139'.split():
    f=f'bank/1669{i_}.mp3';x=rd(f);m=x.mean(1);h=sr//20;r=20*np.log10(np.sqrt((m[:len(m)//h*h].reshape(-1,h)**2).mean(1))+1e-5)
    for i in range(20,len(r)-int(D*20)-20,2):
        on=r[i:i+4].mean()-r[i-12:i-1].mean()
        if on>6: w=r[i:i+int(D*20)];best.append((float(on-1.3*w.std()+.3*(np.percentile(w,30)+30)),f,i/20,round(float(on),1),round(float(w.std()),1)))
best.sort(reverse=True);print(best[:4]);_,f,t,*_=best[0]
N=int(D*sr);o=int(2.2*sr);y=np.zeros((N,2),np.float32)                  # the owl opens, the flute answers
x=rd(f)[int((t-.08)*sr):][:N-o].copy()*10**((-16-lu(f)[0])/20);n=int(.05*sr);x[:n]*=np.linspace(0,1,n)[:,None];y[o:o+len(x)]+=x
b=bed(40,5)[:N]*.05;wr('sh/b.wav',b);y+=b*10**((-16-14-lu('sh/b.wav')[0])/20)
O=owl();
for at,g in((.15,.42),(17.6,.16)): k=int(at*sr);q=O[:N-k]*g;y[k:k+len(q)]+=q
n=int(.25*sr);y[:n]*=np.linspace(.3,1,n)[:,None];n=int(1.8*sr);y[-n:]*=(np.cos(np.linspace(0,np.pi/2,n))**1.2)[:,None]
wr('sh/a.wav',y);v=lu('sh/a.wav');y*=10**((-15.5-v[0])/20);y=np.tanh(y/.9)*.86;wr('sh/a.wav',y);print(f,t,lu('sh/a.wav'))
