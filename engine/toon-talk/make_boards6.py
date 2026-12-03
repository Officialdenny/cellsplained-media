import json
A = lambda id, kind, **kw: dict(id=id, kind=kind, **kw)
P = lambda type, **kw: dict(type=type, **kw)
L = lambda text, at=None, **kw: dict(text=text, at=at, **kw)
BLUE = (.25, .55, .95); RED = (.95, .35, .30); GREEN = (.2, .72, .45); GOLD = (1.0, .78, .2); PURP = (.55, .4, .9); ORANGE = (1, .55, .2)
YEL = (1.0, .84, .2)
B = {}
def end_shots(b, main, set_, cheer_kind, extra=None):
    """last beat: main character cheers on the catchphrase, then a loop shot"""
    return [dict(b=b, set=set_, punch=[["sell splained", .08]], actors=[A(main, cheer_kind, y=950, s=330, mood="happy", poses=[["sell splained", "cheer"]])] + (extra or []),
                 props=[P("sparkles", x=540, y=900, at="sell splained")], label=L("AND THAT'S... CELLSPLAINED!", "sell splained", y=1340, color=GOLD))]

# ---------------------------------------------------------------- 53 chocolate
CH = (.48, .28, .17); MILK = (.66, .44, .28); WHITEC = (.98, .92, .80)
B["53_chocolate_melt"] = dict(cover=["WHY CHOCOLATE MELTS", "IN YOUR MOUTH", "BUILT TO MELT"],
 caption_subs=[["thirty four degrees", "34°C"], ["thirty six to thirty seven degrees", "36–37°C"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "MELTING", ORANGE], [2, 0.3, "SCIENCE MODE", PURP], [11, 0.2, "DELICIOUS", GREEN]],
 shots=[
 dict(b=0, set="mouth", actors=[A("choc", "choc", y=900, s=240, mood="smug", fx="melt", melt_at=0.3, pose="wave", look=[540, 1260]), A("tongue", "tongue", y=1300, s=180, mood="shock", look=[540, 900])],
      props=[P("drips", x=540, y=1030, at=0.4), P("hooktext", x=540, y=500, at=0.05, lines=["WHY DOES IT MELT", "IN YOUR MOUTH?"], size=90)]),
 dict(b=1, set="mouth", actors=[A("tongue", "tongue", y=960, s=330, mood="shock", pose="shrug")]),
 dict(b=2, set="studio", punch=[["cocoa butter", .06]], actors=[A("choc", "choc", y=920, s=300, mood="proud", pose="hips")], label=L("COCOA BUTTER = THE FAT", "cocoa butter", y=1350)),
 dict(b=3, set="studio", actors=[A("choc", "choc", x=820, y=1080, s=200, mood="happy", look=[430, 760])], props=[P("counter", x=430, y=820, at=0.4, dur=2.2, **{"from": 20, "to": 34}, fmt="{:.0f}°C", sub="cocoa butter melts", color=ORANGE)]),
 dict(b=3, at="A normal room", set="cold", actors=[A("choc", "choc", y=920, s=300, mood="chill", pose="thumbs")], label=L("ROOM: STAYS HARD", "stays hard", y=1350)),
 dict(b=4, set="mouth", punch=[["just warm enough", .06]], actors=[A("tongue", "tongue", x=820, y=1100, s=200, mood="happy", look=[430, 760])], props=[P("counter", x=430, y=820, at=0.3, dur=2.0, **{"from": 30, "to": 37}, fmt="{:.0f}°C", sub="inside your mouth", color=RED)],
      label=L("JUST WARM ENOUGH", "just warm enough", y=1390)),
 dict(b=5, set="mouth", actors=[A("choc", "choc", y=880, s=320, mood="smug", fx="melt", melt_at=0, pose="hips")], props=[P("drips", x=540, y=1100)]),
 dict(b=6, set="studio", actors=[A("choc", "choc", y=920, s=300, mood="proud", pose="point")], props=[P("heatwaves", x=540, y=620, at=0.5)], label=L("TEMPERING: HEAT · COOL · REPEAT", "tempering", y=1350, size=46)),
 dict(b=6, at="so it's shiny", set="studio", actors=[A("choc", "choc", y=920, s=300, mood="proud", pose="cheer", enter=False)], props=[P("sparkles", x=540, y=880)], label=L("SHINY · SNAPPY · SMOOTH", "shiny", y=1350)),
 dict(b=7, set="mouth", actors=[A("tongue", "tongue", x=360, y=1080, s=230, mood="chill", look=[760, 820]), A("choc", "choc", x=760, y=820, s=210, mood="happy", fx="melt", melt_at=0, look=[360, 1080])],
      props=[P("signal", x=380, y=980, x2=740, y2=820, at="takes a tiny bit of heat", color=ORANGE)], label=L("FEELS COOL + SILKY", "cool and silky", y=1380)),
 dict(b=8, set="studio", actors=[A("milk", "choc", x=330, y=920, s=210, color=MILK, mood="happy", fx="melt", melt_at="melt even more"), A("white", "choc", x=760, y=920, s=210, color=WHITEC, mood="happy", fx="melt", melt_at="melt even more")],
      label=L("MILK FAT = SOFTER", "milk fat", y=1360)),
 dict(b=9, set="body", actors=[A("choc", "choc", y=880, s=300, mood="worried", pose="shrug")], props=[P("heatwaves", x=540, y=1320, behind=True)]),
 dict(b=10, set="mouth", actors=[A("tongue", "tongue", y=950, s=330, mood="proud", pose="point")]),
] + end_shots(11, "choc", "mouth", "choc"))

