"""Cellsplained 'skit' engine (batch 5+): outlined cel-shaded characters with a face rig
(eyelids, brows, lip-sync from the VO envelope, eye tracking, offset blinks), warm sets,
still shots with cuts, one pill label at a time, word-by-word captions.

    python3 skit.py board_<id>.json preview t1 t2 ...   -> pv_<id>_<t>.png
    python3 skit.py board_<id>.json render              -> vid_<id>.mp4 (silent) + events_<id>.json
"""
import json, math, random, subprocess, sys
import numpy as np, cairo

W, H, FPS = 1080, 1920, 30
OUT = (0.17, 0.08, 0.10)
WHITE = (1, 1, 1); YEL = (1.0, 0.84, 0.20); TEAL = (0.25, 0.85, 0.80)
PAL = {"carrot": (1.0, .55, .15), "eye": (1, 1, 1), "foot": (.98, .78, .64), "potato": (.95, .72, .35), "stomach": (1.0, .58, .62), "nose": (.98, .76, .62), "drop": (.45, .78, 1.0), "pudding": (.42, .25, .16), "skin": (1.0, .80, .68), "mint": (1, 1, 1), "muscle": (0.93, 0.36, 0.38), "mito": (1.0, 0.62, 0.30), "tooth": (0.98, 0.97, 0.93), "brain": (1.0, 0.66, 0.74), "choc": (0.48, 0.28, 0.17), "tongue": (1.0, 0.50, 0.58),
       "ear": (0.96, 0.74, 0.60), "heart": (0.95, 0.30, 0.38), "blob": (0.45, 0.80, 0.95), "clock": (1.0, 0.85, 0.35),
       "lungs": (1.0, 0.60, 0.66), "calendar": (1, 1, 1)}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x, c=2.2):
    x = clamp(x); return max(1e-3, 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2)
def lerp(a, b, k): return a + (b - a) * k
def shade(c, k): return tuple(clamp(v * k) for v in c)
def tint(c, k): return tuple(clamp(v + (1 - v) * k) for v in c)

def font(cr, size, bold=True):
    cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)
def text(cr, s, x, y, size, fill=WHITE, stroke=OUT, sw=12, align="c", alpha=1.0):
    font(cr, size); e = cr.text_extents(s); xx = x - e.x_advance / 2 if align == "c" else x
    cr.move_to(xx, y); cr.text_path(s)
    if sw:
        cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(sw); cr.set_source_rgba(*stroke, alpha); cr.stroke_preserve()
    cr.set_source_rgba(*fill, alpha); cr.fill()
    return e.x_advance
def rrect(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); cr.close_path()

# ------------------------------------------------------------------ timing
B = None; VO = None
def beat_t(i, phrase=None):
    b = VO["beats"][i]
    if phrase is None: return b["start"]
    if isinstance(phrase, (int, float)): return b["start"] + phrase
    for s in b["sents"]:
        k = s["text"].lower().find(phrase.lower())
        if k >= 0: return s["start"] + s["dur"] * (k + 1) / (len(s["text"]) + 4)
    raise KeyError(f"{phrase!r} not in beat {i}")
def cue(c, default_beat):
    """cue = phrase (searched from default beat onward) | number (secs into default beat) | [beat, phrase]"""
    if c is None: return beat_t(default_beat)
    if isinstance(c, list): return beat_t(c[0], c[1])
    if isinstance(c, (int, float)): return beat_t(default_beat) + c
    for i in range(default_beat, len(VO["beats"])):
        try: return beat_t(i, c)
        except KeyError: pass
    raise KeyError(c)
def env_at(t):
    i = int(t * FPS); e = VO["env"]
    return e[i] if 0 <= i < len(e) else 0.0
def speaker_at(t):
    for b in VO["beats"]:
        if b["start"] - .05 <= t < b["start"] + b["dur"] + .05: return b["spk"]
    return None

# ------------------------------------------------------------------ face rig
MOODS = {  # brow tilt (+ angry, - worried), brow lift, smile (-1..1), lid (0 open..1 shut), pupil scale
    "happy": (0.0, 0.0, 0.8, 0.0, 1.0), "worried": (-0.8, 0.25, -0.5, 0.0, 0.9), "shock": (-0.2, 0.6, 0.0, 0.0, 0.6),
    "smug": (0.25, -0.05, 0.55, 0.45, 1.0), "angry": (0.9, -0.1, -0.6, 0.15, 1.0), "sleepy": (0.0, -0.1, 0.0, 0.62, 1.0),
    "cold": (-0.6, 0.2, -0.4, 0.05, 0.9), "chill": (0.0, 0.0, 0.35, 0.3, 1.0), "proud": (0.1, 0.15, 0.9, 0.2, 1.0),
    "confused": (-0.5, 0.35, -0.2, 0.0, 0.9)}

