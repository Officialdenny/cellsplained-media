import json
A = lambda id, kind, **kw: dict(id=id, kind=kind, **kw)
P = lambda type, **kw: dict(type=type, **kw)
L = lambda text, at=None, **kw: dict(text=text, at=at, **kw)
BLUE = (.25, .55, .95); RED = (.95, .35, .30); GREEN = (.2, .72, .45); GOLD = (1.0, .78, .2); PURP = (.55, .4, .9); ORANGE = (1, .55, .2)
YEL = (1.0, .84, .2)
SUBS = [["sell splained", "Cellsplained"]]
B = {}
def end_shots(b, main, set_, kind, extra=None, color=None):
    a = A(main, kind, y=950, s=330, mood="happy", poses=[["sell splained", "cheer"]])
    if color: a["color"] = color
    return [dict(b=b, set=set_, punch=[["sell splained", .08]], actors=[a] + (extra or []),
                 props=[P("sparkles", x=540, y=900, at="sell splained")], label=L("AND THAT'S... CELLSPLAINED!", "sell splained", y=1340, color=GOLD))]
def hook(lines, size=88, y=500): return P("hooktext", x=540, y=y, at=0.05, lines=lines, size=size)
LBL = 1370
MEM = (.72, .62, 1.0)

# ---------------------------------------------------------------- 65 doorway
B["65_doorway_forget"] = dict(cover=["WHY YOU FORGET", "WHY YOU WALKED IN", "BLAME THE DOOR"], caption_subs=SUBS,
 status=[[0, 0.05, "MIND BLANK", PURP], [4, 0.2, "NEW SCENE LOADED", BLUE], [9, 0.2, "MEMORY FOUND", GREEN]],
 shots=[
 dict(b=0, set="studio", actors=[A("brain", "brain", x=700, y=1080, s=250, mood="confused", pose="think")], props=[P("door", x=300, y=1000, at=0.0), hook(["WHY DID I COME", "IN HERE AGAIN?"])]),
 dict(b=1, set="studio", actors=[A("brain", "brain", y=1000, s=300, mood="confused", pose="shrug")], label=L("IT'S NOT JUST YOU", "not just you", y=LBL)),
 dict(b=2, set="studio", actors=[A("brain", "brain", x=760, y=1100, s=200, mood="shock", look=[330, 900])], props=[P("door", x=330, y=950, at="through a doorway")], label=L("DOORWAY = MORE FORGETTING", "doorway", y=LBL)),
 dict(b=3, set="brainlab", actors=[A("memory", "blob", y=1000, s=280, color=MEM, mood="angry", pose="point")]),
 dict(b=4, set="brainlab", actors=[A("brain", "brain", x=760, y=1100, s=190, mood="happy", look=[360, 860])], props=[P("files", x=330, y=880, at="short scenes")], label=L("LIFE SAVED IN 'SCENES'", "short scenes", y=LBL)),
 dict(b=5, set="studio", punch=[["filed with it", .06]], actors=[A("brain", "brain", x=780, y=1120, s=180, mood="sleepy", look=[330, 900])], props=[P("door", x=330, y=950, at=0)], label=L("DOOR = 'SCENE OVER'", "one scene has ended", y=LBL)),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="confused", pose="think")]),
 dict(b=7, set="studio", actors=[A("brain", "brain", x=700, y=1080, s=230, mood="happy", pose="point", look=[300, 900])], props=[P("door", x=300, y=1000, at=0, swing=False)], label=L("STILL THERE · HARDER TO REACH", "still in there", y=LBL, size=46)),
 dict(b=8, set="brainlab", actors=[A("memory", "blob", y=1000, s=300, color=MEM, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=950, at=0.1)]),
 dict(b=9, set="studio", actors=[A("brain", "brain", y=1000, s=290, mood="proud", pose="thumbs")], label=L("SAY IT OUT LOUD", "out loud", y=LBL)),
 dict(b=10, set="studio", actors=[A("brain", "brain", x=700, y=1080, s=240, mood="happy", pose="point")], props=[P("door", x=300, y=1000, at=0)]),
] + end_shots(11, "brain", "brainlab", "brain"))