# ---------------------------------------------------------------- 59 mint
B["59_mint_feels_cold"] = dict(cover=["WHY DOES MINT", "FEEL COLD?", "IT'S A TRICK"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "FREEZING?!", BLUE], [3, 0.3, "BEING TRICKED", PURP], [11, 0.2, "TRICK REVEALED", GREEN]],
 shots=[
 dict(b=0, set="brainlab", shake=[[0.05, 1.4]], actors=[A("brain", "brain", y=1000, s=330, mood="shock", pose="shrug", fx="shiver")],
      props=[P("snow"), P("hooktext", x=540, y=500, at=0.05, lines=["IT'S NOT COLD.", "YOU'VE BEEN TRICKED"], size=88)]),
 dict(b=1, set="mouth", actors=[A("mint", "mint", y=940, s=280, mood="smug", pose="hips")], label=L("NOTHING GOT COLDER", "Nothing", y=1350)),
 dict(b=2, set="mouth", actors=[A("mint", "mint", y=940, s=320, mood="smug", pose="wave", enter=False)]),
 dict(b=3, set="mouth", actors=[], props=[P("alarms", x=540, y=880, at="cold alarms")], label=L("COLD SENSORS = ALARMS", "cold alarms", y=1300)),
 dict(b=4, set="studio", actors=[A("mint", "mint", x=540, y=1150, s=170, mood="smug", pose="point", look=[560, 880])], props=[P("lockkey", x=560, y=820, at="cold sensors")], label=L("SWITCHED ON. NOTHING'S COLD", "switches them on", y=1320)),
 dict(b=5, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="angry", pose="hips")]),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", x=760, y=1050, s=220, mood="confused", pose="shrug", look=[330, 900]), A("mint", "mint", x=300, y=900, s=170, mood="smug", look=[760, 1050])],
      label=L("ICE OR MINT? SAME ALARM", "ice or by a mint", y=1380)),
 dict(b=7, set="cold", actors=[A("drop", "drop", y=950, s=290, mood="shock", fx="shiver", pose="hug")], props=[P("snow")], label=L("WATER FEELS EXTRA ICY", "even icier", y=1350)),
 dict(b=8, set="mouth", actors=[A("mint", "mint", y=940, s=320, mood="smug", pose="thumbs")]),
 dict(b=9, set="body", actors=[A("chilli", "blob", y=950, s=280, color=(.95, .25, .2), mood="smug", pose="hips")], props=[P("heatwaves", x=540, y=640, at="heat sensors")], label=L("CHILLI = FAKE HEAT", "heat sensors", y=1350)),
 dict(b=10, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="angry", pose="shrug")]),
] + end_shots(11, "mint", "mouth", "mint"))

# ---------------------------------------------------------------- 58 dessert stomach
B["58_dessert_stomach"] = dict(cover=["WHY YOU ALWAYS HAVE", "ROOM FOR DESSERT", "IT'S YOUR BRAIN"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "STUFFED", RED], [1, 0.2, "DESSERT DETECTED", GOLD], [11, 0.2, "MYSTERY SOLVED", GREEN]],
 shots=[
 dict(b=0, set="body", actors=[A("stomach", "stomach", y=990, s=330, mood="sleepy", pose="hips")],
      props=[P("hooktext", x=540, y=480, at=0.05, lines=["FULL... BUT NOT", "FOR DESSERT?"], size=92)]),
 dict(b=1, set="brainlab", trans="cut", actors=[A("brain", "brain", x=380, y=1000, s=230, mood="shock", pose="point", look=[780, 1000]), A("pud", "pudding", x=780, y=1000, s=200, mood="smug", look=[380, 1000])]),
 dict(b=2, set="body", actors=[A("stomach", "stomach", y=990, s=330, mood="smug", pose="shrug")]),
 dict(b=3, set="studio", actors=[A("stomach", "stomach", x=330, y=1000, s=200, mood="happy", look=[780, 1000]), A("pud", "pudding", x=780, y=1000, s=190, mood="happy", look=[330, 1000])],
      label=L("BORED OF ONE TASTE", "bored of one taste", y=1350)),
 dict(b=4, set="studio", actors=[A("brain", "brain", x=760, y=1080, s=200, mood="sleepy", look=[400, 900])], props=[P("plate", x=400, y=900, n=5)], label=L("SAME FOOD = LESS EXCITING", "less exciting", y=1360)),
 dict(b=5, set="brainlab", actors=[A("brain", "brain", x=360, y=1020, s=230, mood="happy", moods=[["still seems exciting", "shock"]], look=[780, 960]), A("pud", "pudding", x=780, y=960, s=210, mood="smug", pose="wave")],
      label=L("NEW TASTE = APPETITE BACK", "bounces back", y=1380)),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=900)]),
 dict(b=7, set="studio", actors=[A("stomach", "stomach", x=330, y=1000, s=180, mood="sleepy"), A("pud", "pudding", x=780, y=1000, s=180, mood="proud")], props=[P("plate", x=330, y=1260, n=3)],
      label=L("EATEN = LESS PLEASANT", "less pleasant", y=1380)),
 dict(b=8, set="body", actors=[A("brain", "brain", y=980, s=300, mood="proud", pose="think")], label=L("VARIETY = MORE NUTRIENTS", "different nutrients", y=1350)),
 dict(b=9, set="body", actors=[A("stomach", "stomach", y=990, s=330, mood="confused", pose="shrug")]),
 dict(b=10, set="studio", actors=[A("stomach", "stomach", y=990, s=300, mood="worried", pose="hips")], props=[P("plate", x=540, y=1330, n=5)], label=L("BUFFET = EASY OVEREATING", "buffet", y=1390)),
] + end_shots(11, "stomach", "body", "stomach"))

