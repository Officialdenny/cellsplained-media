import json, math, os, random, subprocess, sys
import numpy as np, cairo

W, H, FPS = 1080, 1920, 30
META = json.load(open("vo3.json"))
LINES = META["lines"]
TAIL = 1.1
os.makedirs("scenes4", exist_ok=True)

BG_IN = (0.11, 0.15, 0.32); BG_OUT = (0.03, 0.04, 0.11)
YEL = (1.0, 0.82, 0.18); TEAL = (0.30, 0.92, 0.86); PINK = (1.0, 0.42, 0.52)
BONE = (0.97, 0.91, 0.80); BONE_D = (0.55, 0.47, 0.40); WHITE = (1, 1, 1)
RED = (1.0, 0.25, 0.30); GREEN = (0.30, 0.90, 0.45); MUTE = (0.62, 0.68, 0.82)
SANS = "Poppins"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c = 2.0
    return max(1e-3, 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2)
def lerp(a, b, k): return a + (b - a) * k
def win(t, a, d=0.3): return ease((t - a) / d)

def scene_bounds(i):
    s = LINES[i]["start"]
    e = LINES[i + 1]["start"] if i + 1 < len(LINES) else META["total"] + TAIL
    return s, e - s

def wt(i, phrase):
    """seconds from scene i start to where phrase is spoken"""
    L = LINES[i]
    for s in L["sents"]:
        idx = s["text"].lower().find(phrase.lower())
        if idx >= 0:
            return s["start"] - L["start"] + s["dur"] * (idx + 1) / (len(s["text"]) + 4)
    raise KeyError(phrase)

# ---------- drawing helpers ----------
def font(cr, size, bold=True):
    cr.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)

def stext(cr, s, x, y, size, fill=WHITE, stroke=(0, 0, 0), sw=12, align="c", alpha=1.0, bold=True):
    font(cr, size, bold)
    ext = cr.text_extents(s)
    if align == "c": x -= ext.x_advance / 2
    elif align == "r": x -= ext.x_advance
    cr.new_path(); cr.move_to(x, y); cr.text_path(s)
    if sw:
        cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(sw)
        cr.set_source_rgba(*stroke, alpha); cr.stroke_preserve()
    cr.set_source_rgba(*fill, alpha); cr.fill()
    return ext.x_advance

def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()

def glow_circle(cr, x, y, r, col, a=0.35):
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill()

