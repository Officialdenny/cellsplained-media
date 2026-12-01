import json, math, os, random, subprocess, sys
import numpy as np, cairo

W, H, FPS = 1080, 1920, 30
META = json.load(open(os.environ.get("VO_JSON", "vo_fat.json")))
LINES = META["lines"]
TAIL = 1.1
os.makedirs("scenes_fat", exist_ok=True)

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

# ---------- fat video characters ----------
FAT = (1.0, 0.74, 0.28)
FAT_D = (0.85, 0.50, 0.12)
BLUE = (0.35, 0.65, 1.0)
GREY = (0.62, 0.66, 0.72)
OXR = (1.0, 0.36, 0.36)
LUNG = (1.0, 0.55, 0.62)

def fatcell(cr, x, y, r, mood, t, a=1.0):
    if r < 1 or a <= 0.01: return
    cr.push_group()
    glow_circle(cr, x, y, r * 1.9, FAT, 0.35)
    wobble(cr, x, y, r, t, 0.045)
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r)
    g.add_color_stop_rgb(0, 1, 0.92, 0.6); g.add_color_stop_rgb(1, *FAT)
    cr.set_source(g); cr.fill_preserve()
    cr.set_line_width(max(2, r * 0.06)); cr.set_source_rgb(*FAT_D); cr.stroke()
    # little lipid droplets inside
    for k in range(5):
        an = k * 1.3 + t * 0.4
        cr.new_path(); cr.arc(x + r * .45 * math.cos(an), y + r * .5 * math.sin(an) + r * .15, r * .09, 0, 2 * math.pi)
        cr.set_source_rgba(1, 1, 1, .35); cr.fill()
    cr.new_path(); cr.arc(x - r * .4, y - r * .45, r * .14, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .85); cr.fill()
    face(cr, x, y + r * .02, r * .75, mood, t, 2.1, (1, 0.85, 0.5))
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def co2(cr, x, y, r, t, seed, a=1.0, mood="happy"):
    if a <= 0.01: return
    cr.push_group()
    for s in (-1, 1):
        ox = x + s * r * 1.15
        glow_circle(cr, ox, y, r * 1.2, OXR, .25)
        cr.new_path(); cr.arc(ox, y, r * .62, 0, 2 * math.pi); cr.set_source_rgb(*OXR); cr.fill()
    gas(cr, x, y, r, mood, t, seed, 1.0, GREY)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def o2(cr, x, y, r, t, seed, a=1.0, mood="happy"):
    if a <= 0.01: return
    cr.push_group()
    glow_circle(cr, x, y, r * 2.4, BLUE, .3)
    for s in (-1, 1):
        cr.new_path(); cr.arc(x + s * r * .6, y, r, 0, 2 * math.pi); cr.set_source_rgb(*BLUE); cr.fill()
    face(cr, x, y + r * .05, r * .9, mood, t, seed, BLUE)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def drop(cr, x, y, r, t, seed, a=1.0, mood="happy"):
    if a <= 0.01: return
    cr.push_group()
    glow_circle(cr, x, y, r * 2.2, BLUE, .3)
    cr.new_path(); cr.move_to(x, y - r * 1.9)
    cr.curve_to(x + r * .4, y - r * 1.2, x + r, y - r * .6, x + r, y)
    cr.arc(x, y, r, 0, math.pi)
    cr.curve_to(x - r, y - r * .6, x - r * .4, y - r * 1.2, x, y - r * 1.9)
    g = cairo.LinearGradient(x, y - r * 2, x, y + r)
    g.add_color_stop_rgb(0, .7, .9, 1); g.add_color_stop_rgb(1, *BLUE)
    cr.set_source(g); cr.fill()
    face(cr, x, y + r * .05, r * .85, mood, t, seed, BLUE)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def atom(cr, x, y, r, letter, a=1.0):
    col = {"C": (0.35, 0.37, 0.42), "H": (0.95, 0.95, 0.97), "O": OXR}[letter]
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, col if letter != "C" else TEAL, .25)
    cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve()
    cr.set_line_width(3); cr.set_source_rgba(1, 1, 1, .5); cr.stroke()
    stext(cr, letter, x, y + r * .36, r * 1.0, (0.05, 0.05, 0.1) if letter == "H" else WHITE, sw=0)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def lungs(cr, cx, cy, s, t, breath=0.0, mood="happy", a=1.0):
    cr.push_group()
    k = 1 + 0.06 * breath
    glow_circle(cr, cx, cy, 330 * s, LUNG, .2)
    # trachea
    cr.new_path(); rrect(cr, cx - 22 * s, cy - 300 * s, 44 * s, 200 * s, 18 * s); cr.set_source_rgb(0.9, 0.75, 0.78); cr.fill()
    for sd in (-1, 1):
        cr.save(); cr.translate(cx + sd * 120 * s, cy + 20 * s); cr.scale(k * s, k * s)
        cr.new_path()
        cr.move_to(-sd * 40, -200)
        cr.curve_to(sd * 120, -230, sd * 150, -40, sd * 140, 120)
        cr.curve_to(sd * 130, 200, sd * 20, 210, -sd * 40, 170)
        cr.curve_to(-sd * 70, 60, -sd * 70, -120, -sd * 40, -200)
        cr.close_path()
        g = cairo.LinearGradient(0, -220, 0, 210)
        g.add_color_stop_rgb(0, 1, .72, .76); g.add_color_stop_rgb(1, *LUNG)
        cr.set_source(g); cr.fill_preserve()
        cr.set_line_width(6); cr.set_source_rgb(.85, .35, .45); cr.stroke()
        cr.restore()
        face(cr, cx + sd * 130 * s, cy + 30 * s, 70 * s, mood, t, 3 + sd)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

