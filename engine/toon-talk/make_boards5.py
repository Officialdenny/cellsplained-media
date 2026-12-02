import json, sys
YEL = (1.0, 0.84, 0.20)
A = lambda id, kind, **kw: dict(id=id, kind=kind, **kw)
P = lambda type, **kw: dict(type=type, **kw)
L = lambda text, at=None, **kw: dict(text=text, at=at, **kw)
B = {}

B["52_teeth_chatter"] = dict(tail=2.4, cover=["WHY DO YOUR TEETH", "CHATTER?", "IT'S YOUR BRAIN"], shots=[
 dict(b=0, set="mouth", chatter=2.2, actors=[A("tooth", "tooth", y=930, s=380, mood="cold", fx="shiver")], props=[P("snow")]),
 dict(b=1, set="mouth", actors=[A("tooth", "tooth", x=380, y=1000, s=280, mood="worried", fx="shiver", enter=False, look=[820, 640]),
                                A("brain", "brain", x=800, y=620, s=200, mood="smug", look=[380, 1000])], label=L("BRAIN IN CHARGE", "Your brain is", y=1330)),
 dict(b=2, set="brainlab", actors=[A("brain", "brain", x=620, y=960, s=330, mood="smug")], props=[P("thermo", x=200, y=1180, at="dropping", **{"from": .75, "to": .3})]),
 dict(b=3, set="brainlab", actors=[A("brain", "brain", y=820, s=300, mood="proud", enter=False)], label=L("HYPOTHALAMUS", "hypothalamus", y=1180),
      props=[P("signal", x=540, y=900, x2=540, y2=1420, at="tells your muscles", color=(1, .6, .3))]),
 dict(b=4, set="body", actors=[A("muscle", "blob", y=960, s=330, color=(.95, .40, .42), mood="worried", fx="shiver")],
      props=[P("heatwaves", x=540, y=720, at="that makes heat")], label=L("TINY FAST SQUEEZES", "tiny, fast", y=1330)),
 dict(b=5, set="mouth", chatter=3.0, actors=[A("t1", "tooth", x=330, y=960, s=260, mood="cold", fx="shiver", look=[750, 960]),
                                             A("t2", "tooth", x=750, y=960, s=260, mood="cold", fx="shiver", look=[330, 960])],
      label=L("CHATTER!", "knock together", y=1330, color=(1, .85, .3))),
 dict(b=6, set="cold", actors=[A("heart", "heart", y=900, s=300, mood="proud")], props=[P("snow")], label=L("WARM BLOOD STAYS DEEP", "warm blood", y=1300)),
 dict(b=7, set="mouth", actors=[A("tooth", "tooth", y=950, s=380, mood="cold", fx="shiver")], props=[P("snow")]),
 dict(b=8, set="mouth", actors=[A("tooth", "tooth", y=950, s=380, mood="confused", enter=False, fx="shiver")]),
 dict(b=9, set="studio", actors=[A("tooth", "tooth", x=860, y=1060, s=170, mood="proud", look=[460, 700])],
      props=[P("counter", x=440, y=820, at="about five times", **{"from": 1, "to": 5}, fmt="×{:.0f}", sub="more heat", color=(1, .5, .3))],
      label=L("PEAK SHIVERING", "at their hardest", y=1390)),
 dict(b=10, set="brainlab", actors=[A("brain", "brain", y=930, s=320, mood="chill")], props=[P("sparkles", x=540, y=900, at="cancelled")]),
 dict(b=11, set="mouth", actors=[A("tooth", "tooth", y=930, s=360, mood="happy")], label=L("WHAT MAKES YOURS CHATTER?", "What makes", y=1330)),
])