def wobble(cr, cx, cy, r, t, amt=0.03):
    cr.new_path()
    for k in range(61):
        a = k / 60 * 2 * math.pi
        rr = r * (1 + amt * math.sin(3 * a + t * 2.3) + amt * .6 * math.sin(5 * a - t * 1.7))
        (cr.line_to if k else cr.move_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    cr.close_path()

def face(cr, x, y, r, mood, t, seed=0.0, body=TEAL):
    ex, ey, er = r * 0.36, -r * 0.08, r * 0.22
    blink = ((t * 0.8 + seed) % 3.1) < 0.12
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "shock": er *= 1.35
    if mood == "worried": er *= 1.15
    for s in (-1, 1):
        cx = x + s * ex
        if blink or mood == "sleepy":
            cr.new_path(); cr.set_line_width(max(2, r * 0.09)); cr.set_source_rgb(0.05, 0.05, 0.1)
            cr.arc(cx, y + ey, er * 0.8, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
            continue
        cr.new_path(); cr.arc(cx, y + ey, er, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill()
        pr = er * (0.38 if mood in ("shock", "worried") else 0.55)
        lx = math.sin(t * 0.9 + seed) * er * 0.25
        cr.new_path(); cr.arc(cx + lx, y + ey + er * 0.12, pr, 0, 2 * math.pi); cr.set_source_rgb(0.05, 0.05, 0.1); cr.fill()
        cr.new_path(); cr.arc(cx + lx - pr * 0.35, y + ey - pr * 0.2, pr * 0.3, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill()
        if mood == "chill":   # lazy eyelids
            cr.new_path(); cr.rectangle(cx - er - 1, y + ey - er - 1, 2 * er + 2, er * 1.05); cr.set_source_rgb(*body); cr.fill()
            cr.new_path(); cr.set_line_width(max(2, r * 0.07)); cr.set_source_rgb(0.05, 0.05, 0.1)
            cr.move_to(cx - er, y + ey + 0.05 * er); cr.line_to(cx + er, y + ey + 0.05 * er); cr.stroke()
        if mood == "worried":
            cr.new_path(); cr.set_line_width(max(2, r * 0.07)); cr.set_source_rgb(0.05, 0.05, 0.1)
            cr.move_to(cx - s * er * 0.9, y + ey - er * 1.5); cr.line_to(cx + s * er * 0.6, y + ey - er * 1.9); cr.stroke()
    my = y + r * 0.38
    cr.new_path(); cr.set_source_rgb(0.05, 0.05, 0.1); cr.set_line_width(max(2, r * 0.09))
    if mood in ("happy", "chill"):
        cr.arc(x, my - r * 0.12, r * 0.22, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
    elif mood == "shock":
        cr.save(); cr.translate(x, my); cr.scale(1, 1.3); cr.arc(0, 0, r * 0.15, 0, 2 * math.pi); cr.restore(); cr.fill()
    elif mood == "worried":
        cr.move_to(x - r * .2, my)
        for k in range(1, 9): cr.line_to(x - r * .2 + k * r * .05, my + (r * .04 if k % 2 else -r * .04))
        cr.stroke()
    elif mood == "sleepy":
        cr.arc(x, my, r * 0.07, 0, 2 * math.pi); cr.fill()

def gas(cr, x, y, r, mood, t, seed, a=1.0, col=TEAL):
    if a <= 0.01: return
    cr.push_group()
    glow_circle(cr, x, y, r * 2.0, col, 0.35)
    cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill()
    cr.new_path(); cr.arc(x - r * .38, y - r * .42, r * .22, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .7); cr.fill()
    face(cr, x, y + r * 0.05, r, mood, t, seed, col)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def hero(cr, x, y, r, mood, t, a=1.0):
    if r < 1: return
    cr.push_group()
    glow_circle(cr, x, y, r * 2.2, TEAL, 0.45)
    wobble(cr, x, y, r, t, 0.035)
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r)
    g.add_color_stop_rgb(0, 0.95, 1, 1); g.add_color_stop_rgb(1, 0.45, 0.85, 0.95)
    cr.set_source(g); cr.fill_preserve()
    cr.set_line_width(max(2, r * 0.07)); cr.set_source_rgb(1, 1, 1); cr.stroke()
    cr.new_path(); cr.arc(x - r * .4, y - r * .45, r * .16, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .9); cr.fill()
    face(cr, x, y + r * .08, r * 0.8, mood, t, 1.3, (0.6, 0.9, 0.97))
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def bone(cr, cx, top, bottom, up, tint=BONE, line=BONE_D):
    w = 150
    cr.new_path(); cr.set_line_width(8); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if up:
        cr.move_to(cx - w / 2, top); cr.line_to(cx - w / 2, bottom - 60)
        cr.curve_to(cx - w / 2 - 30, bottom + 10, cx + w / 2 + 30, bottom + 10, cx + w / 2, bottom - 60)
        cr.line_to(cx + w / 2, top)
    else:
        cr.move_to(cx - w / 2, bottom); cr.line_to(cx - w / 2, top + 50)
        cr.curve_to(cx - w / 2 - 35, top - 25, cx - 40, top + 15, cx, top + 12)
        cr.curve_to(cx + 40, top + 15, cx + w / 2 + 35, top - 25, cx + w / 2, top + 50)
        cr.line_to(cx + w / 2, bottom)
    g = cairo.LinearGradient(cx - w / 2, 0, cx + w / 2, 0)
    g.add_color_stop_rgb(0, *[c * .82 for c in tint]); g.add_color_stop_rgb(.4, *tint); g.add_color_stop_rgb(1, *[c * .75 for c in tint])
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(*line); cr.stroke()

JX, JY = 540, 960
GAS = [(random.Random(i).uniform(-125, 125), random.Random(i * 7 + 1).uniform(-45, 45),
        random.Random(i * 3 + 2).uniform(0, 6.28)) for i in range(14)]

def capsule(cr, sep, t, pulse=0.0):
    hgt = 220 + sep * 2
    for k, a in ((26, .08), (14, .14)):
        rrect(cr, JX - 180 - k, JY - hgt / 2 - k, 360 + 2 * k, hgt + 2 * k, 75 + k)
        cr.set_source_rgba(*TEAL, a + 0.15 * pulse); cr.fill()
    rrect(cr, JX - 180, JY - hgt / 2, 360, hgt, 75)
    cr.set_source_rgba(0.12, 0.45, 0.50, 0.85); cr.fill_preserve()
    cr.set_line_width(5); cr.set_source_rgba(*TEAL, 0.9); cr.stroke()

def joint(cr, t, sep=0.0, mood="happy", gas_a=1.0, converge=0.0, pulse=0.0, bones=True):
    capsule(cr, sep, t, pulse)
    if bones:
        bone(cr, JX, JY - 640, JY - 28 - sep, True)
        bone(cr, JX, JY + 28 + sep, JY + 640, False)
    for n, (dx, dy, ph) in enumerate(GAS):
        x = JX + dx + 7 * math.sin(t * 1.4 + ph)
        y = JY + dy * (0.55 + sep / 90) + 6 * math.cos(t * 1.2 + ph)
        if abs(dx) < 80 and abs(y - JY) < 22 + sep: x += math.copysign(70, dx)
        x, y = lerp(x, JX, converge), lerp(y, JY, converge)
        gas(cr, x, y, 17, mood, t, ph, gas_a * (1 - converge))

# ---------- background & particles ----------
rng = np.random.default_rng(3)
PARTS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 7), rng.uniform(10, 40), rng.uniform(0, 6)) for _ in range(38)]
GRAIN = []
for _ in range(4):
    n = (rng.random((H, W)) * 255).astype(np.uint8)
    a = np.zeros((H, W, 4), np.uint8); a[..., 0] = a[..., 1] = a[..., 2] = n; a[..., 3] = 255
    GRAIN.append((cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, W, H), a))

