import json
A = lambda id, kind, **kw: dict(id=id, kind=kind, **kw)
P = lambda type, **kw: dict(type=type, **kw)
L = lambda text, at=None, **kw: dict(text=text, at=at, **kw)
BLUE = (.25, .55, .95); RED = (.95, .35, .30); GREEN = (.2, .72, .45); GOLD = (1.0, .78, .2)
b = dict(name="52v2_teeth_chatter", vo="vo_52v2_teeth_chatter.json", tail=2.4,
 cover=["WHY DO YOUR TEETH", "CHATTER?", "IT'S NOT THEM"],
 caption_subs=[["sell splained", "Cellsplained"]],
 status=[[0, 0.05, "FREEZING", BLUE], [2, "Turning the heating", "HEATING ON", RED], [10, 0.2, "WARM", GREEN]],
 shots=[
 dict(b=0, set="mouth", chatter=2.3, shake=[[0.05, 2.0]], actors=[A("tooth", "tooth", y=1010, s=350, mood="cold", fx="shiver", pose="hug")],
      props=[P("snow"), P("hooktext", x=540, y=500, at=0.05, lines=["YOUR TEETH AREN'T", "DOING THIS"], size=92)]),
 dict(b=1, set="mouth", trans="cut", actors=[A("tooth", "tooth", x=540, y=980, s=330, mood="worried", fx="shiver", pose="shrug", enter=False)]),
 dict(b=1, at="Your brain is", set="mouth", punch=[["Your brain is", .07]], actors=[A("tooth", "tooth", x=350, y=1040, s=250, mood="shock", fx="shiver", enter=False, look=[790, 660], pose="point"),
      A("brain", "brain", x=790, y=660, s=210, mood="smug", look=[350, 1040], pose="hips")]),
 dict(b=2, set="brainlab", actors=[A("brain", "brain", y=1080, s=280, mood="smug", pose="think", poses=[["Turning the heating", "point"]], look=[540, 470])],
      props=[P("dial", x=540, y=470, at="Turning the heating", **{"from": .1, "to": .9}, text="HEATING ON")]),
 dict(b=3, set="brainlab", punch=[["hypothalamus", .06]], actors=[A("brain", "brain", y=900, s=360, mood="proud", pose="hips")],
      props=[P("glowspot", x=560, y=1010, at="hypothalamus")], label=L("HYPOTHALAMUS = THERMOSTAT", "hypothalamus", y=1330)),
 dict(b=3, at="when it senses", set="brainlab", actors=[A("brain", "brain", x=540, y=600, s=200, mood="smug", pose="point", look=[540, 1180]),
      A("muscle", "muscle", y=1180, s=230, mood="happy", moods=[["shiver", "shock"]], look=[540, 600])],
      props=[P("signal", x=540, y=720, x2=540, y2=1080, at="orders", color=(1, .6, .3))]),
 dict(b=4, set="body", actors=[A("muscle", "muscle", y=960, s=360, mood="worried", fx="squeeze", pose="cheer", poses=[["burns fuel", "hips"]])],
      props=[P("heatwaves", x=540, y=640, at="makes heat")], label=L("SQUEEZE · RELAX · REPEAT", "squeezing", y=1340)),
 dict(b=5, at="Every tiny", set="mouth", chatter=4.0, punch=[["That's the chatter", .08]], actors=[], props=[P("jaw", x=540, y=930)],
      label=L("CHATTER!", "That's the chatter", y=1330, color=GOLD)),
 dict(b=5, set="mouth", actors=[A("muscle", "muscle", x=540, y=950, s=300, mood="proud", fx="squeeze", pose="point", look=[540, 1300])],
      label=L("JAW MUSCLES", "jaw muscles", y=1330)),
 dict(b=6, set="mouth", actors=[A("tooth", "tooth", y=960, s=360, mood="confused", pose="shrug", fx="shiver")]),
 dict(b=7, set="studio", punch=[["five times", .06]], actors=[A("tooth", "tooth", x=860, y=1070, s=170, mood="proud", pose="idle", poses=[["five times", "cheer"]], look=[430, 760])],
      props=[P("counter", x=430, y=820, at="about five times", **{"from": 1, "to": 5}, fmt="×{:.0f}", sub="more heat", color=(1, .5, .3))],
      label=L("PEAK SHIVERING", "at their hardest", y=1390)),
 dict(b=8, set="cold", actors=[], props=[P("vessel", x=540, y=900, at=0.2), P("snow")],
      label=L("WARM BLOOD STAYS IN YOUR CORE", "deep in your core", y=1420)),
 dict(b=8, at="That's why", set="cold", actors=[A("tooth", "tooth", y=950, s=330, mood="cold", fx="shiver", pose="hug")], props=[P("snow")],
      label=L("FINGERS + NOSE GO COLD FIRST", "fingers", y=1340)),
 dict(b=9, set="mouth", trans="cut", actors=[A("tooth", "tooth", y=960, s=360, mood="cold", fx="shiver", pose="hug")], props=[P("snow")]),
 dict(b=10, set="brainlab", actors=[A("brain", "brain", y=1080, s=280, mood="chill", pose="thumbs")],
      props=[P("dial", x=540, y=470, **{"from": .9, "to": .25}, text="HEATING OFF"), P("sparkles", x=540, y=1000, at="Warm again")]),
 dict(b=11, set="mouth", punch=[["sell splained", .08]], actors=[A("tooth", "tooth", y=950, s=350, mood="happy", pose="idle", poses=[["sell splained", "cheer"]])],
      props=[P("sparkles", x=540, y=900, at="sell splained")], label=L("AND THAT'S... CELLSPLAINED!", "sell splained", y=1340, color=GOLD)),
 dict(b=11, at=7.55, set="mouth", trans="cut", chatter=2.6, actors=[A("tooth", "tooth", y=960, s=360, mood="cold", fx="shiver", pose="hug", enter=False)], props=[P("snow")]),
])
json.dump(b, open("board_52v2_teeth_chatter.json", "w"), indent=1); print("ok")
