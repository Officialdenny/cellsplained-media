import json, re, sys
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
B = {}


GOLD = [1.0, 0.80, 0.25]
B["41_red_nose_cold"] = dict(loop_title=["WHY NOSES", "GO RED"], caption_subs=[["B M J", "BMJ"]], scenes=[
 dict(type="title_slam", params=dict(top="BRRR!", big="RED NOSE|ON PURPOSE", character=C("blob", color="red", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="STEP ONE", items=[C("gas", color="blue", label="cold air"), C("blob", color="blue", label="tighten", mood="worried"), C("heart", label="less heat")]), cues=dict(c0="When you get cold", c1="skin tighten", c2="lose less heat")),
 dict(type="labelled_diagram", params=dict(title="AT RISK", character=C("blob", color="blue", mood="worried"), labels=[dict(text="core safe", cue="protects your core", side="right", color="teal", dy=-160), dict(text="nose", cue="your nose", side="left", color="pink"), dict(text="ears", cue="ears", side="right", color="yellow"), dict(text="fingers", cue="fingers", side="left", color="orange", dy=160)], stamps=[S("TOO COLD", "dangerously cold", "red", 1330, 90)]), cues={}),
 dict(type="character_scene", params=dict(title="BACKUP PLAN", character=C("heart", mood="worried"), moods=[["suddenly relax", "happy"]], stamps=[S("A FEW MINUTES", "After a few minutes", "teal"), S("VESSELS OPEN", "relax and open up", "yellow", 1420, 70)]), cues={}),
 dict(type="character_scene", params=dict(title="REWARMING", citation="Daanen (2003)", character=C("heart", mood="happy"), orbit=dict(kind="drop", count=6, radius=270, color="red"), orbit_cue="Warm blood rushes", stamps=[S("WARM WAVES", "in waves", "yellow"), S("HUNTING REACTION", "the hunting reaction", "teal", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="ROSY GLOW", character=C("blob", color="red", mood="happy"), labels=[dict(text="tiny vessels", cue="tiny blood vessels", side="left", color="pink"), dict(text="near surface", cue="close to the surface", side="right", color="yellow"), dict(text="extra blood", cue="extra blood", side="left", color="red", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="BACK INDOORS", cards=[dict(title="OUTSIDE", value="tight", sub="vessels narrowed", color="blue"), dict(title="INSIDE", value="open", sub="blood floods back", color="red")], marks=["none", "tick"]), cues=dict(c0="You can go red", c1="warm up", marks="floods back")),
 dict(type="stat_stamp", params=dict(title="RUDOLPH CHECK", value="PLUS A QUARTER", size=150, caption="more nose vessels than us", character=C("blob", color="red", mood="happy"), citation="Ince et al., BMJ (2012)", stamps=[S("CHRISTMAS STUDY", "Christmas study", "teal", 1385, 60)]), cues=dict(value="a quarter more")),
 dict(type="outro_loop", params=dict(big="FIGHTING|THE FROST", prompt="ROSY CHEEKS?", character=C("blob", color="red", mood="happy")), cues=dict(big="fighting the frost", prompt="Do your cheeks")),
])

B["42_winter_sleepy"] = dict(loop_title=["WINTER", "SLEEPY"], caption_subs=[["thirty minutes", "30 minutes"]], scenes=[
 dict(type="title_slam", params=dict(top="DARK BY FOUR", big="WHY SO|SLEEPY?", character=C("blob", color="purple", mood="sleepy", mood_after="sleepy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="MASTER CLOCK", character=C("brain"), labels=[dict(text="deep inside", cue="Deep in your brain", side="left", color="teal"), dict(text="tiny cluster", cue="tiny cluster", side="right", color="yellow")], stamps=[S("SUPRACHIASMATIC", "suprachiasmatic", "yellow", 1330, 80), S("NUCLEUS", "nucleus", "teal", 1420, 64)]), cues={}),
 dict(type="chain_reaction", params=dict(title="LIGHT SIGNAL", items=[C("blob", color="yellow", label="eyes sense"), C("gas", color="yellow", label="signal"), C("brain", label="clock set", mood="happy")]), cues=dict(c0="using light", c1="send that signal", c2="straight to the clock")),
 dict(type="chain_reaction", params=dict(title="LIGHTS OUT", items=[C("brain", label="it's dark"), C("drop", color="purple", label="melatonin"), C("blob", color="purple", label="night mode", mood="sleepy")]), cues=dict(c0="When it gets dark", c1="release melatonin", c2="hormone of darkness")),
 dict(type="myth_x", params=dict(claim="Knocks you out", verdict="NOPE", verdict_color="red", character=C("brain", mood="chill"), stamps=[S("WIND DOWN", "winding down", "teal", 1385, 70)]), cues=dict(claim=0.1, strike="doesn't knock you out", verdict="night has arrived")),
 dict(type="compare_cards", params=dict(title="LIGHT vs DARK", cards=[dict(title="BRIGHT DAY", value="brakes", sub="less melatonin", color="yellow"), dict(title="LONG NIGHT", value="longer", sub="may make more", color="blue")], marks=["none", "tick"], stamps=[S("SCIENTISTS THINK", "scientists think", "teal", 1395, 64)]), cues=dict(c0="Bright light", c1="long winter nights", marks="make it for longer")),
 dict(type="counter", params=dict(title="BERLIN STUDY", citation="Seidler et al. (2023)", **{"from": 0, "to": 30}, unit=" MIN", sub="more dream sleep in winter", character=C("brain", mood="sleepy")), cues=dict(start="sleep clinic", end="thirty minutes")),
 dict(type="character_scene", params=dict(title="STRONGER DIP?", character=C("brain", mood="worried"), moods=[["talking to a doctor", "chill"]], stamps=[S("AFFECTS MOOD", "affects their mood", "yellow"), S("TALK TO A DOCTOR", "talking to a doctor", "teal", 1420, 64)]), cues={}),
 dict(type="outro_loop", params=dict(big="READING|THE DARK", prompt="WINTER HIBERNATOR?", character=C("blob", color="purple", mood="sleepy")), cues=dict(big="reading the dark", prompt="winter hibernator")),
])

B["43_XMAS-EVE_cant_sleep"] = dict(loop_title=["TOO EXCITED", "TO SLEEP"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="CHRISTMAS EVE", top_color="red", big="CAN'T|SLEEP?", big_color=GOLD, character=C("brain", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="list_cards", params=dict(title="TO FALL ASLEEP", items=[dict(label="wind down", kind="blob", color="purple"), dict(label="heart slows", kind="heart", color="red"), dict(label="temp dips", kind="blob", color="blue"), dict(label="mind settles", kind="brain", color="pink")]), cues=dict(i0="fall asleep", i1="heart rate slows", i2="temperature dips", i3="mind settles")),
 dict(type="character_scene", params=dict(title="ALARM ON", title_color="red", character=C("heart", mood="shock"), stamps=[S("FIGHT OR FLIGHT", "fight or flight", "red"), S("STRESS ALARM", "same alarm", "yellow", 1420, 64)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE RUSH", items=[C("drop", color="red", label="adrenaline"), C("heart", label="faster beat"), C("brain", label="wide awake", mood="shock")]), cues=dict(c0="release adrenaline", c1="beats faster", c2="stays alert")),
 dict(type="character_scene", params=dict(title="DOPAMINE", character=C("brain", mood="happy"), orbit=dict(kind="drop", count=6, radius=270, color="yellow"), orbit_cue="fires up", stamps=[S("REWARD SYSTEM", "reward system", "yellow"), S("EXPECTING GOOD", "expect something good", "green", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="ANTICIPATION", citation="Knutson et al. (2001)", character=C("brain", mood="happy"), labels=[dict(text="reward areas", cue="reward areas", side="left", color="yellow"), dict(text="light up", cue="lighting up", side="right", color="green"), dict(text="tomorrow!", cue="thinking about tomorrow", side="left", color="red", dy=160)]), cues={}),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 60}, unit="MIN", character=C("blob", color="blue", mood="sleepy"), mood_end="shock", citation="Born et al., Nature (1999)", stamps=[dict(S("BODY PLANS AHEAD", "plans ahead", "green", 1425, 60), hold=2.6)]), cues=dict(start="German study", end="about an hour")),
 dict(type="compare_cards", params=dict(title="THE TRADE-OFF", cards=[dict(title="MORE EXCITED", value="buzzing", sub="brain revs up", color="red"), dict(title="LESS SLEEP", value="harder", sub="slow to settle", color="blue")], marks=["none", "none"]), cues=dict(c0="look forward", c1="harder it may be")),
 dict(type="outro_loop", params=dict(big="READY|FOR JOY", prompt="WHAT KEPT YOU UP?", character=C("brain", mood="happy")), cues=dict(big="ready for joy", prompt="What kept you awake")),
])

B["44_XMAS-EVE_mistletoe_kiss"] = dict(loop_title=["THE SCIENCE", "OF A KISS"], caption_subs=[["ten second", "10-second"], ["eighty million", "80 million"]], scenes=[
 dict(type="title_slam", params=dict(top="MISTLETOE!", top_color="green", big="INSIDE|A KISS", character=C("heart", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="YOUR LIPS", character=C("blob", color="pink", mood="happy"), labels=[dict(text="sensitive", cue="most sensitive", side="left", color="yellow"), dict(text="nerve endings", cue="nerve endings", side="right", color="teal"), dict(text="thin skin", cue="thinnest skin", side="left", color="pink", dy=160)]), cues={}),
 dict(type="stat_stamp", params=dict(title="BRAIN TOUCH MAP", value="HUGE LIPS", caption="far bigger than their size", character=C("brain", mood="happy")), cues=dict(value="to your lips")),
 dict(type="labelled_diagram", params=dict(title="PUCKER UP", character=C("blob", color="pink", mood="happy"), labels=[dict(text="main muscle", cue="main muscle", side="left", color="yellow"), dict(text="ring muscle", cue="ring of muscle", side="right", color="teal"), dict(text="circles mouth", cue="circling your mouth", side="left", color="pink", dy=160)], stamps=[S("ORBICULARIS ORIS", "orbicularis oris", "yellow", 1330, 80)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE CHEMISTRY", items=[C("hand", label="affection"), C("brain", label="reward"), C("drop", color="yellow", label="dopamine", mood="happy")]), cues=dict(c0="chemistry", c1="reward system", c2="dopamine")),
 dict(type="compare_cards", params=dict(title="ONE SMALL STUDY", cards=[dict(title="OXYTOCIN", value="shifted", sub="bonding hormone", color="pink"), dict(title="CORTISOL", value="shifted", sub="stress hormone", color="green")], marks=["none", "none"], stamps=[S("UNPUBLISHED", "unpublished", "teal", 1395, 64)]), cues=dict(c0="small, unpublished", c1="cortisol")),
 dict(type="list_cards", params=dict(title="NOT JUST ROMANCE", items=[dict(label="romance", kind="heart", color="red"), dict(label="parents", kind="blob", color="green"), dict(label="friends", kind="blob", color="yellow"), dict(label="hello", kind="hand", color="pink")]), cues=dict(i0="romantic", i1="Parents kiss", i2="friends kiss", i3="simply hello")),
 dict(type="counter", params=dict(title="BONUS FACT", citation="Kort et al., Microbiome (2014)", **{"from": 0, "to": 80}, unit=" MILLION", size=160, sub="bacteria in a 10-second kiss", character=C("bubble", mood="shock")), cues=dict(start="ten second", end="eighty million")),
 dict(type="outro_loop", params=dict(big="WHOLE BODY|EVENT", prompt="MOST KISSES?", character=C("heart", mood="happy")), cues=dict(big="whole body event", prompt="Who gives the most")),
])

B["45_XMAS-DAY_gift_joy"] = dict(loop_title=["GIVING", "FEELS GOOD"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="MERRY CHRISTMAS!", top_color="red", big="WHY GIVING|FEELS GOOD", big_color=GOLD, character=C("heart", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="REWARD AREAS", character=C("brain", mood="happy"), labels=[dict(text="giving", cue="When you give", side="left", color="green"), dict(text="light up", cue="light up", side="right", color="yellow"), dict(text="food", cue="food", side="left", color="orange", dy=160), dict(text="money", cue="money", side="right", color=GOLD, dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="THE EXPERIMENT", citation="Harbaugh et al., Science (2007)", character=C("brain", mood="chill"), moods=[["choose to give", "happy"]], stamps=[S("GIVEN MONEY", "given money", "yellow"), S("FOOD BANK", "local food bank", "green", 1420, 64)]), cues={}),
 dict(type="compare_cards", params=dict(title="BRAIN REWARD", cards=[dict(title="MADE TO", value="glow", sub="some reward", color="grey"), dict(title="CHOSE TO", value="more", sub="even brighter", color=GOLD)], marks=["none", "tick"]), cues=dict(c0="Giving switched", c1="chose to give", marks="made to")),
 dict(type="stat_stamp", params=dict(title="IT HAS A NAME", value="WARM GLOW", color=GOLD, caption="the joy of choosing to give", character=C("heart", mood="happy")), cues=dict(value="warm glow")),
 dict(type="compare_cards", params=dict(title="SPEND IT ON...", citation="Dunn et al., Science (2008)", cards=[dict(title="YOURSELF", value="less", sub="less happy", color="grey"), dict(title="OTHERS", value="happier", sub="spent on others", color=GOLD)], marks=["none", "tick"]), cues=dict(c0="handed cash", c1="spend it on others", marks="ended up happier")),
 dict(type="character_scene", params=dict(title="UNDER TWOS", citation="Aknin et al. (2012)", character=C("blob", color="yellow", mood="happy"), stamps=[S("STARTS EARLY", "starts early", "yellow"), S("GIVING WINS", "giving treats away", "green", 1420, 70)]), cues={}),
 dict(type="chain_reaction", params=dict(title="SOCIAL GLUE", items=[C("hand", label="give"), C("blob", color="green", label="bonding", mood="happy"), C("heart", label="feel good", mood="happy")]), cues=dict(c0="Scientists think", c1="hold families", c2="rewards the giver")),
 dict(type="outro_loop", params=dict(big="THE BEST|PART", prompt="BEST GIFT GIVEN?", character=C("heart", mood="happy")), cues=dict(big="best part", prompt="best gift")),
])

B["46_XMAS-DAY_stomach_stretch"] = dict(loop_title=["HOW FAR IT", "STRETCHES"], caption_subs=[["roo-jee", "rugae"], ["four litres", "4 litres"], ["twenty minutes", "20 minutes"]], scenes=[
 dict(type="title_slam", params=dict(top="CHRISTMAS DINNER", top_color="red", big="HOW FAR IT|STRETCHES", character=C("stomach", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="EMPTY STOMACH", character=C("stomach", mood="chill"), labels=[dict(text="fist size", cue="size of your fist", side="left", color="yellow"), dict(text="folds", cue="scrunched into folds", side="right", color="teal"), dict(text="rugae", cue="roo-jee", side="left", color="pink", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="UNFOLDING", character=C("stomach", mood="happy"), zoom=[["room to grow", 1.15]], stamps=[S("FOLDS FLATTEN", "flatten out", "yellow"), S("ROOM TO GROW", "room to grow", "green", 1420, 70)]), cues={}),
 dict(type="chain_reaction", params=dict(title="ACCOMMODATION", items=[C("brain", label="relax!"), C("stomach", label="top widens"), C("blob", color="green", label="low pressure", mood="chill")]), cues=dict(c0="Your brain", c1="to relax", c2="pressure doesn't")),
 dict(type="compare_cards", params=dict(title="CAPACITY", citation="OpenStax Anatomy & Physiology", cards=[dict(title="ORDINARY MEAL", value="~1 L", sub="about a litre", color="teal"), dict(title="MAX STRETCH", value="~4 L", sub="up to 4 litres", color="orange")], marks=["none", "none"]), cues=dict(c0="ordinary meal", c1="as much as")),
 dict(type="chain_reaction", params=dict(title="STRETCH SIGNAL", items=[C("stomach", label="stretch"), C("gas", color="yellow", label="vagus nerve"), C("brain", label="filling up", mood="happy")]), cues=dict(c0="As it fills", c1="vagus nerve", c2="brainstem")),
 dict(type="character_scene", params=dict(title="SLOW MESSAGES", character=C("stomach", mood="chill"), orbit=dict(kind="drop", count=6, radius=270, color="yellow"), orbit_cue="releases hormones", stamps=[S("GUT HORMONES", "releases hormones", "yellow"), S("TAKES TIME", "take a while", "teal", 1420, 70)]), cues={}),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 20}, unit="MIN", character=C("stomach", mood="chill"), mood_end="happy", stamps=[S("IT VARIES", "though it varies", "teal", 1425, 64)]), cues=dict(start="lag behind", end="twenty minutes")),
 dict(type="outro_loop", params=dict(big="BUILT TO|STRETCH", prompt="WHO GOES BACK?", character=C("stomach", mood="happy")), cues=dict(big="built to stretch", prompt="Who goes back")),
])

B["47_BOXING-DAY_stiff_sofa"] = dict(loop_title=["SOFA", "STIFFNESS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BOXING DAY", top_color="green", big="WHY SO|STIFF?", character=C("blob", color="orange", mood="sleepy", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="INSIDE A JOINT", character=C("drop", mood="happy"), labels=[dict(text="slippery", cue="slippery liquid", side="left", color="teal"), dict(text="synovial fluid", cue="synovial fluid", side="right", color="yellow"), dict(text="like oil", cue="like oil", side="left", color="orange", dy=160), dict(text="bones glide", cue="bones glide", side="right", color="white", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="SYNOVIAL FLUID", cards=[dict(title="STILL", value="thicker", sub="when resting", color="grey"), dict(title="MOVING", value="runnier", sub="when the joint moves", color="teal")], marks=["none", "tick"]), cues=dict(c0="thicker when still", c1="runnier", marks="loosens things up")),
 dict(type="character_scene", params=dict(title="CARTILAGE", citation="AIP Inside Science", character=C("bubble", mood="chill"), orbit=dict(kind="drop", count=6, radius=270), orbit_cue="squeezes fluid", stamps=[S("NO BLOOD SUPPLY", "no blood supply", "red"), S("LIKE A SPONGE", "like a sponge", "teal", 1420, 70)]), cues={}),
 dict(type="stat_stamp", params=dict(title="IT HAS A NAME", value="GEL PHENOMENON", size=150, caption="stiff after resting", character=C("blob", color="orange", mood="worried"), stamps=[S("GUMMY JOINTS", "feel gummy", "teal", 1385, 60)]), cues=dict(value="gel phenomenon")),
 dict(type="labelled_diagram", params=dict(title="HIP MUSCLES", character=C("blob", color="orange", mood="worried"), labels=[dict(text="front of hips", cue="front of your hips", side="left", color="yellow"), dict(text="shortened", cue="shortened position", side="right", color="red")], stamps=[S("MAY PLAY A PART", "may play a part", "teal", 1330, 80)]), cues={}),
 dict(type="chain_reaction", params=dict(title="CALF PUMP", items=[C("heart", label="flow slows"), C("blob", color="orange", label="calf pump"), C("blob", color="grey", label="barely on", mood="sleepy")]), cues=dict(c0="circulation slows", c1="calf muscles", c2="barely work")),
 dict(type="myth_x", params=dict(claim="Stiff forever", verdict="MINUTES", verdict_color="teal", character=C("blob", color="orange", mood="happy"), stamps=[S("LASTS? SEE A DOCTOR", "check with a doctor", "yellow", 1385, 60)]), cues=dict(claim=0.1, strike="eases within minutes", verdict="minutes of moving")),
 dict(type="outro_loop", params=dict(big="JUST|ON PAUSE", prompt="SOFA CHAMPION?", character=C("blob", color="orange", mood="happy")), cues=dict(big="on pause", prompt="sofa champion")),
])

B["48_BOXING-DAY_contagious_laugh"] = dict(loop_title=["LAUGHTER IS", "CATCHING"], caption_subs=[["Pro-vine", "Provine"], ["thirty times", "30 times"]], scenes=[
 dict(type="title_slam", params=dict(top="BOXING DAY", top_color="red", big="WHY LAUGHS|SPREAD", big_color=GOLD, character=C("blob", color="yellow", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="counter", params=dict(title="ROBERT PROVINE", citation="Provine (2000)", **{"from": 1, "to": 30}, unit="x", sub="more laughs with others", character=C("blob", color="yellow", mood="happy")), cues=dict(start="He found", end="thirty times")),
 dict(type="myth_x", params=dict(claim="We laugh at jokes", verdict="MOSTLY NOT", verdict_size=100, verdict_color="red", character=C("blob", color="yellow", mood="chill"), stamps=[S("SOCIAL GLUE", "social glue", "teal", 1385, 70)]), cues=dict(claim=0.1, strike="didn't follow jokes", verdict="ordinary comments")),
 dict(type="character_scene", params=dict(title="THE SCAN", character=C("ear", mood="chill"), moods=[["laughter and cheering", "happy"]], stamps=[S("SCANNING STUDY", "scanning study", "yellow"), S("LAUGHS & CHEERS", "laughter and cheering", "green", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="PREMOTOR CORTEX", citation="Warren et al., J Neurosci (2006)", character=C("brain", mood="happy"), labels=[dict(text="happy sounds", cue="happy sounds", side="left", color="yellow"), dict(text="switched on", cue="switched on", side="right", color="green"), dict(text="face ready", cue="face muscles", side="left", color="pink", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="MIRROR MODE", character=C("brain", mood="happy"), orbit=dict(kind="blob", count=6, radius=270, color="yellow", mood="happy"), orbit_cue="join in", stamps=[S("PRIMED TO JOIN", "prime your brain", "yellow"), S("LIKE A MIRROR", "like a mirror", "teal", 1420, 70)]), cues={}),
 dict(type="compare_cards", params=dict(title="PAIN TEST", citation="Dunbar et al. (2012)", cards=[dict(title="BEFORE", value="normal", sub="pain tolerance", color="grey"), dict(title="AFTER LAUGHS", value="tougher", sub="more pain tolerated", color=GOLD)], marks=["none", "tick"]), cues=dict(c0="more than feel nice", c1="laughed together", marks="more pain")),
 dict(type="chain_reaction", params=dict(title="FEEL GOOD", citation="Manninen et al. (2017)", items=[C("ear", label="laughing"), C("brain", label="endorphins", mood="happy"), C("heart", label="bonding", mood="happy")]), cues=dict(c0="social laughter", c1="releases endorphins", c2="bond a group")),
 dict(type="outro_loop", params=dict(big="ONE GIGGLE|SPREADS", prompt="WHO CRACKS FIRST?", character=C("blob", color="yellow", mood="happy")), cues=dict(big="one giggle", prompt="Who's first")),
])

# two-stamp scenes: keep both stamps clear of the captions
for b in B.values():
    for sc in b["scenes"]:
        st = sc["params"].get("stamps", [])
        if len(st) == 2 and st[1]["y"] >= 1400:
            st[0]["y"] = 1300; st[0]["size"] = min(st[0].get("size", 90), 80); st[1]["y"] = 1405; st[1]["size"] = min(st[1].get("size", 70), 64)
# --- validate every cue phrase against the VOICE text (same sentence, case-insensitive) ---
S_ = json.load(open("batch4b_voice.json"))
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