CH = (.48, .28, .17); MILK = (.66, .44, .28); WHITEC = (.98, .92, .80)
B["53_chocolate_melt"] = dict(cover=["WHY CHOCOLATE", "MELTS IN YOUR MOUTH", "BUILT TO MELT"],
 caption_subs=[["thirty four degrees", "34°C"], ["thirty six to thirty seven degrees", "36–37°C"]], shots=[
 dict(b=0, set="mouth", actors=[A("choc", "choc", y=800, s=270, mood="smug", look=[540, 1250]), A("tongue", "tongue", y=1220, s=210, mood="happy", look=[540, 800])]),
 dict(b=1, set="mouth", actors=[A("choc", "choc", x=760, y=700, s=200, mood="smug", fx="melt", melt_at=0, enter=False), A("tongue", "tongue", x=420, y=1100, s=280, mood="shock", look=[760, 700])]),
 dict(b=2, set="studio", actors=[A("choc", "choc", y=900, s=300, mood="proud")], label=L("COCOA BUTTER", "cocoa butter", y=1360)),
 dict(b=3, set="studio", actors=[A("choc", "choc", x=800, y=1080, s=170, mood="happy", look=[430, 760])], props=[P("counter", x=430, y=820, at="thirty four", **{"from": 20, "to": 34}, fmt="{:.0f}°C", sub="cocoa butter melts", color=(1, .6, .3))]),
 dict(b=3, at="Room temperature", set="cold", actors=[A("choc", "choc", y=900, s=300, mood="chill")], label=L("ROOM TEMP: STAYS SOLID", "stays snappy", y=1360)),
 dict(b=4, set="mouth", actors=[A("tongue", "tongue", x=800, y=1100, s=190, mood="happy", look=[430, 760])], props=[P("counter", x=430, y=820, at="thirty six", **{"from": 30, "to": 37}, fmt="{:.0f}°C", sub="inside your mouth", color=(1, .45, .45))]),
 dict(b=4, at="just above", set="mouth", actors=[A("choc", "choc", y=820, s=280, mood="shock", fx="melt", melt_at="starts to melt")], props=[P("drips", x=540, y=1020, at="starts to melt")], label=L("JUST ABOVE MELTING POINT", "just above", y=1380)),
 dict(b=5, set="mouth", actors=[A("choc", "choc", y=880, s=320, mood="smug", fx="melt", melt_at=0)], props=[P("drips", x=540, y=1100)]),
 dict(b=6, set="studio", actors=[A("choc", "choc", y=900, s=300, mood="proud")], label=L("TEMPERING", "tempering", y=1360)),
 dict(b=6, at="That gives the shine", set="studio", actors=[A("choc", "choc", y=900, s=300, mood="proud", enter=False)], props=[P("sparkles", x=540, y=860)], label=L("SHINE + SNAP + SMOOTH MELT", "the shine", y=1360)),
 dict(b=7, set="mouth", actors=[A("tongue", "tongue", x=360, y=1080, s=230, mood="chill", look=[760, 820]), A("choc", "choc", x=760, y=820, s=210, mood="happy", fx="melt", melt_at=0, look=[360, 1080])],
      props=[P("signal", x=380, y=980, x2=740, y2=820, at="soaks up", color=(1, .55, .3))], label=L("FEELS COOL + SILKY", "feel cool", y=1380)),
 dict(b=8, set="studio", actors=[A("milk", "choc", x=350, y=920, s=220, color=MILK, mood="happy", fx="melt", melt_at="melt even more"), A("white", "choc", x=760, y=920, s=220, color=WHITEC, mood="happy", fx="melt", melt_at="melt even more")],
      label=L("MILK FAT = SOFTER", "milk fat", y=1360)),
 dict(b=9, set="body", actors=[A("choc", "choc", y=880, s=300, mood="worried")], props=[P("heatwaves", x=540, y=1330, behind=True)]),
 dict(b=10, set="mouth", actors=[A("tongue", "tongue", y=950, s=330, mood="proud")]),
 dict(b=11, set="mouth", actors=[A("choc", "choc", x=360, y=900, s=230, mood="happy"), A("tongue", "tongue", x=760, y=950, s=230, mood="happy")], label=L("FAVOURITE FESTIVE CHOC?", "What's your favourite", y=1360)),
])