# ---------------------------------------------------------------- 60 dry skin
B["60_winter_dry_skin"] = dict(cover=["WHY YOUR SKIN GETS", "DRY IN WINTER", "IT'S THIRSTY"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "DRY + ITCHY", ORANGE], [8, "moisturiser", "MOISTURISING", BLUE], [10, 0.2, "SMOOTH", GREEN]],
 shots=[
 dict(b=0, set="cold", actors=[A("skin", "skin", y=980, s=320, mood="worried", fx="shiver", pose="shrug")], props=[P("snow"), P("hooktext", x=540, y=480, at=0.05, lines=["WINTER IS STEALING", "YOUR SKIN'S WATER"], size=86)]),
 dict(b=1, set="cold", actors=[A("drop", "drop", y=960, s=260, mood="worried", fx="float", pose="wave")], props=[P("snow")]),
 dict(b=2, set="cold", actors=[A("drop", "drop", x=540, y=1020, s=220, mood="shock", look=[540, 600])], props=[P("snow"), P("heatwaves", x=540, y=640, at="heating")], label=L("HEATING = EVEN DRIER AIR", "heating", y=1380)),
 dict(b=3, set="body", actors=[A("drop", "drop", y=900, s=300, mood="shock", fx="float", pose="cheer")]),
 dict(b=4, set="body", actors=[], props=[P("bricks", x=540, y=980, at=0.1, crack=False)], label=L("SKIN CELLS + FAT 'CEMENT'", "cement", y=1350)),
 dict(b=5, set="cold", actors=[], props=[P("bricks", x=540, y=980, at=0.1, crack_at_rel=1.0)], label=L("CRACKS = TIGHT + ITCHY", "cracks", y=1350)),
 dict(b=6, set="body", actors=[A("skin", "skin", y=980, s=320, mood="confused", pose="shrug")]),
 dict(b=7, set="body", actors=[A("skin", "skin", y=980, s=300, mood="worried", pose="point")], props=[P("heatwaves", x=540, y=600, at=0.3)], label=L("VERY HOT SHOWERS = LESS FAT", "hot water", y=1350)),
 dict(b=8, set="body", actors=[], props=[P("bricks", x=540, y=980, at=0, crack=False, lid=True)], label=L("MOISTURISER = A LID", "like a lid", y=1350)),
 dict(b=9, set="body", actors=[A("drop", "drop", y=960, s=280, mood="smug", pose="hips")]),
 dict(b=10, set="body", actors=[A("skin", "skin", y=980, s=320, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=950)]),
] + end_shots(11, "skin", "body", "skin"))

