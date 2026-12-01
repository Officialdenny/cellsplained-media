import json, re, numpy as np, soundfile as sf
LINES_OLD=["Your mum lied to you. Cracking your knuckles doesn't give you arthritis, and one doctor spent sixty years proving it. So what is that sound?",
"Okay, so every knuckle sits in this tiny capsule, filled with a slippery liquid called synovial fluid.",
"And that fluid's got gas dissolved in it. Carbon dioxide, nitrogen, just floating around, minding their own business.",
"Now, when you pull or bend the joint, the space inside gets bigger. The pressure drops, and that gas can't stay dissolved anymore.",
"So in a split second, it rushes out and forms a bubble. And that? That's the crack you hear.",
"And this isn't a guess. Back in 2015, scientists put someone's finger in an MRI scanner, and pulled it. The bubble showed up at the exact moment of the crack.",
"It's also why you can't crack the same knuckle again straight away. The gas needs about twenty minutes to dissolve back in.",
"Oh, and that doctor? He cracked the knuckles on just his left hand, for over sixty years. In the end, neither hand had arthritis.",
"So go on, try that same knuckle again. Bet it won't crack. Let me know in the comments."]
import sys; MINGAP=float(sys.argv[1])
LINES=json.load(open(sys.argv[2])); a,sr=sf.read(sys.argv[3]); fr=int(.01*sr)
rms=np.sqrt(np.convolve(a**2,np.ones(fr)/fr,'same'))[::fr]
thr=max(0.008, np.percentile(rms,20)*1.5)
sil=rms<thr
# gaps: (start,end) in seconds
gaps=[];i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        gaps.append((i*.01,j*.01)); i=j
    else: i+=1
speech_start=gaps[0][1] if gaps and gaps[0][0]==0 else 0
speech_end=gaps[-1][0] if gaps and gaps[-1][1]>=len(sil)*.01-.02 else len(a)/sr
inner=[g for g in gaps if g[0]>speech_start+.1 and g[1]<speech_end-.1 and g[1]-g[0]>=MINGAP]
sents=[(li,s) for li,l in enumerate(LINES) for s in re.split(r"(?<=[.?!])\s+",l)]
N=len(sents)
# DP: choose N-1 gaps in order to minimise deviation from char-proportional expected boundaries + reward longer gaps
chars=np.cumsum([len(s)+6 for _,s in sents]); tot=chars[-1]
exp=[speech_start+(speech_end-speech_start)*c/tot for c in chars[:-1]]
G=len(inner); mids=[(g[0]+g[1])/2 for g in inner]; lens=[g[1]-g[0] for g in inner]
INF=1e18; dp=np.full((N,G+1),INF); bk=np.zeros((N,G+1),int)
for g in range(G): dp[1][g]=abs(mids[g]-exp[0])-2*lens[g]
for k in range(2,N):
    best=INF;bi=-1
    for g in range(G):
        if g>0 and dp[k-1][g-1]<best: best=dp[k-1][g-1]; bi=g-1
        if bi>=0: dp[k][g]=best+abs(mids[g]-exp[k-1])-2*lens[g]; bk[k][g]=bi
g=int(np.argmin(dp[N-1][:G])); sel=[g]
for k in range(N-1,1,-1): g=bk[k][g]; sel.append(g)
sel=sel[::-1]
bounds=[speech_start]+[inner[g] for g in sel]+[speech_end]
segs=[]; prev=speech_start
for k in range(N):
    st=prev; en=inner[sel[k]][0] if k<N-1 else speech_end
    segs.append((st,en)); prev=inner[sel[k]][1] if k<N-1 else None
meta=[];
for li,l in enumerate(LINES):
    ss=[{"text":s,"start":segs[k][0],"dur":segs[k][1]-segs[k][0]} for k,(lj,s) in enumerate(sents) if lj==li]
    meta.append({"text":l,"start":ss[0]["start"],"sents":ss,"dur":ss[-1]["start"]+ss[-1]["dur"]-ss[0]["start"]})
meta[0]["start"]=0.0
total=len(a)/sr
json.dump({"sr":sr,"total":total,"lines":meta},open(sys.argv[4],"w"),indent=1)
for k,(lj,s) in enumerate(sents): print(f"{segs[k][0]:6.2f}-{segs[k][1]:6.2f} {(segs[k][1]-segs[k][0])/ (len(s)+1)*100:5.1f}  {s[:50]}")
print("total",round(total,2),"gaps",G)