def background(cr, T, tint=None):
    g = cairo.RadialGradient(W / 2, H * 0.45, 100, W / 2, H * 0.5, 1300)
    g.add_color_stop_rgb(0, *(tint or BG_IN)); g.add_color_stop_rgb(1, *BG_OUT)
    cr.set_source(g); cr.paint()
    for (x, y, r, sp, ph) in PARTS:
        yy = (y - T * sp) % (H + 40) - 20
        xx = x + 18 * math.sin(T * 0.3 + ph)
        cr.new_path(); cr.arc(xx, yy, r, 0, 2 * math.pi)
        cr.set_source_rgba(*TEAL, 0.10 + 0.08 * math.sin(T + ph)); cr.fill()

# ---------- camera ----------
def cam_at(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            k = eio((t - a[0]) / max(1e-3, b[0] - a[0]))
            return tuple(lerp(p, q, k) for p, q in zip(a[1:], b[1:]))
    return keys[-1][1:]

def apply_cam(cr, t, keys, hits):
    cx, cy, z = cam_at(keys, t)
    z *= 1 + 0.10 * (1 - ease(t / 0.35))       # whip-in at scene start
    z *= 1 + 0.012 * t                           # constant slow push
    sx = sy = 0.0
    for (ht, amp) in hits:
        if 0 <= t - ht < 0.45:
            dec = (1 - (t - ht) / 0.45) ** 2
            z *= 1 + 0.07 * amp * dec
            sx += amp * 18 * dec * math.sin((t - ht) * 75)
            sy += amp * 14 * dec * math.cos((t - ht) * 61)
    cr.translate(W / 2 + sx, H / 2 + sy); cr.scale(z, z); cr.translate(-cx, -cy)

def flash(cr, t, ht, a=0.7, col=WHITE):
    if 0 <= t - ht < 0.35:
        cr.set_source_rgba(*col, a * (1 - (t - ht) / 0.35)); cr.paint()

def burst(cr, x, y, t, ht, col=YEL, n=12, r0=150, r1=330):
    if 0 <= t - ht < 0.5:
        k = ease((t - ht) / 0.5)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_width(12 * (1 - k) + 2)
        cr.set_source_rgba(*col, 1 - k)
        for j in range(n):
            a = j / n * 2 * math.pi + 0.2
            cr.new_path(); cr.move_to(x + lerp(r0, r1, k * .6) * math.cos(a), y + lerp(r0, r1, k * .6) * math.sin(a))
            cr.line_to(x + lerp(r0, r1, k) * math.cos(a), y + lerp(r0, r1, k) * math.sin(a)); cr.stroke()

def stamp(cr, s, x, y, t, at, size=150, col=YEL, rot=-0.08, hold=99):
    if t < at or t > at + hold: return
    k = back((t - at) / 0.28)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(k, k)
    stext(cr, s, 0, size * 0.35, size, col, (0.05, 0.05, 0.12), size * 0.12)
    cr.restore()

def label(cr, s, x, y, t, at, size=46, col=WHITE, bg=(0.05, 0.06, 0.14), tx=None, ty=None):
    if t < at: return
    k = back((t - at) / 0.3)
    font(cr, size)
    w = cr.text_extents(s).x_advance + 50
    if tx is not None:
        cr.set_line_width(4); cr.set_source_rgba(*col, clamp(k)); cr.new_path()
        cr.move_to(x, y); cr.line_to(tx, ty); cr.stroke()
        cr.new_path(); cr.arc(tx, ty, 8, 0, 2 * math.pi); cr.fill()
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    rrect(cr, -w / 2, -size * 0.95, w, size * 1.5, size * 0.6); cr.set_source_rgba(*bg, 0.9); cr.fill_preserve()
    cr.set_line_width(4); cr.set_source_rgb(*col); cr.stroke()
    stext(cr, s, 0, size * 0.1, size, col, sw=0)
    cr.restore()

def arrow(cr, x, y, dy, col, a):
    cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.set_source_rgba(*col, a); cr.new_path()
    cr.move_to(x, y); cr.line_to(x, y + dy); cr.stroke()
    s = 1 if dy > 0 else -1
    cr.new_path(); cr.move_to(x - 40, y + dy - s * 40); cr.line_to(x, y + dy); cr.line_to(x + 40, y + dy - s * 40); cr.stroke()

# ---------- scenes: each returns (camera keys, hits) via spec(), draws world via draw_w, screen via draw_s ----------
class S0:
    def spec(self, d):
        self.ta = wt(0, "doesn't give"); self.ts = wt(0, "sixty years"); self.tq = wt(0, "what is that")
        return [(0, JX, JY, 0.62), (self.tq, JX, JY, 0.62), (self.tq + .5, JX, JY, 1.15), (d, JX, JY, 1.2)], [(0.05, 1.4), (self.ta + .6, .9), (self.ts, .6), (self.tq + .3, 1.5)]
    def w(self, cr, t, d):
        if t > self.ta:
            k = win(t, self.ta, .4)
            cr.push_group(); joint(cr, t, mood="worried" if t < self.tq else "shock"); cr.pop_group_to_source(); cr.paint_with_alpha(k)
    def s(self, cr, t, d):
        if t < self.ta + .2:
            a = 1 - win(t, self.ta, .25)
            c1 = back(t / .28)
            sh = 10 * math.sin(t * 50) * clamp(1 - (t - .5) / .5) if t > .5 else 0
            cr.save(); cr.translate(W / 2, 760); cr.scale(c1, c1)
            stext(cr, "YOUR MUM", 0, 0, 150, WHITE, sw=22, alpha=a); cr.restore()
            c2 = back((t - .5) / .25)
            cr.save(); cr.translate(W / 2 + sh, 990); cr.scale(c2, c2); cr.rotate(-0.05)
            stext(cr, "LIED.", 0, 0, 260, RED, sw=30, alpha=a); cr.restore()
        if self.ta < t < self.tq + .1:
            a = 1 - win(t, self.tq, .2)
            k = back((t - self.ta - .1) / .3)
            cr.save(); cr.translate(W / 2, 470); cr.scale(k, k)
            w = stext(cr, "ARTHRITIS", 0, 0, 120, WHITE, sw=18, alpha=a)
            st = clamp((t - self.ta - .6) / .25)
            if st > 0:
                cr.new_path(); cr.set_line_width(18); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*RED, a)
                cr.move_to(-w / 2 - 20, -40); cr.line_to(-w / 2 - 20 + (w + 40) * st, -30); cr.stroke()
            cr.restore()
            stamp(cr, "MYTH", 820, 620, t, self.ta + .6, 120, RED, 0.18, hold=self.tq - self.ta - .5)
            if t > self.ts:
                yrs = int(60 * eio((t - self.ts) / .9))
                stamp(cr, f"{yrs} YEARS", W / 2, 1300, t, self.ts, 110, YEL, -0.04, hold=self.tq - self.ts)
        if t > self.tq:
            k = back((t - self.tq) / .3); bob = 8 * math.sin(t * 7)
            cr.save(); cr.translate(W / 2, 520 + bob); cr.scale(k, k)
            stext(cr, "?", 0, 60, 260, YEL, sw=30); cr.restore()
        burst(cr, W / 2, H / 2, t, self.tq + .3, YEL, 14, 220, 520)
        flash(cr, t, self.tq + .3, 0.6)