# ---------------------------------------------------------------- 61 blocked nose
B["61_blocked_nose_at_night"] = dict(cover=["WHY YOUR NOSE BLOCKS", "WHEN YOU LIE DOWN", "BLAME GRAVITY"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "BLOCKED", RED], [9, "extra pillow", "DRAINING", BLUE], [11, 0.2, "BREATHING EASY", GREEN]],
 shots=[
 dict(b=0, set="bedroom", actors=[A("nose", "nose", y=1000, s=330, mood="angry", pose="shrug")], props=[P("pillows", x=540, y=1380, n=1, behind=True), P("hooktext", x=540, y=560, at=0.05, lines=["FINE ALL DAY,", "BLOCKED IN BED?"], size=90)]),
 dict(b=1, set="bedroom", actors=[A("nose", "nose", y=1000, s=320, mood="worried", pose="hips")]),
 dict(b=2, set="body", actors=[A("nose", "nose", y=980, s=320, mood="worried", fx="squeeze")], label=L("SPONGY TISSUE SWELLS", "swells up", y=1350)),
 dict(b=3, set="body", actors=[A("nose", "nose", y=980, s=280, mood="happy")], props=[P("arrows", x=420, y=470, color=BLUE)], label=L("STANDING: GRAVITY DRAINS", "gravity", y=1350)),
 dict(b=3, at="But when you lie flat", set="bedroom", actors=[A("nose", "nose", y=980, s=280, mood="worried", fx="squeeze")], props=[P("pillows", x=540, y=1340, n=1, behind=True)], label=L("LYING FLAT: MORE SWELLING", "lie flat", y=1390)),
 dict(b=4, set="bedroom", actors=[A("nose", "nose", y=1000, s=330, mood="confused", pose="shrug", fx="squeeze")]),
 dict(b=5, set="body", actors=[A("nose", "nose", y=980, s=300, mood="sleepy")], props=[P("drips", x=540, y=1150, at=0.3, color=(.78, .88, .45))], label=L("MUCUS CAN'T DRAIN", "can't drain", y=1390)),
 dict(b=6, set="bedroom", actors=[A("nose", "nose", y=1000, s=300, mood="shock", pose="point")], label=L("LOWER SIDE BLOCKS UP", "lower side", y=1390)),
 dict(b=7, set="bedroom", actors=[A("nose", "nose", y=1000, s=320, mood="confused", pose="think", fx="jump", jump_at=0.2)]),
 dict(b=8, set="bedroom", actors=[A("nose", "nose", y=1000, s=300, mood="happy", pose="shrug")], label=L("IT SWAPS SIDES", "swaps sides", y=1390)),
 dict(b=9, set="bedroom", actors=[A("nose", "nose", y=980, s=260, mood="chill", pose="thumbs")], props=[P("pillows", x=540, y=1330, n=3, behind=True), P("arrows", x=420, y=470, at="gravity drain", color=BLUE)], label=L("HEAD UP = BETTER DRAINAGE", "Raising your head", y=1390)),
 dict(b=10, set="bedroom", actors=[A("nose", "nose", y=1000, s=320, mood="proud", pose="thumbs")]),
] + end_shots(11, "nose", "body", "nose"))

# ---------------------------------------------------------------- 62 croaky voice
VOICE_C = (1, .62, .66)
B["62_croaky_voice"] = dict(cover=["WHY YOUR VOICE", "GOES CROAKY", "WHEN YOU'RE ILL"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "CROAKY", ORANGE], [5, 0.2, "SWOLLEN", RED], [8, "Resting", "RESTING", BLUE], [11, 0.2, "RECOVERING", GREEN]],
 shots=[
 dict(b=0, set="body", actors=[A("voice", "blob", y=990, s=320, color=VOICE_C, mood="confused", pose="shrug")], props=[P("hooktext", x=540, y=500, at=0.05, lines=["WHY DO YOU SOUND", "LIKE A FROG?"], size=92)]),
 dict(b=1, set="body", actors=[A("voice", "blob", y=990, s=300, color=VOICE_C, mood="worried", pose="hips")]),
 dict(b=2, set="body", punch=[["vocal cords", .06]], actors=[], props=[P("folds", x=540, y=880, at=0.2)], label=L("OVER 100 BUZZES A SECOND", "over a hundred", y=1380)),
 dict(b=3, set="body", actors=[], props=[P("folds", x=540, y=880, at=0)], label=L("SMOOTH = CLEAR VOICE", "clear voice", y=1380)),
 dict(b=4, set="body", actors=[A("voice", "blob", y=990, s=320, color=VOICE_C, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=950)]),
 dict(b=5, set="body", actors=[], props=[P("folds", x=540, y=880, at=0, swell=1)], label=L("SWOLLEN = SLOW + ROUGH", "swollen", y=1380, color=(1, .7, .7))),
 dict(b=6, set="body", punch=[["vanishes", .07]], actors=[], props=[P("folds", x=540, y=880, at=0, swell=1.3)], label=L("GAP = AIR LEAKS OUT", "air leaks", y=1380)),
 dict(b=7, set="body", actors=[A("voice", "blob", y=990, s=320, color=VOICE_C, mood="confused", pose="shrug", fx="squeeze")]),
 dict(b=8, set="body", actors=[A("voice", "blob", x=380, y=1000, s=230, color=VOICE_C, mood="chill", pose="thumbs"), A("drop", "drop", x=790, y=1000, s=180, mood="happy", pose="wave")],
      label=L("REST + SIP WATER", "Resting your voice", y=1380)),
 dict(b=9, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="smug", pose="point")]),
 dict(b=10, set="body", trans="cut", actors=[A("voice", "blob", y=990, s=320, color=VOICE_C, mood="sleepy", pose="shrug")]),
] + end_shots(11, "voice", "body", "blob"))
B["62_croaky_voice"]["shots"][-1]["actors"][0]["color"] = VOICE_C

