import json, re, sys
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
B = {}


GOLD = [1.0, 0.80, 0.25]
B["49_static_shock"] = dict(loop_title=["WINTER", "ZAPS"], caption_subs=[["thirty five thousand volts", "35,000 volts"], ["two to three thousand volts", "2,000 to 3,000 volts"]], scenes=[
 dict(type="title_slam", params=dict(top="ZAP!", top_color="yellow", big="WHY WINTER|SHOCKS?", character=C("hand", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="CHARGING UP", items=[C("blob", color="orange", label="shoe rub"), C("gas", color="yellow", label="electrons"), C("blob", color="yellow", label="charged up", mood="shock")]), cues=dict(c0="As you walk", c1="called electrons", c2="slowly fills up")),
 dict(type="character_scene", params=dict(title="DAMP AIR", character=C("blob", color="yellow", mood="chill"), moods=[["trickle off", "happy"]], orbit=dict(kind="drop", count=6, radius=270), orbit_cue="moisture in the air", stamps=[S("CHARGE LEAKS", "leak away", "teal"), S("TRICKLES OFF", "trickle off", "yellow", 1420, 64)]), cues={}),
 dict(type="compare_cards", params=dict(title="WINTER AIR", cards=[dict(title="HUMID AIR", value="leaks", sub="charge escapes", color="teal"), dict(title="DRY AIR", value="builds", sub="charge stays put", color="orange")], marks=["none", "tick"]), cues=dict(c0="But cold winter air", c1="heating dries", marks="keeps building")),
 dict(type="counter", params=dict(title="CARPET WALK", citation="ESD Association", **{"from": 0, "to": 35000}, unit=" V", size=180, sub="max on a very dry day", character=C("hand", mood="worried")), cues=dict(start="Electronics safety", end="thirty five thousand volts")),
 dict(type="labelled_diagram", params=dict(title="THE JUMP", character=C("hand", mood="worried"), labels=[dict(text="metal", cue="reach for metal", side="left", color="grey"), dict(text="tiny gap", cue="tiny gap", side="right", color="teal"), dict(text="spark!", cue="as a spark", side="left", color="yellow", dy=160)], stamps=[S("SPARK LEAPS", "charge leaps", "yellow", 1330, 80)]), cues={}),
 dict(type="stat_stamp", params=dict(title="FEEL IT?", value="2,000–3,000 V", size=150, caption="where most people notice", citation="Desco; In Compliance", character=C("hand", mood="chill"), stamps=[S("SILENT ZAPS BELOW", "without noticing", "teal", 1385, 60)]), cues=dict(value="feel it above")),
 dict(type="labelled_diagram", params=dict(title="WHY IT STINGS", character=C("hand", mood="shock"), labels=[dict(text="one tiny spot", cue="one tiny spot", side="left", color="yellow"), dict(text="fingertips", cue="your fingertips", side="right", color="pink"), dict(text="nerve endings", cue="nerve endings", side="left", color="teal", dy=160)], stamps=[S("STING!", "It stings", "red", 1330, 80)]), cues={}),
 dict(type="outro_loop", params=dict(big="TINY|LIGHTNING", prompt="WHAT ZAPS YOU?", character=C("hand", mood="happy")), cues=dict(big="volts sound scary", prompt="What zaps you")),
])

B["50_cold_clumsy_fingers"] = dict(loop_title=["CLUMSY", "COLD FINGERS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BRRR!", big="CLUMSY|FINGERS?", character=C("hand", color="blue", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="myth_x", params=dict(claim="Just blood flow", verdict="NOT ONLY", verdict_color="red", character=C("brain", mood="chill"), stamps=[S("NERVES TOO", "electrical signals", "teal", 1385, 70)]), cues=dict(claim=0.1, strike="not just about blood flow", verdict="Your nerves")),
 dict(type="chain_reaction", params=dict(title="SLOW SIGNALS", citation="Heus et al. (1995)", items=[C("hand", color="blue", label="cold fingers"), C("gas", color="yellow", label="slow signal"), C("brain", label="lagging", mood="worried")]), cues=dict(c0="As your fingers cool", c1="travel more slowly", c2="start to lag")),
 dict(type="character_scene", params=dict(title="DULL TOUCH", character=C("hand", color="blue", mood="chill"), moods=[["rough and slow", "worried"]], stamps=[S("DULLER SENSORS", "touch sensors", "yellow"), S("CAN'T FEEL IT", "feel the button", "teal", 1420, 64)]), cues={}),
 dict(type="character_scene", params=dict(title="TOO COLD", character=C("hand", color="blue", mood="sleepy"), stamps=[S("NERVES PAUSE", "stop firing", "yellow"), S("NUMB AND WOODEN", "wooden feeling", "teal", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="PLOT TWIST", character=C("hand", mood="shock"), labels=[dict(text="fingers", cue="bend your fingers", side="left", color="yellow"), dict(text="forearm muscles", cue="in your forearm", side="right", color="pink"), dict(text="long tendons", cue="long tendons", side="left", color="teal", dy=160)], stamps=[S("NOT IN HAND", "in your hand", "yellow", 1330, 80)]), cues={}),
 dict(type="compare_cards", params=dict(title="MUSCLE TEST", cards=[dict(title="WARM", value="strong", sub="quick, strong pull", color=GOLD), dict(title="COLD", value="weaker", sub="slower, weaker pull", color="blue")], marks=["tick", "none"], stamps=[S("CLUMSY FINGERS", "clumsy fingers", "teal", 1395, 64)]), cues=dict(c0="When muscles cool", c1="contract more slowly", marks="pull as hard")),
 dict(type="labelled_diagram", params=dict(title="STIFF JOINTS", citation="Hunter et al. (1952)", character=C("hand", color="blue", mood="worried"), labels=[dict(text="finger joint", cue="cold finger joints", side="left", color="yellow"), dict(text="stiffer", cue="get stiffer", side="right", color="red"), dict(text="thicker fluid", cue="thicker joint fluid", side="left", color="teal", dy=160)], stamps=[S("JOINTS STIFFEN", "joints stiffen", "yellow", 1330, 80)]), cues={}),
 dict(type="outro_loop", params=dict(big="WARM UP,|BOUNCE BACK", prompt="HARDEST COLD TASK?", character=C("hand", mood="happy")), cues=dict(big="bounce back", prompt="hardest thing")),
])

B["51_frosty_tingle"] = dict(loop_title=["THE", "HOT ACHES"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BACK INDOORS", big="WHY FINGERS|BURN", big_color="orange", character=C("hand", color="red", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="OUT IN THE COLD", items=[C("gas", color="blue", label="freezing air"), C("heart", label="clamp down"), C("brain", label="nerves quiet", mood="sleepy")]), cues=dict(c0="Out in the cold", c1="clamps down", c2="go quiet")),
 dict(type="character_scene", params=dict(title="NUMB", character=C("hand", color="blue", mood="sleepy"), stamps=[S("NOT BROKEN", "aren't broken", "yellow"), S("JUST TOO COLD", "too cold to send", "teal", 1420, 64)]), cues={}),
 dict(type="character_scene", params=dict(title="WARMING UP", character=C("heart", mood="happy"), orbit=dict(kind="drop", count=6, radius=270, color="red"), orbit_cue="warm blood rushes", stamps=[S("VESSELS OPEN", "vessels open", "yellow"), S("BRIGHT RED", "bright red", "red", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="NERVES WAKE", character=C("hand", color="red", mood="shock"), labels=[dict(text="waking up", cue="nerves wake up", side="right", color="green", dy=-160), dict(text="rewarming", cue="As they rewarm", side="left", color="orange"), dict(text="messy firing", cue="messy burst", side="right", color="yellow"), dict(text="pins & needles", cue="pins and needles", side="left", color="pink", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE BURN", citation="Not fully understood yet", items=[C("drop", color="orange", label="chemicals"), C("hand", color="red", label="pain sensors"), C("brain", label="ouch!", mood="shock")]), cues=dict(c0="join in too", c1="built up", c2="set them off")),
 dict(type="stat_stamp", params=dict(title="IT HAS A NAME", value="HOT ACHES", color="orange", caption="winter climbers know it well", citation="Sports Med Open (2016)", character=C("hand", color="red", mood="shock"), stamps=[S("SCOTTISH STUDY", "Scottish winter climbers", "teal", 1385, 60)]), cues=dict(value="the hot aches")),
 dict(type="list_cards", params=dict(title="WATCH FOR", stat="USUALLY FADES", stat_size=110, stat_color="green", stat_sub="but these could be frostbite", items=[dict(label="stays numb", kind="hand", color="blue"), dict(label="hard or pale", kind="hand", color="grey"), dict(label="blisters", kind="bubble", color="pink")], stamps=[dict(S("GET HELP", "get medical help", "red", 1190, 70), x=780)]), cues=dict(stat="It usually fades", i0="stays numb", i1="turns hard", i2="blistered")),
 dict(type="outro_loop", params=dict(big="BACK|ONLINE", prompt="EVER HAD THEM?", character=C("hand", mood="happy")), cues=dict(big="coming back online", prompt="Have you ever")),
])

# two-stamp scenes: keep both stamps clear of the captions
for b in B.values():
    for sc in b["scenes"]:
        st = sc["params"].get("stamps", [])
        if len(st) == 2 and st[1]["y"] >= 1400:
            st[0]["y"] = 1300; st[0]["size"] = min(st[0].get("size", 90), 80); st[1]["y"] = 1405; st[1]["size"] = min(st[1].get("size", 70), 64)
# --- validate every cue phrase against the VOICE text (same sentence, case-insensitive) ---
S_ = json.load(open("batch4c_voice.json"))
bad = 0
for vid, b in B.items():
    lines = S_[vid]
    assert len(lines) == len(b["scenes"]) == 9, vid
    for i, (sc, line) in enumerate(zip(b["scenes"], lines)):
        sents = [s.lower() for s in re.split(r"(?<=[.?!])\s+", line)]
        p = sc["params"]
        ph = [v for v in sc["cues"].values() if isinstance(v, str)]
        ph += [s["cue"] for s in p.get("stamps", [])] + [l["cue"] for l in p.get("labels", [])]
        ph += [p[k] for k in ("boom", "orbit_cue") if isinstance(p.get(k), str)] + [m[0] for m in p.get("moods", [])]
        for x in ph:
            if not any(x.lower() in s for s in sents):
                print("MISSING", vid, i, repr(x)); bad += 1
    for a, _ in b["caption_subs"]:
        if not any(a in l for l in lines): print("SUB NOT FOUND", vid, repr(a)); bad += 1
print("bad", bad)
# --- text-width lint (px, Poppins bold) so nothing clips at the frame edge ---
import cairo
_cr = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10))
def tw(s, size):
    _cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); _cr.set_font_size(size); return _cr.text_extents(s).x_advance
warn = 0
def chk(cond, *msg):
    global warn
    if not cond: print("WIDTH", *msg); warn += 1
for vid, b in B.items():
    for i, sc in enumerate(b["scenes"]):
        p = sc["params"]; ty = sc["type"]
        for L in p.get("labels", []):
            w0 = tw(L["text"].upper(), 40)
            if w0 > 270: L["size"] = int(40 * 270 / w0)
            chk(tw(L["text"].upper(), L.get("size", 40)) <= 290, vid, i, "label", L["text"])
        if ty == "chain_reaction":
            for it in p["items"]: chk(tw(it["label"].upper(), 40) <= 300, vid, i, "chain label", it["label"], round(tw(it["label"].upper(), 40)))
        for s in p.get("stamps", []):
            eff = min(s.get("size", 90), s.get("size", 90) * 960 / tw(s["text"], s.get("size", 90)))
            chk(eff >= 56, vid, i, "stamp shrinks", s["text"], round(eff))
        if ty == "myth_x":
            chk(len(p["claim"]) <= 17, vid, i, "claim", p["claim"])
            vs = p.get("verdict_size", 130); chk(tw(p["verdict"], vs) <= 660, vid, i, "verdict", p["verdict"], round(tw(p["verdict"], vs)))
        if ty == "compare_cards":
            for cd in p["cards"]:
                chk(110 * min(1, 360 / tw(cd["value"], 110)) >= 70, vid, i, "card value", cd["value"])
                chk(46 * min(1, 360 / tw(cd["title"].upper(), 46)) >= 36, vid, i, "card title", cd["title"])
        if ty == "outro_loop": chk(tw(p["prompt"], 52) + 90 <= 980, vid, i, "prompt", p["prompt"])
        if ty == "list_cards":
            for it in p["items"]: chk(40 * min(1, 360 / tw(it["label"].upper(), 40)) >= 32, vid, i, "list label", it["label"])
        if p.get("title"): chk(tw(p["title"], 86) <= 960, vid, i, "title shrinks", p["title"])
print("width warnings", warn)
if bad and "--force" not in sys.argv: sys.exit(1)
for vid, b in B.items():
    b.update(name=f"cs{vid}", vo=f"vo_{vid}.json")
    json.dump(b, open(f"board_{vid}.json", "w"), indent=1)
print("written", len(B))