class S1:
    def spec(self, d):
        self.tc = wt(1, "tiny capsule"); self.tf = wt(1, "synovial")
        return [(0, JX, JY, 0.5), (self.tc - .3, JX, JY, 0.55), (self.tc + .4, JX, JY, 1.05), (self.tf, JX, JY, 1.1), (self.tf + .5, JX + 20, JY, 1.35), (d, JX + 20, JY, 1.4)], [(self.tc, .5), (self.tf, .6)]
    def w(self, cr, t, d):
        pulse = 0.5 + 0.5 * math.sin(t * 6) if t > self.tc else 0
        joint(cr, t, mood="happy", pulse=pulse)
        label(cr, "KNUCKLE JOINT", JX + 150, JY - 430, t, 0.3, 46, YEL, tx=JX + 60, ty=JY - 300)
        label(cr, "SYNOVIAL FLUID", JX + 130, JY + 250, t, self.tf, 34, TEAL, tx=JX + 140, ty=JY + 80)

class S2:
    def spec(self, d):
        self.tg = wt(2, "dissolved"); self.tm = wt(2, "minding")
        return [(0, JX + 20, JY, 1.4), (self.tg, JX, JY, 2.6), (self.tm, JX - 40, JY, 2.8), (d, JX + 40, JY, 3.0)], [(self.tg + .2, .5)]
    def w(self, cr, t, d):
        mood = "chill" if t > self.tm - .2 else "happy"
        joint(cr, t, mood=mood)
        names = ["CO2", "N2", "CO2", "N2"]
        for n, (dx, dy, ph) in enumerate(GAS[:4]):
            at = self.tg + 0.35 + n * 0.25
            if t > at:
                x = JX + dx + 7 * math.sin(t * 1.4 + ph); y = JY + dy * .55 + 6 * math.cos(t * 1.2 + ph)
                if abs(dx) < 80 and abs(y - JY) < 22: x += math.copysign(70, dx)
                k = back((t - at) / .25)
                cr.save(); cr.translate(x, y - 34); cr.scale(k * .5, k * .5)
                stext(cr, names[n], 0, 0, 34, YEL, sw=8); cr.restore()
    def s(self, cr, t, d):
        stamp(cr, "DISSOLVED GAS", W / 2, 470, t, self.tg + 0.1, 92, TEAL, -0.03)