# ---------------------------------------------------------------- 66 music chills
B["66_music_chills"] = dict(cover=["WHY MUSIC GIVES", "YOU CHILLS", "BRAIN REWARD"], caption_subs=SUBS + [["frisson", "frisson"]],
 status=[[0, 0.05, "TINGLING", PURP], [4, 0.2, "DOPAMINE RELEASED", GOLD], [11, 0.2, "VIBING", GREEN]],
 shots=[
 dict(b=0, set="night", actors=[A("skin", "skin", y=1130, s=260, mood="shock", pose="cheer", fx="shiver")], props=[P("notes", x=540, y=960, color=(.75, .6, 1)), hook(["THAT SONG JUST", "GAVE YOU CHILLS?"])]),
 dict(b=1, set="night", actors=[A("skin", "skin", y=1000, s=300, mood="happy", pose="hug", fx="shiver")], props=[P("notes", x=540, y=850, color=(.75, .6, 1))], label=L("FRISSON = MUSIC CHILLS", "frisson", y=LBL)),
 dict(b=2, set="studio", actors=[A("brain", "brain", y=1050, s=260, mood="shock")], props=[P("notes", x=540, y=800, color=PURP)], label=L("KEY CHANGE · CHOIR · LOUDER", "key change", y=LBL, size=48)),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="proud", pose="hips")]),
 dict(b=4, set="brainlab", punch=[["dopamine", .07]], actors=[A("brain", "brain", y=1000, s=300, mood="happy", pose="cheer")], props=[P("glowspot", x=540, y=980, at="dopamine"), P("sparkles", x=540, y=900, at="reward")], label=L("DOPAMINE = REWARD", "dopamine", y=LBL)),
 dict(b=5, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="shock", pose="think")], label=L("IT KNOWS IT'S COMING", "it's coming", y=LBL)),
 dict(b=6, set="body", actors=[A("skin", "skin", y=1000, s=300, mood="shock", pose="shrug", fx="shiver")]),
 dict(b=7, set="cold", actors=[A("skin", "skin", y=1000, s=280, mood="happy", fx="shiver", pose="hug")], props=[P("snow")], label=L("SAME AS COLD GOOSEBUMPS", "goosebump reflex", y=LBL)),
 dict(b=8, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="smug", pose="thumbs")], props=[P("notes", x=540, y=800, color=GOLD)]),
 dict(b=9, set="studio", actors=[A("brain", "brain", x=760, y=1100, s=180, mood="confused", look=[400, 800])], props=[P("bigtext", x=400, y=800, at="half to two thirds", text="1/2 – 2/3", size=120, color=PURP)], label=L("NOT EVERYONE GETS THEM", "Not everyone", y=LBL)),
 dict(b=10, set="night", actors=[A("skin", "skin", y=1000, s=300, mood="proud", pose="cheer")], props=[P("notes", x=540, y=850, color=(.75, .6, 1))]),
] + end_shots(11, "skin", "night", "skin"))

# ---------------------------------------------------------------- 67 eyes water
B["67_eyes_water_cold"] = dict(cover=["WHY YOUR EYES", "WATER IN THE COLD", "NOT SAD. PROTECTING"], caption_subs=SUBS,
 status=[[0, 0.05, "WATERING", BLUE], [4, 0.2, "TEARS ON", BLUE], [10, 0.2, "PROTECTED", GREEN]],
 shots=[
 dict(b=0, set="cold", actors=[A("drop", "drop", y=1060, s=290, mood="worried", pose="shrug", fx="shiver")], props=[P("wind", y=950), P("snow"), hook(["CRYING IN THE", "COLD? NOT SAD."], size=90)]),
 dict(b=1, set="cold", actors=[A("eye", "eye", y=1000, s=300, mood="worried", pose="hug")], props=[P("wind", y=950)], label=L("IT'S PROTECTION", "protect themselves", y=LBL)),
 dict(b=2, set="body", actors=[A("eye", "eye", y=1000, s=300, mood="happy", pose="point")], label=L("A THIN LAYER OF TEARS", "thin layer", y=LBL)),
 dict(b=3, set="cold", actors=[A("eye", "eye", y=1000, s=290, mood="angry", fx="squeeze")], props=[P("wind", y=950)], label=L("COLD WIND DRIES IT OUT", "dries that layer", y=LBL)),
 dict(b=4, set="cold", shake=[[0.0, 0.8]], actors=[A("drop", "drop", y=1000, s=300, mood="shock", pose="cheer", fx="jump", jump_at=0.1)]),
 dict(b=5, set="body", actors=[A("eye", "eye", y=980, s=290, mood="happy")], props=[P("tears", x=540, y=930, at=0.4, s=290)], label=L("REFLEX TEARS", "reflex tears", y=LBL)),
 dict(b=6, set="body", actors=[A("eye", "eye", y=1000, s=300, mood="worried", pose="shrug")], label=L("DRAINS IN THE CORNER", "tiny holes", y=LBL)),
 dict(b=7, set="cold", actors=[A("eye", "eye", y=980, s=290, mood="shock")], props=[P("tears", x=540, y=930, at=0.1, s=290, heavy=True)], label=L("TOO MANY = SPILL OVER", "spill over", y=LBL)),
 dict(b=8, set="cold", actors=[A("nose", "nose", y=1000, s=310, mood="angry", pose="point")]),
 dict(b=9, set="body", actors=[A("eye", "eye", x=330, y=1000, s=200, mood="happy", look=[780, 1000]), A("nose", "nose", x=780, y=1000, s=200, mood="worried", look=[330, 1000])], props=[P("signal", x=400, y=980, x2=720, y2=980, at="drains lead", color=(.45, .78, 1))], label=L("EYE DRAINS INTO NOSE", "lead into your nose", y=LBL)),
 dict(b=10, set="cold", actors=[A("drop", "drop", y=1000, s=300, mood="smug", pose="hips")]),
] + end_shots(11, "eye", "cold", "eye"))