# triglyceride layout: glycerol backbone (3 C) + 3 tails
def tri_atoms():
    pts = []
    bx, by = JX - 300, JY - 200
    for row in range(3):
        y = by + row * 200
        pts.append((bx, y, "C", 0))
        pts.append((bx + 80, y, "O", 1))
        for k in range(5):
            x = bx + 170 + k * 85
            yy = y + (24 if k % 2 else -24)
            pts.append((x, yy, "C", 2 + k))
            pts.append((x, yy + (-52 if k % 2 == 0 else 52), "H", 2 + k))
    return pts
TRI = tri_atoms()

def draw_tri(cr, t, appear_t, spacing=0.07, explode=0.0, a=1.0):
    # bonds
    if explode < 0.05:
        cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        bx = JX - 300
        for row in range(3):
            y = JY - 200 + row * 200
            k = clamp((t - appear_t - row * 0.25) / 0.6)
            if k <= 0: continue
            cr.set_source_rgba(1, 1, 1, 0.5 * a)
            cr.new_path(); cr.move_to(bx, y)
            xs = [bx + 80] + [bx + 170 + j * 85 for j in range(5)]
            ys = [y] + [y + (24 if j % 2 else -24) for j in range(5)]
            n = int(len(xs) * k) + 1
            for xx, yy in list(zip(xs, ys))[:n]: cr.line_to(xx, yy)
            cr.stroke()
        cr.new_path(); cr.move_to(bx, JY - 200); cr.line_to(bx, JY + 200); cr.set_source_rgba(1, 1, 1, .5 * a); cr.stroke()
    for n, (x, y, L, order) in enumerate(TRI):
        row = n // 12
        at = appear_t + row * 0.25 + order * spacing
        if t < at: continue
        k = back((t - at) / 0.25)
        r = {"C": 30, "O": 28, "H": 18}[L] * k
        if explode > 0:
            ang = (n * 2.399) % (2 * math.pi)
            dist = 420 * ease(explode) + 40 * math.sin(t * 2 + n)
            x = x + math.cos(ang) * dist; y = y + math.sin(ang) * dist * 0.8
        atom(cr, x, y, max(1, r), L, a)

