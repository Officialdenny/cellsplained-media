import json
C = lambda kind, **kw: dict(kind=kind, **kw)

boards = {}

boards["03_wrinkly_fingers"] = dict(loop_title=["WRINKLY FINGERS", "AREN'T SOGGY"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BATH TIME FACT", big="WRINKLY FINGERS|AREN'T SOGGY", character=C("hand", wrinkly=1, mood_after="shock")), cues=dict(top=0.1, big="not just", char=0.4)),
 dict(type="myth_x", params=dict(claim="Skin swells like a sponge", verdict="NOPE", character=C("drop")), cues=dict(claim="sponge", strike="if that were true", verdict="every time")),
 dict(type="labelled_diagram", params=dict(title="THE CLUE", character=C("hand", wrinkly=0, mood="worried"), labels=[dict(text="nerve damage", cue="damage", side="left", color="red"), dict(text="no wrinkles", cue="don't get wrinkles", side="right", color="yellow")]), cues={}),
 dict(type="character_scene", params=dict(title="IT'S ON PURPOSE", character=C("brain"), moods=[[0.1, "chill"], ["on purpose", "happy"]], stamps=[dict(text="NERVOUS SYSTEM", cue="nervous system", color="teal", y=1330)]), cues={}),
 dict(type="chain_reaction", params=dict(title="HERE'S HOW", items=[C("drop", label="wet hands"), C("brain", label="nerves fire"), C("hand", wrinkly=0.4, label="vessels tighten")]), cues=dict(c0="wet", c1="nerves tell", c2="tighten")),
 dict(type="character_scene", params=dict(title="VOLUME DROPS", character=C("hand", wrinkly=1, mood="shock"), boom="folds", stamps=[dict(text="RIDGES!", cue="ridges", color="yellow", y=1330, size=110)]), cues={}),
 dict(type="question", params=dict(text="SO WHY BOTHER?", character=C("hand", wrinkly=1), mood_after="happy", stamps=[dict(text="LIKE TYRE TREADS", cue="treads", color="teal", y=1330)]), cues=dict(text="why bother", react="grip")),
 dict(type="compare_cards", params=dict(title="THE GRIP TEST", cards=[dict(title="WRINKLY", value="faster", sub="wet objects", color="teal"), dict(title="SMOOTH", value="slower", sub="wet objects", color="pink")], marks=["tick", "none"], citation="Kareklas et al., Biology Letters (2013)", stamps=[dict(text="NOT EVERY STUDY AGREES", cue="not every study", color="white", y=1400, size=50)]), cues=dict(c0=0.2, c1=0.7, marks="faster")),
 dict(type="outro_loop", params=dict(big="YOUR BODY|GETTING A GRIP", prompt="DID YOU KNOW THIS?", character=C("hand", wrinkly=1, mood="happy")), cues=dict(big="getting a grip", prompt=0.5)),
])