# ---------------------------------------------------------------- 63 deja vu
MEM = (.72, .62, 1.0)
B["63_deja_vu"] = dict(cover=["WHAT IS", "DÉJÀ VU?", "A BRAIN GLITCH"], caption_subs=[["deja vu", "déjà vu"], ["Deja vu", "Déjà vu"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "DÉJÀ VU?!", PURP], [4, 0.1, "SEARCHING FILES", BLUE], [11, 0.2, "ALL NORMAL", GREEN]],
 shots=[
 dict(b=0, set="brainlab", actors=[A("brain", "brain", y=1000, s=330, mood="confused", pose="think")], props=[P("hooktext", x=540, y=500, at=0.05, lines=["WAIT... HAS THIS", "HAPPENED BEFORE?"], size=90)]),
 dict(b=1, set="brainlab", actors=[A("brain", "brain", y=980, s=300, mood="shock", pose="shrug")], label=L("DÉJÀ VU = 'ALREADY SEEN'", "already seen", y=1360)),
 dict(b=2, set="studio", actors=[A("brain", "brain", y=980, s=300, mood="confused", pose="think")], label=L("NOBODY'S 100% SURE", "aren't completely sure", y=1360)),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", x=330, y=1000, s=200, mood="happy", look=[780, 1000]), A("memory", "blob", x=780, y=1000, s=200, color=MEM, mood="proud", look=[330, 1000])],
      label=L("FEELING  vs  FINDING", "Another part", y=1380)),
 dict(b=4, set="brainlab", actors=[A("memory", "blob", x=870, y=1120, s=160, color=MEM, mood="worried", look=[330, 900])], props=[P("files", x=300, y=900, at=0.1)]),
 dict(b=5, set="brainlab", actors=[A("brain", "brain", y=980, s=310, mood="confused", pose="shrug")], props=[P("sparkles", x=540, y=950, at="switches on")], label=L("FAMILIAR + NO MEMORY", "no real memory", y=1360)),
 dict(b=6, set="studio", actors=[A("brain", "brain", x=870, y=1120, s=160, mood="shock", look=[330, 880])], props=[P("files", x=300, y=880, at="laid out")], label=L("SIMILAR LAYOUT = DÉJÀ VU", "laid out", y=1380)),
 dict(b=7, set="brainlab", actors=[A("brain", "brain", y=980, s=330, mood="confused", pose="point")]),
 dict(b=8, set="brainlab", actors=[A("brain", "brain", y=980, s=300, mood="chill", pose="thumbs")], label=L("A HARMLESS FILING GLITCH", "glitch", y=1360)),
 dict(b=9, set="studio", actors=[A("brain", "brain", y=980, s=300, mood="proud", pose="cheer")], label=L("MOST COMMON IN TEENS + 20s", "teenagers", y=1360)),
 dict(b=10, set="brainlab", actors=[A("memory", "blob", y=980, s=300, color=MEM, mood="proud", pose="thumbs")]),
] + end_shots(11, "brain", "brainlab", "brain"))

# ---------------------------------------------------------------- 54 fireworks
B["54_NYE_fireworks_jump"] = dict(cover=["WHY FIREWORKS", "MAKE YOU JUMP", "EVEN WHEN YOU KNOW"],
 caption_subs=[["a thirtieth of a second", "1/30th of a second"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "STARTLED!", RED], [7, 0.2, "STANDING DOWN", BLUE], [11, 0.2, "HAPPY NEW YEAR", GREEN]],
 shots=[
 dict(b=0, set="night", shake=[[0.0, 0.8]], actors=[A("heart", "heart", y=1140, s=280, mood="shock", fx="jump", jump_at=0.05, pose="cheer")],
      props=[P("firework", x=300, y=520, at=0.0, color=(1, .4, .5)), P("firework", x=800, y=420, at=0.1, color=(.4, .9, 1)), P("bang", x=540, y=560, at=0.0)]),
 dict(b=1, set="night", actors=[A("heart", "heart", y=1000, s=300, mood="worried", pose="shrug")], props=[P("firework", x=780, y=500, at=0.6, color=(1, .85, .3))]),
 dict(b=2, set="brainlab", actors=[A("ear", "ear", x=300, y=1120, s=170, mood="shock", look=[760, 760]), A("brain", "brain", x=760, y=900, s=220, mood="shock", moods=[["doesn't wait", "proud"]], look=[300, 1120])],
      props=[P("signal", x=320, y=1060, x2=720, y2=920, at="travels", color=YEL)], label=L("BRAIN STEM = FAST LANE", "brain stem", y=1370)),
 dict(b=3, set="studio", punch=[["thirtieth", .06]], actors=[A("eye", "blob", x=800, y=1100, s=190, color=(.55, .85, 1), mood="shock")], props=[P("counter", x=420, y=800, at="thirtieth", **{"from": 0, "to": 33}, fmt="{:.0f} ms", size=170, sub="blink starts (~1/30 s)", color=(1, .5, .4))], label=L("STARTLE REFLEX", "startle reflex", y=1380)),
 dict(b=4, set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", fx="jump", jump_at="wave")], label=L("A WAVE DOWN YOUR BODY", "wave", y=1380)),
 dict(b=4, at="Neck", set="studio", trans="cut", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="Neck", pose="shrug")], label=L("NECK", "Neck", y=1380)),
 dict(b=4, at="shoulders", set="studio", trans="cut", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="shoulders", pose="cheer")], label=L("SHOULDERS", "shoulders", y=1380)),
 dict(b=4, at="arms", set="studio", trans="cut", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="arms", pose="shrug")], label=L("ARMS", "arms", y=1380)),
 dict(b=4, at="legs", set="studio", trans="cut", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="worried", enter=False, fx="jump", jump_at="legs", pose="hug")], label=L("LEGS", "legs", y=1380)),
 dict(b=5, set="night", actors=[A("ear", "ear", y=980, s=320, mood="worried", pose="shrug")], props=[P("rings", x=180, y=980, color=(1, .9, .4))]),
 dict(b=6, set="body", actors=[A("heart", "heart", y=930, s=320, mood="worried", fx="squeeze", pose="hug")], label=L("READY FOR DANGER", "danger", y=1360)),
 dict(b=7, set="brainlab", actors=[A("brain", "brain", y=950, s=320, mood="smug", pose="hips")]),
 dict(b=8, set="night", actors=[A("ear", "ear", y=1060, s=260, mood="chill", pose="thumbs")], props=[P("firework", x=300, y=520, at=0.3, color=(1, .8, .3))], label=L("WARNING = SMALLER JUMP", "smaller", y=1380)),
 dict(b=9, set="night", actors=[A("heart", "heart", y=1060, s=250, mood="shock")], props=[P("firework", x=540, y=480, at=0.2, color=(1, .4, .6)), P("rings", x=540, y=520, at="push on your whole body", color=(1, .7, .9))], label=L("FELT IN YOUR CHEST", "felt in your chest", y=1390)),
 dict(b=10, set="night", actors=[A("heart", "heart", y=1000, s=300, mood="chill", pose="hips")]),
 dict(b=11, set="night", punch=[["sell splained", .08]], actors=[A("ear", "ear", x=290, y=1080, s=180, mood="happy", poses=[["sell splained", "cheer"]]), A("heart", "heart", x=540, y=1000, s=180, mood="happy", poses=[["sell splained", "cheer"]]), A("brain", "brain", x=800, y=1080, s=180, mood="happy", poses=[["sell splained", "cheer"]])],
      props=[P("firework", x=300, y=480, at=0.2, color=(1, .4, .5)), P("firework", x=780, y=420, at=1.0, color=(.4, .9, 1)), P("firework", x=540, y=560, at="sell splained", color=(1, .85, .3))], label=L("AND THAT'S... CELLSPLAINED!", "sell splained", y=1380, color=GOLD)),
])