# ---------------------------------------------------------------- 68 carrot myth
B["68_carrot_myth"] = dict(cover=["CAN CARROTS", "HELP YOU SEE IN THE DARK?", "A WAR STORY"], caption_subs=SUBS + [["World War Two", "World War Two"]],
 status=[[0, 0.05, "MYTH CHECK", ORANGE], [7, 0.2, "1940s FILE", PURP], [11, 0.2, "MYTH BUSTED", GREEN]],
 shots=[
 dict(b=0, set="night", actors=[A("carrot", "carrot", y=1130, s=260, mood="smug", pose="hips")], props=[hook(["CARROTS = NIGHT", "VISION? NOT QUITE"], size=86)]),
 dict(b=1, set="studio", actors=[A("carrot", "carrot", x=360, y=1050, s=220, mood="smug", look=[780, 1000]), A("eye", "eye", x=780, y=1050, s=200, mood="confused", look=[360, 1050])], label=L("HALF TRUE · HALF WAR STORY", "half true", y=LBL, size=48)),
 dict(b=2, set="studio", actors=[A("carrot", "carrot", y=1000, s=280, mood="proud", pose="point")], label=L("CARROTS = VITAMIN A", "vitamin A", y=LBL)),
 dict(b=3, set="night", actors=[A("eye", "eye", y=1000, s=300, mood="happy", pose="cheer")]),
 dict(b=4, set="night", actors=[A("eye", "eye", y=1000, s=280, mood="worried", pose="shrug")], label=L("TOO LITTLE = POOR NIGHT SIGHT", "don't get enough", y=LBL, size=46)),
 dict(b=5, set="studio", punch=[["won't give you", .06]], actors=[A("eye", "eye", y=1000, s=290, mood="smug", pose="hips")], label=L("EXTRA ≠ SUPER VISION", "super night vision", y=LBL)),
 dict(b=6, set="studio", actors=[A("carrot", "carrot", y=1000, s=300, mood="angry", pose="hips")]),
 dict(b=7, set="night", actors=[], props=[P("plane", y=700, at=0)], label=L("WW2: SECRET RADAR", "radar", y=LBL)),
 dict(b=8, set="night", actors=[A("carrot", "carrot", x=540, y=1100, s=220, mood="smug", pose="thumbs")], props=[P("plane", y=600, at=0, radar=False)], label=L("CREDIT IT TO CARROTS!", "credited to carrots", y=LBL)),
 dict(b=9, set="studio", actors=[A("carrot", "carrot", x=780, y=1100, s=180, mood="confused", look=[400, 800])], props=[P("bigtext", x=400, y=780, at="eighty years", text="80+ YEARS", size=120, color=ORANGE)], label=L("HISTORIANS STILL DEBATE IT", "Historians", y=LBL)),
 dict(b=10, set="studio", actors=[A("eye", "eye", y=1000, s=300, mood="shock", pose="shrug")]),
] + end_shots(11, "carrot", "studio", "carrot"))