class S3:
    def spec(self, d):
        self.tp = wt(3, "pull"); self.tb = wt(3, "bigger"); self.td = wt(3, "pressure drops")
        return [(0, JX, JY, 1.2), (.6, JX, JY, 0.85), (self.td, JX, JY, 0.9), (d, JX, JY, 1.2)], [(self.td, .6), (d - .4, .9)]
    def sep(self, t): return 50 * eio((t - self.tp) / max(.3, self.tb - self.tp + .4))
    def w(self, cr, t, d):
        mood = "worried" if t > self.td - .3 else "happy"
        jit = 4 * math.sin(t * 80) * clamp((t - self.td) / (d - self.td))
        cr.save(); cr.translate(jit, 0)
        joint(cr, t, sep=self.sep(t), mood=mood)
        cr.restore()
        a = win(t, self.tp, .3)
        arrow(cr, JX, JY - 520, -170, PINK, a); arrow(cr, JX, JY + 520, 170, PINK, a)
    def s(self, cr, t, d):
        # pressure gauge HUD
        gx, gy, gr = 840, 560, 120
        a = win(t, self.tp - .3, .4)
        cr.new_path(); cr.arc(gx, gy, gr + 14, 0, 2 * math.pi); cr.set_source_rgba(0.05, 0.06, 0.14, .85 * a); cr.fill()
        cr.new_path(); cr.set_line_width(18); cr.set_line_cap(cairo.LINE_CAP_BUTT)
        for k, col in enumerate((RED, YEL, GREEN)):
            cr.new_path(); cr.arc(gx, gy, gr - 20, math.pi * (0.8 + k * .47), math.pi * (0.8 + (k + 1) * .47)); cr.set_source_rgba(*col, a); cr.stroke()
        p = eio((t - self.td + .5) / 1.6)
        ang = math.pi * (2.0 - 1.15 * p) + 0.04 * math.sin(t * 40) * p
        cr.new_path(); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(1, 1, 1, a)
        cr.move_to(gx, gy); cr.line_to(gx + (gr - 30) * math.cos(ang), gy + (gr - 30) * math.sin(ang)); cr.stroke()
        stext(cr, "PRESSURE", gx, gy + gr + 60, 40, WHITE, sw=8, alpha=a)
        stamp(cr, "DROPPING!", gx, gy + gr + 120, t, self.td + .2, 52, RED, 0.0)
        # red warning pulse
        if t > self.td:
            w = 0.18 * (0.5 + 0.5 * math.sin(t * 12)) * clamp((t - self.td) / 1)
            g = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1200)
            g.add_color_stop_rgba(0, *RED, 0); g.add_color_stop_rgba(1, *RED, w)
            cr.set_source(g); cr.paint()

class S4:
    def spec(self, d):
        self.tr = wt(4, "rushes"); self.tb = wt(4, "forms a bubble") + .25; self.tc = wt(4, "crack you hear")
        return [(0, JX, JY, 1.2), (self.tb, JX, JY, 1.25), (self.tb + .3, JX, JY, 1.7), (d, JX, JY, 1.75)], [(0.0, 1.0), (self.tb, 1.8), (self.tc, .7)]
    def w(self, cr, t, d):
        conv = eio((t - self.tr) / max(.2, self.tb - self.tr))
        joint(cr, t, sep=50, mood="shock", converge=conv)
        if t > self.tb:
            r = 85 * back((t - self.tb) / .4)
            hero(cr, JX, JY, r, "happy", t)
        if t > self.tc:   # sound rings
            for j in range(3):
                k = ((t - self.tc) * 0.9 + j / 3) % 1
                cr.new_path(); cr.arc(JX, JY, 110 + 330 * k, 0, 2 * math.pi)
                cr.set_line_width(6); cr.set_source_rgba(*YEL, 0.7 * (1 - k)); cr.stroke()
    def s(self, cr, t, d):
        burst(cr, W / 2, H / 2, t, self.tb, YEL, 16, 220, 560)
        flash(cr, t, self.tb, 0.8)
        stamp(cr, "POP!", 800, 640, t, self.tb, 150, YEL, 0.12)
        stamp(cr, "CAVITATION", W / 2, 1230, t, self.tb + 0.6, 84, TEAL, -0.04, hold=self.tc - self.tb - .5)

class S5:
    def spec(self, d):
        self.ty = wt(5, "2015"); self.tpu = wt(5, "and pulled"); self.tb = wt(5, "bubble showed") + .2
        return [(0, JX, JY, 0.8), (self.ty, JX, JY, 0.85), (self.tb, JX, JY, 1.0), (self.tb + .4, JX, JY, 1.55), (d, JX, JY, 1.6)], [(self.ty, .6), (self.tb, 1.2)]
    def w(self, cr, t, d):
        R = 400
        a = win(t, 0.05, .4)
        glow_circle(cr, JX, JY, R + 120, TEAL, 0.25 * a)
        cr.new_path(); cr.arc(JX, JY, R, 0, 2 * math.pi); cr.set_source_rgba(0.02, 0.02, 0.03, a); cr.fill()
        cr.save(); cr.new_path(); cr.arc(JX, JY, R - 8, 0, 2 * math.pi); cr.clip()
        sep = 30 * eio((t - self.tpu) / .6)
        for (y0, y1) in ((JY - 470, JY - 40 - sep), (JY + 40 + sep, JY + 470)):
            g = cairo.LinearGradient(JX - 95, 0, JX + 95, 0)
            g.add_color_stop_rgba(0, .5, .5, .5, 0); g.add_color_stop_rgba(.5, .82, .82, .82, a); g.add_color_stop_rgba(1, .5, .5, .5, 0)
            cr.new_path(); rrect(cr, JX - 95, y0, 190, y1 - y0, 70); cr.set_source(g); cr.fill()
        if t > self.tb:
            b = ease((t - self.tb) / .3)
            cr.new_path(); cr.arc(JX, JY, 48 * b, 0, 2 * math.pi); cr.set_source_rgb(0, 0, 0); cr.fill()
        sy = JY - R + ((t * 420) % (2 * R))
        g = cairo.LinearGradient(0, sy - 60, 0, sy)
        g.add_color_stop_rgba(0, *TEAL, 0); g.add_color_stop_rgba(1, *TEAL, .6)
        cr.new_path(); cr.rectangle(JX - R, sy - 60, 2 * R, 62); cr.set_source(g); cr.fill()
        cr.restore()
        cr.new_path(); cr.arc(JX, JY, R, 0, 2 * math.pi); cr.set_line_width(10); cr.set_source_rgba(*TEAL, a); cr.stroke()
        if t > self.tb + .2:
            k = win(t, self.tb + .2, .3); rr = 80 + 10 * math.sin(t * 8)
            cr.new_path(); cr.arc(JX, JY, rr, 0, 2 * math.pi); cr.set_line_width(6); cr.set_source_rgba(*YEL, k); cr.stroke()
            for s in range(4):
                an = s * math.pi / 2
                cr.new_path(); cr.move_to(JX + (rr + 10) * math.cos(an), JY + (rr + 10) * math.sin(an))
                cr.line_to(JX + (rr + 40) * math.cos(an), JY + (rr + 40) * math.sin(an)); cr.stroke()
    def s(self, cr, t, d):
        if (t * 1.5) % 1 < .6:
            cr.new_path(); cr.arc(110, 300, 16, 0, 2 * math.pi); cr.set_source_rgb(*RED); cr.fill()
        stext(cr, "REC", 140, 314, 40, WHITE, sw=0, align="l")
        stext(cr, f"00:{int(t)%60:02d}:{int(t*30)%30:02d}", W - 80, 314, 36, WHITE, sw=0, align="r", bold=False)
        stamp(cr, "REAL MRI · 2015", W / 2, 470, t, self.ty, 76, YEL, -0.03)
        stamp(cr, "THE BUBBLE", W / 2, 1270, t, self.tb + .3, 80, YEL, 0.05)
        a = win(t, self.ty + .3, .4)
        stext(cr, "Kawchuk et al., PLOS ONE (2015)", W / 2, 1830, 30, MUTE, sw=0, alpha=a, bold=False)