class S0:
    def spec(self, d):
        self.tl = wt(0, "When you lose"); self.tm = wt(0, "through your mouth"); self.tb = wt(0, "breathe it out")
        return [(0, JX, JY, 1.15), (self.tl, JX, JY, 1.0), (self.tm, JX, JY - 80, 0.85), (d, JX, JY - 80, 0.9)], [(0.05, 1.2), (self.tb, 1.6)]
    def w(self, cr, t, d):
        shrink = eio((t - self.tl) / (d - self.tl))
        mood = "happy" if t < self.tm else "shock"
        fatcell(cr, JX, JY + 120, 230 * (1 - 0.45 * shrink), mood, t)
        if t > self.tm:
            for j in range(9):
                k = ((t - self.tm) * 0.55 + j / 9) % 1
                x = JX + 160 * math.sin(j * 2.1 + t) * (0.4 + k)
                y = JY - 40 - 620 * k
                co2(cr, x, y, 24, t, j, a=(1 - k) * win(t, self.tm, .4))
    def s(self, cr, t, d):
        if t < self.tb:
            stamp(cr, "NOBODY TELLS YOU THIS", W / 2, 470, t, 0.1, 74, WHITE, -0.03, hold=self.tb - 0.2)
        else:
            c1 = back((t - self.tb) / .25); c2 = back((t - self.tb - .2) / .25)
            cr.save(); cr.translate(W / 2, 400); cr.scale(c1, c1); stext(cr, "YOU BREATHE OUT", 0, 0, 90, WHITE, sw=16); cr.restore()
            cr.save(); cr.translate(W / 2, 545); cr.scale(c2, c2); cr.rotate(-0.04); stext(cr, "YOUR FAT", 0, 0, 158, YEL, sw=24); cr.restore()
        burst(cr, W / 2, 480, t, self.tb + .2, YEL, 14, 220, 520)
        flash(cr, t, self.tb, 0.6)