# ---------------------------------------------------------------- 69 hangry
B["69_hangry"] = dict(cover=["WHY HUNGER MAKES", "YOU ANGRY", "HANGRY IS REAL"], caption_subs=SUBS,
 status=[[0, 0.05, "HANGRY", RED], [2, 0.2, "FUEL LOW", ORANGE], [10, 0.2, "SNACK = CALM", GREEN]],
 shots=[
 dict(b=0, set="studio", shake=[[0.05, 0.6]], actors=[A("stomach", "stomach", y=1060, s=300, mood="angry", pose="hips")], props=[hook(["HUNGRY + ANGRY", "= HANGRY"], size=92)]),
 dict(b=1, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="angry", pose="point")], label=L("HANGRY IS REAL", "Hangry is real", y=LBL)),
 dict(b=2, set="brainlab", actors=[A("brain", "brain", x=780, y=1100, s=190, mood="sleepy", look=[380, 900])], props=[P("bucket", x=380, y=900, at=0.2, **{"from": .85, "to": .25}, dur=3, text="BLOOD SUGAR")], label=L("BRAIN RUNS ON SUGAR", "runs mostly on sugar", y=LBL)),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="worried", pose="shrug")]),
 dict(b=4, set="body", actors=[A("brain", "brain", y=1000, s=280, mood="shock", fx="squeeze")], props=[P("alarms", x=540, y=700, at="stress hormones")], label=L("STRESS HORMONES RELEASED", "stress hormones", y=LBL)),
 dict(b=5, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="angry", pose="hips", fx="shiver")], label=L("READY FOR A FIGHT", "ready for a fight", y=LBL)),
 dict(b=6, set="studio", actors=[A("stomach", "stomach", y=1000, s=320, mood="angry", pose="point")]),
 dict(b=7, set="studio", actors=[A("stomach", "stomach", x=330, y=1050, s=200, mood="angry", look=[780, 1050]), A("blob", "blob", x=780, y=1050, s=180, mood="worried", look=[330, 1050])], label=L("JUDGING OTHERS HARSHLY", "harshly", y=LBL)),
 dict(b=8, set="studio", actors=[A("stomach", "stomach", y=1000, s=290, mood="sleepy", pose="shrug")], label=L("NOTICING IT HELPS", "noticed", y=LBL)),
 dict(b=9, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="happy", pose="think")]),
 dict(b=10, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="happy", pose="cheer")], props=[P("plate", x=540, y=1250, n=3)], label=L("+ A SNACK", "snack", y=1400)),
] + end_shots(11, "stomach", "studio", "stomach"))

# ---------------------------------------------------------------- 70 dreams
B["70_forget_dreams"] = dict(cover=["WHY YOU FORGET", "YOUR DREAMS", "THE SAVE BUTTON'S OFF"], caption_subs=SUBS + [["R E M", "REM"]],
 status=[[0, 0.05, "DREAM FADING", PURP], [2, 0.2, "REM SLEEP", BLUE], [10, 0.2, "DREAM SAVED", GREEN]],
 shots=[
 dict(b=0, set="bedroom", actors=[A("brain", "brain", y=1150, s=250, mood="sleepy", pose="think")], props=[P("dreamcloud", x=540, y=800, at=0.05, fade_at_rel=1.5), hook(["WHY DO DREAMS", "VANISH SO FAST?"], size=86, y=470)]),
 dict(b=1, set="bedroom", actors=[A("brain", "brain", y=1050, s=280, mood="confused", pose="shrug")], props=[P("zzz", x=760, y=820)], label=L("MOST PEOPLE DREAM NIGHTLY", "every night", y=LBL)),
 dict(b=2, set="bedroom", actors=[A("brain", "brain", x=540, y=1100, s=240, mood="sleepy")], props=[P("dreamcloud", x=540, y=680, at=0.2)], label=L("REM SLEEP: SAVING TURNED DOWN", "turned way down", y=LBL, size=44)),
 dict(b=3, set="brainlab", actors=[A("memory", "blob", y=1000, s=280, color=MEM, mood="sleepy", pose="shrug")]),
 dict(b=4, set="brainlab", actors=[A("brain", "brain", x=780, y=1100, s=190, mood="sleepy", look=[380, 900])], props=[P("bucket", x=380, y=900, at=0.2, **{"from": .8, "to": .1}, dur=2.5, text="NORADRENALINE")], label=L("MEMORY CHEMICAL DROPS", "drops very low", y=LBL)),
 dict(b=5, set="bedroom", actors=[A("brain", "brain", y=1100, s=240, mood="sleepy")], props=[P("dreamcloud", x=540, y=680, at=0, fade_at_rel=0.8)], label=L("LIVED IT. NOT SAVED.", "barely writes it down", y=LBL)),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="confused", pose="think")]),
 dict(b=7, set="bedroom", shake=[[0.2, 0.6]], actors=[A("clock", "clock", y=1050, s=260, mood="shock", fx="shiver")], label=L("WAKE MID-DREAM = REMEMBER", "right after a dream", y=LBL, size=46)),
 dict(b=8, set="bedroom", actors=[A("brain", "brain", y=1100, s=240, mood="worried")], props=[P("dreamcloud", x=540, y=680, at=0, fade_at_rel=0.5)], label=L("GONE IN MINUTES", "within minutes", y=LBL)),
 dict(b=9, set="brainlab", actors=[A("memory", "blob", y=1000, s=300, color=MEM, mood="shock", pose="point")]),
 dict(b=10, set="bedroom", actors=[A("brain", "brain", y=1050, s=280, mood="proud", pose="thumbs")], label=L("DREAM DIARY BY YOUR BED", "notebook", y=LBL)),
] + end_shots(11, "brain", "bedroom", "brain"))