class S6:
    def spec(self, d):
        self.tg = wt(6, "the gas needs"); self.tw = wt(6, "twenty")
        return [(0, JX, JY, 1.3), (1.2, JX, JY, 1.0), (self.tg, JX, JY, 0.95), (d, JX, JY, 1.15)], [(0.4, .6), (self.tw, .7)]
    def w(self, cr, t, d):
        p = eio((t - self.tg) / max(.5, d - self.tg - .6))
        joint(cr, t, sep=50 - 50 * p, mood="sleepy", gas_a=p, bones=True)
        hero(cr, JX, JY, 85 * (1 - p) + 0.5, "sleepy", t, 1 - p * .3)
        if p < .9:
            for j in range(3):
                k = (t * .6 + j / 3) % 1
                stext(cr, "z", JX + 90 + 70 * k, JY - 80 - 140 * k, 40 + 30 * k, WHITE, sw=6, alpha=(1 - k) * (1 - p))
    def s(self, cr, t, d):
        a = win(t, 0.2, .3)
        cx, cy, R = W / 2, 470, 120
        cr.new_path(); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.set_source_rgba(0.05, 0.06, 0.14, .9 * a); cr.fill()
        cr.new_path(); cr.set_line_width(16); cr.set_source_rgba(1, 1, 1, .15 * a); cr.arc(cx, cy, R - 14, 0, 2 * math.pi); cr.stroke()
        p = eio((t - self.tg) / max(.5, d - self.tg - .6))
        if p > 0.002:
            cr.new_path(); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*YEL, a)
            cr.arc(cx, cy, R - 14, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); cr.stroke()
        stext(cr, f"{int(20 * p):02d}:00", cx, cy + 22, 60, WHITE, sw=0, alpha=a)
        stamp(cr, "20 MIN", W / 2, 1230, t, self.tw, 110, YEL, -0.05)
        if t < self.tg:
            stamp(cr, "NOT YET", W / 2, 700, t, 0.6, 90, RED, 0.06, hold=self.tg - .7)

