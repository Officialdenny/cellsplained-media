"""Multi-voice VO for batch 5 skits.  python3 voice5.py batch5_scripts.json [ids]
-> vo_<id>.wav (24 kHz mono) + vo_<id>.json {total, beats:[{spk,text,start,dur,sents}], env:[per-frame 0..1]}"""
import json, re, sys, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('voices/kokoro-v1.0.int8.onnx', 'voices/voices-v1.0.bin')
st = k.get_voice_style
NARR = 0.55*st('am_michael') + 0.35*st('am_liam') + 0.10*st('am_puck')   # voice "C"
ROLES = {  # style, speed, pitch factor (applied after), lang
    "narrator":     (NARR, 1.10, 1.00, 'en-us'),
    "small_high":   (0.7*st('am_puck') + 0.3*st('af_sky'), 1.08, 1.22, 'en-us'),
    "brit_smug":    (st('bm_george'), 1.02, 0.97, 'en-gb'),
    "posh_female":  (st('bf_emma'), 1.00, 1.04, 'en-gb'),
    "deep_panicky": (st('am_fenrir'), 1.16, 0.92, 'en-us'),
}
SR = 24000; FPS = 30
def pitch(a, f):
    if abs(f - 1) < 1e-3: return a
    sf.write('/tmp/p_in.wav', a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/p_in.wav', '-af',
                    f'asetrate={int(SR*f)},aresample={SR},atempo={1/f:.4f}', '/tmp/p_out.wav'], check=True)
    b, _ = sf.read('/tmp/p_out.wav'); return b.astype(np.float32)

S = json.load(open(sys.argv[1])); ids = sys.argv[2:] or list(S)
for vid in ids:
    v = S[vid]; cast = v["cast"]; out = []; beats = []; t = 0.0; prev = None
    for bi, (spk, line) in enumerate(v["beats"]):
        style, speed, pf, lang = ROLES[cast[spk]]
        # quick hand-off between different speakers, slightly longer pause inside narration
        lead = 0.0 if bi == 0 else (0.16 if spk != prev else 0.30)
        out.append(np.zeros(int(lead * SR), np.float32)); t += lead
        b = {"spk": spk, "text": line, "start": t, "sents": []}
        sents = re.split(r"(?<=[.?!])\s+", line)
        for j, s in enumerate(sents):
            sp = speed * (0.96 if s.endswith('?') else 1.0)
            a, _ = k.create(s, voice=style, speed=sp, lang=lang)
            nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 500): nz[-1] + 1200]
            a = pitch(a, pf)
            d = len(a) / SR; b["sents"].append({"text": s, "start": t, "dur": d})
            out.append(a); t += d
            if j < len(sents) - 1: out.append(np.zeros(int(0.2 * SR), np.float32)); t += 0.2
        b["dur"] = t - b["start"]; beats.append(b); prev = spk
    out.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
    sig = np.concatenate(out)
    sf.write(f'raw_{vid}.wav', sig, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'raw_{vid}.wav', '-af',
      'highpass=f=80,equalizer=f=170:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=3,loudnorm=I=-16:TP=-1.5',
      '-ar', str(SR), '-ac', '1', f'vo_{vid}.wav'], check=True)
    x, _ = sf.read(f'vo_{vid}.wav'); hop = SR // FPS
    env = [float(np.sqrt(np.mean(x[i:i + hop] ** 2))) for i in range(0, len(x), hop)]
    m = max(env) or 1; env = [round(min(1, e / (0.45 * m)), 3) for e in env]
    json.dump({"total": len(x) / SR, "beats": beats, "env": env}, open(f'vo_{vid}.json', 'w'), indent=1)
    print(vid, round(len(x) / SR, 1))