B["54_NYE_fireworks_jump"] = dict(cover=["WHY FIREWORKS", "MAKE YOU JUMP", "EVEN WHEN YOU KNOW"],
 caption_subs=[["thirty to forty milliseconds", "30–40 milliseconds"]], shots=[
 dict(b=0, set="night", actors=[A("ear", "ear", y=1080, s=260, mood="happy", moods=[["BANG", "shock"]], jump_at="BANG")],
      props=[P("counter", x=540, y=620, at=0.1, **{"from": 3, "to": 0}, dur=2.4, fmt="{:.0f}", size=220, color=YEL), P("firework", x=300, y=520, at="BANG", color=(1, .4, .5)), P("firework", x=800, y=420, at="BANG", color=(.4, .9, 1)), P("bang", x=540, y=600, at="BANG")]),
 dict(b=1, set="night", actors=[A("ear", "ear", y=960, s=340, mood="shock")], props=[P("rings", x=200, y=960, color=(1, .9, .4))]),
 dict(b=2, set="brainlab", actors=[A("ear", "ear", x=300, y=1120, s=170, mood="shock", look=[760, 760]), A("brain", "brain", x=760, y=760, s=230, mood="shock", moods=[["doesn't wait", "proud"]], look=[300, 1120])],
      props=[P("signal", x=320, y=1060, x2=740, y2=820, at="zips", color=(1, .85, .3))], label=L("BRAINSTEM", "brainstem", y=1370)),
 dict(b=3, set="studio", actors=[A("eye", "blob", x=800, y=1100, s=190, color=(.55, .85, 1), mood="shock")], props=[P("counter", x=420, y=800, at="thirty to forty", **{"from": 0, "to": 40}, fmt="{:.0f} ms", size=170, sub="blink starts", color=(1, .5, .4))], label=L("STARTLE REFLEX", "startle reflex", y=1380)),
 dict(b=3, at="faster than you", set="brainlab", actors=[A("brain", "brain", y=900, s=310, mood="confused")], label=L("NO TIME TO THINK", "faster than", y=1360)),
 dict(b=4, set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", fx="jump", jump_at="like a wave")], label=L("A WAVE", "like a wave", y=1380)),
 dict(b=4, at="Neck", set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="Neck")], label=L("NECK", "Neck", y=1380)),
 dict(b=4, at="shoulders", set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="shoulders")], label=L("SHOULDERS", "shoulders", y=1380)),
 dict(b=4, at="arms", set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="shock", enter=False, fx="jump", jump_at="arms")], label=L("ARMS", "arms", y=1380)),
 dict(b=4, at="finally legs", set="studio", actors=[A("you", "blob", y=980, s=300, color=(.98, .75, .45), mood="worried", enter=False, fx="jump", jump_at="legs")], label=L("LEGS", "legs", y=1380)),
 dict(b=5, set="mouth", actors=[A("tooth", "tooth", y=930, s=340, mood="angry", fx="shiver")], label=L("JAW CLENCHES", "chewing muscle", y=1360)),
 dict(b=6, set="night", actors=[A("ear", "ear", y=960, s=330, mood="worried")], props=[P("rings", x=200, y=960, color=(1, .9, .4))]),
 dict(b=7, set="body", actors=[A("heart", "heart", y=930, s=330, mood="shock", fx="jump", jump_at=0.1)]),
 dict(b=8, set="body", actors=[A("heart", "heart", y=900, s=300, mood="worried", fx="shiver")], label=L("READY FOR DANGER", "ready for danger", y=1360)),
 dict(b=9, set="brainlab", actors=[A("brain", "brain", y=930, s=320, mood="smug")]),
 dict(b=10, set="night", actors=[A("ear", "ear", y=1080, s=250, mood="chill")], props=[P("firework", x=300, y=520, at=0.3, color=(1, .8, .3)), P("firework", x=780, y=600, at=1.6, color=(.6, 1, .6))], label=L("WARNING HELPS A BIT", "soften the jump", y=1380)),
 dict(b=10, at="Big booms", set="night", actors=[A("heart", "heart", y=1050, s=260, mood="shock")], props=[P("firework", x=540, y=480, at="Big booms", color=(1, .4, .6)), P("rings", x=540, y=500, at="felt in your chest", color=(1, .7, .9))], label=L("FELT IN YOUR CHEST", "felt in your chest", y=1390)),
 dict(b=11, set="night", actors=[A("ear", "ear", x=290, y=1080, s=190, mood="happy"), A("heart", "heart", x=540, y=1000, s=190, mood="happy"), A("brain", "brain", x=800, y=1080, s=190, mood="happy")],
      props=[P("firework", x=300, y=480, at=0.2, color=(1, .4, .5)), P("firework", x=780, y=420, at=1.0, color=(.4, .9, 1)), P("firework", x=540, y=560, at=2.0, color=(1, .85, .3))], label=L("ARE YOU A JUMPER?", "Are you", y=1380)),
])

