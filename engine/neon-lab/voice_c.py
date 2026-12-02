import json, re, sys, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
k = Kokoro('voices/kokoro-v1.0.int8.onnx', 'voices/voices-v1.0.bin')
st = k.get_voice_style
STYLE = 0.55*st('am_michael') + 0.35*st('am_liam') + 0.10*st('am_puck')   # refined "C"
scripts = json.load(open(sys.argv[1]))
ids = sys.argv[2:] or list(scripts)
for vid in ids:
    lines = scripts[vid]; out=[]; meta=[]; t=0.0; sr=24000
    for li, line in enumerate(lines):
        sents = re.split(r"(?<=[.?!])\s+", line); lm={"text":line,"start":t,"sents":[]}
        for j, s in enumerate(sents):
            sp = 1.06 if s.endswith('?') else 1.10        # questions slightly slower
            a, sr = k.create(s, voice=STYLE, speed=sp, lang='en-us')
            nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0,nz[0]-600): nz[-1]+1500]
            d = len(a)/sr; lm["sents"].append({"text":s,"start":t,"dur":d})
            gap = 0.22 if j < len(sents)-1 else (0.45 if li == 0 else 0.34)
            out += [a, np.zeros(int(gap*sr), a.dtype)]; t += d + gap
        lm["dur"] = t - lm["start"] - gap; meta.append(lm)
    sf.write(f'raw_{vid}.wav', np.concatenate(out), sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'raw_{vid}.wav','-af',
      'highpass=f=80,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=7000:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=3,aecho=0.8:0.6:16:0.07,loudnorm=I=-16:TP=-1.5',
      '-ar','24000','-ac','1',f'vo_{vid}.wav'], check=True)
    json.dump({"sr":sr,"total":t,"lines":meta}, open(f'vo_{vid}.json','w'), indent=1)
    print(vid, round(t,1))