class S7:
    def spec(self, d):
        self.tl = wt(7, "just his left"); self.ts = wt(7, "sixty"); self.tn = wt(7, "neither hand")
        return [(0, W / 2, H / 2, 1.0), (d, W / 2, H / 2, 1.06)], [(0.1, .8), (self.tn, .9), (self.tn + .3, .6)]
    def w(self, cr, t, d):
        cards = [("LEFT HAND", PINK, self.tl), ("RIGHT HAND", TEAL, self.tl + .5)]
        for j, (h, col, at) in enumerate(cards):
            k = back((t - at) / .35)
            if t < at: continue
            x = 110 + j * 460; y = 640
            cr.save(); cr.translate(x + 200, y + 320); cr.scale(k, k); cr.translate(-(x + 200), -(y + 320))
            glow_circle(cr, x + 200, y + 300, 380, col, 0.18)
            rrect(cr, x, y, 400, 620, 44); cr.set_source_rgb(0.08, 0.10, 0.22); cr.fill_preserve()
            cr.set_line_width(7); cr.set_source_rgb(*col); cr.stroke()
            stext(cr, h, x + 200, y + 90, 50, col, sw=0)
            if j == 0:
                yrs = int(60 * eio((t - self.ts + .5) / 1.2))
                stext(cr, f"{yrs}+", x + 200, y + 250, 130, WHITE, sw=0)
                stext(cr, "years cracked", x + 200, y + 315, 40, MUTE, sw=0, bold=False)
            else:
                stext(cr, "barely", x + 200, y + 230, 74, WHITE, sw=0)
                stext(cr, "cracked", x + 200, y + 305, 40, MUTE, sw=0, bold=False)
            ct = self.tn + .15 + j * .3
            if t > ct:
                c = back((t - ct) / .3)
                cr.save(); cr.translate(x + 200, y + 450); cr.scale(c, c)
                glow_circle(cr, 0, 0, 120, GREEN, .4)
                cr.new_path(); cr.arc(0, 0, 62, 0, 2 * math.pi); cr.set_source_rgb(*GREEN); cr.fill()
                cr.new_path(); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(1, 1, 1)
                cr.move_to(-28, 2); cr.line_to(-6, 24); cr.line_to(30, -20); cr.stroke(); cr.restore()
                stext(cr, "no arthritis", x + 200, y + 575, 40, GREEN, sw=0, alpha=clamp(c))
            cr.restore()
    def s(self, cr, t, d):
        if t < self.tl + .2:
            sh = 8 * math.sin(t * 30) * clamp(1 - t / .8)
            c = back(t / .3)
            cr.save(); cr.translate(W / 2 + sh, 900); cr.scale(c, c)
            stext(cr, "THAT DOCTOR?", 0, 0, 112, YEL, sw=18, alpha=1 - win(t, self.tl, .2)); cr.restore()
        else:
            stext(cr, "THE 60-YEAR TEST", W / 2, 520, 80, YEL, sw=14, alpha=win(t, self.tl, .3))
        a = win(t, self.ts, .4)
        stext(cr, "Dr Donald Unger · Arthritis & Rheumatism, 1998", W / 2, 1830, 30, MUTE, sw=0, alpha=a, bold=False)
        if t > self.tn + 1.0:
            k = back((t - self.tn - 1.0) / .3)
            cr.save(); cr.translate(W / 2, 1385); cr.scale(k, k)
            rrect(cr, -250, -40, 500, 70, 35); cr.set_source_rgb(*YEL); cr.fill()
            stext(cr, "Won an Ig Nobel Prize", 0, 12, 36, (0.05, 0.05, 0.12), sw=0); cr.restore()

class S8:
    def spec(self, d):
        self.tt = wt(8, "try"); self.tb = wt(8, "bet it"); self.tc = wt(8, "comment")
        self.tl = LINES[8]["dur"] + 0.15
        return [(0, JX, JY, 1.3), (self.tt, JX, JY, 1.0), (self.tc, JX, JY, 0.75), (d, JX, JY, 0.7)], [(self.tb + .5, .9), (self.tl, 1.6)]
    def w(self, cr, t, d):
        if t > self.tl: return
        sep = 30 * clamp(math.sin(clamp((t - self.tt) / 1.4) * math.pi))
        joint(cr, t, sep=sep, mood="sleepy", gas_a=0.6)
        hero(cr, JX, JY, 22, "sleepy", t)
        a = win(t, self.tt, .3) * (1 - win(t, self.tb + .3, .3))
        arrow(cr, JX, JY - 520, -150, PINK, a); arrow(cr, JX, JY + 520, 150, PINK, a)
    def s(self, cr, t, d):
        if t > self.tl:   # loop back to the opening
            flash(cr, t, self.tl, 0.9)
            c1 = back((t - self.tl) / .25)
            cr.save(); cr.translate(W / 2, 760); cr.scale(c1, c1); stext(cr, "YOUR MUM", 0, 0, 150, WHITE, sw=22); cr.restore()
            c2 = back((t - self.tl - .3) / .25)
            cr.save(); cr.translate(W / 2, 990); cr.scale(c2, c2); cr.rotate(-0.05); stext(cr, "LIED.", 0, 0, 260, RED, sw=30); cr.restore()
            return
        stamp(cr, "NOPE.", W / 2, 520, t, self.tb + .5, 140, RED, -0.06)
        if t > self.tc:
            k = back((t - self.tc) / .3); bob = 10 * math.sin(t * 8)
            cr.save(); cr.translate(W / 2, 1180 + bob); cr.scale(k, k)
            rrect(cr, -260, -70, 520, 120, 60); cr.set_source_rgb(*PINK); cr.fill()
            cr.new_path(); cr.move_to(-120, 48); cr.line_to(-150, 95); cr.line_to(-80, 48); cr.fill()
            stext(cr, "COMMENT BELOW", 0, 14, 52, WHITE, sw=0); cr.restore()

SCENES = [S0(), S1(), S2(), S3(), S4(), S5(), S6(), S7(), S8()]

# ---------- captions ----------
def cap_chunks(i):
    L = LINES[i]; out = []
    for s in L["sents"]:
        words = s["text"].split(); tot = sum(len(w) + 1 for w in words) + 3
        c = 0; cur = []
        for w in words:
            cur.append((w, s["start"] - L["start"] + s["dur"] * c / tot)); c += len(w) + 1
            if len(cur) >= 3 or w[-1] in ",.?!":
                out.append(cur); cur = []
        if cur: out.append(cur)
    res = []
    for n, ch in enumerate(out):
        end = out[n + 1][0][1] if n + 1 < len(out) else L["dur"] + 0.25
        res.append((ch, ch[0][1], end))
    return res

CAPS = [cap_chunks(i) for i in range(len(LINES))]