# ---------------------------------------------------------------- 55 second wind
B["55_NYE_second_wind"] = dict(cover=["WHY YOU GET A", "SECOND WIND AT NIGHT", "BODY CLOCK TRICK"], caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "WIDE AWAKE?!", PURP], [7, 0.2, "BEDTIME", BLUE], [11, 0.2, "COUNTDOWN READY", GREEN]],
 shots=[
 dict(b=0, set="bedroom", actors=[A("brain", "brain", y=1000, s=320, mood="shock", pose="shrug")], props=[P("hooktext", x=540, y=540, at=0.05, lines=["TIRED ALL DAY,", "WIDE AWAKE AT 10PM?"], size=84)]),
 dict(b=1, set="bedroom", actors=[A("clock", "clock", y=1000, s=300, mood="smug", pose="point")]),
 dict(b=2, set="studio", actors=[A("brain", "brain", x=780, y=1080, s=190, mood="sleepy", look=[380, 900])], props=[P("bucket", x=380, y=900, at="like sand", **{"from": .1, "to": .8}, dur=3)], label=L("SLEEP PRESSURE BUILDS", "sleep pressure", y=1390)),
 dict(b=3, set="brainlab", actors=[A("clock", "clock", y=980, s=290, mood="proud", pose="hips")], props=[P("glowspot", x=540, y=980, at="tiny group of cells")], label=L("BODY CLOCK: WAKE-UP SIGNAL", "wake up signal", y=1360)),
 dict(b=4, set="bedroom", punch=[["forbidden zone", .07]], actors=[A("clock", "clock", y=980, s=290, mood="smug", pose="cheer")], props=[P("sparkles", x=540, y=950, at="strongest")], label=L("THE 'FORBIDDEN ZONE' FOR SLEEP", "forbidden zone", y=1360, size=46)),
 dict(b=5, set="bedroom", actors=[A("brain", "brain", y=1000, s=320, mood="proud", pose="cheer", fx="hop")]),
 dict(b=6, set="bedroom", actors=[A("brain", "brain", x=360, y=1020, s=220, mood="happy", look=[780, 1000]), A("clock", "clock", x=780, y=1000, s=210, mood="smug", look=[360, 1020])], label=L("THE SECOND WIND", "second wind", y=1380)),
 dict(b=7, set="bedroom", actors=[A("clock", "clock", y=1000, s=300, mood="sleepy", pose="wave")]),
 dict(b=8, set="studio", actors=[A("brain", "brain", x=780, y=1080, s=190, mood="sleepy", look=[380, 900])], props=[P("bucket", x=380, y=900, at=0, **{"from": .8, "to": .98}, dur=2), P("zzz", x=760, y=920, at="take over")], label=L("SLEEP PRESSURE WINS", "take over", y=1390)),
 dict(b=9, set="night", actors=[A("brain", "brain", y=1060, s=260, mood="sleepy")], props=[P("firework", x=300, y=480, at=0.3, color=(1, .8, .3)), P("zzz", x=620, y=900, at="crash")], label=L("THE POST-MIDNIGHT CRASH", "crash", y=1390)),
 dict(b=10, set="night", actors=[A("brain", "brain", y=1040, s=280, mood="happy", pose="thumbs")], props=[P("firework", x=780, y=480, at=0.2, color=(.4, .9, 1))]),
] + end_shots(11, "brain", "night", "brain"))