# ---------------------------------------------------------------- 71 tip of tongue
B["71_tip_of_tongue"] = dict(cover=["WHY A WORD GETS", "STUCK ON YOUR TONGUE", "THE LINK SLIPS"], caption_subs=SUBS,
 status=[[0, 0.05, "SEARCHING...", PURP], [4, 0.2, "LINK FAILED", RED], [10, 0.2, "WORD FOUND", GREEN]],
 shots=[
 dict(b=0, set="studio", actors=[A("brain", "brain", y=1080, s=280, mood="angry", pose="think")], props=[P("bigtext", x=540, y=730, at=0.3, text="S _ _ _ _ _", size=110, color=PURP), hook(["IT'S ON THE TIP", "OF MY TONGUE!"])]),
 dict(b=1, set="mouth", actors=[A("tongue", "tongue", y=1000, s=300, mood="confused", pose="shrug")]),
 dict(b=2, set="studio", actors=[A("brain", "brain", y=1000, s=300, mood="worried", pose="shrug")], label=L("'TIP OF THE TONGUE' MOMENT", "tip of the tongue moment", y=LBL, size=48)),
 dict(b=3, set="studio", actors=[A("brain", "brain", x=780, y=1100, s=180, mood="happy", look=[400, 800])], props=[P("bigtext", x=400, y=800, at="one a week", text="~1 A WEEK", size=120, color=BLUE)], label=L("MORE COMMON WITH AGE", "older", y=LBL)),
 dict(b=4, set="brainlab", actors=[A("brain", "brain", x=780, y=1100, s=180, mood="proud", look=[360, 860])], props=[P("files", x=330, y=860, at="one place")], label=L("MEANING ≠ SOUND", "how it sounds", y=LBL)),
 dict(b=5, set="brainlab", punch=[["failed", .06]], actors=[A("brain", "brain", x=760, y=1080, s=200, mood="worried", look=[340, 900])], props=[P("signal", x=300, y=900, x2=700, y2=900, at="link to the sound", color=RED)], label=L("MEANING: YES · SOUND: NO", "link to the sound", y=LBL)),
 dict(b=6, set="studio", actors=[A("brain", "brain", y=1000, s=300, mood="angry", pose="hips")]),
 dict(b=7, set="studio", actors=[A("brain", "brain", x=780, y=1100, s=180, mood="confused", look=[400, 800])], props=[P("bigtext", x=400, y=800, at="first letter", text="S...?", size=150, color=PURP)], label=L("PART OF THE SOUND GETS THROUGH", "first letter", y=LBL, size=44)),
 dict(b=8, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="angry", fx="squeeze")], label=L("TRYING HARDER = STUCK", "worse", y=LBL)),
 dict(b=9, set="studio", actors=[A("brain", "brain", y=1000, s=300, mood="chill", pose="thumbs")], label=L("STOP. DO SOMETHING ELSE", "stop trying", y=LBL)),
 dict(b=10, set="studio", punch=[["Sebastian", .07]], actors=[A("brain", "brain", y=1000, s=310, mood="proud", pose="cheer", fx="jump", jump_at=0.1)], props=[P("sparkles", x=540, y=900, at=0.1)]),
] + end_shots(11, "brain", "studio", "brain"))