B["56_NEWYEAR_21_day_myth"] = dict(cover=["DOES A HABIT", "TAKE 21 DAYS?", "THE REAL NUMBER"],
 caption_subs=[["twenty one days", "21 days"], ["sixty six", "66"], ["eighteen days", "18 days"], ["two hundred and fifty four", "254"], ["day twenty two", "day 22"]], shots=[
 dict(b=0, set="studio", actors=[A("brain", "brain", x=760, y=1120, s=190, mood="happy", moods=[["myth", "shock"]], look=[440, 760])], props=[P("bigtext", x=440, y=800, at=0.3, text="21 DAYS?", size=150, color=(1, .5, .3), strike_at="myth")]),
 dict(b=1, set="brainlab", actors=[A("brain", "brain", y=930, s=330, mood="confused")]),
 dict(b=2, set="studio", actors=[A("cal", "calendar", y=880, s=300, label="1960")], label=L("SELF-HELP BOOK", "self-help book", y=1360)),
 dict(b=2, at="He said", set="studio", actors=[A("cal", "calendar", x=540, y=880, s=280, label="21+", enter=True)], label=L("\"A MINIMUM OF ABOUT 21 DAYS\"", "minimum", y=1360, size=48)),
 dict(b=3, set="studio", actors=[A("brain", "brain", y=900, s=300, mood="smug")], label=L("ADJUSTING ≠ HABIT", "adjusting", y=1360)),
 dict(b=3, at="When researchers", set="studio", actors=[A("brain", "brain", x=820, y=1130, s=170, mood="shock", look=[430, 760])], props=[P("counter", x=430, y=820, at="sixty six", **{"from": 21, "to": 66}, fmt="{:.0f} DAYS", size=150, sub="on average (UCL)", color=(.3, .75, 1))]),
 dict(b=4, set="studio", actors=[A("brain", "brain", x=540, y=1150, s=170, mood="worried", look=[540, 800])], props=[P("range", y=820, at="ranged", ticks=[["18", .0], ["66", .2], ["254", 1.0]])], label=L("DEPENDS ON YOU + THE HABIT", "depending", y=1400)),
 dict(b=5, set="brainlab", actors=[A("brain", "brain", y=930, s=330, mood="shock", fx="shiver")]),
 dict(b=6, set="body", actors=[A("brain", "brain", y=900, s=310, mood="happy")], props=[P("sparkles", x=540, y=880, at="didn't seriously")], label=L("MISSED A DAY? KEEP GOING", "missing a single day", y=1360)),
 dict(b=7, set="brainlab", actors=[A("brain", "brain", y=900, s=310, mood="chill")], label=L("SAME CUE, REPEATED", "same situation", y=1360)),
 dict(b=7, at="So tie", set="mouth", actors=[A("tooth", "tooth", y=920, s=330, mood="proud")], props=[P("sparkles", x=540, y=860)], label=L("AFTER BRUSHING YOUR TEETH", "after brushing", y=1360)),
 dict(b=8, set="brainlab", actors=[A("brain", "brain", y=930, s=330, mood="proud")]),
 dict(b=9, set="studio", actors=[A("cal", "calendar", x=330, y=950, s=220, label="22"), A("brain", "brain", x=770, y=980, s=210, mood="happy", look=[330, 950])], props=[P("sparkles", x=540, y=900, at="Happy New Year")], label=L("WHAT HABIT ARE YOU STARTING?", "What habit", y=1360)),
])

if __name__ == "__main__":
    for vid, b in B.items():
        b.update(name=vid, vo=f"vo_{vid}.json"); json.dump(b, open(f"board_{vid}.json", "w"), indent=1)
    print("written", list(B))