boards["04_goosebumps"] = dict(loop_title=["GOOSEBUMPS ARE", "LEFTOVER FUR"], caption_subs=[["2020", "2020"]], scenes=[
 dict(type="title_slam", params=dict(top="COLD? SCARED?", big="GOOSEBUMPS ARE|LEFTOVER FUR", character=C("blob", color="orange", mood_after="shock")), cues=dict(top=0.0, big="leftover", char=0.0)),
 dict(type="labelled_diagram", params=dict(title="MOST HAIRS HAVE A MUSCLE", character=C("blob", color="pink"), labels=[dict(text="hair", cue="most hairs", side="right", color="yellow"), dict(text="arrector pili", cue="arrector", side="left", color="teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE REFLEX", items=[C("icecream", label="cold or scared"), C("brain", label="nerves fire"), C("blob", color="orange", label="hairs stand up", mood="shock")]), cues=dict(c0="cold or frightened", c1="nervous system", c2="upright")),
 dict(type="character_scene", params=dict(title="FUR = PUFFER JACKET", character=C("blob", color="orange", size=1.2), orbit=dict(kind="bubble", count=8, radius=300), orbit_cue="warm air", stamps=[dict(text="TRAPS WARM AIR", cue="traps", color="teal", y=1330)]), cues={}),
 dict(type="character_scene", params=dict(title="LOOK BIGGER", character=C("blob", color="purple", mood="shock"), boom="back arched", stamps=[dict(text="LIKE AN ANGRY CAT", cue="cat", color="yellow", y=1330)]), cues={}),
 dict(type="myth_x", params=dict(claim="We still have fur", verdict="BUMPS!", verdict_color="yellow", character=C("blob", color="pink")), cues=dict(claim="lost most", strike="it's just bumps", verdict="never went away")),
 dict(type="question", params=dict(text="HERE'S THE TWIST", character=C("blob", color="teal"), mood_after="shock", citation="Shwartz et al., Cell (2020)"), cues=dict(text="twist", react="another job")),
 dict(type="chain_reaction", params=dict(title="IN MICE", items=[C("icecream", label="long cold"), C("brain", label="same nerves"), C("blob", color="green", label="hair grows", mood="happy")], citation="Shwartz et al., Cell (2020)"), cues=dict(c0="cold lasts", c1="wake up", c2="grow new hair")),
 dict(type="outro_loop", params=dict(big="FLUFFING FUR|YOU DON'T HAVE", prompt="DID YOU KNOW THIS?", character=C("blob", color="orange", mood="happy")), cues=dict(big="fluff up", prompt=0.5)),
])

boards["05_onions_cry"] = dict(loop_title=["ONIONS ARE", "CHEMICAL WEAPONS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="SERIOUSLY", big="ONIONS MAKE|CHEMICAL WEAPONS", character=C("onion", mood_after="chill")), cues=dict(top=0.0, big="chemical weapon", char=0.0)),
 dict(type="labelled_diagram", params=dict(title="INSIDE AN ONION CELL", character=C("onion"), labels=[dict(text="sulfur", cue="sulfur", side="left", color="yellow"), dict(text="enzyme", cue="enzyme", side="right", color="teal")]), cues={}),
 dict(type="character_scene", params=dict(title="KNIFE GOES IN", character=C("onion", mood="shock"), boom="breaks those cells", stamps=[dict(text="THEY MEET", cue="finally meet", color="yellow", y=1330, size=100)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE REACTION", items=[C("blob", color="yellow", label="sulfur"), C("blob", color="teal", label="enzymes"), C("gas", label="tear gas", mood="happy")], stamps=[dict(text="syn-propanethial S-oxide", cue="gas called", color="white", y=1330, size=46)], citation="Imai et al., Nature (2002)"), cues=dict(c0="react", c1="second enzyme", c2="gas called")),
 dict(type="character_scene", params=dict(title="INCOMING", character=C("onion", mood="happy"), orbit=dict(kind="gas", count=7, radius=320), orbit_cue="floats up", stamps=[dict(text="STRAIGHT FOR YOUR FACE", cue="towards your face", color="red", y=1330, size=60)]), cues={}),
 dict(type="chain_reaction", params=dict(title="WHY YOU CRY", items=[C("gas", label="gas hits eyes"), C("brain", label="nerves sting"), C("drop", label="tears!", mood="worried")]), cues=dict(c0="reaches your eyes", c1="irritates", c2="tears")),
 dict(type="character_scene", params=dict(title="ONION DEFENCE SYSTEM", character=C("onion", mood="chill", size=1.2), boom="face full", stamps=[dict(text="DON'T BITE ME", cue="bites", color="yellow", y=1330)]), cues={}),
 dict(type="list_cards", params=dict(title="CRY LESS", items=[dict(label="sharp knife", kind="blob", color="teal"), dict(label="chill it first", kind="icecream")]), cues=dict(i0="sharp knife", i1="chilling")),
 dict(type="outro_loop", params=dict(big="THE ONION IS|FIGHTING BACK", prompt="DID YOU KNOW THIS?", character=C("onion", mood="happy")), cues=dict(big="fighting back", prompt=0.5)),
])

boards["06_brain_freeze"] = dict(loop_title=["BRAIN FREEZE", "ISN'T YOUR BRAIN"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="IT'S NOT FROZEN", big="BRAIN FREEZE|ISN'T YOUR BRAIN", character=C("brain", mood_after="worried")), cues=dict(top=0.1, big="blood vessels", char=0.4)),
 dict(type="chain_reaction", params=dict(title="FIRST", items=[C("icecream", label="ice cold"), C("blob", color="pink", label="roof of mouth"), C("blob", color="blue", label="vessels chill", mood="shock")]), cues=dict(c0="really cold", c1="roof of your mouth", c2="fast")),
 dict(type="compare_cards", params=dict(title="ONE IDEA", cards=[dict(title="SQUEEZE", value="tighten", sub="blood vessels", color="blue"), dict(title="RUSH", value="widen", sub="blood flows in", color="red")], marks=["none", "none"]), cues=dict(c0="tighten up", c1="widen", marks="widen")),
 dict(type="stat_stamp", params=dict(title="MEASURED IN THE BRAIN", value="FLOW SPIKES", caption="then the pain fades as it settles", character=C("brain", mood="shock"), citation="Serrador et al. (2012)"), cues=dict(value="jumping up")),
 dict(type="question", params=dict(text="WHY MY FOREHEAD?", character=C("brain", mood="worried"), mood_after="chill", stamps=[dict(text="ONE NERVE, WHOLE FACE", cue="also covers", color="teal", y=1330)]), cues=dict(text="forehead", react="nerve")),
 dict(type="character_scene", params=dict(title="WRONG ADDRESS", character=C("brain", mood="worried"), moods=[["can't tell", "shock"]], stamps=[dict(text="FEELS BEHIND YOUR EYES", cue="behind your eyes", color="yellow", y=1330, size=60)]), cues={}),
 dict(type="title_slam", params=dict(top="THE MEDICAL NAME", big="SPHENOPALATINE|GANGLIONEURALGIA", big_color="yellow", character=C("icecream", mood_after="happy")), cues=dict(top="name for it", big="sphenopalatine", char="mouth full")),
 dict(type="stat_stamp", params=dict(title="THE GOOD NEWS", value="1–2 MIN", caption="it usually passes", character=C("brain", mood="happy"), stamps=[dict(text="TONGUE TO ROOF OF MOUTH", cue="tongue", color="teal", y=1360, size=52)]), cues=dict(value="minute or two")),
 dict(type="outro_loop", params=dict(big="JUST|SLOW DOWN", prompt="WHAT'S YOUR FAVOURITE ICE CREAM?", character=C("icecream", mood="happy")), cues=dict(big="slow down", prompt="thank you")),
])

boards["07_voice_recording"] = dict(loop_title=["WHY YOUR VOICE", "SOUNDS WEIRD"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="HATE YOUR VOICE?", big="THAT'S HOW|YOU REALLY SOUND", character=C("ear", mood_after="shock")), cues=dict(top="hate", big="everyone else hears", char=0.4)),
 dict(type="question", params=dict(text="TWO WAYS AT ONCE", character=C("ear"), mood_after="chill"), cues=dict(text="two ways", react="at once")),
 dict(type="chain_reaction", params=dict(title="WAY 1: AIR", items=[C("blob", color="pink", label="your mouth"), C("gas", label="sound waves"), C("ear", label="your ears", mood="happy")]), cues=dict(c0="out of your mouth", c1="travels", c2="into your ears")),
 dict(type="chain_reaction", params=dict(title="WAY 2: BONE", items=[C("blob", color="pink", label="your voice"), C("blob", color="grey", label="skull vibrates"), C("ear", label="inner ear", mood="shock")]), cues=dict(c0="through your skull", c1="vibrations", c2="inner ear")),
 dict(type="compare_cards", params=dict(title="IN YOUR HEAD", cards=[dict(title="BONE", value="deeper", sub="low sounds boosted", color="teal"), dict(title="AIR", value="normal", sub="what others hear", color="pink")], marks=["tick", "none"]), cues=dict(c0="low sounds", c1="your own head", marks="deeper and richer")),
 dict(type="myth_x", params=dict(claim="Bone sound in recordings", verdict="NO BONE", verdict_color="red", character=C("ear", mood="worried")), cues=dict(claim="only captures", strike="no bone", verdict="higher")),
 dict(type="character_scene", params=dict(title="WHY IT FEELS WRONG", character=C("brain", mood="worried"), moods=[["feels wrong", "shock"]], stamps=[dict(text="THE CRINGE HAS A NAME", cue="name for that cringe", color="yellow", y=1330, size=60)]), cues={}),
 dict(type="stat_stamp", params=dict(title="PSYCHOLOGISTS CALL IT", value="VOICE CONFRONTATION", caption="loads of people feel it", character=C("ear", mood="shock"), citation="Holzman & Rousey (1966)"), cues=dict(value="voice confrontation")),
 dict(type="outro_loop", params=dict(big="NOBODY THINKS|IT'S WEIRD", prompt="DO YOU HATE YOUR VOICE TOO?", character=C("ear", mood="happy")), cues=dict(big="nobody else", prompt="how you sound")),
])

boards["08_stomach_growl"] = dict(loop_title=["YOUR STOMACH", "IS CLEANING"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="GRRRUMBLE", big="YOUR STOMACH|NEVER STOPS", character=C("stomach", mood_after="shock")), cues=dict(top=0.0, big="all the time", char=0.0)),
 dict(type="labelled_diagram", params=dict(title="A SQUEEZING TUBE", character=C("stomach"), labels=[dict(text="food", cue="food", side="left", color="yellow"), dict(text="liquid", cue="liquid", side="right", color="blue"), dict(text="gas", cue="gas along", side="left", color="teal", dy=160)]), cues={}),
 dict(type="title_slam", params=dict(top="IT HAS A NAME", big="BORBORYGMI", big_color="yellow", character=C("gas", mood_after="happy")), cues=dict(top="name", big="borborygmi", char="squished")),
 dict(type="compare_cards", params=dict(title="WHY LOUDER WHEN HUNGRY?", cards=[dict(title="FULL", value="muffled", sub="food softens sound", color="teal"), dict(title="EMPTY", value="LOUD", sub="nothing to muffle", color="red")], marks=["none", "tick"]), cues=dict(c0="louder", c1="empty", marks="muffle")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 2}, unit="HRS", label="between sweeps", character=C("stomach", mood="chill"), mood_end="worried"), cues=dict(start="something else", end="cleaning cycle")),
 dict(type="character_scene", params=dict(title="HOUSEKEEPING CREW", character=C("stomach", mood="happy", size=1.1), orbit=dict(kind="bubble", count=6, radius=300), orbit_cue="sweep through", stamps=[dict(text="CLEARING LEFTOVERS", cue="leftovers", color="teal", y=1330)]), cues={}),
 dict(type="character_scene", params=dict(title="ECHO!", character=C("stomach", mood="shock", size=1.2), boom="big embarrassing", stamps=[dict(text="GRRRRRR", cue="echoes", color="yellow", y=1330, size=120)]), cues={}),
 dict(type="chain_reaction", params=dict(title="HUNGER HORMONES", items=[C("blob", color="purple", label="ghrelin"), C("stomach", label="early waves"), C("gas", label="more noise", mood="shock")]), cues=dict(c0="ghrelin", c1="kick in sooner", c2="noisier")),
 dict(type="outro_loop", params=dict(big="SAY IT'S|CLEANING", prompt="HAS THIS HAPPENED TO YOU?", character=C("stomach", mood="happy")), cues=dict(big="cleaning", prompt="quiet room")),
])

for vid, b in boards.items():
    b.update(name=f"cs{vid}", vo=f"vo_{vid}.json")
    json.dump(b, open(f"board_{vid}.json", "w"), indent=1)
print("written", len(boards))