# ---------------------------------------------------------------- 72 smelly feet
B["72_smelly_feet"] = dict(cover=["WHY FEET", "SMELL", "IT'S THE BACTERIA"], caption_subs=SUBS + [["a hundred and twenty five thousand", "125,000"]],
 status=[[0, 0.05, "SMELLY", ORANGE], [4, 0.2, "BACTERIA FEEDING", RED], [9, 0.2, "FRESHENING UP", GREEN]],
 shots=[
 dict(b=0, set="studio", actors=[A("nose", "nose", x=330, y=1060, s=230, mood="angry", pose="point", look=[780, 1060]), A("foot", "foot", x=780, y=1080, s=230, mood="worried", look=[330, 1060])], props=[P("heatwaves", x=780, y=780, at=0.1, color=(.6, .8, .3)), hook(["WHY DO FEET", "SMELL SO BAD?"], size=92)]),
 dict(b=1, set="studio", actors=[A("foot", "foot", y=1000, s=300, mood="angry", pose="shrug")]),
 dict(b=2, set="body", actors=[A("foot", "foot", x=780, y=1080, s=200, mood="confused", look=[360, 900])], props=[P("germs", x=360, y=900, at=0.3)], label=L("IT'S THE BACTERIA", "bacteria", y=LBL)),
 dict(b=3, set="body", actors=[A("foot", "foot", x=780, y=1100, s=180, mood="shock", look=[400, 800])], props=[P("counter", x=400, y=800, at=0.4, dur=2.2, **{"from": 0, "to": 125000}, fmt="{:,.0f}", size=120, sub="sweat glands per foot", color=BLUE)]),
 dict(b=4, set="body", actors=[], props=[P("germs", x=540, y=880, at=0, n=9)], label=L("BACTERIA EAT SWEAT", "feed on sweat", y=LBL)),
 dict(b=5, set="body", actors=[A("foot", "foot", x=780, y=1100, s=190, mood="worried", look=[380, 860])], props=[P("germs", x=380, y=880, at=0), P("heatwaves", x=380, y=640, at="smelly gases", color=(.6, .8, .3))], label=L("SMELLY GASES (CHEESY!)", "cheesy smell", y=LBL)),
 dict(b=6, set="studio", actors=[A("foot", "foot", y=1000, s=300, mood="smug", pose="hips")]),
 dict(b=7, set="studio", actors=[A("nose", "nose", y=1000, s=300, mood="angry", pose="point")]),
 dict(b=8, set="cold", actors=[A("foot", "foot", y=1050, s=270, mood="sleepy")], props=[P("heatwaves", x=540, y=760, at=0.4, color=(.6, .8, .3))], label=L("BOOTS TRAP WARM SWEAT", "trap warmth", y=LBL)),
 dict(b=9, set="studio", actors=[A("foot", "foot", y=1000, s=280, mood="happy", pose="thumbs")], props=[P("sparkles", x=540, y=950, at="Change your socks")], label=L("DRY · FRESH SOCKS · REST SHOES", "Wash and fully dry", y=LBL, size=46)),
 dict(b=10, set="studio", actors=[A("foot", "foot", y=1000, s=300, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=950)]),
] + end_shots(11, "foot", "studio", "foot"))

# ---------------------------------------------------------------- 73 butterflies
B["73_butterflies"] = dict(cover=["WHY YOU GET", "BUTTERFLIES", "BRAIN TALKS TO GUT"], caption_subs=SUBS,
 status=[[0, 0.05, "NERVOUS", PURP], [2, 0.2, "FIGHT OR FLIGHT", RED], [10, 0.2, "CALMING DOWN", GREEN]],
 shots=[
 dict(b=0, set="body", actors=[A("stomach", "stomach", y=1060, s=290, mood="worried", pose="hug", fx="shiver")], props=[P("sparkles", x=540, y=950), hook(["BUTTERFLIES IN", "YOUR STOMACH?"], size=92)]),
 dict(b=1, set="body", actors=[A("stomach", "stomach", x=760, y=1080, s=210, mood="worried", look=[360, 860]), A("brain", "brain", x=340, y=860, s=170, mood="happy", look=[760, 1080])], props=[P("signal", x=400, y=880, x2=700, y2=1040, at="brain talking", color=YEL)], label=L("BRAIN TALKS TO GUT", "brain talking", y=LBL)),
 dict(b=2, set="brainlab", actors=[A("brain", "brain", y=1000, s=290, mood="shock")], props=[P("alarms", x=540, y=700, at="fight or flight")], label=L("FIGHT OR FLIGHT MODE", "fight or flight", y=LBL)),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="proud", pose="point")]),
 dict(b=4, set="body", actors=[A("heart", "heart", x=360, y=1050, s=200, mood="shock", fx="squeeze"), A("lungs", "lungs", x=780, y=1050, s=190, mood="shock")], props=[P("arrows", x=540, y=600, color=RED)], label=L("BLOOD TO MUSCLES, HEART, LUNGS", "muscles, heart and lungs", y=LBL, size=44)),
 dict(b=5, set="body", actors=[A("stomach", "stomach", y=1000, s=290, mood="sleepy")], label=L("LESS BLOOD TO YOUR GUT", "away from your stomach", y=LBL)),
 dict(b=6, set="body", actors=[A("stomach", "stomach", y=1000, s=310, mood="angry", pose="hips")]),
 dict(b=7, set="body", actors=[A("stomach", "stomach", x=760, y=1080, s=200, mood="worried", look=[360, 860]), A("brain", "brain", x=340, y=860, s=170, mood="worried")], props=[P("signal", x=400, y=880, x2=700, y2=1040, at="network of nerves", color=YEL)], label=L("MILLIONS OF GUT NERVES", "millions", y=LBL)),
 dict(b=8, set="body", actors=[A("stomach", "stomach", y=1000, s=300, mood="worried", fx="squeeze")], props=[P("sparkles", x=540, y=950, at="fluttery")], label=L("THE 'FLUTTERY' FEELING", "fluttery", y=LBL)),
 dict(b=9, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="happy", pose="thumbs")]),
 dict(b=10, set="body", actors=[A("lungs", "lungs", y=1000, s=300, mood="chill", fx="float")], label=L("SLOW, DEEP BREATHS", "Slow, deep breaths", y=LBL)),
] + end_shots(11, "stomach", "body", "stomach"))