# ---------------------------------------------------------------- 56 21-day myth
B["56_NEWYEAR_21_day_myth"] = dict(cover=["DOES A HABIT", "TAKE 21 DAYS?", "THE REAL NUMBER"],
 caption_subs=[["twenty one day", "21-day"], ["twenty one days", "21 days"], ["sixty six", "66"], ["eighteen days", "18 days"], ["two hundred and fifty four", "254"], ["day twenty two", "day 22"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "NEW YEAR MODE", PURP], [5, 0.2, "REAL SCIENCE", BLUE], [11, 0.2, "HABIT LOADING", GREEN]],
 shots=[
 dict(b=0, set="studio", actors=[A("brain", "brain", x=760, y=1120, s=200, mood="proud", pose="cheer", look=[420, 760])], props=[P("bigtext", x=420, y=780, at=0.05, text="21 DAYS?", size=150, color=ORANGE)]),
 dict(b=1, set="studio", trans="cut", punch=[["myth", .08]], actors=[A("brain", "brain", x=760, y=1120, s=200, mood="shock", enter=False, look=[420, 760])], props=[P("bigtext", x=420, y=780, at=0, text="21 DAYS?", size=150, color=ORANGE, strike_at="myth")]),
 dict(b=2, set="studio", actors=[A("cal", "calendar", y=880, s=290, label="1960")], label=L("A 1960 SELF-HELP BOOK", "self help book", y=1360)),
 dict(b=3, set="studio", actors=[A("brain", "brain", y=940, s=300, mood="smug", pose="point")], label=L("GETTING USED TO ≠ HABIT", "getting used to", y=1360)),
 dict(b=4, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="confused", pose="shrug")]),
 dict(b=5, set="studio", punch=[["sixty six", .06]], actors=[A("brain", "brain", x=820, y=1130, s=170, mood="shock", look=[430, 760])], props=[P("counter", x=430, y=800, at="sixty six", **{"from": 21, "to": 66}, fmt="{:.0f} DAYS", size=150, sub="on average", color=(.3, .75, 1))], label=L("UCL STUDY", "University College London", y=1380)),
 dict(b=6, set="studio", actors=[A("brain", "brain", x=540, y=1150, s=170, mood="worried", look=[540, 800])], props=[P("range", y=820, at="varied", ticks=[["18", .0], ["66", .2], ["254", 1.0]])], label=L("DEPENDS ON YOU + THE HABIT", "depending", y=1400)),
 dict(b=7, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="shock", fx="shiver", pose="shrug")]),
 dict(b=8, set="body", actors=[A("brain", "brain", y=960, s=310, mood="happy", pose="thumbs")], props=[P("sparkles", x=540, y=940, at="didn't really set")], label=L("MISSED A DAY? KEEP GOING", "Missing one day", y=1360)),
 dict(b=9, set="mouth", actors=[A("tooth", "tooth", y=930, s=320, mood="proud", pose="point")], props=[P("sparkles", x=540, y=880)], label=L("SAME TIME, SAME PLACE", "same time", y=1360)),
 dict(b=10, set="brainlab", actors=[A("brain", "brain", y=960, s=330, mood="proud", pose="hips")]),
] + end_shots(11, "brain", "studio", "brain"))