def face(cr, x, y, s, mood, look, talk, blink, body, t, open_o=False):
    bt, bl, sm, lid, ps = MOODS.get(mood, MOODS["happy"])
    lid = max(lid, blink)
    ex, ey, rx, ry = .21 * s, -.05 * s, .15 * s, .19 * s
    lx, ly = look
    for side in (-1, 1):
        cx = x + side * ex; cy = y + ey
        cr.save(); cr.translate(cx, cy); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(.032 * s); cr.set_source_rgb(*OUT); cr.stroke()
        # pupil
        pr = .075 * s * ps; px = cx + lx * rx * .45; py = cy + ly * ry * .4
        cr.arc(px, py, pr, 0, 2 * math.pi); cr.set_source_rgb(*OUT); cr.fill()
        cr.arc(px - pr * .35, py - pr * .4, pr * .32, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill()
        # upper lid (body coloured) sliding down
        if lid > 0.02:
            cr.save(); cr.translate(cx, cy); cr.scale(1, ry / rx); cr.arc(0, 0, rx * 1.02, 0, 2 * math.pi); cr.restore(); cr.clip()
            yl = cy - ry + 2 * ry * lid
            cr.rectangle(cx - rx * 1.2, cy - ry * 1.3, rx * 2.4, yl - (cy - ry * 1.3)); cr.set_source_rgb(*body); cr.fill()
            cr.reset_clip()
            hw = rx * math.sqrt(max(0, 1 - ((yl - cy) / ry) ** 2)) if abs(yl - cy) < ry else 0
            cr.move_to(cx - hw, yl); cr.line_to(cx + hw, yl); cr.set_line_width(.03 * s); cr.set_source_rgb(*OUT); cr.stroke()
        # brow
        byy = cy - ry - .07 * s - bl * .07 * s
        ang = side * bt * .35
        cr.save(); cr.translate(cx, byy); cr.rotate(ang)
        cr.move_to(-.09 * s, 0); cr.line_to(.09 * s, 0); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_line_width(.05 * s); cr.set_source_rgb(*OUT); cr.stroke(); cr.restore()
    # mouth
    my = y + .27 * s; mw = .17 * s
    if talk > 0.06 or open_o:
        o = max(talk, .5 if open_o else 0); vis = int(t * 11) % 3
        wf = (1.0, 0.7, 1.15)[vis] if not open_o else 0.75; hf = (1.0, 1.15, 0.6)[vis] if not open_o else 1.0
        h = (.03 * s + .15 * s * o) * hf; w = mw * wf * (1.0 - .15 * o)
        cr.save(); cr.translate(x, my); cr.scale(1, h / w); cr.arc(0, 0, w, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgb(.45, .08, .14); cr.fill_preserve(); cr.save(); cr.clip()
        cr.arc(x, my + h * .9, w * .7, 0, 2 * math.pi); cr.set_source_rgb(1.0, .45, .55); cr.fill(); cr.restore()
        cr.save(); cr.translate(x, my); cr.scale(1, h / w); cr.arc(0, 0, w, 0, 2 * math.pi); cr.restore()
        cr.set_line_width(.032 * s); cr.set_source_rgb(*OUT); cr.stroke()
    else:
        cr.move_to(x - mw, my - sm * .02 * s)
        cr.curve_to(x - mw * .4, my + sm * .09 * s, x + mw * .4, my + sm * .09 * s, x + mw, my - sm * .02 * s)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_width(.04 * s); cr.set_source_rgb(*OUT); cr.stroke()
    # blush
    for side in (-1, 1):
        cr.save(); cr.translate(x + side * .36 * s, y + .17 * s); cr.scale(1, .55); cr.arc(0, 0, .07 * s, 0, 2 * math.pi); cr.restore()
        cr.set_source_rgba(1, .35, .45, .35); cr.fill()

# ------------------------------------------------------------------ bodies (path builders, unit ~ radius s)
def p_tooth(cr, x, y, s):
    cr.move_to(x - .55 * s, y - .25 * s)
    cr.curve_to(x - .62 * s, y - .85 * s, x - .15 * s, y - .8 * s, x, y - .62 * s)
    cr.curve_to(x + .15 * s, y - .8 * s, x + .62 * s, y - .85 * s, x + .55 * s, y - .25 * s)
    cr.curve_to(x + .52 * s, y + .25 * s, x + .5 * s, y + .45 * s, x + .42 * s, y + .9 * s)
    cr.curve_to(x + .38 * s, y + 1.02 * s, x + .2 * s, y + 1.0 * s, x + .16 * s, y + .85 * s)
    cr.curve_to(x + .1 * s, y + .55 * s, x - .1 * s, y + .55 * s, x - .16 * s, y + .85 * s)
    cr.curve_to(x - .2 * s, y + 1.0 * s, x - .38 * s, y + 1.02 * s, x - .42 * s, y + .9 * s)
    cr.curve_to(x - .5 * s, y + .45 * s, x - .52 * s, y + .25 * s, x - .55 * s, y - .25 * s); cr.close_path()
def p_brain(cr, x, y, s):
    pts = [(-.62, .1), (-.55, -.35), (-.25, -.62), (.12, -.66), (.45, -.5), (.65, -.15), (.6, .25), (.3, .45), (-.1, .48), (-.45, .4)]
    n = len(pts); cr.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for i in range(n):
        a = pts[i]; b = pts[(i + 1) % n]; mx = (a[0] + b[0]) / 2; my = (a[1] + b[1]) / 2
        d = math.hypot(mx, my) or 1; bump = .2
        cr.curve_to(x + (a[0] + mx * bump / d * 1.2) * s, y + (a[1] + my * bump / d * 1.2) * s,
                    x + (b[0] + mx * bump / d * 1.2) * s, y + (b[1] + my * bump / d * 1.2) * s, x + b[0] * s, y + b[1] * s)
    cr.close_path()
def p_choc(cr, x, y, s): rrect(cr, x - .6 * s, y - .8 * s, 1.2 * s, 1.6 * s, .14 * s)
def p_tongue(cr, x, y, s):
    cr.move_to(x - .6 * s, y - .7 * s); cr.line_to(x + .6 * s, y - .7 * s)
    cr.curve_to(x + .7 * s, y + .3 * s, x + .5 * s, y + .9 * s, x, y + .9 * s)
    cr.curve_to(x - .5 * s, y + .9 * s, x - .7 * s, y + .3 * s, x - .6 * s, y - .7 * s); cr.close_path()
def p_ear(cr, x, y, s):
    cr.move_to(x - .1 * s, y + .85 * s)
    cr.curve_to(x - .75 * s, y + .7 * s, x - .7 * s, y - .85 * s, x + .05 * s, y - .85 * s)
    cr.curve_to(x + .75 * s, y - .85 * s, x + .7 * s, y + .1 * s, x + .3 * s, y + .35 * s)
    cr.curve_to(x + .1 * s, y + .5 * s, x + .2 * s, y + .85 * s, x - .1 * s, y + .85 * s); cr.close_path()
def p_heart(cr, x, y, s):
    cr.move_to(x, y + .8 * s)
    cr.curve_to(x - .9 * s, y + .1 * s, x - .75 * s, y - .85 * s, x, y - .45 * s)
    cr.curve_to(x + .75 * s, y - .85 * s, x + .9 * s, y + .1 * s, x, y + .8 * s); cr.close_path()
def p_blob(cr, x, y, s): cr.arc(x, y, .62 * s, 0, 2 * math.pi)
def p_clock(cr, x, y, s): cr.arc(x, y, .65 * s, 0, 2 * math.pi)
def p_calendar(cr, x, y, s): rrect(cr, x - .62 * s, y - .62 * s, 1.24 * s, 1.3 * s, .1 * s)
def p_muscle(cr, x, y, s):
    cr.move_to(x - .7 * s, y); cr.curve_to(x - .7 * s, y - .62 * s, x + .7 * s, y - .62 * s, x + .7 * s, y)
    cr.curve_to(x + .7 * s, y + .62 * s, x - .7 * s, y + .62 * s, x - .7 * s, y); cr.close_path()
def p_mito(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.scale(1, .68); cr.arc(0, 0, .72 * s, 0, 2 * math.pi); cr.restore()
def p_stomach(cr, x, y, s):
    cr.move_to(x - .25 * s, y - .8 * s); cr.curve_to(x - .15 * s, y - .45 * s, x - .7 * s, y - .5 * s, x - .65 * s, y + .1 * s)
    cr.curve_to(x - .6 * s, y + .75 * s, x + .5 * s, y + .9 * s, x + .68 * s, y + .3 * s)
    cr.curve_to(x + .82 * s, y - .2 * s, x + .4 * s, y - .5 * s, x + .1 * s, y - .35 * s)
    cr.curve_to(x + .02 * s, y - .5 * s, x + .02 * s, y - .7 * s, x + .05 * s, y - .8 * s); cr.close_path()
def p_nose(cr, x, y, s):
    cr.move_to(x, y - .85 * s); cr.curve_to(x + .2 * s, y - .5 * s, x + .3 * s, y + .1 * s, x + .62 * s, y + .35 * s)
    cr.curve_to(x + .85 * s, y + .55 * s, x + .55 * s, y + .9 * s, x + .25 * s, y + .78 * s)
    cr.curve_to(x + .1 * s, y + .9 * s, x - .1 * s, y + .9 * s, x - .25 * s, y + .78 * s)
    cr.curve_to(x - .55 * s, y + .9 * s, x - .85 * s, y + .55 * s, x - .62 * s, y + .35 * s)
    cr.curve_to(x - .3 * s, y + .1 * s, x - .2 * s, y - .5 * s, x, y - .85 * s); cr.close_path()
def p_drop(cr, x, y, s):
    cr.move_to(x, y - .85 * s); cr.curve_to(x + .3 * s, y - .35 * s, x + .62 * s, y + .05 * s, x + .62 * s, y + .3 * s)
    cr.curve_to(x + .62 * s, y + .7 * s, x + .3 * s, y + .82 * s, x, y + .82 * s)
    cr.curve_to(x - .3 * s, y + .82 * s, x - .62 * s, y + .7 * s, x - .62 * s, y + .3 * s)
    cr.curve_to(x - .62 * s, y + .05 * s, x - .3 * s, y - .35 * s, x, y - .85 * s); cr.close_path()
def p_lungs(cr, x, y, s):
    for side in (-1, 1):
        cr.move_to(x + side * .08 * s, y - .55 * s)
        cr.curve_to(x + side * .75 * s, y - .7 * s, x + side * .78 * s, y + .75 * s, x + side * .45 * s, y + .78 * s)
        cr.curve_to(x + side * .2 * s, y + .8 * s, x + side * .08 * s, y + .5 * s, x + side * .08 * s, y - .55 * s); cr.close_path()
def p_pudding(cr, x, y, s):
    cr.move_to(x - .7 * s, y + .55 * s); cr.curve_to(x - .75 * s, y - .75 * s, x + .75 * s, y - .75 * s, x + .7 * s, y + .55 * s)
    cr.curve_to(x + .4 * s, y + .75 * s, x - .4 * s, y + .75 * s, x - .7 * s, y + .55 * s); cr.close_path()
def p_skin(cr, x, y, s): rrect(cr, x - .62 * s, y - .62 * s, 1.24 * s, 1.3 * s, .3 * s)
def p_carrot(cr, x, y, s):
    cr.move_to(x - .5 * s, y - .55 * s); cr.curve_to(x - .2 * s, y - .7 * s, x + .2 * s, y - .7 * s, x + .5 * s, y - .55 * s)
    cr.curve_to(x + .4 * s, y + .1 * s, x + .15 * s, y + .7 * s, x, y + .95 * s)
    cr.curve_to(x - .15 * s, y + .7 * s, x - .4 * s, y + .1 * s, x - .5 * s, y - .55 * s); cr.close_path()
def p_eye(cr, x, y, s): cr.arc(x, y, .64 * s, 0, 2 * math.pi)
def p_foot(cr, x, y, s):  # footprint-style sole, toes drawn as details
    cr.move_to(x, y - .62 * s)
    cr.curve_to(x + .5 * s, y - .62 * s, x + .62 * s, y - .1 * s, x + .48 * s, y + .3 * s)
    cr.curve_to(x + .38 * s, y + .6 * s, x + .4 * s, y + .92 * s, x, y + .92 * s)
    cr.curve_to(x - .4 * s, y + .92 * s, x - .38 * s, y + .6 * s, x - .48 * s, y + .3 * s)
    cr.curve_to(x - .62 * s, y - .1 * s, x - .5 * s, y - .62 * s, x, y - .62 * s); cr.close_path()
def p_potato(cr, x, y, s):
    cr.save(); cr.translate(x, y); cr.rotate(-.15); cr.scale(1, .8); cr.arc(0, 0, .7 * s, 0, 2 * math.pi); cr.restore()
PATHS = {"carrot": p_carrot, "eye": p_eye, "foot": p_foot, "potato": p_potato, "stomach": p_stomach, "nose": p_nose, "drop": p_drop, "lungs": p_lungs, "pudding": p_pudding, "skin": p_skin, "mint": p_blob, "muscle": p_muscle, "mito": p_mito, "tooth": p_tooth, "brain": p_brain, "choc": p_choc, "tongue": p_tongue, "ear": p_ear, "heart": p_heart,
         "blob": p_blob, "clock": p_clock, "calendar": p_calendar, }
FACE_DY = {"carrot": -.15, "eye": .22, "foot": .15, "potato": .05, "stomach": .05, "nose": .2, "drop": .2, "lungs": .05, "pudding": .1, "skin": .0, "mint": 0, "muscle": -.05, "mito": -.05, "tooth": -.15, "brain": -.05, "choc": -.2, "tongue": -.2, "ear": -.15, "heart": -.1, "blob": 0, "clock": 0, "calendar": .1}

def draw_body(cr, kind, x, y, s, col, t, extra=None):
    pth = PATHS[kind]
    if kind == "foot":  # five toes along the top
        for (tx, ty, tr) in [(-.42, -.62, .13), (-.2, -.8, .14), (.05, -.86, .15), (.3, -.8, .13), (.5, -.62, .11)]:
            cr.arc(x + tx * s, y + ty * s, tr * s, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_line_width(.05 * s); cr.set_source_rgb(*OUT); cr.stroke()
    if kind == "carrot":  # leafy top behind the body
        for i, ang in enumerate((-.5, 0, .5)):
            cr.save(); cr.translate(x + ang * .3 * s, y - .6 * s); cr.rotate(ang + math.sin(t * 3 + i) * .08)
            cr.move_to(0, 0); cr.curve_to(-.18 * s, -.25 * s, -.1 * s, -.5 * s, 0, -.55 * s); cr.curve_to(.1 * s, -.5 * s, .18 * s, -.25 * s, 0, 0); cr.restore()
            cr.set_source_rgb(.3, .75, .35); cr.fill_preserve(); cr.set_line_width(.04 * s); cr.set_source_rgb(*OUT); cr.stroke()
    cr.new_path(); pth(cr, x, y, s); path = cr.copy_path()
    # flat base
    cr.set_source_rgb(*col); cr.fill_preserve(); cr.save(); cr.clip()
    # cel shadow: everything not covered by an up-left shifted copy
    cr.rectangle(x - 2 * s, y - 2 * s, 4 * s, 4 * s); cr.new_sub_path(); pth(cr, x - .13 * s, y - .12 * s, s)
    cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.set_source_rgba(*shade(col, .78), 1); cr.fill(); cr.set_fill_rule(cairo.FILL_RULE_WINDING)
    # details
    if kind == "choc":
        cr.set_line_width(.04 * s); cr.set_source_rgb(*shade(col, .7))
        for gx in (-.2, .2): cr.move_to(x + gx * s, y - .8 * s); cr.line_to(x + gx * s, y + .8 * s)
        for gy in (-.27, .27): cr.move_to(x - .6 * s, y + gy * s); cr.line_to(x + .6 * s, y + gy * s)
        cr.stroke()
    if kind == "brain":
        cr.set_line_width(.035 * s); cr.set_source_rgb(*shade(col, .72)); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for (a, b, c2, d) in [(-.45, -.3, -.2, -.42), (.1, -.5, .35, -.3), (-.5, .2, -.25, .3), (.25, .25, .5, .1)]:
            cr.move_to(x + a * s, y + b * s); cr.curve_to(x + (a + .1) * s, y + (b - .12) * s, x + (c2 - .05) * s, y + (d + .12) * s, x + c2 * s, y + d * s)
        cr.stroke()
    if kind == "tongue":
        cr.move_to(x, y - .7 * s); cr.curve_to(x + .04 * s, y - .2 * s, x - .04 * s, y + .2 * s, x, y + .55 * s)
        cr.set_line_width(.04 * s); cr.set_source_rgb(*shade(col, .75)); cr.stroke()
    if kind == "ear":
        cr.move_to(x + .1 * s, y + .45 * s); cr.curve_to(x - .35 * s, y + .3 * s, x - .3 * s, y - .5 * s, x + .1 * s, y - .5 * s)
        cr.curve_to(x + .4 * s, y - .5 * s, x + .4 * s, y - .1 * s, x + .15 * s, y + .05 * s)
        cr.set_line_width(.05 * s); cr.set_source_rgb(*shade(col, .72)); cr.stroke()
    if kind == "clock":
        for i in range(12):
            a = i * math.pi / 6; cr.move_to(x + math.cos(a) * .52 * s, y + math.sin(a) * .52 * s)
            cr.line_to(x + math.cos(a) * .58 * s, y + math.sin(a) * .58 * s)
        cr.set_line_width(.03 * s); cr.set_source_rgb(*OUT); cr.stroke()
    if kind == "mint":
        cr.set_source_rgb(.92, .2, .3)
        for i in range(6):
            a0 = i * math.pi / 3 + t * .6; cr.move_to(x, y); cr.arc(x, y, .62 * s, a0, a0 + .45); cr.close_path(); cr.fill()
    if kind == "pudding":
        cr.move_to(x - .55 * s, y - .25 * s)
        for i in range(5): cr.rel_curve_to(.08 * s, .2 * s, .14 * s, .2 * s, .22 * s, 0)
        cr.line_to(x + .45 * s, y - .5 * s); cr.curve_to(x + .2 * s, y - .72 * s, x - .2 * s, y - .72 * s, x - .5 * s, y - .5 * s); cr.close_path()
        cr.set_source_rgb(1, .98, .9); cr.fill()
        for dx_ in (-.08, .1):
            cr.arc(x + dx_ * s, y - .66 * s, .07 * s, 0, 2 * math.pi); cr.set_source_rgb(.9, .15, .2); cr.fill()
    if kind == "nose":
        for side in (-1, 1):
            cr.save(); cr.translate(x + side * .28 * s, y + .62 * s); cr.scale(1, .55); cr.arc(0, 0, .1 * s, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(*shade(col, .55)); cr.fill()
    if kind == "muscle":
        cr.set_line_width(.035 * s); cr.set_source_rgba(1, 1, 1, .35); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for gy in (-.32, -.12, .12, .32):
            cr.move_to(x - .55 * s, y + gy * s); cr.curve_to(x - .2 * s, y + (gy - .06) * s, x + .2 * s, y + (gy + .06) * s, x + .55 * s, y + gy * s)
        cr.stroke()
    if kind == "mito":
        cr.set_line_width(.045 * s); cr.set_source_rgb(*shade(col, .75)); cr.move_to(x - .55 * s, y + .22 * s)
        for i in range(6): cr.rel_curve_to(.06 * s, -.28 * s, .12 * s, -.28 * s, .18 * s, 0) if i % 2 == 0 else cr.rel_curve_to(.06 * s, .28 * s, .12 * s, .28 * s, .18 * s, 0)
        cr.stroke()
    if kind == "carrot":
        cr.set_line_width(.035 * s); cr.set_source_rgb(*shade(col, .72))
        for gy in (-.25, .1, .45): cr.move_to(x - .25 * s * (1 - gy), y + gy * s); cr.line_to(x - .05 * s, y + gy * s)
        cr.stroke()
    if kind == "eye":
        cr.arc(x, y - .3 * s, .25 * s, 0, 2 * math.pi); cr.set_source_rgb(.30, .62, .95); cr.fill()
        cr.arc(x, y - .3 * s, .12 * s, 0, 2 * math.pi); cr.set_source_rgb(*OUT); cr.fill()
        cr.arc(x - .06 * s, y - .36 * s, .045 * s, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill()
        cr.set_line_width(.025 * s); cr.set_source_rgba(.9, .3, .35, .6)
        for a in (2.6, 3.4, -.2, .5): cr.move_to(x + math.cos(a) * .62 * s, y + math.sin(a) * .62 * s); cr.line_to(x + math.cos(a) * .45 * s, y + math.sin(a) * .5 * s)
        cr.stroke()
    if kind == "potato":
        for (dx_, dy_) in [(-.3, -.25), (.25, .35), (.35, -.15)]:
            cr.arc(x + dx_ * s, y + dy_ * s, .05 * s, 0, 2 * math.pi); cr.set_source_rgb(*shade(col, .6)); cr.fill()
        cr.save(); cr.translate(x, y + .2 * s); cr.scale(1, .5); cr.arc(0, 0, .6 * s, .2, math.pi - .2); cr.restore(); cr.set_line_width(.08 * s); cr.set_source_rgba(.75, .45, .15, .5); cr.stroke()
    if kind == "calendar":
        cr.rectangle(x - .62 * s, y - .62 * s, 1.24 * s, .32 * s); cr.set_source_rgb(.92, .25, .3); cr.fill()
    cr.restore()
    # highlight
    cr.save(); cr.translate(x - .3 * s, y - .42 * s); cr.rotate(-.5); cr.scale(1, .45); cr.arc(0, 0, .12 * s, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(1, 1, 1, .55 if kind != "choc" else .25); cr.fill()
    cr.new_path(); cr.append_path(path); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(.055 * s); cr.set_source_rgb(*OUT); cr.stroke()
    if kind == "clock":  # hands on top of face? keep simple: drawn by actor fx
        pass

# ------------------------------------------------------------------ sets
_GRAIN = None
def grain():
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(7); a = (rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
        img = np.zeros((H // 2, W // 2, 4), np.uint8); img[..., 3] = (a > 200) * 10; img[..., :3] = 255 * (a > 228)[..., None]
        _GRAIN = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)), cairo.FORMAT_ARGB32, W // 2, H // 2)
    return _GRAIN
SETS = {"mouth": ((0.98, 0.52, 0.56), (0.70, 0.20, 0.28)), "brainlab": ((0.80, 0.72, 0.98), (0.48, 0.38, 0.78)),
        "night": ((0.16, 0.20, 0.42), (0.04, 0.05, 0.14)), "studio": ((1.0, 0.95, 0.84), (0.98, 0.80, 0.62)),
        "body": ((1.0, 0.82, 0.74), (0.92, 0.55, 0.52)), "cold": ((0.78, 0.92, 1.0), (0.42, 0.62, 0.90)), "sea": ((0.62, 0.86, 0.95), (0.10, 0.42, 0.62)), "bedroom": ((0.30, 0.30, 0.58), (0.12, 0.12, 0.30))}
def draw_set(cr, name, t, seed=0):
    top, bot = SETS[name]
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); cr.set_source(g); cr.paint()
    rng = random.Random(seed)
    if name == "mouth":
        for row, yy, flip in ((0, 120, 1), (1, H - 120, -1)):
            cr.set_source_rgb(*shade(bot, 1.1)); cr.rectangle(0, yy - 140 * flip - (0 if flip > 0 else 0), W, 1);
            gum = (0.95, 0.42, 0.50)
            cr.move_to(-20, yy - 200 * flip); cr.line_to(W + 20, yy - 200 * flip); cr.line_to(W + 20, yy + 30 * flip)
            for i in range(9, -1, -1): cr.line_to(i * 120 + 60, yy + (30 + 20 * math.sin(i)) * flip)
            cr.line_to(-20, yy + 30 * flip); cr.close_path(); cr.set_source_rgb(*gum); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
            for i in range(9):
                x = i * 120 + 60; rrect(cr, x - 50, yy + (20 if flip > 0 else -120), 100, 100, 26)
                cr.set_source_rgb(.99, .97, .92); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
    elif name == "sea":
        for j in range(4):
            yy = 760 + j * 260
            cr.move_to(0, yy)
            for i in range(13): cr.rel_curve_to(45, -28 + 6 * math.sin(t * 2 + j), 45, 28, 90, 0)
            cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgba(1, 1, 1, .10 + .04 * j); cr.fill()
    elif name == "bedroom":
        rrect(cr, 640, 330, 300, 360, 30); cr.set_source_rgb(.10, .12, .28); cr.fill_preserve(); cr.set_line_width(10); cr.set_source_rgb(*OUT); cr.stroke()
        cr.arc(800, 450, 55, 0, 2 * math.pi); cr.set_source_rgb(1, .95, .7); cr.fill(); cr.arc(825, 435, 50, 0, 2 * math.pi); cr.set_source_rgb(.10, .12, .28); cr.fill()
        rrect(cr, -40, 1350, W + 80, 700, 60); cr.set_source_rgb(.55, .62, .95); cr.fill_preserve(); cr.set_line_width(10); cr.set_source_rgb(*OUT); cr.stroke()
    elif name == "night":
        for i in range(70):
            x = rng.uniform(0, W); y = rng.uniform(0, H * .7); r = rng.uniform(1.5, 4)
            cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .4 + .4 * math.sin(t * 2 + i)); cr.fill()
        cr.move_to(0, H)
        x = 0
        while x < W + 100:
            hgt = rng.uniform(180, 420); wd = rng.uniform(90, 170)
            cr.line_to(x, H - hgt); cr.line_to(x + wd, H - hgt); x += wd
        cr.line_to(W, H); cr.close_path(); cr.set_source_rgb(.05, .06, .14); cr.fill()
    else:
        for i in range(14):
            x = rng.uniform(0, W); y = rng.uniform(0, H); r = rng.uniform(40, 120); dy = math.sin(t * .4 + i) * 12
            cr.arc(x, y + dy, r, 0, 2 * math.pi); cr.set_source_rgba(*tint(top, .35), .35); cr.fill_preserve()
            cr.set_line_width(5); cr.set_source_rgba(*shade(bot, .9), .25); cr.stroke()
    # vignette + grain
    v = cairo.RadialGradient(W / 2, H * .45, H * .25, W / 2, H * .45, H * .75)
    v.add_color_stop_rgba(0, 0, 0, 0, 0); v.add_color_stop_rgba(1, 0, 0, 0, .28); cr.set_source(v); cr.paint()

# ------------------------------------------------------------------ props
def draw_prop(cr, p, t, t0):
    k = p["type"]; at = p.get("_at", t0); lt = t - at
    if lt < 0: return
    x, y = p.get("x", W / 2), p.get("y", 900); col = tuple(p.get("color", YEL))
    if k == "heatwaves":
        for i in range(3):
            xx = x + (i - 1) * 70; a = clamp(lt / .4) * (.6 + .4 * math.sin(t * 4 + i))
            cr.move_to(xx, y)
            for j in range(6): cr.rel_curve_to(18, -15, -18, -30, 0, -45)
            cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(1, .55, .25, a); cr.stroke()
    elif k == "rings":
        for i in range(4):
            r = ((lt * 1.6 + i * .25) % 1.0); cr.arc(x, y, 60 + 360 * r, -0.9, 0.9)
            cr.set_line_width(14 * (1 - r)); cr.set_source_rgba(*col, 1 - r); cr.stroke()
    elif k == "firework":
        n = 16; r = 330 * ease(lt / .7); a = clamp(1 - (lt - .5) / 1.2)
        for i in range(n):
            ang = i * 2 * math.pi / n; cr.move_to(x + math.cos(ang) * r * .3, y + math.sin(ang) * r * .3 + lt * 40)
            cr.line_to(x + math.cos(ang) * r, y + math.sin(ang) * r + lt * 60)
            cr.set_line_width(10); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*col, a); cr.stroke()
        if lt < .12: cr.set_source_rgba(1, 1, 1, .5 * (1 - lt / .12)); cr.paint()
    elif k == "bang":
        s = back(lt / .25) * (1 + .03 * math.sin(t * 30)); cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(-.12)
        n = 14; cr.move_to(240, 0)
        for i in range(1, 2 * n + 1):
            r = 240 if i % 2 == 0 else 150; ang = i * math.pi / n; cr.line_to(math.cos(ang) * r, math.sin(ang) * r * .7)
        cr.close_path(); cr.set_source_rgb(*YEL); cr.fill_preserve(); cr.set_line_width(9); cr.set_source_rgb(*OUT); cr.stroke()
        text(cr, p.get("text", "BANG!"), 0, 34, 110, (1, .3, .3), OUT, 14); cr.restore()
    elif k == "snow":
        rng = random.Random(3)
        for i in range(40):
            xx = (rng.uniform(0, W) + math.sin(t + i) * 30) % W; yy = (rng.uniform(0, H) + t * rng.uniform(60, 140)) % H
            cr.arc(xx, yy, rng.uniform(4, 9), 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .8); cr.fill()
    elif k == "thermo":
        lv = lerp(p.get("from", .8), p.get("to", .2), eio(lt / 1.2)); h = 520
        rrect(cr, x - 40, y - h, 80, h, 40); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        cr.arc(x, y + 30, 72, 0, 2 * math.pi); cr.set_source_rgb(.95, .28, .32); cr.fill_preserve(); cr.set_source_rgb(*OUT); cr.stroke()
        rrect(cr, x - 20, y - h * lv, 40, h * lv + 20, 20); cr.set_source_rgb(.95, .28, .32); cr.fill()
    elif k == "drips":
        for i in range(3):
            xx = x + (i - 1) * 110; L = 60 + 160 * ease((lt - i * .3) / 1.5)
            if lt < i * .3: continue
            cr.move_to(xx - 22, y); cr.line_to(xx - 22, y + L); cr.arc_negative(xx, y + L, 22, math.pi, 0); cr.line_to(xx + 22, y)
            cr.close_path(); cr.set_source_rgb(*p.get("color", (.42, .24, .14))); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "sparkles":
        rng = random.Random(int(x))
        for i in range(7):
            xx = x + rng.uniform(-260, 260); yy = y + rng.uniform(-260, 200); ph = (lt * 1.5 + i * .3) % 1.2
            s = 30 * math.sin(clamp(ph / 1.2) * math.pi)
            cr.save(); cr.translate(xx, yy); cr.move_to(0, -s); cr.line_to(s * .25, -s * .25); cr.line_to(s, 0); cr.line_to(s * .25, s * .25)
            cr.line_to(0, s); cr.line_to(-s * .25, s * .25); cr.line_to(-s, 0); cr.line_to(-s * .25, -s * .25); cr.close_path()
            cr.set_source_rgb(1, 1, 1); cr.fill(); cr.restore()
    elif k == "signal":
        x1, y1 = p["x2"], p["y2"]
        for i in range(5):
            u = clamp((lt * 1.4 - i * .12));
            if u <= 0 or u >= 1: continue
            xx = lerp(x, x1, ease(u)); yy = lerp(y, y1, ease(u)) - math.sin(u * math.pi) * 120
            cr.arc(xx, yy, 18, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_line_width(5); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "zzz":
        for i in range(3):
            u = (lt * .6 + i * .33) % 1; text(cr, "Z", x + 60 * u + i * 30, y - 220 * u, 70 + 40 * u, WHITE, OUT, 10, alpha=1 - u)
    elif k == "bigtext":
        s = back(lt / .3); cr.save(); cr.translate(x, y); cr.rotate(p.get("rot", -.05)); cr.scale(s, s)
        text(cr, p["text"], 0, 0, p.get("size", 150), col, OUT, 18); cr.restore()
        if p.get("strike_at") is not None and t >= p["_strike"]:
            u = ease((t - p["_strike"]) / .3); cr.move_to(x - 330, y - 110); cr.line_to(x - 330 + 660 * u, y - 110 + 160 * u)
            cr.move_to(x + 330, y - 110); cr.line_to(x + 330 - 660 * u, y - 110 + 160 * u)
            cr.set_line_width(30); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(.95, .2, .25); cr.stroke()
    elif k == "counter":
        v = lerp(p["from"], p["to"], ease((lt) / p.get("dur", 1.4))); s = back(lt / .3)
        cr.save(); cr.translate(x, y); cr.scale(s, s)
        text(cr, p.get("fmt", "{:.0f}").format(v), 0, 0, p.get("size", 190), col, OUT, 20)
        if p.get("sub"): text(cr, p["sub"], 0, 90, 58, WHITE, OUT, 10)
        cr.restore()
    elif k == "jaw":  # side view: upper teeth row fixed, lower row clacks
        clack = abs(math.sin(lt * 22)) * 40 * clamp(lt / .3)
        for row, yy in ((0, y - 60), (1, y + 60 + clack)):
            rrect(cr, x - 330, yy - (110 if row == 0 else -10), 660, 100, 40); cr.set_source_rgb(.95, .42, .5); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
            for i in range(6):
                xx = x - 275 + i * 110; ty = yy - 20 if row == 0 else yy + 20
                rrect(cr, xx - 45, ty - (70 if row == 0 else 0) + (0 if row == 0 else -70) + (0 if row == 0 else 0), 90, 90, 22)
                cr.set_source_rgb(.99, .97, .92); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "vessel":  # skin layer + vessel narrowing
        u = eio(lt / 3.0); wv = lerp(130, 70, u)
        cr.rectangle(0, y - 260, W, 120); cr.set_source_rgb(1.0, .80, .70); cr.fill()
        text(cr, "SKIN", 120, y - 185, 44, OUT, WHITE, 0, align="l")
        rrect(cr, -20, y - wv / 2, W + 40, wv, wv / 2); cr.set_source_rgb(.85, .25, .32); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
        rrect(cr, -20, y + 250, W + 40, 120, 60); cr.set_source_rgb(.85, .25, .32); cr.fill_preserve(); cr.stroke()
        text(cr, "CORE", 120, y + 425, 44, WHITE, OUT, 8, align="l")
        for i in range(10):
            xx = (i * 130 + lt * 260) % (W + 100) - 50
            cr.save(); cr.translate(xx, y + 310); cr.scale(1, .55); cr.arc(0, 0, 34, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(.95, .3, .35); cr.fill_preserve(); cr.set_line_width(5); cr.set_source_rgb(*OUT); cr.stroke()
        for i in range(int(lerp(6, 1, u))):
            xx = (i * 190 + lt * 120) % (W + 100) - 50
            cr.arc(xx, y, max(8, wv * .38), 0, 2 * math.pi); cr.set_source_rgb(.95, .3, .35); cr.fill()
    elif k == "dial":
        v = lerp(p.get("from", 0.1), p.get("to", 0.9), back(lt / .9, 1.4)); r = 170
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(10); cr.set_source_rgb(*OUT); cr.stroke()
        for i in range(9):
            a = math.pi * (0.75 + 1.5 * i / 8); c = (lerp(.3, 1, i / 8), lerp(.6, .3, i / 8), lerp(1, .3, i / 8))
            cr.arc(x, y, r - 30, a - .08, a + .08); cr.set_line_width(28); cr.set_source_rgb(*c); cr.stroke()
        a = math.pi * (0.75 + 1.5 * v); cr.move_to(x, y); cr.line_to(x + math.cos(a) * (r - 45), y + math.sin(a) * (r - 45))
        cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*OUT); cr.stroke(); cr.arc(x, y, 18, 0, 2 * math.pi); cr.fill()
        text(cr, p.get("text", "HEATING"), x, y + r + 70, 50, WHITE, OUT, 10)
    elif k == "glowspot":
        r = 60 + 20 * math.sin(t * 6); g = cairo.RadialGradient(x, y, 0, x, y, r * 2)
        g.add_color_stop_rgba(0, 1, 1, .6, .95); g.add_color_stop_rgba(1, 1, .9, .3, 0); cr.set_source(g); cr.arc(x, y, r * 2, 0, 2 * math.pi); cr.fill()
    elif k == "hooktext":
        k2 = back(lt / .25); wig = math.sin(t * 5) * .02
        cr.save(); cr.translate(x, y); cr.rotate(-.03 + wig); cr.scale(k2, k2)
        for i, line in enumerate(p["lines"]):
            text(cr, line, 0, i * 112, p.get("size", 100), YEL if i == len(p["lines"]) - 1 else WHITE, OUT, 18)
        cr.restore()
    elif k == "bricks":  # skin wall: cells + fat cement, cracks open and water escapes
        crack = clamp((lt - p.get("crack_at_rel", 1.5)) / 1.5) if p.get("crack", True) else 0
        # fat 'cement' behind the cells: golden when healthy, fades to dark gaps when dry
        rrect(cr, x - 470, y - 215, 940, 400, 30)
        cr.set_source_rgb(lerp(1.0, .30, crack), lerp(.82, .22, crack), lerp(.35, .35, crack)); cr.fill_preserve()
        cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
        for r_ in range(4):
            for c_ in range(5):
                off = 95 if r_ % 2 else 0
                if r_ % 2 and c_ == 4: continue
                bx = x - 380 + c_ * 190 + off; by = y - 145 + r_ * 95
                shrink = 1 - .14 * crack
                rrect(cr, bx - 85 * shrink, by - 38 * shrink, 170 * shrink, 76 * shrink, 22)
                cr.set_source_rgb(1, lerp(.80, .74, crack), lerp(.68, .62, crack)); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
                if crack > 0.05 and (r_ * 5 + c_) % 3 == 0:  # zig-zag crack across some cells
                    cr.move_to(bx - 50, by - 30)
                    for j, (dx, dy) in enumerate([(-20, -8), (5, 4), (-5, 14), (25, 30)]):
                        cr.line_to(bx - 50 + (j + 1) * 25 * crack + dx * crack, by - 30 + dy * 2 * crack + j * 6 * crack)
                    cr.set_line_width(5); cr.set_source_rgb(*OUT); cr.stroke()
        if p.get("lid"):  # moisturiser film settles on top like a lid
            u = ease(clamp(lt / 1.2)); ly = lerp(y - 520, y - 245, u)
            rrect(cr, x - 490, ly, 980, 60, 30); cr.set_source_rgba(.55, .85, 1, .85); cr.fill_preserve()
            cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
            text(cr, "MOISTURISER", x, ly - 40, 48, (.55, .85, 1), OUT, 8)
        for i in range(6):
            u = ((lt * .7 + i * .17) % 1.0)
            if (crack > 0.05 or p.get("leak", False)) and not p.get("lid"):
                xx = x - 380 + i * 150; yy = y - 220 - u * 420
                cr.save(); cr.translate(xx, yy); cr.scale(.35, .35); p_drop(cr, 0, 0, 100); cr.restore()
                cr.set_source_rgba(.45, .78, 1, 1 - u); cr.fill()
    elif k == "alarms":  # cold sensors ringing
        for i in range(3):
            xx = x + (i - 1) * 260; on = lt > i * .25; sh = math.sin(t * 40) * 6 if on else 0
            cr.arc(xx + sh, y, 70, math.pi, 0); cr.line_to(xx + 80 + sh, y + 40); cr.line_to(xx - 80 + sh, y + 40); cr.close_path()
            cr.set_source_rgb(*((0.45, 0.8, 1) if on else (.8, .8, .85))); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
            if on: text(cr, "COLD!", xx, y - 100, 46, (0.45, 0.8, 1), OUT, 8)
    elif k == "lockkey":  # menthol key into cold-sensor lock
        u = ease(lt / 1.0)
        rrect(cr, x - 20, y - 90, 200, 180, 30); cr.set_source_rgb(.45, .8, 1); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        cr.arc(x + 80, y - 90, 60, math.pi, 0); cr.set_line_width(26); cr.stroke()
        kx = lerp(x - 420, x - 40, u); cr.arc(kx - 60, y, 50, 0, 2 * math.pi); cr.set_source_rgb(.4, .9, .55); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        rrect(cr, kx - 15, y - 16, 120, 32, 10); cr.set_source_rgb(.4, .9, .55); cr.fill_preserve(); cr.set_source_rgb(*OUT); cr.stroke()
        text(cr, "MENTHOL", kx - 60, y + 110, 44, (.4, .9, .55), OUT, 8)
        if u >= 1: text(cr, "CLICK!", x + 80, y - 190, 56, YEL, OUT, 10)
    elif k == "cochlea":
        cr.save(); cr.translate(x, y)
        cr.move_to(0, 0)
        for i in range(200):
            a = i * .08; r = 8 + i * 1.3; cr.line_to(math.cos(a) * r, math.sin(a) * r)
        cr.set_line_width(46); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*OUT); cr.stroke_preserve()
        cr.set_line_width(32); cr.set_source_rgb(1, .78, .7); cr.stroke(); cr.restore()
        loud = p.get("loud", 0); bend = (math.sin(t * (30 if loud else 4)) * (0.6 if loud else .15))
        tired = clamp((lt - p.get("tired_at_rel", 99)) / 1.0)
        for i in range(9):
            hx = x - 360 + i * 90; hy = y + 380
            cr.move_to(hx, hy); cr.line_to(hx + bend * 60 + tired * 40, hy - 90 + tired * 40)
            cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*OUT); cr.stroke()
            cr.arc(hx, hy + 10, 22, 0, 2 * math.pi); cr.set_source_rgb(1, .7, .6); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
        text(cr, "HAIR CELLS", x, y + 470, 46, WHITE, OUT, 8)
    elif k == "bucket":
        lv = clamp(lerp(p.get("from", .1), p.get("to", .9), eio(lt / p.get("dur", 3.0))))
        cr.move_to(x - 150, y - 180); cr.line_to(x + 150, y - 180); cr.line_to(x + 115, y + 180); cr.line_to(x - 115, y + 180); cr.close_path()
        cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); path = cr.copy_path(); cr.save(); cr.clip()
        cr.rectangle(x - 160, y + 180 - 360 * lv, 320, 360 * lv); cr.set_source_rgb(.98, .82, .45); cr.fill(); cr.restore()
        cr.append_path(path); cr.set_line_width(9); cr.set_source_rgb(*OUT); cr.stroke()
        text(cr, p.get("text", "SLEEP PRESSURE"), x, y + 260, 46, WHITE, OUT, 8)
    elif k == "folds":  # vocal cords from above: two bands that vibrate; swollen = puffy, slower, gap stays open
        sw = p.get("swell", 0) * clamp(lt / 1.0); vib = abs(math.sin(t * (55 - 25 * sw))) * (26 - 6 * sw)
        rrect(cr, x - 260, y - 300, 520, 600, 120); cr.set_source_rgb(.55, .12, .2); cr.fill()
        for side in (-1, 1):
            rx = 85 + 45 * sw; gap = 6 + vib + 22 * sw
            cr.save(); cr.translate(x + side * (gap + rx), y); cr.scale(rx / 270, 1); cr.arc(0, 0, 270, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(*((1, .82, .82) if sw < .5 else (1, .55, .55))); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        text(cr, "VOCAL CORDS", x, y + 380, 46, WHITE, OUT, 8)
    elif k == "files":
        for i in range(3):
            yy = y - 220 + i * 170; op = ease((lt - i * .3) / .4) * 110
            rrect(cr, x - 220, yy, 440, 150, 16); cr.set_source_rgb(.75, .7, .95); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
            rrect(cr, x - 200 + op, yy + 15, 400, 120, 12); cr.set_source_rgb(.9, .88, 1); cr.fill_preserve(); cr.stroke()
        if lt > 1.2: text(cr, "EMPTY!", x + 100, y - 280, 70, (1, .45, .45), OUT, 12)
    elif k == "pillows":
        for i in range(p.get("n", 2)):
            yy = y - i * 70; rrect(cr, x - 230, yy - 45, 460, 100, 50); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "arrows":  # gravity arrows
        for i in range(3):
            u = (lt * 1.2 + i * .33) % 1; xx = x + (i - 1) * 140; yy = y + u * 200 * (1 if p.get("dir", "down") == "down" else -1)
            cr.move_to(xx, yy - 50); cr.line_to(xx, yy + 40); cr.move_to(xx - 30, yy + 10); cr.line_to(xx, yy + 45); cr.line_to(xx + 30, yy + 10)
            cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*col, 1 - u); cr.stroke()
    elif k == "plate":
        cr.save(); cr.translate(x, y); cr.scale(1, .32); cr.arc(0, 0, 260, 0, 2 * math.pi); cr.restore(); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        for i in range(p.get("n", 5)):
            cr.save(); cr.translate(x - 160 + i * 80, y - 20 - (i % 2) * 18); cr.scale(1, .75); cr.arc(0, 0, 44, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(.95, .78, .35); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "door":  # open doorway, optional 'swing' after lt
        rrect(cr, x - 170, y - 330, 340, 560, 18); cr.set_source_rgb(.55, .36, .22); cr.fill_preserve(); cr.set_line_width(9); cr.set_source_rgb(*OUT); cr.stroke()
        rrect(cr, x - 135, y - 295, 270, 525, 10); cr.set_source_rgb(.98, .93, .80); cr.fill()
        u = ease(lt / .8) if p.get("swing", True) else 0
        cr.move_to(x - 135, y - 295); cr.line_to(x - 135 + 270 * (1 - .75 * u), y - 295 + 40 * u); cr.line_to(x - 135 + 270 * (1 - .75 * u), y + 230 - 40 * u); cr.line_to(x - 135, y + 230); cr.close_path()
        cr.set_source_rgb(.72, .50, .32); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
        cr.arc(x - 135 + 270 * (1 - .75 * u) - 25, y - 30, 12, 0, 2 * math.pi); cr.set_source_rgb(1, .8, .3); cr.fill()
    elif k == "notes":  # floating music notes
        for i in range(5):
            u = ((lt * .45 + i * .2) % 1.0); xx = x + (i - 2) * 120 + math.sin(lt * 2 + i) * 30; yy = y - u * 380
            cr.save(); cr.translate(xx, yy); cr.rotate(math.sin(lt * 3 + i) * .25)
            cr.save(); cr.scale(1, .75); cr.arc(0, 0, 26, 0, 2 * math.pi); cr.restore(); cr.set_source_rgba(*col, 1 - u); cr.fill()
            cr.rectangle(18, -90, 9, 90); cr.fill(); cr.move_to(27, -90); cr.curve_to(60, -75, 60, -45, 40, -30); cr.set_line_width(9); cr.set_source_rgba(*col, 1 - u); cr.stroke(); cr.restore()
    elif k == "wind":  # wind streaks blowing from left
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(6):
            u = ((lt * .9 + i * .17) % 1.0); yy = y - 220 + i * 85; xx = -200 + u * (W + 400)
            cr.move_to(xx - 160, yy); cr.curve_to(xx - 80, yy - 20, xx, yy + 20, xx + 60, yy - 10)
            cr.set_line_width(10); cr.set_source_rgba(1, 1, 1, .75 * math.sin(u * math.pi)); cr.stroke()
    elif k == "plane":  # little WW2 plane crossing with radar rings
        u = (lt * .18) % 1.0; xx = -150 + u * (W + 300)
        cr.save(); cr.translate(xx, y)
        rrect(cr, -110, -22, 220, 44, 22); cr.set_source_rgb(.45, .55, .40); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
        cr.move_to(-25, -12); cr.line_to(15, -95); cr.line_to(45, -95); cr.line_to(30, -12); cr.close_path(); cr.move_to(-25, 12); cr.line_to(15, 95); cr.line_to(45, 95); cr.line_to(30, 12); cr.close_path()
        cr.move_to(-110, 0); cr.line_to(-140, -45); cr.line_to(-120, -45); cr.line_to(-90, -10); cr.close_path()
        cr.set_source_rgb(.38, .47, .33); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke(); cr.restore()
        if p.get("radar", True):
            for i in range(3):
                r = ((lt * .6 + i / 3) % 1.0) * 380; cr.arc(W / 2, y + 520, r, math.pi * 1.15, math.pi * 1.85)
                cr.set_line_width(8); cr.set_source_rgba(.4, 1, .6, 1 - r / 380); cr.stroke()
    elif k == "dreamcloud":  # thought cloud with stars; fades out after fade_at_rel
        fade = clamp((lt - p.get("fade_at_rel", 99)) / 1.5); a = (1 - fade) * ease(lt / .5)
        for (cx, cy, r) in [(-150, 0, 110), (-40, -60, 130), (90, -30, 120), (170, 30, 90), (0, 50, 110), (-110, 60, 80)]:
            cr.arc(x + cx, y + cy, r, 0, 2 * math.pi); cr.new_sub_path()
        cr.set_source_rgba(1, 1, 1, .95 * a); cr.fill()
        for i in range(5):
            sx = x - 150 + i * 75; sy = y - 10 + math.sin(lt * 2 + i) * 25
            cr.arc(sx, sy, 14, 0, 2 * math.pi); cr.set_source_rgba(.65, .5, 1, a); cr.fill()
        for (cx, cy, r) in [(60, 210, 26), (100, 270, 16)]:
            cr.arc(x + cx, y + cy, r, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .9 * a); cr.fill()
    elif k == "canals":  # three loops of the inner ear with swirling fluid dots
        spin = p.get("spin", 1.0)
        for i, (cx, cy, rx, ry, rot) in enumerate([(-130, -40, 150, 110, -.3), (110, -70, 120, 150, .4), (20, 120, 170, 90, 0)]):
            cr.save(); cr.translate(x + cx, y + cy); cr.rotate(rot); cr.scale(1, ry / rx); cr.arc(0, 0, rx, 0, 2 * math.pi); cr.restore()
            cr.set_line_width(46); cr.set_source_rgb(*OUT); cr.stroke_preserve(); cr.set_line_width(32); cr.set_source_rgb(1, .86, .78); cr.stroke()
            for j in range(4):
                a = j * math.pi / 2 + lt * 2.2 * spin * (1 if i % 2 else -1)
                px = math.cos(a) * rx; py = math.sin(a) * rx
                cr.save(); cr.translate(x + cx, y + cy); cr.rotate(rot); cr.scale(1, ry / rx); cr.arc(px, py, 11 * rx / ry if ry < rx else 11, 0, 2 * math.pi); cr.restore()
                cr.set_source_rgb(.35, .7, 1); cr.fill()
        cr.arc(x - 10, y + 10, 50, 0, 2 * math.pi); cr.set_source_rgb(1, .86, .78); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
    elif k == "germs":  # wobbly green bacteria
        n = p.get("n", 7)
        for i in range(n):
            gx = x + math.cos(i * 2.4) * (120 + 60 * (i % 3)) + math.sin(lt * 1.5 + i) * 15
            gy = y + math.sin(i * 2.4) * (90 + 40 * (i % 2)) + math.cos(lt * 1.8 + i) * 12
            cr.save(); cr.translate(gx, gy); cr.rotate(i + lt * .5); cr.scale(1, .55); cr.arc(0, 0, 40, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(.55, .82, .35); cr.fill_preserve(); cr.set_line_width(6); cr.set_source_rgb(*OUT); cr.stroke()
            for e in (-1, 1): cr.arc(gx + e * 9, gy - 4, 4.5, 0, 2 * math.pi); cr.set_source_rgb(*OUT); cr.fill()
    elif k == "tears":  # teardrops falling from both sides of an eye actor at x,y (size s)
        sz = p.get("s", 280); n = 3 if not p.get("heavy") else 5
        for side in (-1, 1):
            for i in range(n):
                u = ((lt * (1.1 if p.get("heavy") else .8) + i / n) % 1.0)
                xx = x + side * (.58 * sz + 25 * u); yy = y + .05 * sz + u * 380
                cr.save(); cr.translate(xx, yy); cr.scale(.32, .32); p_drop(cr, 0, 0, 100); cr.restore()
                cr.set_source_rgba(.45, .78, 1, 1 - u * .8); cr.fill_preserve(); cr.set_line_width(4); cr.set_source_rgba(*OUT, 1 - u * .8); cr.stroke()
    elif k == "range":  # bar from a to b
        u = ease(lt / 1.2); x0, x1 = 140, W - 140
        rrect(cr, x0, y - 30, x1 - x0, 60, 30); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
        rrect(cr, x0 + 6, y - 24, (x1 - x0 - 12) * u, 48, 24); cr.set_source_rgb(*TEAL); cr.fill()
        for lab, fx in p.get("ticks", []):
            if u >= fx:
                xx = x0 + (x1 - x0) * fx; text(cr, lab, xx, y - 60, 52, WHITE, OUT, 10)

# ------------------------------------------------------------------ actors
def actor_state(a, t, t0, shot):
    x, y, s = a.get("x", W / 2), a.get("y", 980), a.get("s", 300)
    # entrance overshoot
    ent = a.get("enter", True); k = back((t - t0) / .42) if ent else 1.0
    sx = sy = k
    seed = sum(map(ord, a["id"]))
    # idle breathe
    br = math.sin(t * 2.2 + seed) * .018; sx *= 1 - br; sy *= 1 + br
    # talking squash
    talk = 0.0
    if speaker_at(t) == a["id"].upper():
        talk = env_at(t); sy *= 1 + .05 * talk; sx *= 1 - .03 * talk
    fx = a.get("fx")
    if fx == "shiver": x += math.sin(t * 61 + seed) * 7; y += math.cos(t * 47) * 3
    if fx == "float": y += math.sin(t * 1.6 + seed) * 18
    if fx == "squeeze": q = math.sin(t * 38 + seed); sx *= 1 - .07 * q; sy *= 1 + .05 * q
    if fx == "hop" : y -= abs(math.sin(t * 5 + seed)) * 20
    if fx == "melt":
        m = eio((t - a["_melt"]) / 3.0) if "_melt" in a else 0; sy *= 1 - .22 * m; sx *= 1 + .1 * m; y += s * .18 * m
    if fx == "jump" and "_jump" in a:
        u = (t - a["_jump"]) / .45
        if 0 <= u <= 1: y -= math.sin(u * math.pi) * 160; sy *= 1 + .12 * math.sin(u * math.pi); sx *= 1 - .08 * math.sin(u * math.pi)
        if 1 < u < 1.4: sy *= 1 - .12 * (1 - (u - 1) / .4); sx *= 1 + .1 * (1 - (u - 1) / .4)
    # mood
    mood = a.get("mood", "happy")
    for at, m in a.get("_moods", []):
        if t >= at: mood = m
    # blink: per-actor random schedule
    rng = random.Random(seed); blink = 0.0; tt = rng.uniform(.5, 2.5)
    while tt < t + .2:
        if 0 <= t - tt < .13: blink = math.sin((t - tt) / .13 * math.pi)
        tt += rng.uniform(2.0, 4.5)
    # look
    lk = a.get("look", "cam")
    sp = speaker_at(t)
    if lk == "auto":
        tgt = None
        if sp and sp != a["id"].upper():
            for o in shot["actors"]:
                if o["id"].upper() == sp: tgt = (o.get("x", W / 2), o.get("y", 980))
        lk = tgt or "cam"
    if lk == "cam": look = (math.sin(t * .7 + seed) * .15, math.sin(t * .5 + seed) * .1)
    else:
        tx, ty = lk if isinstance(lk, (list, tuple)) else (W / 2, 980); dx, dy = tx - x, ty - y; d = math.hypot(dx, dy) or 1
        look = (dx / d, dy / d)
    return x, y, s, sx, sy, mood, blink, look, talk

POSES = {  # (left hand dx,dy), (right hand dx,dy) in units of s, relative to body centre
    "idle": ((-.82, .45), (.82, .45)), "point": ((-.8, .45), (1.0, -.25)), "hug": ((.25, .2), (-.25, .28)),
    "shrug": ((-.95, -.2), (.95, -.2)), "wave": ((-.8, .45), (.85, -.55)), "hips": ((-.62, .3), (.62, .3)),
    "cheer": ((-.75, -.7), (.75, -.7)), "think": ((-.8, .45), (.18, .32)), "thumbs": ((-.8, .45), (.95, .0))}
def pose_at(a, t):
    cur = a.get("pose", "idle"); prev = cur; at = -9
    for c, p in a.get("_poses", []):
        if t >= c: prev, cur, at = cur, p, c
    k = back((t - at) / .28, 1.6)
    P0, P1 = POSES[prev], POSES[cur]
    return [tuple(lerp(P0[i][j], P1[i][j], k) for j in (0, 1)) for i in (0, 1)], cur
def limb(cr, x0, y0, x1, y1, s, col, bend=1):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = x1 - x0, y1 - y0
    cx, cy = mx - dy * .25 * bend, my + dx * .25 * bend
    for w, c in ((.13 * s, OUT), (.075 * s, col)):
        cr.move_to(x0, y0); cr.curve_to(cx, cy, cx, cy, x1, y1); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.set_source_rgb(*c); cr.stroke()
def hand(cr, x, y, s, col, thumb=False):
    r = .12 * s; cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_line_width(.045 * s); cr.set_source_rgb(*OUT); cr.stroke()
    if thumb:
        rrect(cr, x - .04 * s, y - .24 * s, .08 * s, .16 * s, .04 * s); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(*OUT); cr.stroke()

def draw_actor(cr, a, t, t0, shot):
    x, y, s, sx, sy, mood, blink, look, talk = actor_state(a, t, t0, shot)
    kind = a["kind"]; col = tuple(a.get("color", PAL.get(kind, (1, .7, .7))))
    cr.save(); cr.translate(x, y + s * .9); cr.scale(sx * (-1 if a.get("flip") else 1), sy); cr.translate(-x, -(y + s * .9))
    # contact shadow
    cr.save(); cr.translate(x, y + s * 1.0); cr.scale(1, .18); cr.arc(0, 0, s * .55, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgba(0, 0, 0, .18); cr.fill()
    limbs = a.get("limbs", kind in ("carrot", "eye", "foot", "potato", "tooth", "brain", "choc", "tongue", "ear", "heart", "blob", "muscle", "mito", "stomach", "nose", "drop", "lungs", "pudding", "skin", "mint", "clock"))
    lc = shade(col, .9) if kind != "tooth" else (0.96, 0.93, 0.86)
    if limbs:  # legs behind body
        hop = abs(math.sin(t * 9)) * .05 * s if a.get("fx") in ("shiver", "squeeze") else 0
        for side in (-1, 1):
            hx, hy = x + side * .25 * s, y + .7 * s; fx_, fy_ = x + side * .3 * s, y + 1.12 * s - hop
            limb(cr, hx, hy, fx_, fy_, s, lc, 0)
            cr.save(); cr.translate(fx_ + side * .05 * s, fy_ + .02 * s); cr.scale(1, .6); cr.arc(0, 0, .14 * s, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(*shade(col, .55) if kind != "tooth" else (0.35, 0.55, 0.95)); cr.fill_preserve(); cr.set_line_width(.04 * s); cr.set_source_rgb(*OUT); cr.stroke()
    draw_body(cr, kind, x, y, s, col, t)
    if limbs:
        hands, pname = pose_at(a, t)
        if a.get("fx") == "shiver" and pname == "idle": hands = POSES["hug"]
        wob = talk * .06
        for side, (hx, hy) in zip((-1, 1), hands):
            sxp, syp = x + side * .55 * s, y + .12 * s
            if pname == "wave" and side == 1: hx += math.sin(t * 12) * .15
            ex_, ey_ = x + hx * s, y + (hy - wob * (1 if side > 0 else .5) * math.sin(t * 9)) * s
            if a.get("fx") == "shiver": ex_ += math.sin(t * 70 + side) * .02 * s
            limb(cr, sxp, syp, ex_, ey_, s, lc, -side)
            hand(cr, ex_, ey_, s, lc, thumb=(pname == "thumbs" and side == 1))
    if kind == "clock":
        for ang, L in ((t * .3, .38), (t * 3.6, .5)):
            cr.move_to(x, y); cr.line_to(x + math.sin(ang) * L * s, y - math.cos(ang) * L * s)
            cr.set_line_width(.05 * s); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*OUT); cr.stroke()
    if kind == "calendar":
        if a.get("label"): text(cr, a["label"], x, y + .2 * s, .5 * s, OUT, WHITE, 0)
    else:
        face(cr, x, y + FACE_DY.get(kind, 0) * s, s * a.get("face_s", .85), mood, look, talk, blink, shade(col, .78) if False else col, t,
             open_o=(mood == "shock"))
    if kind == "mito":
        fy = y + FACE_DY.get(kind, 0) * s; fs = s * a.get("face_s", .85)
        for side in (-1, 1):
            cr.arc(x + side * .21 * fs, fy - .05 * fs, .2 * fs, 0, 2 * math.pi); cr.set_line_width(.05 * fs); cr.set_source_rgb(.25, .7, .95); cr.stroke()
        cr.move_to(x - .41 * fs, fy - .05 * fs); cr.line_to(x - .62 * fs, fy - .12 * fs); cr.move_to(x + .41 * fs, fy - .05 * fs); cr.line_to(x + .62 * fs, fy - .12 * fs)
        cr.set_line_width(.05 * fs); cr.set_source_rgb(.25, .7, .95); cr.stroke()
    # sweat drop on worried/cold
    if mood in ("worried", "cold", "shock") and a.get("sweat", True):
        u = (t * .8 + sum(map(ord, a["id"])) * .1) % 1
        dx, dy = x + .5 * s, y - .5 * s + u * .4 * s
        cr.move_to(dx, dy - 30); cr.curve_to(dx + 22, dy, dx + 18, dy + 22, dx, dy + 22); cr.curve_to(dx - 18, dy + 22, dx - 22, dy, dx, dy - 30)
        cr.set_source_rgba(.6, .85, 1, 1 - u); cr.fill_preserve(); cr.set_line_width(4); cr.set_source_rgba(*OUT, 1 - u); cr.stroke()
    cr.restore()

# ------------------------------------------------------------------ label + captions + hud
def pill(cr, s, x, y, t, at, col=WHITE, txt=OUT, size=54):
    if t < at: return
    k = back((t - at) / .3); font(cr, size); w = cr.text_extents(s).x_advance + 70; h = size + 40
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    rrect(cr, -w / 2 + 6, -h / 2 + 8, w, h, h / 2); cr.set_source_rgba(0, 0, 0, .25); cr.fill()
    rrect(cr, -w / 2, -h / 2, w, h, h / 2); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*OUT); cr.stroke()
    text(cr, s, 0, size * .36, size, txt, sw=0); cr.restore()

CAPS = []
def build_caps():
    subs = B.get("caption_subs", [])
    for b in VO["beats"]:
        for s in b["sents"]:
            txt = s["text"]
            for a_, c_ in subs: txt = txt.replace(a_, c_)
            words = txt.split(); tot = sum(len(w) + 1 for w in words) + 2; c = 0; cur = []
            for w in words:
                cur.append((w, s["start"] + s["dur"] * c / tot)); c += len(w) + 1
                if len(cur) >= 3 or w[-1] in ",.?!": CAPS.append((cur, b["spk"])); cur = []
            if cur: CAPS.append((cur, b["spk"]))
def captions(cr, t):
    for n, (ws, spk) in enumerate(CAPS):
        a = ws[0][1]; b_ = CAPS[n + 1][0][0][1] if n + 1 < len(CAPS) else VO["total"]
        if a <= t < b_:
            pop = back((t - a) / .14); words = [w.upper() for w, _ in ws]
            font(cr, 92); sp = cr.text_extents(" ").x_advance
            tot = sum(cr.text_extents(w).x_advance for w in words) + sp * (len(words) - 1)
            size = 92 if tot < 940 else 92 * 940 / tot; font(cr, size)
            wd = [cr.text_extents(w).x_advance for w in words]; sp = cr.text_extents(" ").x_advance
            tot = sum(wd) + sp * (len(words) - 1); x = W / 2 - tot / 2; y = 1590
            cr.save(); cr.translate(W / 2, y - 30); cr.scale(.85 + .15 * pop, .85 + .15 * pop); cr.translate(-W / 2, -(y - 30))
            hi = YEL if spk == "N" else (0.55, 0.95, 1.0)
            nxt = [w_ for _, w_ in ws[1:]] + [b_]
            for w, (_, wt_), d, we in zip(words, ws, wd, nxt):
                text(cr, w, x, y, size, hi if wt_ <= t < we else WHITE, OUT, 16, align="l"); x += d + sp
            cr.restore(); return
def hud(cr):
    s = "@cellsplained"; font(cr, 32); tw = cr.text_extents(s).x_advance; w = tw + 76; x0 = (W - w) / 2; y0 = 258
    rrect(cr, x0, y0, w, 56, 28); cr.set_source_rgba(0, 0, 0, .35); cr.fill()
    cr.arc(x0 + 30, y0 + 28, 9, 0, 2 * math.pi); cr.set_source_rgb(*TEAL); cr.fill()
    text(cr, s, x0 + 50, y0 + 39, 32, WHITE, sw=0, align="l", alpha=.9)

# ------------------------------------------------------------------ frame
SHOTS = []
def prep():
    global SHOTS
    SHOTS = []
    for sh in B["shots"]:
        sh = json.loads(json.dumps(sh)); bi = sh["b"]
        sh["t0"] = beat_t(bi) - (0.12 if bi > 0 else 0) if sh.get("at") is None else cue(sh["at"], bi) - .05
        for a in sh["actors"]:
            a["_moods"] = [(cue(c, bi), m) for c, m in a.get("moods", [])]
            if a.get("melt_at") is not None: a["_melt"] = cue(a["melt_at"], bi)
            if a.get("jump_at") is not None: a["_jump"] = cue(a["jump_at"], bi)
            a["_poses"] = [(cue(c, bi), p_) for c, p_ in a.get("poses", [])]
        for p in sh.get("props", []):
            p["_at"] = cue(p.get("at"), bi) if p.get("at") is not None else sh["t0"]
            if p.get("strike_at") is not None: p["_strike"] = cue(p["strike_at"], bi)
        if sh.get("label"): sh["label"]["_at"] = cue(sh["label"].get("at"), bi) if sh["label"].get("at") is not None else sh["t0"] + .25
        SHOTS.append(sh)
        for c, amt in sh.get("punch", []): PUNCH.append((cue(c, bi), amt))
        for c, d in sh.get("shake", []): SHAKE.append((cue(c, bi), d))
    for bi, c, txt, col in B.get("status", []): STATUS.append((cue(c, bi), txt, tuple(col)))
    SHOTS.sort(key=lambda s: s["t0"]); SHOTS[0]["t0"] = 0.0
    build_caps()
def total(): return VO["total"] + B.get("tail", 1.6)
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if s["t0"] <= t: cur = s
    return cur

def draw_scene(cr, sh, t, cover=False):
    t0 = sh["t0"]
    cr.save()
    pz, sdx, sdy = cam_fx(t) if not cover else (0, 0, 0)
    z = 1 + sh.get("push", .03) * ((t - t0) / 3.0) + pz
    fx, fy = sh.get("focus", (W / 2, 980))
    cr.translate(fx + sdx, fy + sdy); cr.scale(z, z); cr.translate(-fx, -fy)
    draw_set(cr, sh.get("set", "body"), t, sh.get("seed", 0))
    for p in sh.get("props", []):
        if p.get("behind", False) and not cover: draw_prop(cr, p, t, t0)
    if cover: cr.translate(0, 170)
    for a in sorted(sh["actors"], key=lambda a: a.get("z", a.get("y", 980))):
        draw_actor(cr, a, t, t0 if not cover else t0 - 5, sh)
    for p in sh.get("props", []):
        if not p.get("behind", False) and not cover: draw_prop(cr, p, t, t0)
    if not cover: fg_bubbles(cr, t, sh.get("set", "body"))
    cr.restore()

def draw_frame(cr, t, cover=False):
    sh = shot_at(t); t0 = sh["t0"]; idx = SHOTS.index(sh)
    u = (t - t0) / .38
    if not cover and idx > 0 and u < 1 and sh.get("trans", "cell") == "cell":
        draw_scene(cr, SHOTS[idx - 1], t)
        r = ease(u) * 1250; cx, cy = sh.get("focus", (W / 2, 980))
        cr.save(); cr.new_path()
        for i in range(73):
            a = i / 72 * 2 * math.pi; rr = r * (1 + .06 * math.sin(a * 5 + t * 8))
            (cr.move_to if i == 0 else cr.line_to)(cx + math.cos(a) * rr, cy + math.sin(a) * rr)
        cr.close_path(); path = cr.copy_path(); cr.clip()
        draw_scene(cr, sh, t); cr.restore()
        cr.new_path(); cr.append_path(path); cr.set_line_width(26); cr.set_source_rgb(.72, .55, 1.0); cr.stroke_preserve()
        cr.set_line_width(8); cr.set_source_rgb(*OUT); cr.stroke()
    else:
        draw_scene(cr, sh, t, cover)
    if sh.get("title"):
        tt = sh["title"]; k = back((t - t0) / .3)
        cr.save(); cr.translate(W / 2, 470); cr.scale(k, k); text(cr, tt, 0, 0, sh.get("title_size", 96), WHITE, OUT, 16); cr.restore()
    if sh.get("label") and not cover: L = sh["label"]; pill(cr, L["text"], L.get("x", W / 2), L.get("y", 1340), t, L["_at"], tuple(L.get("color", WHITE)), size=L.get("size", 54))
    hud(cr)
    if not cover: status_chip(cr, t); mito(cr, t); captions(cr, t)
    else:
        c = B["cover"]
        rrect(cr, 50, 330, W - 100, 270, 40); cr.set_source_rgba(0, 0, 0, .38); cr.fill()
        def fit(s_, sz):
            font(cr, sz); w_ = cr.text_extents(s_).x_advance; return sz if w_ < 920 else sz * 920 / w_
        text(cr, c[0], W / 2, 440, fit(c[0], 80), WHITE, OUT, 14); text(cr, c[1], W / 2, 560, fit(c[1], 108), YEL, OUT, 18)
        if len(c) > 2: pill(cr, c[2], W / 2, 1500, 99, 0, (1, .45, .55), WHITE, 56)

def fg_bubbles(cr, t, setname):
    if setname in ("night", "studio"): return
    rng = random.Random(11)
    for i in range(5):
        r = rng.uniform(120, 220); x = (rng.uniform(0, W) + t * rng.uniform(25, 60)) % (W + 2 * r) - r
        y = rng.choice([rng.uniform(80, 420), rng.uniform(H - 420, H - 60)])
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .07); cr.fill()

def status_chip(cr, t):
    cur = None
    for at, txt, col in STATUS:
        if t >= at: cur = (at, txt, col)
    if not cur: return
    at, txt, col = cur; k = back((t - at) / .3); font(cr, 40); w = cr.text_extents("BODY STATUS: " + txt).x_advance + 64
    cr.save(); cr.translate(W / 2, 352); cr.scale(k, k)
    rrect(cr, -w / 2, -30, w, 60, 30); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_line_width(5); cr.set_source_rgb(*OUT); cr.stroke()
    text(cr, "BODY STATUS: " + txt, 0, 14, 40, WHITE, OUT, 6); cr.restore()

def mito(cr, t):
    """Cellsplained's host: pops in at bottom-right on narrator lines and lip-syncs to them."""
    vis = 0.0
    for b in VO["beats"]:
        if b["spk"] == "N":
            a0, a1 = b["start"] - .1, b["start"] + b["dur"] + .2
            if a0 <= t <= a1: vis = max(vis, min(back((t - a0) / .35), clamp((a1 - t) / .2) * 1.0 + (0 if t < a1 - .2 else 0)))
    if vis <= 0.01: return
    s = 112; x, y = W - 140 + (1 - vis) * 300, 540
    m = {"id": "N", "kind": "mito", "x": x, "y": y, "s": s, "mood": "happy", "enter": False, "look": [W / 2, 1000], "limbs": True,
         "pose": "point", "face_s": .9}
    draw_actor(cr, m, t, -9, {"actors": [m]})

PUNCH = []; SHAKE = []; STATUS = []
def cam_fx(t):
    z = 0.0; dx = dy = 0.0
    for at, amt in PUNCH:
        u = t - at
        if 0 <= u < .45: z += amt * (1 - eio(u / .45)) * (min(1, u / .05))
    for at, dur in SHAKE:
        u = t - at
        if 0 <= u < dur: f = 1 - u / dur; dx += math.sin(u * 90) * 18 * f; dy += math.cos(u * 70) * 12 * f
    return z, dx, dy

def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); return s, cairo.Context(s)

def load(path):
    global B, VO
    B = json.load(open(path)); VO = json.load(open(B["vo"])); prep()

def events():
    """sfx cue list for the mixer"""
    ev = []
    for i, sh in enumerate(SHOTS):
        if i > 0: ev.append({"t": sh["t0"], "k": "whoosh" if sh.get("trans", "cell") == "cell" else "cut"})
        for a in sh["actors"]:
            if a.get("enter", True): ev.append({"t": sh["t0"] + .05, "k": "pop"})
            if "_jump" in a: ev.append({"t": a["_jump"], "k": "boing"})
            if "_melt" in a: ev.append({"t": a["_melt"], "k": "squelch"})
        for p in sh.get("props", []):
            m = {"firework": "boom", "bang": "boom", "sparkles": "sparkle", "bigtext": "stamp", "counter": "tick", "drips": "squelch",
                 "rings": "ring", "signal": "zip", "thermo": "slide", "range": "slide"}.get(p["type"])
            if m: ev.append({"t": p["_at"], "k": m})
            if p.get("_strike") is not None: ev.append({"t": p["_strike"], "k": "buzz"})
        if sh.get("label"): ev.append({"t": sh["label"]["_at"], "k": "pop2"})
        if sh.get("chatter"): ev.append({"t": sh["t0"], "k": "chatter", "d": sh["chatter"]})
    for at, amt in PUNCH: ev.append({"t": at, "k": "thump"})
    for at, txt, col in STATUS: ev.append({"t": at, "k": "pop2"})
    return {"total": total(), "events": sorted(ev, key=lambda e: e["t"])}

if __name__ == "__main__":
    load(sys.argv[1]); name = B["name"]; mode = sys.argv[2]
    if mode == "preview":
        for ts in sys.argv[3:]:
            s, cr = surface(); draw_frame(cr, float(ts), cover=(ts == "cover")) if ts != "cover" else draw_frame(cr, 0.6, True)
            s.write_to_png(f"pv_{name}_{ts}.png")
    elif mode == "render":
        json.dump(events(), open(f"events_{name}.json", "w"), indent=1)
        n = int(total() * FPS)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                              "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", f"vid_{name}.tmp.mp4"],
                             stdin=subprocess.PIPE)
        s, cr = surface()
        for f in range(n):
            t = f / FPS; cr.set_operator(cairo.OPERATOR_SOURCE); cr.set_source_rgb(0, 0, 0); cr.paint(); cr.set_operator(cairo.OPERATOR_OVER)
            draw_frame(cr, t, cover=(f < 2)); s.flush(); p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); p.wait()
        import os; os.replace(f"vid_{name}.tmp.mp4", f"vid_{name}.mp4"); print("rendered", name, n)
