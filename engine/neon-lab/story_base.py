import json, math, os, random, subprocess, sys
import numpy as np, cairo

W, H, FPS = 1080, 1920, 30
META = None; LINES = None; TAIL = 1.1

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
