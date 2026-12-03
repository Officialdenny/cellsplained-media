"""Mixer for skit videos: VO + light plucky music (ducked) + cartoon SFX from events_<id>.json.
python3 audio5.py <id> [seed]  -> mix_<id>.wav (48 kHz)"""
import json, sys, numpy as np, soundfile as sf
vid = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
SR = 48000
E = json.load(open(f"events_{vid}.json")); vo, vsr = sf.read(f"vo_{vid}.wav")
vo = np.interp(np.arange(int(len(vo) * SR / vsr)) / SR, np.arange(len(vo)) / vsr, vo)
TOTAL = E["total"]; n = int(TOTAL * SR); t = np.arange(n) / SR; R = np.random.default_rng(seed)
def put(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i >= n or i + len(sig) < 0: return
    j = min(n, i + len(sig)); buf[max(0, i):j] += sig[max(0, -i):j - i] * g
def env(L, a, dec): tt = np.arange(L) / SR; return np.minimum(1, tt / a) * np.exp(-tt * dec)
def tone(f, dur, dec, a=.002, f2=None):
    L = int(dur * SR); tt = np.arange(L) / SR; ff = f if f2 is None else np.linspace(f, f2, L)
    return np.sin(2 * np.pi * np.cumsum(np.ones(L) * ff) / SR) * env(L, a, dec)
def pluck(f, dur=.6):  # Karplus-Strong
    N = int(SR / f); buf = R.uniform(-1, 1, N); L = int(dur * SR); out = np.zeros(L)
    for i in range(L):
        out[i] = buf[i % N]; buf[i % N] = .5 * (buf[i % N] + buf[(i + 1) % N]) * .996
    return out * env(L, .001, 3)
def noise(dur, dec, lp=1):
    L = int(dur * SR); x = R.normal(0, 1, L)
    if lp > 1: x = np.convolve(x, np.ones(lp) / lp, 'same')
    return x * env(L, .002, dec)
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
# ---- music: bouncy pizzicato in a major key, varied per seed
keys = [60, 62, 65, 57]; root = keys[seed % 4]; bpm = [112, 104, 118, 108][seed % 4]; beat = 60 / bpm
prog = [[0, 4, 7], [5, 9, 12], [7, 11, 14], [0, 4, 7]] if seed % 2 else [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]]
cache = {}
def P(m, d=.5):
    k = (m, d)
    if k not in cache: cache[k] = pluck(mid(m), d)
    return cache[k]
mus = np.zeros(n); b = 0; tm = .2
patt = [0, 2, 1, 2, 0, 2, 1, 1] if seed % 2 else [0, 1, 2, 1, 0, 2, 1, 2]
while tm < TOTAL:
    ch = prog[(b // 8) % 4]
    if b % 4 == 0: put(mus, P(root + ch[0] - 12, .9), tm, .9)
    if b % 2 == 0 or R.random() < .3: put(mus, P(root + ch[patt[b % 8]] + (12 if b % 8 == 7 else 0), .45), tm, .55)
    if b % 4 == 2: put(mus, noise(.06, 70, 2), tm, .12)   # soft shaker
    b += 1; tm += beat / 2
mus = mus / (np.abs(mus).max() + 1e-9) * .13
mus *= np.minimum(1, t / .5) * np.minimum(1, (TOTAL - t) / .8)
e = np.zeros(n); L = min(n, len(vo)); e[:L] = np.abs(vo[:L]); e = np.convolve(e, np.ones(int(.15 * SR)) / int(.15 * SR), 'same')
mus *= 1 - .55 * np.clip(e / .04, 0, 1)
# ---- sfx
def sfx(k, d=1.0):
    if k == "pop": return tone(500, .12, 30, .001, 900) * .5
    if k == "pop2": return tone(700, .1, 35, .001, 1200) * .35
    if k == "cut": return noise(.18, 25, 6) * .12
    if k == "whoosh": return noise(.35, 7, 12) * np.sin(np.linspace(0, np.pi, int(.35 * SR))) * .35
    if k == "thump": return tone(110, .25, 14, .002, 60) * .6
    if k == "boing": return tone(180, .45, 6, .002, 420) * np.sin(np.linspace(0, 60, int(.45 * SR))) * .45
    if k == "squelch": return (noise(.3, 12, 20) * .6 + tone(140, .3, 10, .01, 70) * .5) * .5
    if k == "sparkle": return sum(tone(f, .35, 9) * .12 for f in (1800, 2400, 3100))
    if k == "stamp": return (noise(.15, 30, 4) * .5 + tone(90, .15, 18) * .8) * .55
    if k == "buzz": return (np.sign(tone(110, .35, 5)) * env(int(.35 * SR), .002, 6)) * .15
    if k == "tick": return tone(1500, .03, 150) * .25
    if k == "boom": return (noise(1.2, 3, 60) * 1.2 + tone(60, 1.2, 4, .005, 35) * 1.0) * .55
    if k == "ring": return tone(880, .6, 5) * .15 + tone(1320, .6, 6) * .08
    if k == "zip": return tone(400, .25, 8, .002, 1600) * .25
    if k == "slide": return tone(300, .4, 6, .01, 600) * .2
    if k == "chatter":
        L = int(d * SR); out = np.zeros(L); k_ = 0
        while k_ < L - 2000: out[k_:k_ + 1600] += noise(1600 / SR, 120, 2) * .4; k_ += int(R.uniform(.06, .09) * SR)
        return out * .5
    return np.zeros(1)
fx = np.zeros(n)
for ev in E["events"]:
    if ev["k"] == "tick":  # counter ticks over ~1.3 s
        for i in range(12): put(fx, tone(1500 + i * 40, .03, 150), ev["t"] + i * .11, .22)
    else: put(fx, sfx(ev["k"], ev.get("d", 1.0)), ev["t"])
v = np.zeros(n); v[:L] = vo[:L]
mix = v * 1.0 + mus + fx * .8
sf.write(f"mix_{vid}.wav", mix.astype(np.float32), SR)
print("mixed", vid, round(TOTAL, 1))
