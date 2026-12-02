"""
Cellsplained storyboard engine.

    python3 story.py STORY.json preview i:t [i:t ...]   -> sp_<i>_<t>.png
    python3 story.py STORY.json events                  -> <name>_events.json
    python3 story.py STORY.json render 0 1 2 ...        -> scenes_<name>/s<i>.mp4

STORY.json (full spec in STORY_FORMAT.md):
{
  "name": "fat",                     # output prefix
  "vo": "vo_fat.json",               # timings from split2.py
  "lines": [...9 strings...],        # optional (defaults to vo lines), for reference only
  "caption_subs": [["a hundred and fifty","150"], ...],
  "loop_title": ["YOU BREATHE OUT", "YOUR FAT"],
  "scenes": [ {"type": "title_slam", "params": {...}, "cues": {"big": "breathe it out"}}, ... ]
}
Cue values are phrases spoken in that scene's line (looked up with wt), or a number = seconds into the scene.
Every scene also accepts params "title", "stamps": [{"text","cue","color","y","size","rot"}], "citation", "boom" (cue key for a
flash+burst+boom), "zoom": [[cue, z], ...] extra camera zoom keyframes.
"""
import json, math, os, subprocess, sys
import numpy as np, cairo
import story_base as B
from story_base import (W, H, FPS, clamp, ease, eio, back, lerp, win, font, stext, rrect, glow_circle, wobble, face, gas,
                        hero, fatcell, co2, o2, drop, atom, lungs, stamp, label, flash, burst, apply_cam, background, GRAIN,
                        YEL, TEAL, PINK, WHITE, RED, GREEN, MUTE, BLUE, GREY, FAT, LUNG, OXR)

COLORS = {"yellow": YEL, "teal": TEAL, "pink": PINK, "white": WHITE, "red": RED, "green": GREEN, "muted": MUTE,
          "blue": BLUE, "grey": GREY, "orange": FAT, "purple": (0.72, 0.52, 1.0)}
def col(c, default=YEL):
    if c is None: return default
    if isinstance(c, (list, tuple)): return tuple(c)
    return COLORS.get(c, default)

STORY = None; SC = []; NAME = "story"
CX, CY = W / 2, 960          # content centre (world coords)
TITLE_Y, CAP_TOP = 430, 1470  # keep content between these

# ---------------------------------------------------------------- characters
SKIN = (0.93, 0.72, 0.56); SKIN_D = (0.70, 0.45, 0.32)

def _shape_fill(cr, top, bottom, line=None, lw=6):
    g = cairo.LinearGradient(0, top[1], 0, bottom[1])
    g.add_color_stop_rgb(0, *[min(1, c * 1.15 + .08) for c in top[0]]); g.add_color_stop_rgb(1, *bottom[0])
    cr.set_source(g); cr.fill_preserve()
    if line: cr.set_line_width(lw); cr.set_source_rgb(*line); cr.stroke()
    else: cr.new_path()