def captions(cr, i, t):
    if i == 8 and t > SCENES[8].tl: return
    for ws, a, b in CAPS[i]:
        if a <= t < b:
            pop = back((t - a) / 0.15)
            font(cr, 96)
            words = [w.upper() for w, _ in ws]
            sp = cr.text_extents(" ").x_advance
            widths = [cr.text_extents(w).x_advance for w in words]
            total = sum(widths) + sp * (len(words) - 1)
            size = 96 if total < 960 else 96 * 960 / total
            font(cr, size); widths = [cr.text_extents(w).x_advance for w in words]; sp = cr.text_extents(" ").x_advance
            total = sum(widths) + sp * (len(words) - 1)
            x = W / 2 - total / 2; y = 1560
            cr.save(); cr.translate(W / 2, y - 35); cr.scale(.8 + .2 * pop, .8 + .2 * pop); cr.translate(-W / 2, -(y - 35))
            nxt = [wt_ for _, wt_ in ws[1:]] + [b]
            for (w, (_, wt_), wd, we) in zip(words, ws, widths, nxt):
                on = wt_ <= t < we
                stext(cr, w, x, y, size, YEL if on else WHITE, (0, 0, 0), 16, align="l")
                x += wd + sp
            cr.restore()
            break

def hud(cr):
    # brand tag: top-centre, below every app's top UI (TikTok tabs/LIVE, Reels header) and above titles
    txt = "@cellsplained"; font(cr, 34, True); tw = cr.text_extents(txt).x_advance
    w = tw + 80; x0 = (W - w) / 2; y0 = 258
    rrect(cr, x0, y0, w, 58, 29); cr.set_source_rgba(0, 0, 0, .38); cr.fill()
    cr.new_path(); cr.arc(x0 + 32, y0 + 29, 10, 0, 2 * math.pi); cr.set_source_rgba(*TEAL, .9); cr.fill()
    stext(cr, txt, x0 + 52, y0 + 41, 34, WHITE, sw=0, align="l", alpha=.85)

def render_scene(i, preview=None):
    start, d = scene_bounds(i)
    sc = SCENES[i]; keys, hits = sc.spec(d)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    def draw(t, f):
        background(cr, start + t)
        cr.save(); apply_cam(cr, t, keys, hits); sc.w(cr, t, d); cr.restore()
        if hasattr(sc, "s"): sc.s(cr, t, d)
        if not (i == 5 and True): hud(cr) if i != 5 else None
        captions(cr, i, t)
        cr.set_operator(cairo.OPERATOR_SOFT_LIGHT); cr.set_source_surface(GRAIN[f // 2 % 4][0]); cr.paint_with_alpha(0.08)
        cr.set_operator(cairo.OPERATOR_OVER)
        g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .45); cr.set_source(g); cr.paint()
        surf.flush()
    if preview is not None:
        for pt in preview:
            draw(pt, 0); surf.write_to_png(f"p3_{i}_{pt:05.2f}.png")
        return
    n = int(round(d * FPS)); tmp = f"scenes4/s{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        draw(f / FPS, f); p.stdin.write(surf.get_data())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"scenes4/s{i}.mp4")
    print("scene", i, n, flush=True)

def events():
    ev = {"pop": [], "whoosh": [], "ding": [], "chime": [], "tick": [], "riser": [], "buzz": [], "boom": [], "beep": []}
    for i, sc in enumerate(SCENES):
        s, d = scene_bounds(i); sc.spec(d)
        if i: ev["whoosh"].append(s - 0.12)
    g = lambda i, t: scene_bounds(i)[0] + t
    S = SCENES
    ev["boom"] += [g(0, 0.05), g(0, 0.5)]; ev["pop"] += [g(0, S[0].tq + .3), g(4, S[4].tb)]; ev["boom"] += [g(4, S[4].tb)]
    ev["buzz"] += [g(0, S[0].ta + .6), g(8, S[8].tb + .5), g(6, .6)]
    ev["ding"] += [g(0, S[0].ts)]
    ev["ding"] += [g(1, .3), g(1, S[1].tc), g(1, S[1].tf), g(2, S[2].tg + .1), g(4, S[4].tb + .6), g(6, S[6].tw), g(7, S[7].tn + 1.0), g(8, S[8].tc)]
    ev["ding"] += [g(2, S[2].tg + .35 + n * .25) for n in range(4)]
    ev["riser"] += [(g(3, S[3].tp), g(4, S[4].tb))]
    ev["beep"] += [g(5, x) for x in np.arange(0.3, scene_bounds(5)[1], 1.0)] + [g(5, S[5].ty)]
    ev["boom"] += [g(5, S[5].tb)]
    s6, d6 = scene_bounds(6); ev["tick"] += [g(6, x) for x in np.arange(S[6].tg, d6 - .4, 0.25)]
    ev["chime"] += [g(7, S[7].tn + .15), g(7, S[7].tn + .45)]
    ev["boom"] += [g(7, 0.1), g(8, S[8].tl)]; ev["pop"] += [g(8, S[8].tl)]
    ev["total"] = META["total"] + TAIL
    ev["vo_offset"] = 0.0
    json.dump(ev, open("events3.json", "w"), indent=1, default=float)

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for arg in sys.argv[2:]:
            i, t = arg.split(":"); render_scene(int(i), [float(t)])
    elif sys.argv[1] == "events": events()
    else:
        for i in map(int, sys.argv[1:]): render_scene(i)
