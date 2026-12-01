import json, numpy as np, soundfile as sf
E=json.load(open("events_fat.json")); vo,sr=sf.read("fat.wav")
TOTAL=E["total"]; n=int(TOTAL*sr); t=np.arange(n)/sr; R=np.random.default_rng(5)
def put(buf,sig,at,g=1.0):
    i=int(at*sr); 
    if i>=n or i+len(sig)<0: return
    j=min(n,i+len(sig)); buf[max(0,i):j]+=sig[max(0,-i):j-i]*g
def env(L,a,dec): tt=np.arange(L)/sr; return np.minimum(1,tt/a)*np.exp(-tt*dec)
def tone(f,dur,dec,a=.002):
    L=int(dur*sr); tt=np.arange(L)/sr; return np.sin(2*np.pi*f*tt)*env(L,a,dec)
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
# ---- music: 100 bpm lo-fi beat
bpm=100; beat=60/bpm; mus=np.zeros(n)
kick=lambda: (lambda tt: np.sin(2*np.pi*(50+90*np.exp(-tt*25))*tt)*np.exp(-tt*9))(np.arange(int(.35*sr))/sr)
hat=lambda: R.normal(0,1,int(.05*sr))*env(int(.05*sr),.001,90)*.25
snr=lambda: (lp(R.normal(0,1,int(.2*sr)),3)*.5+tone(190,.2,30))*env(int(.2*sr),.001,22)
chords=[[57,60,64,67],[53,57,60,64],[48,52,55,60],[55,59,62,65]]
mid=lambda m:440*2**((m-69)/12)
b=0; tm=0.0
while tm<TOTAL:
    bar=b//4; ch=chords[bar%4]; pos=b%4
    if pos in (0,2): put(mus,kick(),tm,.9)
    if pos in (1,3): put(mus,snr(),tm,.45)
    for h in (0,.5): put(mus,hat(),tm+h*beat,.7 if h else 1)
    if pos==0:
        for m in ch:
            L=int(4*beat*sr); tt=np.arange(L)/sr
            pad=(np.sin(2*np.pi*mid(m)*tt)+.3*np.sin(2*np.pi*mid(m)*2*tt))*np.minimum(1,tt/.3)*np.exp(-tt*.5)
            put(mus,pad,tm,.06)
        put(mus,tone(mid(ch[0]-24),4*beat,.8,.01)*1.0,tm,.35)
    put(mus,tone(mid(ch[(b*3)%4]+12),.4,9),tm+beat*.5,.10)
    b+=1; tm+=beat
mus=mus/np.abs(mus).max()*.16
mus*=np.minimum(1,t/.4)*np.minimum(1,(TOTAL-t)/.6)
e=np.zeros(n); e[:len(vo)]=np.abs(vo); e=lp(e,int(.2*sr)); mus*=1-.5*np.clip(e/.04,0,1)
# ---- sfx
sfx=np.zeros(n)
def whoosh():
    L=int(.4*sr); tt=np.arange(L)/sr; x=R.normal(0,1,L)
    out=np.zeros(L); 
    for k,(a,b2) in enumerate([(30,4),(12,2)]): out+=lp(x,a)*(1-k*.4)
    return out*np.sin(np.pi*tt/tt[-1])**3*.5
def pop():
    L=int(.14*sr); tt=np.arange(L)/sr
    s=np.sin(2*np.pi*(1100*np.exp(-tt*28)+140)*tt)*np.exp(-tt*30)
    s[:240]+=R.normal(0,.7,240)*np.linspace(1,0,240); return s*.8
def boom():
    L=int(.8*sr); tt=np.arange(L)/sr
    return (np.sin(2*np.pi*(40+80*np.exp(-tt*12))*tt)*np.exp(-tt*5)+lp(R.normal(0,1,L),25)*np.exp(-tt*9)*.6)*.8
ding=lambda: (tone(1568,.6,7)+.4*tone(2349,.6,9))*.22
chime=lambda: sum(tone(f,.8,5)*.15 for f in (1047,1319,1568))
tick=lambda: (R.normal(0,1,int(.015*sr))*env(int(.015*sr),.0005,300))*.35
beep=lambda: tone(1800,.08,25)*.12
def buzz():
    L=int(.35*sr); tt=np.arange(L)/sr; sq=np.sign(np.sin(2*np.pi*110*tt))
    return lp(sq,6)*np.minimum(1,tt/.01)*np.exp(-tt*4)*.2
for a in E["whoosh"]: put(sfx,whoosh(),a)
for a in E["pop"]: put(sfx,pop(),a)
for a in E["boom"]: put(sfx,boom(),a,.9)
for a in E["ding"]: put(sfx,ding(),a)
for a in E["chime"]: put(sfx,chime(),a)
for a in E["tick"]: put(sfx,tick(),a)
for a in E["beep"]: put(sfx,beep(),a)
for a in E["buzz"]: put(sfx,buzz(),a)
for a,b2 in E["riser"]:
    L=int((b2-a)*sr); tt=np.arange(L)/sr; T=tt[-1]
    f=200+800*(tt/T)**2; ph=2*np.cumsum(np.pi*f/sr)
    r=(np.sin(ph)*.5+lp(R.normal(0,1,L),8)*.5)*(tt/T)**2*.25
    put(sfx,r,a)
mix=mus+sfx*.85; mix[:len(vo)]+=vo*1.15
mix=np.tanh(mix*1.1)/np.tanh(1.1); mix/=max(1,np.abs(mix).max()/.97)
sf.write("mix_fat.wav",np.stack([mix,mix],1),sr); print("ok",round(TOTAL,2))