def blob(cr, x, y, r, mood, t, color=TEAL, a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.9, color, .3)
    wobble(cr, x, y, r, t, .045)
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r)
    g.add_color_stop_rgb(0, *[min(1, c + .35) for c in color]); g.add_color_stop_rgb(1, *color)
    cr.set_source(g); cr.fill_preserve(); cr.set_line_width(max(2, r * .06)); cr.set_source_rgb(*[c * .7 for c in color]); cr.stroke()
    cr.new_path(); cr.arc(x - r * .4, y - r * .45, r * .14, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, .8); cr.fill()
    face(cr, x, y, r * .75, mood, t, 1.7, [min(1, c + .2) for c in color])
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def brain(cr, x, y, r, mood, t, color=(1.0, 0.62, 0.72), a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .3)
    cr.save(); cr.translate(x, y); cr.scale(1.25, 1.0)
    wobble(cr, 0, 0, r, t, .05); cr.restore()
    cr.set_source_rgb(*color); cr.fill()
    cr.set_line_width(max(2, r * .05)); cr.set_source_rgb(*[c * .7 for c in color])
    cr.new_path(); cr.move_to(x, y - r * .95); cr.curve_to(x - r * .1, y - r * .4, x + r * .1, y, x, y + r * .9); cr.stroke()
    for k in range(6):
        sx = x + (-1 if k % 2 else 1) * r * (.35 + .25 * (k // 2) % .6); sy = y - r * .55 + (k // 2) * r * .5
        cr.new_path(); cr.arc(sx, sy, r * .22, math.pi * .9, math.pi * 2.0); cr.stroke()
    face(cr, x, y + r * .15, r * .6, mood, t, 4.2, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def hand(cr, x, y, r, mood, t, color=SKIN, a=1.0, wrinkly=0.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .2)
    fw, fl = r * .32, r * 1.05
    for k, (dx, ln) in enumerate(((-.75, .85), (-.25, 1.0), (.25, .95), (.75, .78))):
        fx = x + dx * r * .95; top = y - r * .55 - fl * ln
        cr.new_path(); rrect(cr, fx - fw / 2, top, fw, fl * ln + r * .3, fw / 2); _shape_fill(cr, (color, top), (color, y), SKIN_D, max(2, r * .04))
        if wrinkly > 0:
            cr.set_line_width(max(1.5, r * .02)); cr.set_source_rgba(*SKIN_D, wrinkly)
            for j in range(4):
                yy = top + fw * .5 + j * fw * .28
                cr.new_path(); cr.move_to(fx - fw * .3, yy); cr.curve_to(fx - fw * .1, yy + fw * .12, fx + fw * .1, yy - fw * .12, fx + fw * .3, yy); cr.stroke()
    cr.new_path(); cr.save(); cr.translate(x - r * 1.05, y + r * .1); cr.rotate(-0.9)
    rrect(cr, -fw / 2, -fl * .75, fw, fl * .8, fw / 2); cr.restore(); _shape_fill(cr, (color, y - r), (color, y + r), SKIN_D, max(2, r * .04))
    cr.new_path(); rrect(cr, x - r * 1.0, y - r * .7, r * 2.0, r * 1.6, r * .45); _shape_fill(cr, (color, y - r), (color, y + r), SKIN_D, max(2, r * .04))
    face(cr, x, y + r * .05, r * .55, mood, t, 5.1, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def onion(cr, x, y, r, mood, t, color=(0.78, 0.45, 0.85), a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .25)
    cr.new_path(); cr.move_to(x, y - r * 1.5)
    cr.curve_to(x + r * .3, y - r * 1.0, x + r * 1.05, y - r * .6, x + r * 1.0, y + r * .1)
    cr.curve_to(x + r * .95, y + r * .9, x - r * .95, y + r * .9, x - r * 1.0, y + r * .1)
    cr.curve_to(x - r * 1.05, y - r * .6, x - r * .3, y - r * 1.0, x, y - r * 1.5); cr.close_path()
    _shape_fill(cr, (color, y - r * 1.5), ([c * .8 for c in color], y + r), [c * .6 for c in color], max(2, r * .05))
    cr.set_line_width(max(1.5, r * .03)); cr.set_source_rgba(1, 1, 1, .35)
    for s in (-.5, .5):
        cr.new_path(); cr.move_to(x, y - r * 1.4); cr.curve_to(x + s * r * 1.2, y - r * .5, x + s * r * 1.1, y + r * .5, x + s * r * .3, y + r * .75); cr.stroke()
    cr.set_line_width(max(2, r * .06)); cr.set_source_rgb(.45, .75, .35)
    cr.new_path(); cr.move_to(x, y - r * 1.45); cr.curve_to(x - r * .1, y - r * 1.8, x + r * .15, y - r * 1.9, x + r * .05, y - r * 2.1); cr.stroke()
    face(cr, x, y + r * .05, r * .6, mood, t, 6.3, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def icecream(cr, x, y, r, mood, t, color=(1.0, 0.70, 0.80), a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .25)
    cr.new_path(); cr.move_to(x - r * .8, y); cr.line_to(x + r * .8, y); cr.line_to(x, y + r * 1.7); cr.close_path()
    _shape_fill(cr, ((0.95, 0.75, 0.45), y), ((0.80, 0.55, 0.28), y + r * 1.7), (0.6, 0.4, 0.2), max(2, r * .04))
    cr.save(); cr.new_path(); cr.move_to(x - r * .8, y); cr.line_to(x + r * .8, y); cr.line_to(x, y + r * 1.7); cr.close_path(); cr.clip()
    cr.set_line_width(max(1.5, r * .03)); cr.set_source_rgba(.55, .35, .15, .7)
    for k in range(-3, 4):
        cr.new_path(); cr.move_to(x + k * r * .3 - r * .5, y); cr.line_to(x + k * r * .3 + r * .5, y + r * 1.7); cr.stroke()
    cr.restore()
    wobble(cr, x, y - r * .45, r * .95, t, .05); _shape_fill(cr, (color, y - r * 1.4), ([c * .85 for c in color], y), [c * .7 for c in color], max(2, r * .05))
    face(cr, x, y - r * .4, r * .6, mood, t, 7.7, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def ear(cr, x, y, r, mood, t, color=SKIN, a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .2)
    cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(.75, 1.0); cr.arc(0, 0, r, 0, 2 * math.pi); cr.restore()
    _shape_fill(cr, (color, y - r), (color, y + r), SKIN_D, max(2, r * .05))
    cr.set_line_width(max(3, r * .09)); cr.set_source_rgb(*SKIN_D)
    cr.new_path(); cr.arc(x + r * .05, y - r * .1, r * .48, math.pi * .75, math.pi * 2.15); cr.stroke()
    face(cr, x - r * .05, y + r * .45, r * .32, mood, t, 8.1, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def stomach(cr, x, y, r, mood, t, color=(1.0, 0.55, 0.55), a=1.0):
    cr.push_group()
    glow_circle(cr, x, y, r * 1.8, color, .25)
    cr.new_path(); cr.move_to(x - r * .2, y - r * 1.2)
    cr.curve_to(x - r * .3, y - r * .6, x - r * 1.2, y - r * .5, x - r * 1.0, y + r * .4)
    cr.curve_to(x - r * .8, y + r * 1.2, x + r * .6, y + r * 1.1, x + r * 1.0, y + r * .2)
    cr.curve_to(x + r * 1.2, y - r * .5, x + r * .5, y - r * .8, x + r * .2, y - r * .5)
    cr.curve_to(x + r * .1, y - r * .8, x + r * .2, y - r * 1.1, x + r * .25, y - r * 1.3); cr.close_path()
    _shape_fill(cr, (color, y - r), ([c * .85 for c in color], y + r), [c * .65 for c in color], max(2, r * .05))
    face(cr, x, y + r * .25, r * .55, mood, t, 9.3, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def heart(cr, x, y, r, mood, t, color=(1.0, 0.33, 0.42), a=1.0, beat=0.0):
    cr.push_group()
    s = r * (1 + .06 * beat)
    glow_circle(cr, x, y, s * 1.9, color, .3)
    cr.new_path(); cr.move_to(x, y + s * .95)
    cr.curve_to(x - s * 1.4, y + s * .1, x - s * 1.0, y - s * 1.1, x, y - s * .45)
    cr.curve_to(x + s * 1.0, y - s * 1.1, x + s * 1.4, y + s * .1, x, y + s * .95); cr.close_path()
    _shape_fill(cr, (color, y - s), ([c * .8 for c in color], y + s), [c * .6 for c in color], max(2, s * .05))
    face(cr, x, y - s * .05, s * .55, mood, t, 10.1, color)
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def character(cr, spec, x, y, r, t, mood=None, a=1.0):
    """spec: {"kind": blob|cell|fat|bubble|drop|gas|co2|o2|lungs|brain|hand|onion|icecream|ear|stomach|heart|atom, "color", "label", "mood", "letter", "wrinkly"}"""
    if not spec or a <= 0.01: return
    if isinstance(spec, str): spec = {"kind": spec}
    k = spec.get("kind", "blob"); m = mood or spec.get("mood", "happy"); c = spec.get("color")
    if k in ("fat", "cell") and not c: fatcell(cr, x, y, r, m, t, a)
    elif k in ("blob", "cell", "fat"): blob(cr, x, y, r, m, t, col(c, TEAL), a)
    elif k == "bubble": hero(cr, x, y, r, m, t, a)
    elif k == "drop": drop(cr, x, y, r * .6, t, 2.2, a, m)
    elif k == "gas": gas(cr, x, y, r * .5, m, t, 1.3, a, col(c, TEAL))
    elif k == "co2": co2(cr, x, y, r * .45, t, 1.1, a, m)
    elif k == "o2": o2(cr, x, y, r * .45, t, 1.2, a, m)
    elif k == "lungs": lungs(cr, x, y, r / 300, t, .5 + .5 * math.sin(t * 2.5), m, a)
    elif k == "brain": brain(cr, x, y, r, m, t, col(c, (1.0, 0.62, 0.72)), a)
    elif k == "hand": hand(cr, x, y, r, m, t, col(c, SKIN), a, spec.get("wrinkly", 0.0))
    elif k == "onion": onion(cr, x, y, r, m, t, col(c, (0.78, 0.45, 0.85)), a)
    elif k == "icecream": icecream(cr, x, y, r, m, t, col(c, (1.0, 0.70, 0.80)), a)
    elif k == "ear": ear(cr, x, y, r, m, t, col(c, SKIN), a)
    elif k == "stomach": stomach(cr, x, y, r, m, t, col(c, (1.0, 0.55, 0.55)), a)
    elif k == "heart": heart(cr, x, y, r, m, t, col(c, (1.0, 0.33, 0.42)), a, .5 + .5 * math.sin(t * 7))
    elif k == "atom": atom(cr, x, y, r * .5, spec.get("letter", "C"), a)
    else: blob(cr, x, y, r, m, t, col(c, TEAL), a)
    if spec.get("label"):
        stext(cr, spec["label"], x, y + r * 1.15 + 50, max(30, min(48, r * .3)), WHITE, sw=8, alpha=a)

# ---------------------------------------------------------------- scene base
def fit_size(cr, s, size, maxw=980, bold=True):
    font(cr, size, bold); w = cr.text_extents(s).x_advance
    return size if w <= maxw else size * maxw / w

def big_text(cr, s, x, y, size, color=WHITE, sw=None, alpha=1.0, rot=0.0, scale=1.0, maxw=980):
    size = fit_size(cr, s, size, maxw)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(max(scale, 1e-3), max(scale, 1e-3))
    stext(cr, s, 0, size * .35, size, color, (0.02, 0.02, 0.08), sw if sw is not None else size * .14, alpha=alpha)
    cr.restore()

def stamp_fit(cr, s, x, y, t, at, size=120, color=YEL, rot=-0.06, hold=99):
    if t < at or t > at + hold: return
    big_text(cr, s, x, y, size, color, rot=rot, scale=back((t - at) / .28), maxw=960)

class Scene:
    hit_keys = ()           # cue keys that get a punch-zoom
    def __init__(self, i, spec):
        self.i = i; self.p = spec.get("params", {}); self.cues_raw = spec.get("cues", {}); self.type = spec["type"]
    # --- timing
    def cue(self, key, default=None):
        v = self.cues_raw.get(key)
        if v is None: return default
        if isinstance(v, (int, float)): return float(v)
        try: return B.wt(self.i, v)
        except KeyError: raise KeyError(f"scene {self.i}: cue {key!r} phrase {v!r} not found in line: {B.LINES[self.i]['text']!r}")
    def prepare(self, d):
        self.d = d; self.c = {}
        for k in self.cues_raw: self.c[k] = self.cue(k)
        for s in self.p.get("stamps", []):
            s["_t"] = self.cue_any(s.get("cue", 0.3))
        self.setup(d)
    def cue_any(self, v):
        if isinstance(v, (int, float)): return float(v)
        if v in self.c: return self.c[v]
        return B.wt(self.i, v)
    def g(self, key, default=0.3): return self.c.get(key, default)
    def title_hold(self): return 99
    def setup(self, d): pass
    # --- camera
    def cam(self, d):
        keys = [(0, CX, CY, 1.0), (d, CX, CY, 1.06)]
        for (cue, z) in self.p.get("zoom", []):
            t = self.cue_any(cue); keys.append((t, CX, CY, z))
        keys.sort(key=lambda k: k[0])
        hits = [(0.05, .8)] + [(self.c[k], .9) for k in self.hit_keys if k in self.c]
        if "boom" in self.p: hits.append((self.cue_any(self.p["boom"]), 1.6))
        return keys, hits
    # --- drawing: world (camera) then screen
    def w(self, cr, t): pass
    def s(self, cr, t): pass
    def common_s(self, cr, t):
        p = self.p
        if p.get("title"):
            stamp_fit(cr, p["title"], W / 2, TITLE_Y, t, self.g("title", 0.15), p.get("title_size", 86), col(p.get("title_color"), WHITE), -0.03,
                      hold=max(.3, self.title_hold() - self.g("title", 0.15) - .05))
        for s in p.get("stamps", []):
            stamp_fit(cr, s["text"], s.get("x", W / 2), s.get("y", 1330), t, s["_t"], s.get("size", 90), col(s.get("color"), YEL), s.get("rot", -0.05), s.get("hold", 99))
        if p.get("citation"):
            stext(cr, p["citation"], W / 2, 1840, 30, MUTE, sw=0, alpha=win(t, .4, .4), bold=False)
        if "boom" in p:
            bt = self.cue_any(p["boom"]); burst(cr, W / 2, CY, t, bt, YEL, 14, 220, 540); flash(cr, t, bt, .65)
    # --- sound
    def sfx(self):
        ev = []
        if self.p.get("title"): ev.append(("ding", self.g("title", .15)))
        for s in self.p.get("stamps", []): ev.append(("pop", s["_t"]))
        if "boom" in self.p:
            bt = self.cue_any(self.p["boom"]); ev += [("boom", bt), ("pop", bt)]
        return ev + self.events()
    def events(self): return []
    caption_end = None

# ---------------------------------------------------------------- scene types
class title_slam(Scene):
    """params: top, big, big_color, top_color, character{}, char_y, sub ; cues: top, big, char"""
    hit_keys = ("big",)
    def w(self, cr, t):
        ch = self.p.get("character")
        if ch:
            at = self.g("char", 0.2); k = back((t - at) / .4)
            character(cr, ch, CX, self.p.get("char_y", 1080 + 60 * (len(self.p.get("big", "").split("|")) - 1)), 160 * k, t, ch.get("mood_after") if t > self.g("big", 99) and ch.get("mood_after") else None)
    def s(self, cr, t):
        p = self.p; tt = self.g("top", 0.05); tb = self.g("big", 0.5)
        if p.get("top") and t > tt: big_text(cr, p["top"], W / 2, 420, p.get("top_size", 96), col(p.get("top_color"), WHITE), scale=back((t - tt) / .28))
        if p.get("big") and t > tb:
            sh = 9 * math.sin(t * 50) * clamp(1 - (t - tb) / .5)
            parts = p["big"].split("|"); bs = p.get("big_size", 170 if len(parts) == 1 else 150)
            for j, part in enumerate(parts):
                big_text(cr, part.strip(), W / 2 + sh, 580 + j * bs * 1.05, bs, col(p.get("big_color"), YEL), rot=-0.04, scale=back((t - tb - j * .15) / .25))
        if p.get("sub") and t > tb + .5: stext(cr, p["sub"], W / 2, 600 + len(p.get("big", "").split("|")) * 170, 44, MUTE, sw=0, alpha=win(t, tb + .5, .3), bold=False)
    def events(self): return [("boom", self.g("top", .05)), ("boom", self.g("big", .5))]

class question(Scene):
    """params: text, character{}, mood_after ; cues: text, react"""
    hit_keys = ("react",)
    def w(self, cr, t):
        ch = self.p.get("character", {"kind": "blob"}); tr = self.g("react", 99)
        character(cr, ch, CX, 1040, 190 * back(t / .4), t, self.p.get("mood_after", "shock") if t > tr else None)
        if t > tr:
            for j in range(3):
                k = back((t - tr - j * .12) / .3); a = j * .9 - .9
                if k > 0.01: stext(cr, "?", CX + 300 * math.sin(a), 800 - 120 * math.cos(a) + 8 * math.sin(t * 5 + j), 90 * k, YEL, sw=12)
    def s(self, cr, t):
        tt = self.g("text", .1)
        if t > tt: big_text(cr, self.p.get("text", "WHY?"), W / 2, 470, self.p.get("size", 110), col(self.p.get("color"), WHITE), scale=back((t - tt) / .3))
    def events(self): return [("ding", self.g("text", .1)), ("pop", self.g("react", 99))]

class poll(Scene):
    """params: answers[], highlight(idx), highlight_label, people[{kind,color,label}], sub ; cues: answers, highlight"""
    hit_keys = ("highlight",)
    def w(self, cr, t):
        ppl = self.p.get("people", [])
        for j, ch in enumerate(ppl):
            k = back((t - .2 - j * .15) / .3)
            if k > .01: character(cr, dict(ch, label=None), CX + (j - (len(ppl) - 1) / 2) * 300, 640, 70 * k, t, "worried")
        ta = self.g("answers", .5); th = self.g("highlight", 99); hi = self.p.get("highlight", 0)
        for j, ans in enumerate(self.p.get("answers", [])):
            at = ta + j * .35
            if t < at: continue
            k = back((t - at) / .3); on = (j == hi and t > th)
            y = 900 + j * 140
            cr.save(); cr.translate(CX, y); cr.scale(k * (1.06 if on else 1), k * (1.06 if on else 1))
            if on: glow_circle(cr, 0, 0, 420, YEL, .22)
            rrect(cr, -340, -55, 680, 110, 55); cr.set_source_rgb(*(YEL if on else (0.10, 0.13, 0.28))); cr.fill_preserve()
            cr.set_line_width(5); cr.set_source_rgb(*(YEL if on else MUTE)); cr.stroke()
            s = fit_size(cr, ans.upper(), 52, 600); stext(cr, ans.upper(), 0, s * .35, s, (0.05, 0.05, 0.12) if on else WHITE, sw=0)
            cr.restore()
    def s(self, cr, t):
        if self.p.get("sub"): stext(cr, self.p["sub"], W / 2, 330, 44, MUTE, sw=0, alpha=win(t, .3, .3), bold=False)
        th = self.g("highlight", 99)
        if self.p.get("highlight_label") and t > th + .3:
            stamp_fit(cr, self.p["highlight_label"], W / 2, 1360, t, th + .3, 56, YEL, .03)
    def events(self):
        ta = self.g("answers", .5); n = len(self.p.get("answers", []))
        return [("ding", ta + j * .35) for j in range(n)] + [("chime", self.g("highlight", 99))]

class myth_x(Scene):
    """params: claim, verdict, verdict_color, character{} ; cues: claim, strike, verdict"""
    hit_keys = ("verdict",)
    def w(self, cr, t):
        ch = self.p.get("character")
        if ch: character(cr, ch, CX, 1080, 160 * back(t / .4), t, "shock" if t > self.g("verdict", 99) else None)
    def s(self, cr, t):
        tc = self.g("claim", .1); ts = self.g("strike", tc + 1.0); tv = self.g("verdict", ts + .3)
        if t > tc:
            s = fit_size(cr, self.p.get("claim", "").upper(), 96, 820)
            big_text(cr, self.p.get("claim", "").upper(), W / 2, 520, s, WHITE, scale=min(1.0, back((t - tc) / .3)), maxw=820)
            k = clamp((t - ts) / .25)
            if k > 0:
                font(cr, s); w = cr.text_extents(self.p.get("claim", "").upper()).x_advance
                cr.new_path(); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*RED)
                cr.move_to(W / 2 - w / 2 - 20, 520); cr.line_to(W / 2 - w / 2 - 20 + (w + 40) * k, 530); cr.stroke()
        stamp_fit(cr, self.p.get("verdict", "MYTH"), W / 2 + 180, 700, t, tv, self.p.get("verdict_size", 130), col(self.p.get("verdict_color"), RED), .14)
    def events(self): return [("ding", self.g("claim", .1)), ("buzz", self.g("verdict", 1.4)), ("pop", self.g("verdict", 1.4))]

class character_scene(Scene):
    """params: character{}, size, moods[[cue,mood]], orbit{kind,count,radius,color}, orbit_cue ; cues: free (use in moods/orbit_cue)"""
    def w(self, cr, t):
        ch = self.p.get("character", {"kind": "blob"}); m = None
        for cue, mood in self.p.get("moods", []):
            if t > self.cue_any(cue): m = mood
        r = self.p.get("size", 220)
        character(cr, ch, CX, 1000, r * back(t / .4), t, m)
        ob = self.p.get("orbit")
        if ob:
            ot = self.cue_any(self.p.get("orbit_cue", .5)); n = ob.get("count", 8); R = ob.get("radius", r + 140)
            for j in range(n):
                at = ot + j * .07
                if t < at: continue
                k = back((t - at) / .25); an = j / n * 2 * math.pi + t * .3
                character(cr, {"kind": ob.get("kind", "gas"), "color": ob.get("color"), "letter": "CHO"[j % 3]},
                          CX + R * math.cos(an), 1000 + R * .85 * math.sin(an), 60 * k, t, ob.get("mood"))
    def events(self):
        ev = [("pop", self.cue_any(c)) for c, _ in self.p.get("moods", [])]
        if self.p.get("orbit"): ev.append(("ding", self.cue_any(self.p.get("orbit_cue", .5))))
        return ev

class chain_reaction(Scene):
    """params: items[{kind,color,label}] (2-3), arrow_color ; cues: c0, c1, c2"""
    hit_keys = ("c1", "c2")
    def w(self, cr, t):
        items = self.p.get("items", []); n = len(items)
        ys = [700 + j * (560 / max(1, n - 1)) for j in range(n)] if n > 1 else [1000]
        for j, it in enumerate(items):
            at = self.g(f"c{j}", .3 + j * 1.2)
            if t < at: continue
            character(cr, dict(it, label=None), CX, ys[j], 105 * back((t - at) / .35), t)
            if it.get("label"): label(cr, it["label"].upper(), CX + 265, ys[j], t, at + .1, 38, col(it.get("color"), YEL))
            if j > 0:
                a = win(t, at - .25, .3); y0 = ys[j - 1] + 120; y1 = ys[j] - 110
                cr.new_path(); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgba(*col(self.p.get("arrow_color"), PINK), a)
                cr.move_to(CX, y0); cr.line_to(CX, lerp(y0, y1, a)); cr.stroke()
                if a > .9:
                    cr.new_path(); cr.move_to(CX - 35, y1 - 35); cr.line_to(CX, y1); cr.line_to(CX + 35, y1 - 35); cr.stroke()
    def events(self): return [("ding" if j == 0 else "pop", self.g(f"c{j}", .3 + j * 1.2)) for j in range(len(self.p.get("items", [])))]

class labelled_diagram(Scene):
    """params: character{}, size, labels[{text,cue,side(left|right),dy,color}] (max 4) ; cues: free"""
    def w(self, cr, t):
        r = self.p.get("size", 200)
        character(cr, self.p.get("character", {"kind": "blob"}), CX, 1000, r * back(t / .4), t)
        for L in self.p.get("labels", [])[:4]:
            at = self.cue_any(L.get("cue", .5)); sd = -1 if L.get("side", "right") == "left" else 1
            dy = L.get("dy", 0); tx, ty = CX + sd * r * .55, 1000 + dy * .6
            label(cr, L["text"].upper(), CX + sd * (r + 120) * .9, 1000 + dy, t, at, L.get("size", 40), col(L.get("color"), YEL), tx=tx, ty=ty)
    def events(self): return [("ding", self.cue_any(L.get("cue", .5))) for L in self.p.get("labels", [])[:4]]

class counter(Scene):
    """params: from, to, decimals, prefix, unit, sub, color, character{} ; cues: start, end"""
    def title_hold(self): return self.g("start", .4) if self.p.get('to', None) is not None else 99
    hit_keys = ("start",)
    def frac(self, t):
        a = self.g("start", .4); b = self.g("end", a + 1.5)
        return eio((t - a) / max(.6, b - a))
    def w(self, cr, t):
        ch = self.p.get("character")
        if ch: character(cr, ch, CX, 1080, 170 * back(t / .4), t, "shock" if self.frac(t) > .99 else None)
    def s(self, cr, t):
        a = self.g("start", .4)
        if t < a: return
        v = lerp(self.p.get("from", 0), self.p.get("to", 100), self.frac(t)); d = self.p.get("decimals", 0)
        txt = f"{self.p.get('prefix', '')}{v:,.{d}f}{self.p.get('unit', '')}"
        big_text(cr, txt, W / 2, 560, self.p.get("size", 200), col(self.p.get("color"), YEL), scale=back((t - a) / .3))
        if self.p.get("sub"): stext(cr, self.p["sub"], W / 2, 720, 54, WHITE, sw=10, alpha=win(t, a + .3, .3))
    def events(self):
        a = self.g("start", .4); b = self.g("end", a + 1.5); b = a + max(.6, b - a)
        return [("boom", a)] + [("tick", x) for x in np.arange(a, b, .1)] + [("chime", b)]

class compare_cards(Scene):
    """params: cards[{title,value,sub,color}] (2), marks[tick|cross|none] ; cues: c0, c1, marks"""
    hit_keys = ("marks",)
    def w(self, cr, t):
        cards = self.p.get("cards", [])[:2]; tm = self.g("marks", 99)
        for j, cd in enumerate(cards):
            at = self.g(f"c{j}", .3 + j * .5)
            if t < at: continue
            k = back((t - at) / .35); x = 110 + j * 460; y = 640; c = col(cd.get("color"), PINK if j == 0 else TEAL)
            cr.save(); cr.translate(x + 200, y + 310); cr.scale(k, k); cr.translate(-(x + 200), -(y + 310))
            glow_circle(cr, x + 200, y + 300, 380, c, .16)
            rrect(cr, x, y, 400, 620, 44); cr.set_source_rgb(0.08, 0.10, 0.22); cr.fill_preserve(); cr.set_line_width(7); cr.set_source_rgb(*c); cr.stroke()
            stext(cr, cd.get("title", "").upper(), x + 200, y + 90, fit_size(cr, cd.get("title", "").upper(), 46, 360), c, sw=0)
            stext(cr, str(cd.get("value", "")), x + 200, y + 250, fit_size(cr, str(cd.get("value", "")), 110, 360), WHITE, sw=0)
            if cd.get("sub"): stext(cr, cd["sub"], x + 200, y + 320, fit_size(cr, cd["sub"], 40, 360, False), MUTE, sw=0, bold=False)
            mk = (self.p.get("marks") or ["none", "none"])[j]
            if mk != "none" and t > tm + j * .3:
                m = back((t - tm - j * .3) / .3); mc = GREEN if mk == "tick" else RED
                cr.save(); cr.translate(x + 200, y + 470); cr.scale(m, m)
                glow_circle(cr, 0, 0, 120, mc, .4); cr.new_path(); cr.arc(0, 0, 62, 0, 2 * math.pi); cr.set_source_rgb(*mc); cr.fill()
                cr.new_path(); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(1, 1, 1)
                if mk == "tick": cr.move_to(-28, 2); cr.line_to(-6, 24); cr.line_to(30, -20)
                else: cr.move_to(-24, -24); cr.line_to(24, 24); cr.move_to(24, -24); cr.line_to(-24, 24)
                cr.stroke(); cr.restore()
            cr.restore()
    def events(self):
        ev = [("ding", self.g(f"c{j}", .3 + j * .5)) for j in range(len(self.p.get("cards", [])[:2]))]
        for j, mk in enumerate(self.p.get("marks") or []):
            if mk != "none": ev.append(("chime" if mk == "tick" else "buzz", self.g("marks", 99) + j * .3))
        return ev

class list_cards(Scene):
    """params: items[{label,kind,color}] (max 4), stat (big text above), stat_color ; cues: stat, i0..i3"""
    def title_hold(self): return self.g("stat", .2) if self.p.get('stat', None) is not None else 99
    def w(self, cr, t):
        items = self.p.get("items", [])[:4]
        for j, it in enumerate(items):
            at = self.g(f"i{j}", .6 + j * .5)
            if t < at: continue
            k = back((t - at) / .3); x = 300 + (j % 2) * 480; y = 860 + (j // 2) * 330
            cr.save(); cr.translate(x, y); cr.scale(k, k)
            rrect(cr, -200, -140, 400, 280, 36); cr.set_source_rgb(0.08, 0.10, 0.22); cr.fill_preserve()
            cr.set_line_width(5); cr.set_source_rgb(*col(it.get("color"), BLUE)); cr.stroke()
            character(cr, {"kind": it.get("kind", "drop"), "color": it.get("color")}, 0, -25, 70, t)
            stext(cr, it.get("label", "").upper(), 0, 110, fit_size(cr, it.get("label", "").upper(), 40, 360), WHITE, sw=0)
            cr.restore()
    def s(self, cr, t):
        if self.p.get("stat"):
            ts = self.g("stat", .2); big_text(cr, self.p["stat"], W / 2, 470, self.p.get("stat_size", 170), col(self.p.get("stat_color"), BLUE), scale=back((t - ts) / .3)) if t > ts else None
            if self.p.get("stat_sub") and t > ts + .4: stext(cr, self.p["stat_sub"], W / 2, 620, 48, WHITE, sw=10, alpha=win(t, ts + .4, .3))
    def events(self):
        ev = [("boom", self.g("stat", .2))] if self.p.get("stat") else []
        return ev + [("ding", self.g(f"i{j}", .6 + j * .5)) for j in range(len(self.p.get("items", [])[:4]))]

class stat_stamp(Scene):
    """params: value, caption, color, character{}, stream{kind,count} ; cues: value"""
    def title_hold(self): return self.g("value", .5) if self.p.get('value', None) is not None else 99
    hit_keys = ("value",)
    def w(self, cr, t):
        ch = self.p.get("character")
        if ch: character(cr, ch, CX, 1100, 190 * back(t / .4), t)
        st = self.p.get("stream")
        if st:
            for j in range(st.get("count", 8)):
                k = ((t * .45) + j / st.get("count", 8)) % 1
                character(cr, {"kind": st.get("kind", "co2")}, CX + 260 * math.sin(j * 2.3) * (.3 + k), 1000 - 450 * k, 50, t, None, (1 - k) * win(t, .2, .4))
    def s(self, cr, t):
        tv = self.g("value", .5)
        if t > tv:
            big_text(cr, self.p.get("value", "84%"), W / 2, 520, self.p.get("size", 230), col(self.p.get("color"), YEL), scale=back((t - tv) / .3))
            if self.p.get("caption"): stext(cr, self.p["caption"], W / 2, 700, 52, WHITE, sw=10, alpha=win(t, tv + .3, .3))
    def events(self): return [("boom", self.g("value", .5)), ("chime", self.g("value", .5) + .3)]

class timer_ring(Scene):
    """params: from, to, unit, label, character{}, mood_end ; cues: start, end"""
    def frac(self, t):
        a = self.g("start", .5); b = self.g("end", self.d - .4); return eio((t - a) / max(.6, b - a))
    def w(self, cr, t):
        p = self.frac(t)
        ch = self.p.get("character")
        if ch: character(cr, ch, CX, 1000, 150 * back(t / .4), t, self.p.get("mood_end") if p > .99 else None)
        cr.new_path(); cr.set_line_width(26); cr.set_source_rgba(1, 1, 1, .12); cr.arc(CX, 1000, 330, 0, 2 * math.pi); cr.stroke()
        if p > .002:
            cr.new_path(); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*YEL); cr.arc(CX, 1000, 330, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); cr.stroke()
    def s(self, cr, t):
        v = lerp(self.p.get("from", 0), self.p.get("to", 20), self.frac(t))
        big_text(cr, f"{int(round(v))} {self.p.get('unit', 'MIN')}", W / 2, 520, 130, WHITE, scale=win(t, .2, .3))
        if self.p.get("label"): stext(cr, self.p["label"], W / 2, 625, 40, MUTE, sw=0, alpha=win(t, .4, .3), bold=False)
    def events(self):
        a = self.g("start", .5); b = self.g("end", self.d - .4); b = a + max(.6, b - a)
        return [("tick", x) for x in np.arange(a, b, .25)] + [("chime", b)]

class outro_loop(Scene):
    """params: big, big_color, prompt, character{} ; cues: big, prompt. Ends with a flash to loop_title."""
    def setup(self, d): self.tl = B.LINES[self.i]["dur"] + .15
    def cam(self, d):
        keys, hits = super().cam(d); return keys, hits + [(self.tl, 1.6)]
    def w(self, cr, t):
        if t > self.tl: return
        ch = self.p.get("character")
        if ch: character(cr, ch, CX, 1060, 170 * back(t / .4), t, "sleepy" if t > self.g("prompt", 99) else None)
    def s(self, cr, t):
        if t > self.tl:
            flash(cr, t, self.tl, .9); lt = STORY.get("loop_title", ["CELLSPLAINED", ""])
            big_text(cr, lt[0], W / 2, 420, 96, WHITE, scale=back((t - self.tl) / .25))
            if len(lt) > 1 and lt[1]: big_text(cr, lt[1], W / 2, 580, 170, YEL, rot=-0.04, scale=back((t - self.tl - .3) / .25))
            return
        tb = self.g("big", .3)
        if self.p.get("big") and t > tb:
            parts = self.p["big"].split("|")
            c = col(self.p.get("big_color"), YEL)
            if len(parts) == 1:
                stamp_fit(cr, parts[0], W / 2, 520, t, tb, self.p.get("big_size", 130), c, -0.06)
            else:
                stamp_fit(cr, parts[0], W / 2, 450, t, tb, 96, WHITE, -0.03)
                stamp_fit(cr, parts[1], W / 2, 610, t, tb + .25, self.p.get("big_size", 130), c, -0.05)
        tp = self.g("prompt", 99)
        if t > tp:
            k = back((t - tp) / .3); bob = 10 * math.sin(t * 8)
            txt = self.p.get("prompt", "COMMENT BELOW")
            cr.save(); cr.translate(W / 2, 1300 + bob); cr.scale(k, k)
            font(cr, 52); w = cr.text_extents(txt).x_advance + 90
            rrect(cr, -w / 2, -70, w, 120, 60); cr.set_source_rgb(*PINK); cr.fill()
            cr.new_path(); cr.move_to(-w / 4, 48); cr.line_to(-w / 4 - 30, 95); cr.line_to(-w / 4 + 40, 48); cr.fill()
            stext(cr, txt, 0, 14, 52, WHITE, sw=0); cr.restore()
    def common_s(self, cr, t):
        if t <= self.tl: super().common_s(cr, t)
    def events(self): return [("buzz" if self.p.get("big_color", "red") == "red" else "pop", self.g("big", .3)), ("ding", self.g("prompt", 99)), ("boom", self.tl), ("pop", self.tl)]
    @property
    def caption_end(self): return self.tl

TYPES = {c.__name__: c for c in (title_slam, question, poll, myth_x, character_scene, chain_reaction, labelled_diagram,
                                 counter, compare_cards, list_cards, stat_stamp, timer_ring, outro_loop)}

# ---------------------------------------------------------------- captions / hud / render
def cap_chunks(i):
    L = B.LINES[i]; out = []
    for s in L["sents"]:
        txt = s["text"]
        for a, b in STORY.get("caption_subs", []): txt = txt.replace(a, b)
        words = txt.split(); tot = sum(len(w) + 1 for w in words) + 3; c = 0; cur = []
        for w in words:
            cur.append((w, s["start"] - L["start"] + s["dur"] * c / tot)); c += len(w) + 1
            if len(cur) >= 3 or w[-1] in ",.?!": out.append(cur); cur = []
        if cur: out.append(cur)
    return [(ch, ch[0][1], out[n + 1][0][1] if n + 1 < len(out) else L["dur"] + .25) for n, ch in enumerate(out)]

def captions(cr, i, t, caps):
    ce = SC[i].caption_end
    if ce is not None and t > ce: return
    for ws, a, b in caps:
        if a <= t < b:
            pop = back((t - a) / .15); words = [w.upper() for w, _ in ws]
            font(cr, 96); sp = cr.text_extents(" ").x_advance
            total = sum(cr.text_extents(w).x_advance for w in words) + sp * (len(words) - 1)
            size = 96 if total < 960 else 96 * 960 / total
            font(cr, size); widths = [cr.text_extents(w).x_advance for w in words]; sp = cr.text_extents(" ").x_advance
            total = sum(widths) + sp * (len(words) - 1); x = W / 2 - total / 2; y = 1560
            cr.save(); cr.translate(W / 2, y - 35); cr.scale(.8 + .2 * pop, .8 + .2 * pop); cr.translate(-W / 2, -(y - 35))
            nxt = [w_ for _, w_ in ws[1:]] + [b]
            for (w, (_, wt_), wd, we) in zip(words, ws, widths, nxt):
                stext(cr, w, x, y, size, YEL if wt_ <= t < we else WHITE, (0, 0, 0), 16, align="l"); x += wd + sp
            cr.restore(); break

def hud(cr, sc=None, t=0):
    # brand tag: top-centre, below every app's top UI (TikTok tabs/LIVE, Reels header) and above titles.
    # In the outro it grows into a teal FOLLOW button.
    k = 0.0
    if sc is not None and type(sc).__name__ == "outro_loop":
        tp = sc.g("prompt", 99) + .35
        if tp < t <= sc.tl: k = clamp((t - tp) / .3, 0, 1)
    if k <= 0:
        txt = "@cellsplained"; font(cr, 34, True); tw = cr.text_extents(txt).x_advance
        w = tw + 80; x0 = (W - w) / 2; y0 = 258
        rrect(cr, x0, y0, w, 58, 29); cr.set_source_rgba(0, 0, 0, .40); cr.fill()
        cr.new_path(); cr.arc(x0 + 32, y0 + 29, 10, 0, 2 * math.pi); cr.set_source_rgba(*TEAL, .95); cr.fill()
        stext(cr, txt, x0 + 52, y0 + 41, 34, WHITE, sw=0, align="l", alpha=.88)
        return
    s = back(k); bob = 4 * math.sin(t * 7)
    ft = "FOLLOW @cellsplained"; cr.save(); cr.translate(W / 2, 290 + bob); cr.scale(s, s)
    font(cr, 44); fw = cr.text_extents(ft).x_advance + 84
    rrect(cr, -fw / 2, -42, fw, 84, 42); cr.set_source_rgb(*TEAL); cr.fill()
    stext(cr, ft, 0, 15, 44, (0.02, 0.05, 0.1), sw=0); cr.restore()


def render_scene(i, preview=None):
    start, d = B.scene_bounds(i); sc = SC[i]; sc.prepare(d); keys, hits = sc.cam(d); caps = cap_chunks(i)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    def draw(t, f):
        background(cr, start + t)
        cr.save(); apply_cam(cr, t, keys, hits); sc.w(cr, t); cr.restore()
        sc.s(cr, t); sc.common_s(cr, t); hud(cr, sc, t); captions(cr, i, t, caps)
        cr.set_operator(cairo.OPERATOR_SOFT_LIGHT); cr.set_source_surface(GRAIN[f // 2 % 4][0]); cr.paint_with_alpha(.08)
        cr.set_operator(cairo.OPERATOR_OVER)
        g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .45)
        cr.set_source(g); cr.paint(); surf.flush()
    if preview is not None:
        for pt in preview: draw(pt, 0); surf.write_to_png(f"sp_{i}_{pt:05.2f}.png")
        return
    out = f"scenes_{NAME}"; os.makedirs(out, exist_ok=True); n = int(round(d * FPS)); tmp = f"{out}/s{i}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n): draw(f / FPS, f); p.stdin.write(surf.get_data())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{out}/s{i}.mp4")
    print("scene", i, n, flush=True)

def events():
    ev = {k: [] for k in ("pop", "whoosh", "ding", "chime", "tick", "riser", "buzz", "boom", "beep")}
    for i, sc in enumerate(SC):
        s, d = B.scene_bounds(i); sc.prepare(d)
        if i: ev["whoosh"].append(s - .12)
        for kind, t in sc.sfx():
            if t is None or t > d + 1: continue
            ev[kind].append(s + float(t))
        rz = sc.p.get("riser")   # [cue_from, cue_to]
        if rz: ev["riser"].append((s + sc.cue_any(rz[0]), s + sc.cue_any(rz[1])))
    ev["total"] = B.META["total"] + B.TAIL; ev["vo_offset"] = 0.0
    json.dump(ev, open(f"{NAME}_events.json", "w"), indent=1, default=float)
    print("events", f"{NAME}_events.json", round(ev["total"], 2))

def load(path):
    global STORY, SC, NAME
    STORY = json.load(open(path)); NAME = STORY.get("name", "story")
    B.META = json.load(open(STORY["vo"])); B.LINES = B.META["lines"]
    if len(STORY["scenes"]) != len(B.LINES): raise SystemExit(f"{len(STORY['scenes'])} scenes but {len(B.LINES)} voiceover lines")
    SC = [TYPES[s["type"]](i, s) for i, s in enumerate(STORY["scenes"])]
    for i, sc in enumerate(SC): sc.prepare(B.scene_bounds(i)[1])   # validates all cues early

if __name__ == "__main__":
    load(sys.argv[1]); cmd = sys.argv[2]
    if cmd == "preview":
        for a in sys.argv[3:]: i, t = a.split(":"); render_scene(int(i), [float(t)])
    elif cmd == "events": events()
    elif cmd == "render":
        for i in map(int, sys.argv[3:]): render_scene(i)