# ---------------------------------------------------------------- 57 cold dip
B["57_NEWYEAR_cold_dip"] = dict(cover=["WHAT COLD WATER", "DOES TO YOUR BODY", "FLOAT TO LIVE"], caption_subs=[["fifteen degrees", "15°C"], ["about twelve", "about 12°C"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "COLD SHOCK", BLUE], [6, 0.2, "PASSING", ORANGE], [9, 0.2, "CALMING DOWN", GREEN]],
 shots=[
 dict(b=0, set="sea", shake=[[0.05, 1.5]], actors=[A("lungs", "lungs", y=1000, s=320, mood="shock", fx="shiver", pose="shrug")], props=[P("hooktext", x=540, y=500, at=0.05, lines=["THE FIRST MINUTE", "IN COLD WATER"], size=92)]),
 dict(b=1, set="sea", actors=[A("lungs", "lungs", y=980, s=300, mood="worried", fx="shiver", pose="hug")], label=L("COLD WATER SHOCK", "cold water shock", y=1360)),
 dict(b=2, set="sea", punch=[["huge gasp", .07]], actors=[A("lungs", "lungs", y=980, s=320, mood="shock", fx="squeeze")], label=L("GASP + FAST BREATHING", "huge gasp", y=1360)),
 dict(b=3, set="sea", actors=[A("heart", "heart", y=960, s=300, mood="worried", fx="squeeze", pose="hug")], props=[P("vessel", x=540, y=900, at=0.1, behind=True)], label=L("HEART WORKS MUCH HARDER", "work much harder", y=1390)),
 dict(b=4, set="sea", actors=[A("lungs", "lungs", y=1000, s=330, mood="shock", fx="shiver", pose="cheer")]),
 dict(b=5, set="sea", actors=[A("lungs", "lungs", x=820, y=1100, s=170, mood="worried", look=[430, 780])], props=[P("counter", x=430, y=800, at="fifteen degrees", **{"from": 25, "to": 15}, fmt="< {:.0f}°C", size=150, sub="counts as cold", color=BLUE)], label=L("UK SEAS: ABOUT 12°C", "UK seas", y=1380)),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", y=960, s=320, mood="chill", pose="hips")]),
 dict(b=7, set="studio", actors=[A("lungs", "lungs", x=780, y=1100, s=180, mood="worried", look=[420, 800])], props=[P("counter", x=420, y=800, at=0.2, dur=2.2, **{"from": 0, "to": 1}, fmt="~{:.0f} MIN", size=140, sub="worst part passes", color=GREEN)]),
 dict(b=8, set="sea", punch=[["float to live", .08]], actors=[A("you", "blob", y=980, s=280, color=(.98, .75, .45), mood="chill", pose="cheer", fx="float")], label=L("FLOAT TO LIVE", "float to live", y=1360, color=GOLD)),
 dict(b=9, set="sea", actors=[A("lungs", "lungs", y=980, s=320, mood="chill", fx="float", pose="thumbs")]),
 dict(b=10, set="sea", actors=[A("you", "blob", y=980, s=280, color=(.98, .75, .45), mood="happy", pose="wave")], label=L("THEN SWIM OR CALL FOR HELP", "swim to safety", y=1360)),
] + end_shots(11, "lungs", "sea", "lungs"))

# ---------------------------------------------------------------- 64 ears ringing
B["64_ears_ringing"] = dict(cover=["WHY YOUR EARS RING", "AFTER A LOUD NIGHT", "HAIR CELL STRESS"], caption_subs=[["beeeep", "BEEEEP"], ["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "RINGING", RED], [6, 0.2, "HEARING HANGOVER", ORANGE], [10, 0.2, "VOLUME DOWN", GREEN]],
 shots=[
 dict(b=0, set="bedroom", actors=[A("ear", "ear", y=1080, s=300, mood="worried", pose="shrug", fx="shiver")], props=[P("rings", x=180, y=1000, color=(1, .4, .4)), P("hooktext", x=540, y=540, at=0.05, lines=["PARTY'S OVER.", "WHY THE RINGING?"], size=90)]),
 dict(b=1, set="bedroom", actors=[A("ear", "ear", y=1000, s=300, mood="sleepy", pose="hips")]),
 dict(b=2, set="body", actors=[], props=[P("cochlea", x=540, y=720, at=0.1)], label=L("SNAIL-SHAPED TUBE", "snail shell", y=1390)),
 dict(b=3, set="night", actors=[], props=[P("cochlea", x=540, y=720, at=0, loud=1, tired_at_rel=3.0), P("firework", x=200, y=420, at=0.5, color=(1, .4, .5))], label=L("LOUD = HAIR CELLS SHAKEN", "bend and shake", y=1390)),
 dict(b=4, set="body", actors=[A("ear", "ear", y=1000, s=320, mood="sleepy", pose="hug")]),
 dict(b=5, set="bedroom", actors=[A("ear", "ear", y=1000, s=290, mood="worried")], props=[P("rings", x=200, y=1000, at=0.3, color=(1, .9, .4))], label=L("FIRING = RING, BUZZ, HISS", "ring, a buzz", y=1380)),
 dict(b=6, set="body", actors=[A("ear", "ear", y=1000, s=300, mood="worried", pose="shrug")], label=L("FADING ≠ NO DAMAGE", "doesn't always", y=1380)),
 dict(b=7, set="studio", punch=[["don't grow back", .08]], actors=[A("ear", "ear", x=540, y=1120, s=190, mood="shock", look=[540, 760])], props=[P("bigtext", x=540, y=760, at="don't grow back", text="NO REGROWTH", size=100, color=RED)], label=L("DAMAGE CAN BE PERMANENT", "for good", y=1390)),
 dict(b=8, set="bedroom", actors=[A("ear", "ear", y=1000, s=320, mood="shock", pose="shrug")]),
 dict(b=9, set="studio", actors=[A("ear", "ear", y=980, s=300, mood="proud", pose="thumbs")], label=L("EARPLUGS + LOWER VOLUME", "earplugs", y=1360)),
 dict(b=10, set="brainlab", actors=[A("brain", "brain", y=960, s=320, mood="chill", pose="point")]),
] + end_shots(11, "ear", "body", "ear"))

if __name__ == "__main__":
    for vid, b in B.items():
        tot = json.load(open(f"vo_{vid}.json"))["total"]
        b.update(name=vid, vo=f"vo_{vid}.json", tail=round(max(2.0, 62.3 - tot), 2))
        json.dump(b, open(f"board6_{vid}.json", "w"), indent=1)
    print("written", len(B))
