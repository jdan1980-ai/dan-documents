import sys,subprocess,numpy as np
V,out=sys.argv[1],sys.argv[2]
W,H=1920,1080
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3);n=len(fr)
cx=[];top=[];bot=[]
for f in fr:
    L=f.mean(2);m=L[300:1060,500:1500]<55
    ys,xs=np.nonzero(m);cx.append(xs.mean()+500)
    # hat top: first row with enough dark/hat pixels -> use robust percentile of dark rows
    top.append(np.percentile(ys,2)+300);bot.append(np.percentile(ys,98)+300)
t=np.arange(n);cx,top,bot=map(np.array,(cx,top,bot))
fit=lambda y:np.polyval(np.polyfit(t,y,2),t)
cxs,tops,bots=fit(cx),fit(top),fit(bot)
h=bots-tops
np.savez(out,cx=cx,top=top,bot=bot,cxs=cxs,tops=tops,bots=bots)
print('cx',cx[0].round(),cx[-1].round(),'h',h[0].round(1),h[-1].round(1),'raw h std',np.std((bot-top)-h).round(1))