class S1:
    def spec(self, d):
        self.th = wt(1, "a hundred"); self.te = wt(1, "energy, or heat")
        return [(0, W / 2, H / 2, 1.0), (d, W / 2, H / 2, 1.05)], [(self.th, .6), (self.te, .9)]
    def w(self, cr, t, d):
        # three cute confused people icons (heads) for experts
        if t > self.th:
            for j, (lab, col) in enumerate((("DOCTORS", PINK), ("DIETITIANS", TEAL), ("TRAINERS", YEL))):
                k = back((t - self.th - j * .2) / .3)
                x = 230 + j * 310; y = 640
                cr.save(); cr.translate(x, y); cr.scale(k, k)
                glow_circle(cr, 0, 0, 130, col, .2)
                cr.new_path(); cr.arc(0, 0, 70, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill()
                face(cr, 0, 4, 56, "worried", t, j, col)
                stext(cr, lab, 0, 125, 34, WHITE, sw=0)
                cr.restore()
        opts = [("ENERGY / HEAT", 0), ("POOP", 1), ("MUSCLE", 2)]
        for name, j in opts:
            at = self.th + 1.0 + j * .35
            if t < at: continue
            k = back((t - at) / .3)
            hl = name.startswith("ENERGY") and t > self.te
            x, y = W / 2, 930 + j * 150
            cr.save(); cr.translate(x, y); cr.scale(k * (1.06 if hl else 1), k * (1.06 if hl else 1))
            if hl: glow_circle(cr, 0, 0, 420, YEL, .25)
            rrect(cr, -330, -55, 660, 110, 55)
            cr.set_source_rgb(*(YEL if hl else (0.10, 0.13, 0.28))); cr.fill_preserve()
            cr.set_line_width(5); cr.set_source_rgb(*(YEL if hl else MUTE)); cr.stroke()
            stext(cr, name, 0, 18, 52, (0.05, 0.05, 0.12) if hl else WHITE, sw=0)
            cr.restore()
    def s(self, cr, t, d):
        stamp(cr, "WHERE DOES FAT GO?", W / 2, 420, t, 0.1, 86, WHITE, -0.03)
        if t > self.th:
            a = win(t, self.th, .3)
            stext(cr, "150 experts asked", W / 2, 520, 44, MUTE, sw=0, alpha=a, bold=False)
        if t > self.te + .3:
            stamp(cr, "MOST COMMON ANSWER", W / 2, 1420, t, self.te + .3, 54, YEL, 0.03)
        stext(cr, "Meerman & Brown, BMJ (2014)", W / 2, 1830, 30, MUTE, sw=0, alpha=win(t, .3, .4), bold=False)

class S2:
    def spec(self, d):
        self.tm = wt(2, "Mass doesn't"); self.ta = wt(2, "Every atom")
        return [(0, JX, JY, 1.1), (self.tm, JX, JY, 0.9), (self.ta, JX, JY, 1.0), (d, JX, JY, 1.1)], [(0.1, 1.3), (self.tm, .6), (self.ta, .6)]
    def w(self, cr, t, d):
        fatcell(cr, JX, JY + 40, 150, "shock" if t > self.ta else "happy", t)
        if t > self.tm:
            letters = "CHOCHHCHOCHH"
            for j, L in enumerate(letters):
                at = self.tm + j * 0.08
                if t < at: continue
                k = back((t - at) / .25)
                an = j / len(letters) * 2 * math.pi + t * 0.25
                x = JX + 300 * math.cos(an); y = JY + 40 + 300 * math.sin(an)
                atom(cr, x, y, {"C": 30, "O": 28, "H": 20}[L] * k, L)
                if t > self.ta + j * 0.05:
                    q = win(t, self.ta + j * .05, .3)
                    stext(cr, "?", x + 32, y - 30 + 6 * math.sin(t * 5 + j), 44, YEL, sw=8, alpha=q)
    def s(self, cr, t, d):
        stamp(cr, "WRONG", W / 2, 470, t, 0.1, 170, RED, -0.08, hold=self.tm - 0.2)
        stamp(cr, "ONLY 3 OF 150 GOT IT RIGHT", W / 2, 640, t, 0.5, 50, WHITE, 0.02, hold=self.tm - 0.6)
        if t > self.tm:
            stamp(cr, "MASS CAN'T VANISH", W / 2, 420, t, self.tm, 84, YEL, -0.03)
        if t > self.ta + .6:
            stamp(cr, "EVERY ATOM GOES SOMEWHERE", W / 2, 560, t, self.ta + .6, 52, WHITE, 0.02)

class S3:
    def spec(self, d):
        self.tt = wt(3, "triglycerides"); self.tc = wt(3, "carbon"); self.th = wt(3, "hydrogen"); self.to = wt(3, "oxygen")
        return [(0, JX, JY, 0.75), (self.tt, JX, JY, 0.8), (d, JX + 20, JY, 0.95)], [(self.tt, .7)]
    def w(self, cr, t, d):
        draw_tri(cr, t, 0.3)
    def s(self, cr, t, d):
        stamp(cr, "TRIGLYCERIDE", W / 2, 430, t, self.tt, 96, YEL, -0.03)
        stext(cr, "how fat is stored", W / 2, 525, 40, MUTE, sw=0, alpha=win(t, self.tt + .2, .3), bold=False)
        for j, (L, name, at) in enumerate((("C", "CARBON", self.tc), ("H", "HYDROGEN", self.th), ("O", "OXYGEN", self.to))):
            if t < at: continue
            k = back((t - at) / .3)
            x = 190 + j * 350; y = 1340
            cr.save(); cr.translate(x, y); cr.scale(k, k)
            rrect(cr, -165, -50, 330, 100, 50); cr.set_source_rgba(0.05, 0.06, 0.14, .9); cr.fill()
            atom(cr, -95, 0, 32, L)
            stext(cr, name, 35, 13, 32, WHITE, sw=0)
            cr.restore()

class S4:
    def spec(self, d):
        self.tf = wt(4, "burns them"); self.tb = wt(4, "breaks those"); self.to = wt(4, "oxygen you")
        return [(0, JX, JY, 0.95), (self.tb, JX, JY, 0.85), (self.tb + .3, JX, JY, 0.75), (d, JX, JY, 0.8)], [(self.tb, 1.7), (self.to, .6)]
    def w(self, cr, t, d):
        ex = clamp((t - self.tb) / 0.8) if t > self.tb else 0.0
        jit = 6 * math.sin(t * 70) * clamp((t - self.tf) / max(.2, self.tb - self.tf)) if t < self.tb else 0
        cr.save(); cr.translate(jit, 0)
        draw_tri(cr, t, -10, explode=ex)
        cr.restore()
        if t > self.tf and t < self.tb:   # heat glow
            glow_circle(cr, JX, JY, 600, (1.0, 0.5, 0.2), 0.25 * clamp((t - self.tf) / 1.0))
        if t > self.to:
            for j in range(8):
                k = ease((t - self.to - j * 0.12) / 0.9)
                if k <= 0: continue
                an = j / 8 * 2 * math.pi + 0.4
                sx, sy = JX + 900 * math.cos(an), JY + 1100 * math.sin(an)
                ex_, ey_ = JX + 260 * math.cos(an + 0.5), JY + 260 * math.sin(an + 0.5)
                o2(cr, lerp(sx, ex_, k), lerp(sy, ey_, k) + 8 * math.sin(t * 3 + j), 30, t, j)
    def s(self, cr, t, d):
        if t > self.tf and t < self.tb:
            stamp(cr, "BURNING FOR FUEL", W / 2, 430, t, self.tf, 76, (1.0, 0.6, 0.25), -0.03)
        burst(cr, W / 2, H / 2, t, self.tb, YEL, 16, 220, 560)
        flash(cr, t, self.tb, 0.75)
        stamp(cr, "SNAP!", W / 2, 470, t, self.tb, 170, YEL, -0.1, hold=max(.6, self.to - self.tb - .1))
        if t > self.to:
            stamp(cr, "+ OXYGEN", W / 2, 470, t, self.to, 110, BLUE, 0.04)

class S5:
    def spec(self, d):
        self.tc = wt(5, "Carbon dioxide"); self.tw = wt(5, "and water"); self.tp = wt(5, "eighty-four"); self.tl = wt(5, "through your lungs")
        return [(0, JX, JY, 0.9), (self.tp, JX, JY, 0.95), (self.tl, JX, JY - 100, 1.05), (d, JX, JY - 100, 1.1)], [(self.tp, 1.2), (self.tl, .6)]
    def w(self, cr, t, d):
        br = math.sin(t * 2.4)
        lungs(cr, JX, JY + 40, 1.0, t, br, "happy")
        if t > self.tc:
            for j in range(10):
                k = ((t - self.tc) * 0.45 + j / 10) % 1
                x = JX + 50 * math.sin(j * 1.7 + t * 1.5)
                y = JY + 380 - 1050 * k
                co2(cr, x, y, 22, t, j, a=win(t, self.tc, .4) * clamp(min(k * 5, (1 - k) * 4)))
        if t > self.tw:
            drop(cr, JX + 330, JY + 330 + 10 * math.sin(t * 3), 34, t, 1, a=win(t, self.tw, .3))
    def s(self, cr, t, d):
        stamp(cr, "WHAT COMES OUT?", W / 2, 420, t, 0.1, 86, WHITE, -0.03, hold=max(.3, self.tp - .2))
        if self.tc < t < self.tp:
            label(cr, "CO2", 250, 1250, t, self.tc, 54, GREY)
        if self.tw < t < self.tp:
            label(cr, "H2O", 830, 1250, t, self.tw, 54, BLUE)
        if t > self.tp:
            pct = int(84 * eio((t - self.tp) / 1.0))
            k = back((t - self.tp) / .3)
            cr.save(); cr.translate(W / 2, 520); cr.scale(k, k)
            stext(cr, f"{pct}%", 0, 50, 220, YEL, sw=28); cr.restore()
            stext(cr, "breathed out as CO2", W / 2, 690, 50, WHITE, sw=10, alpha=win(t, self.tp + .5, .3))
        stext(cr, "Meerman & Brown, BMJ (2014)", W / 2, 1830, 30, MUTE, sw=0, alpha=win(t, .3, .4), bold=False)

class S6:
    def spec(self, d):
        self.tsx = wt(6, "sixteen"); self.ts = wt(6, "sweat"); self.tp = wt(6, "pee"); self.tt = wt(6, "tears"); self.tb = wt(6, "breath")
        return [(0, W / 2, H / 2, 1.0), (d, W / 2, H / 2, 1.05)], [(self.tsx, 1.0)]
    def w(self, cr, t, d):
        cards = [("SWEAT", self.ts, 300, 820), ("PEE", self.tp, 780, 820), ("TEARS", self.tt, 300, 1200), ("BREATH", self.tb, 780, 1200)]
        cx, cy = W / 2, 1010
        drop(cr, cx, cy + 30, 60, t, 0, a=1.0)
        for j, (name, at, x, y) in enumerate(cards):
            if t < at: continue
            k = back((t - at) / .3)
            cr.save(); cr.translate(x, y); cr.scale(k, k)
            glow_circle(cr, 0, 0, 220, BLUE, .15)
            rrect(cr, -170, -130, 340, 260, 40); cr.set_source_rgb(0.08, 0.11, 0.25); cr.fill_preserve()
            cr.set_line_width(5); cr.set_source_rgb(*BLUE); cr.stroke()
            # icon
            cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(1, 1, 1)
            if name == "SWEAT":
                cr.new_path(); cr.arc(-10, -30, 55, math.pi * 1.05, math.pi * 1.95); cr.stroke()
                drop(cr, 45, -10, 16, t, 5)
            elif name == "PEE":
                cr.new_path(); rrect(cr, -45, -75, 90, 40, 10); cr.stroke()
                cr.new_path(); cr.move_to(-55, -30); cr.curve_to(-55, 30, 55, 30, 55, -30); cr.close_path(); cr.stroke()
            elif name == "TEARS":
                cr.new_path(); cr.move_to(-60, -30); cr.curve_to(-20, -75, 20, -75, 60, -30); cr.curve_to(20, 10, -20, 10, -60, -30); cr.stroke()
                cr.new_path(); cr.arc(0, -32, 14, 0, 2 * math.pi); cr.fill()
                drop(cr, 30, 30, 13, t, 6)
            else:
                for q in range(3):
                    cr.new_path(); cr.arc(-40 + q * 40, -25 + (q % 2) * -12, 30, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .85); cr.fill()
            stext(cr, name, 0, 95, 40, WHITE, sw=0)
            cr.restore()
            # travelling drop
            m = ease((t - at) / .6)
            if m < 1:
                drop(cr, lerp(cx, x, m), lerp(cy, y, m), 22, t, j + 2, a=1 - m * .5)
    def s(self, cr, t, d):
        k = back((t - self.tsx) / .3) if t > self.tsx else 0
        if k:
            cr.save(); cr.translate(W / 2, 470); cr.scale(k, k)
            stext(cr, "16%", 0, 40, 190, BLUE, sw=26); cr.restore()
            stext(cr, "leaves as water", W / 2, 600, 48, WHITE, sw=10, alpha=win(t, self.tsx + .4, .3))

class S7:
    def spec(self, d):
        self.tk = wt(7, "ten kilos"); self.te = wt(7, "eight and a half"); self.ta = wt(7, "into the air")
        return [(0, JX, JY, 0.95), (self.te, JX, JY, 1.0), (d, JX, JY - 60, 1.08)], [(self.tk, .7), (self.te, .9), (self.ta, .6)]
    def w(self, cr, t, d):
        p = eio((t - self.tk - .5) / max(.8, self.te + .9 - self.tk - .5))
        # scale platform
        cr.new_path(); rrect(cr, JX - 260, JY + 30, 520, 60, 30); cr.set_source_rgb(0.75, 0.78, 0.86); cr.fill()
        cr.new_path(); rrect(cr, JX - 40, JY + 90, 80, 160, 20); cr.set_source_rgb(0.55, 0.58, 0.66); cr.fill()
        cr.new_path(); rrect(cr, JX - 200, JY + 240, 400, 50, 25); cr.set_source_rgb(0.55, 0.58, 0.66); cr.fill()
        fatcell(cr, JX, JY + 30 - 180 * (1 - 0.6 * p), 180 * (1 - 0.6 * p), "happy" if p < .5 else "shock", t, a=win(t, 0.1, .4))
        if t > self.te:
            for j in range(12):
                k = ((t - self.te) * 0.5 + j / 12) % 1
                x = JX + 240 * math.sin(j * 2.3) * (0.3 + k)
                y = JY - 170 - 520 * k
                co2(cr, x, y, 20, t, j, a=(1 - k) * win(t, self.te, .4))
        # readout
        kg = 10.0 - 8.4 * p
        cr.new_path(); rrect(cr, JX - 150, JY + 130, 300, 80, 16); cr.set_source_rgb(0.05, 0.06, 0.12); cr.fill()
        stext(cr, f"{kg:4.1f} kg", JX, JY + 190, 54, GREEN, sw=0)
    def s(self, cr, t, d):
        stamp(cr, "10 KG OF FAT", W / 2, 430, t, self.tk, 100, YEL, -0.03, hold=.5)
        if t > self.tk + .5:
            p = eio((t - self.tk - .5) / max(.8, self.te + .9 - self.tk - .5))
            k = back((t - self.tk - .5) / .3)
            cr.save(); cr.translate(W / 2, 450); cr.scale(k, k)
            stext(cr, f"≈ {8.4 * p:3.1f} KG", 0, 30, 140, WHITE, sw=22); cr.restore()
            stext(cr, "BREATHED OUT", W / 2, 560, 64, YEL, sw=12, alpha=win(t, self.te + .3, .3))

class S8:
    def spec(self, d):
        self.tf = wt(8, "breathing faster"); self.tn = wt(8, "won't burn"); self.to = wt(8, "Your body only"); self.tx = wt(8, "next time you exhale"); self.tb = wt(8, "say bye")
        self.tl = LINES[8]["dur"] + 0.25
        return [(0, JX, JY, 1.0), (self.tx, JX, JY, 0.9), (d, JX, JY, 0.9)], [(self.tn, 1.0), (self.tb, 1.0), (self.tl, 1.6)]
    def w(self, cr, t, d):
        if t > self.tl: return
        fast = self.tf < t < self.to
        br = math.sin(t * (14 if fast else 2.4))
        mood = "worried" if fast else "happy"
        lungs(cr, JX, JY + 60, 0.95, t, br, mood)
        if t > self.tx:
            k = ease((t - self.tx) / 1.2)
            for q in range(5):
                cr.new_path(); cr.arc(JX - 120 + q * 60, JY - 330 - 160 * k + (q % 2) * -30, 60 + 30 * k, 0, 2 * math.pi)
                cr.set_source_rgba(1, 1, 1, .35 * (1 - .4 * k)); cr.fill()
            for j in range(6):
                co2(cr, JX - 200 + j * 80, JY - 380 - 300 * k + 20 * math.sin(t * 3 + j), 20, t, j, a=1 - .5 * k)
    def s(self, cr, t, d):
        if t > self.tl:
            flash(cr, t, self.tl, 0.9)
            c1 = back((t - self.tl) / .25); c2 = back((t - self.tl - .2) / .25)
            cr.save(); cr.translate(W / 2, 400); cr.scale(c1, c1); stext(cr, "YOU BREATHE OUT", 0, 0, 90, WHITE, sw=16); cr.restore()
            cr.save(); cr.translate(W / 2, 545); cr.scale(c2, c2); cr.rotate(-0.04); stext(cr, "YOUR FAT", 0, 0, 158, YEL, sw=24); cr.restore()
            return
        if t < self.to:
            stamp(cr, "BREATHE FASTER?", W / 2, 420, t, self.tf, 92, WHITE, -0.03, hold=self.to - self.tf)
            stamp(cr, "NOPE", W / 2, 580, t, self.tn, 160, RED, 0.06, hold=self.to - self.tn)
        elif t < self.tx:
            stamp(cr, "ONLY WHEN YOU USE ENERGY", W / 2, 440, t, self.to + .2, 60, YEL, -0.02)
        if t > self.tb:
            stamp(cr, "BYE!", W / 2, 470, t, self.tb, 200, YEL, -0.1)

SCENES = [S0(), S1(), S2(), S3(), S4(), S5(), S6(), S7(), S8()]

# ---------- captions ----------
def cap_chunks(i):
    L = LINES[i]; out = []
    for s in L["sents"]:
        txt = s["text"]
        for a, b in (("a hundred and fifty", "150"), ("eighty-four percent", "84%"), ("sixteen percent", "16%"), ("ten kilos", "10 kilos")):
            txt = txt.replace(a, b)
        words = txt.split(); tot = sum(len(w) + 1 for w in words) + 3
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
    txt = "@cellsplained"; font(cr, 34, True); tw = cr.text_extents(txt).x_advance
    w = tw + 80; x0 = (W - w) / 2; y0 = 258
    rrect(cr, x0, y0, w, 58, 29); cr.set_source_rgba(0, 0, 0, .40); cr.fill()
    cr.new_path(); cr.arc(x0 + 32, y0 + 29, 10, 0, 2 * math.pi); cr.set_source_rgba(*TEAL, .95); cr.fill()
    stext(cr, txt, x0 + 52, y0 + 41, 34, WHITE, sw=0, align="l", alpha=.88)


def render_scene(i, preview=None):
    start, d = scene_bounds(i)
    sc = SCENES[i]; keys, hits = sc.spec(d)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    def draw(t, f):
        background(cr, start + t)
        cr.save(); apply_cam(cr, t, keys, hits); sc.w(cr, t, d); cr.restore()
        if hasattr(sc, "s"): sc.s(cr, t, d)
        hud(cr)
        captions(cr, i, t)
        cr.set_operator(cairo.OPERATOR_SOFT_LIGHT); cr.set_source_surface(GRAIN[f // 2 % 4][0]); cr.paint_with_alpha(0.08)
        cr.set_operator(cairo.OPERATOR_OVER)
        g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .45); cr.set_source(g); cr.paint()
        surf.flush()
    if preview is not None:
        for pt in preview:
            draw(pt, 0); surf.write_to_png(f"pf_{i}_{pt:05.2f}.png")
        return
    n = int(round(d * FPS)); tmp = f"scenes_fat/s{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        draw(f / FPS, f); p.stdin.write(surf.get_data())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"scenes_fat/s{i}.mp4")
    print("scene", i, n, flush=True)

def events():
    ev = {"pop": [], "whoosh": [], "ding": [], "chime": [], "tick": [], "riser": [], "buzz": [], "boom": [], "beep": []}
    for i, sc in enumerate(SCENES):
        s, d = scene_bounds(i); sc.spec(d)
        if i: ev["whoosh"].append(s - 0.12)
    g = lambda i, t: scene_bounds(i)[0] + t
    S = SCENES
    ev["boom"] += [g(0, 0.05), g(0, S[0].tb)]; ev["pop"] += [g(0, S[0].tb + .2)]
    ev["ding"] += [g(0, .1)]
    ev["beep"] += [g(0, S[0].tm + x) for x in (0, .4, .8)]
    ev["ding"] += [g(1, .1)] + [g(1, S[1].th + j * .2) for j in range(3)] + [g(1, S[1].th + 1.0 + j * .35) for j in range(3)]
    ev["chime"] += [g(1, S[1].te)]
    ev["buzz"] += [g(2, .1)]; ev["ding"] += [g(2, S[2].tm)]
    ev["pop"] += [g(2, S[2].tm + j * .08) for j in range(0, 12, 3)]
    ev["ding"] += [g(2, S[2].ta + .6)]
    ev["pop"] += [g(3, .3 + r * .25 + o * .07) for r in range(3) for o in (0, 3, 6)]
    ev["ding"] += [g(3, S[3].tt), g(3, S[3].tc), g(3, S[3].th), g(3, S[3].to)]
    ev["riser"] += [(g(4, S[4].tf), g(4, S[4].tb))]
    ev["boom"] += [g(4, S[4].tb)]; ev["pop"] += [g(4, S[4].tb)]
    ev["ding"] += [g(4, S[4].to)]
    ev["ding"] += [g(5, .1), g(5, S[5].tc), g(5, S[5].tw)]
    ev["boom"] += [g(5, S[5].tp)]; ev["tick"] += [g(5, S[5].tp + x) for x in np.arange(0, 1.0, 0.08)]; ev["chime"] += [g(5, S[5].tp + 1.0)]
    ev["boom"] += [g(6, S[6].tsx)]; ev["ding"] += [g(6, S[6].ts), g(6, S[6].tp), g(6, S[6].tt), g(6, S[6].tb)]
    ev["ding"] += [g(7, S[7].tk)]; ev["boom"] += [g(7, S[7].te)]
    p7 = max(.8, S[7].ta - S[7].te + .6); ev["tick"] += [g(7, S[7].te + x) for x in np.arange(0, p7, 0.1)]; ev["chime"] += [g(7, S[7].te + p7)]
    ev["buzz"] += [g(8, S[8].tn)]; ev["ding"] += [g(8, S[8].to + .2)]; ev["pop"] += [g(8, S[8].tb)]
    ev["boom"] += [g(8, S[8].tl)]; ev["pop"] += [g(8, S[8].tl)]
    ev["total"] = META["total"] + TAIL
    ev["vo_offset"] = 0.0
    json.dump(ev, open("events_fat.json", "w"), indent=1, default=float)

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for arg in sys.argv[2:]:
            i, t = arg.split(":"); render_scene(int(i), [float(t)])
    elif sys.argv[1] == "events": events()
    else:
        for i in map(int, sys.argv[1:]): render_scene(i)