# ---------------------------------------------------------------- 74 dizzy
B["74_dizzy_spinning"] = dict(cover=["WHY YOU GET DIZZY", "AFTER SPINNING", "EAR FLUID"], caption_subs=SUBS,
 status=[[0, 0.05, "DIZZY", PURP], [5, 0.2, "FLUID SWIRLING", BLUE], [8, 0.2, "SETTLING", GREEN]],
 shots=[
 dict(b=0, set="studio", shake=[[0.05, 1.6]], actors=[A("ear", "ear", y=1080, s=280, mood="shock", pose="cheer", fx="shiver")], props=[P("rings", x=540, y=1000, color=PURP), hook(["WHY IS THE ROOM", "STILL SPINNING?"])]),
 dict(b=1, set="studio", actors=[A("ear", "ear", y=1000, s=300, mood="confused", pose="shrug")], label=L("IT'S IN YOUR EARS", "inside your ears", y=LBL)),
 dict(b=2, set="body", actors=[], props=[P("canals", x=540, y=850, at=0.1, spin=0.2)], label=L("3 FLUID LOOPS = BALANCE", "three tiny loops", y=LBL)),
 dict(b=3, set="body", actors=[], props=[P("canals", x=540, y=850, at=0, spin=1.0)], label=L("FLUID BENDS HAIR CELLS", "bends them", y=LBL)),
 dict(b=4, set="body", actors=[A("ear", "ear", y=1000, s=300, mood="proud", pose="point")]),
 dict(b=5, set="body", punch=[["suddenly stop", .07]], actors=[], props=[P("canals", x=540, y=850, at=0, spin=1.6)], label=L("STOP... FLUID KEEPS SWIRLING", "keeps swirling", y=LBL, size=46)),
 dict(b=6, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="confused", pose="shrug", fx="shiver")]),
 dict(b=7, set="studio", shake=[[0.1, 1.2]], actors=[A("brain", "brain", y=1000, s=280, mood="worried", fx="shiver")], label=L("EARS vs EYES = DIZZY", "mix up", y=LBL)),
 dict(b=8, set="body", actors=[], props=[P("canals", x=540, y=850, at=0, spin=0.1)], label=L("A FEW SECONDS TO SETTLE", "few seconds", y=LBL)),
 dict(b=9, set="studio", actors=[A("ear", "ear", y=1000, s=300, mood="confused", pose="think")]),
 dict(b=10, set="studio", actors=[A("ear", "ear", y=1000, s=280, mood="proud", pose="cheer")], props=[P("glowspot", x=540, y=700, at="spotting")], label=L("DANCERS: 'SPOTTING'", "spotting", y=LBL)),
] + end_shots(11, "ear", "studio", "ear"))

# ---------------------------------------------------------------- 75 Christmas Eve wait
B["75_XMAS-EVE_long_wait"] = dict(cover=["WHY CHRISTMAS EVE", "FEELS SO LONG", "CLOCK WATCHING"], caption_subs=SUBS,
 status=[[0, 0.05, "WAITING...", PURP], [4, 0.2, "CLOCK WATCHING", ORANGE], [9, 0.2, "KEEPING BUSY", GREEN]],
 shots=[
 dict(b=0, set="night", actors=[A("brain", "brain", y=1080, s=270, mood="happy", pose="cheer", fx="hop")], props=[P("snow"), hook(["WHY DOES CHRISTMAS", "EVE TAKE FOREVER?"], size=84)]),
 dict(b=1, set="night", actors=[A("clock", "clock", y=1000, s=300, mood="sleepy", pose="hips")], props=[P("snow")]),
 dict(b=2, set="studio", actors=[A("brain", "brain", y=1000, s=300, mood="confused", pose="shrug")], label=L("SAME DAY. DIFFERENT FEELING", "measuring time differently", y=LBL, size=46)),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", y=1000, s=300, mood="happy", pose="think")], label=L("NO PERFECT BRAIN CLOCK", "perfect clock", y=LBL)),
 dict(b=4, set="studio", actors=[A("brain", "brain", x=360, y=1050, s=200, mood="sleepy", look=[780, 1000]), A("clock", "clock", x=780, y=1000, s=200, mood="smug", look=[360, 1050])], label=L("WATCH TIME = TIME DRAGS", "slower it seems", y=LBL)),
 dict(b=5, set="studio", actors=[A("clock", "clock", y=1000, s=300, mood="smug", pose="point")]),
 dict(b=6, set="studio", actors=[A("brain", "brain", y=1000, s=290, mood="happy", pose="cheer")], props=[P("sparkles", x=540, y=950, at="fly by")], label=L("BUSY = TIME FLIES", "fly by", y=LBL)),
 dict(b=7, set="night", actors=[A("brain", "brain", y=1000, s=300, mood="shock", pose="shrug")], props=[P("snow")]),
 dict(b=8, set="night", actors=[A("brain", "brain", y=1050, s=270, mood="worried", fx="shiver")], props=[P("snow")], label=L("EXCITEMENT = MINUTES DRAG", "drag", y=LBL)),
 dict(b=9, set="studio", actors=[A("brain", "brain", y=1000, s=290, mood="proud", pose="thumbs")], label=L("GAME · FILM · HELP WITH DINNER", "Play a game", y=LBL, size=46)),
 dict(b=10, set="night", actors=[A("brain", "brain", y=1000, s=300, mood="happy", pose="think")], props=[P("snow")]),
] + end_shots(11, "brain", "night", "brain", extra=[]))

# ---------------------------------------------------------------- 76 Christmas Day roast
B["76_XMAS-DAY_roast_smell"] = dict(cover=["WHY ROAST DINNER", "SMELLS SO GOOD", "IT'S CHEMISTRY"], caption_subs=SUBS + [["a hundred and forty degrees Celsius", "140°C"], ["a hundred and forty degrees", "140°C"], ["a hundred degrees", "100°C"], ["Maillard", "Maillard"]],
 status=[[0, 0.05, "HUNGRY", ORANGE], [2, 0.2, "MAILLARD MODE", GOLD], [11, 0.2, "MERRY CHRISTMAS", GREEN]],
 shots=[
 dict(b=0, set="studio", actors=[A("nose", "nose", x=330, y=1060, s=230, mood="happy", look=[780, 1080]), A("potato", "potato", x=780, y=1100, s=200, mood="smug", pose="hips")], props=[P("heatwaves", x=780, y=820, at=0.1, color=GOLD), P("snow"), hook(["WHY DOES ROAST", "DINNER SMELL SO GOOD?"], size=80)]),
 dict(b=1, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="worried", pose="hug")]),
 dict(b=2, set="studio", punch=[["Maillard", .07]], actors=[A("potato", "potato", y=1000, s=300, mood="proud", pose="point")], label=L("THE MAILLARD REACTION", "Maillard", y=LBL)),
 dict(b=3, set="studio", actors=[A("potato", "potato", x=780, y=1100, s=180, mood="shock", look=[400, 800])], props=[P("counter", x=400, y=800, at=0.3, dur=2.2, **{"from": 20, "to": 140}, fmt="{:.0f}°C+", size=140, sub="sugars + proteins react", color=ORANGE)]),
 dict(b=4, set="studio", actors=[A("potato", "potato", y=1000, s=300, mood="proud", pose="cheer")], props=[P("sparkles", x=540, y=950, at="hundreds")], label=L("BROWN + CRISPY = 100s OF FLAVOURS", "hundreds", y=LBL, size=44)),
 dict(b=5, set="studio", actors=[A("nose", "nose", y=1000, s=300, mood="happy", pose="hug")], props=[P("heatwaves", x=540, y=640, at=0.1, color=GOLD)]),
 dict(b=6, set="cold", actors=[A("potato", "potato", x=780, y=1100, s=180, color=(1, .95, .8), mood="sleepy", look=[400, 800])], props=[P("bigtext", x=400, y=800, at="a hundred degrees", text="MAX 100°C", size=110, color=BLUE)], label=L("BOILED = PALE + BLAND", "pale", y=LBL)),
 dict(b=7, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="smug", pose="shrug")]),
 dict(b=8, set="studio", actors=[A("nose", "nose", x=330, y=1050, s=200, mood="happy", look=[780, 1050]), A("stomach", "stomach", x=780, y=1050, s=200, mood="happy", look=[330, 1050])], props=[P("signal", x=400, y=1000, x2=700, y2=1000, at="mouth water", color=GOLD)], label=L("SMELL = SALIVA + HUNGER", "mouth water", y=LBL)),
 dict(b=9, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="shock", pose="cheer")], props=[P("heatwaves", x=540, y=640, at=0, color=GOLD)]),
 dict(b=10, set="studio", actors=[A("stomach", "stomach", y=1000, s=300, mood="proud", pose="thumbs")], props=[P("plate", x=540, y=1330, n=5)]),
] + end_shots(11, "potato", "studio", "potato", extra=[]))

if __name__ == "__main__":
    for vid, b in B.items():
        tot = json.load(open(f"vo_{vid}.json"))["total"]
        b.update(name=vid, vo=f"vo_{vid}.json", tail=round(max(2.0, 62.3 - tot), 2))
        json.dump(b, open(f"board7_{vid}.json", "w"), indent=1, ensure_ascii=False)
    print("written", len(B))
