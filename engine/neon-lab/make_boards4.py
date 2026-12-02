import json, re, sys
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
B = {}

B["29_shivering"] = dict(loop_title=["YOUR BUILT-IN", "HEATER"], caption_subs=[["thirty seven", "37"], ["five times", "5 times"]], scenes=[
 dict(type="title_slam", params=dict(top="BRRR!", big="WHY YOU|SHIVER", character=C("blob", color="blue", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="YOUR THERMOSTAT", character=C("brain"), labels=[dict(text="hypothalamus", cue="hypothalamus", side="left", color="pink"), dict(text="core 37°C", cue="thirty seven", side="right", color="yellow")]), cues={}),
 dict(type="character_scene", params=dict(title="STEP ONE", character=C("blob", color="blue", mood="worried"), stamps=[S("VESSELS TIGHTEN", "tightens the blood vessels", "yellow", 1330, 80), S("KEEP HEAT IN", "stop heat escaping", "teal", 1420, 70)]), cues={}),
 dict(type="character_scene", params=dict(title="STEP TWO", character=C("blob", color="blue", mood="shock"), boom="Shiver", stamps=[S("SHIVER!", "Shiver", "yellow", 1330, 100), S("TINY BURSTS", "tiny bursts", "teal", 1420, 70)]), cues={}),
 dict(type="compare_cards", params=dict(title="WHERE IT GOES", cards=[dict(title="MOVEMENT", value="tiny", sub="you stay put", color="grey"), dict(title="HEAT", value="most", sub="almost all of it", color="orange")], marks=["none", "tick"]), cues=dict(c0="pull against each other", c1="comes out as heat", marks="Almost all")),
 dict(type="counter", params=dict(title="AT FULL BLAST", citation="Eyolfson et al. (2001)", **{"from": 1, "to": 5}, unit="x", sub="heat made vs. at rest", character=C("blob", color="blue", mood="happy")), cues=dict(start="At full blast", end="five times")),
 dict(type="character_scene", params=dict(title="CHATTER", character=C("blob", color="blue", mood="shock"), stamps=[S("JAW JOINS IN", "jaw muscles", "yellow"), S("TEETH CHATTER", "teeth chatter", "teal", 1420, 70)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="BROWN FAT", citation="Cannon & Nedergaard (2004)", character=C("fat"), labels=[dict(text="mitochondria", cue="mitochondria", side="left", color="teal"), dict(text="leaks energy", cue="leak energy", side="right", color="yellow"), dict(text="pure heat", cue="pure heat", side="left", color="orange", dy=160)]), cues={}),
 dict(type="outro_loop", params=dict(big="FIRE FROM|THE INSIDE", prompt="TEETH CHATTERING?", character=C("blob", color="blue", mood="happy")), cues=dict(big="lighting a fire", prompt="teeth chattering yet")),
])

B["30_cold_runny_nose"] = dict(loop_title=["WHY YOUR NOSE", "RUNS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="DRIP, DRIP", big="COLD NOSE?|NOT ILL", character=C("blob", color="blue", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="AIR CONDITIONER", character=C("blob", color="blue", mood="happy"), labels=[dict(text="warms air", cue="warmed", side="left", color="orange"), dict(text="adds moisture", cue="moistened", side="right", color="teal"), dict(text="then to lungs", cue="reaches your lungs", side="left", color="white", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="WINTER AIR", cards=[dict(title="COLD AIR", value="very dry", sub="little moisture", color="blue"), dict(title="AIRWAYS NEED", value="moist", sub="nose adds water", color="pink")], marks=["cross", "tick"]), cues=dict(c0="very dry", c1="much more moisture", marks="protect your airways")),
 dict(type="chain_reaction", params=dict(title="THE REFLEX", items=[C("gas", color="blue", label="cold dry air"), C("brain", label="nerves fire", mood="shock"), C("drop", label="extra fluid")]), cues=dict(c0="sense the cold", c1="trigger a reflex", c2="extra watery fluid")),
 dict(type="stat_stamp", params=dict(title="IT HAS A NICKNAME", value="SKIER'S NOSE", caption="the extra just runs out", character=C("drop", mood="shock")), cues=dict(value="skier's nose")),
 dict(type="labelled_diagram", params=dict(title="BREATHING OUT", character=C("blob", color="pink"), labels=[dict(text="warm damp air", cue="warm, damp air", side="left", color="orange"), dict(text="cold nose tip", cue="cold tip", side="right", color="blue")]), cues={}),
 dict(type="character_scene", params=dict(title="CONDENSATION", character=C("drop", mood="happy"), orbit=dict(kind="drop", count=6, radius=270), orbit_cue="condenses into droplets", stamps=[S("DROPLETS FORM", "condenses into droplets"), S("LIKE MIRROR STEAM", "bathroom mirror", "teal", 1420, 64)]), cues={}),
 dict(type="myth_x", params=dict(claim="You're ill", verdict="REFLEX", verdict_color="teal", character=C("blob", color="blue")), cues=dict(claim=0.1, strike="not an infection", verdict="warm up")),
 dict(type="outro_loop", params=dict(big="NOSE HEATER|FLAT OUT", prompt="DOES YOURS RUN?", character=C("blob", color="blue", mood="happy")), cues=dict(big="flat out", prompt="Does your nose run")),
])

B["31_turkey_sleep"] = dict(loop_title=["IT'S NOT", "THE TURKEY"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="FOOD COMA?", big="BLAME|THE TURKEY?", character=C("stomach", mood_after="sleepy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="THE STORY", items=[C("blob", color="orange", label="tryptophan"), C("brain", label="serotonin"), C("blob", color="purple", label="melatonin", mood="sleepy")]), cues=dict(c0="The story goes", c1="serotonin", c2="melatonin")),
 dict(type="compare_cards", params=dict(title="TRYPTOPHAN", cards=[dict(title="TURKEY", value="normal", sub="not unusually high", color="orange"), dict(title="CHICKEN", value="same", sub="about the same", color="yellow")], marks=["none", "none"]), cues=dict(c0="unusually high", c1="Chicken")),
 dict(type="character_scene", params=dict(title="TRAFFIC JAM", character=C("brain", mood="worried"), orbit=dict(kind="gas", count=8, radius=260, color="orange"), orbit_cue="compete", stamps=[S("CROWDED OUT", "crowded out", "red", 1385, 64)]), cues={}),
 dict(type="myth_x", params=dict(claim="Turkey = sleepy", verdict="MYTH", verdict_color="red", character=C("stomach")), cues=dict(claim="eating more turkey", strike="doesn't flood", verdict="doesn't back that up")),
 dict(type="character_scene", params=dict(title="THE REAL SUSPECT", character=C("stomach", mood="shock"), moods=[["slow and drowsy", "sleepy"]], stamps=[S("BIG MEAL", "very big meal", "yellow", 1330, 100), S("SLOW & DROWSY", "slow and drowsy", "teal", 1420, 70)]), cues={}),
 dict(type="chain_reaction", params=dict(title="CARB SIDE QUEST", items=[C("blob", color="yellow", label="carbs"), C("drop", label="insulin"), C("brain", label="limited", mood="chill")]), cues=dict(c0="Carbs", c1="insulin", c2="limits the effect")),
 dict(type="list_cards", params=dict(title="ALSO GUILTY", items=[dict(label="warm room", kind="blob", color="orange"), dict(label="late nights", kind="blob", color="purple"), dict(label="afternoon nap", kind="blob", color="blue")]), cues=dict(i0="warm room", i1="late nights", i2="afternoon nap")),
 dict(type="outro_loop", params=dict(big="IT'S THE|WHOLE FEAST", prompt="WHO SLEEPS FIRST?", character=C("stomach", mood="happy")), cues=dict(big="whole feast", prompt="Who falls asleep")),
])

B["32_cold_hands"] = dict(loop_title=["COLD HANDS", "ON PURPOSE"], caption_subs=[["G P", "GP"]], scenes=[
 dict(type="title_slam", params=dict(top="FROZEN FINGERS?", big="IT'S A|SACRIFICE", character=C("hand", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="PROTECT THE CORE", character=C("heart"), labels=[dict(text="your core", cue="protecting your core", side="left", color="yellow"), dict(text="vital organs", cue="vital organs", side="right", color="pink")]), cues={}),
 dict(type="compare_cards", params=dict(title="FAST HEAT LOSS", cards=[dict(title="SURFACE", value="lots", sub="more skin to cool", color="red"), dict(title="MUSCLE", value="little", sub="less heat made", color="blue")], marks=["none", "none"]), cues=dict(c0="surface area", c1="not much muscle")),
 dict(type="chain_reaction", params=dict(title="THE SQUEEZE", items=[C("brain", label="nerves fire"), C("heart", label="vessels shut"), C("blob", color="pink", label="less blood", mood="worried")]), cues=dict(c0="nervous system", c1="squeezes", c2="fingers and toes")),
 dict(type="labelled_diagram", params=dict(title="SHORTCUT VESSELS", character=C("hand"), labels=[dict(text="shortcuts", cue="shortcut vessels", side="left", color="teal"), dict(text="clamp shut", cue="clamp down", side="right", color="red"), dict(text="less flow", cue="cutting blood flow", side="left", color="yellow", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="WHERE HEAT GOES", cards=[dict(title="FINGERS", value="cooler", sub="less warm blood", color="blue"), dict(title="CORE", value="warm", sub="heat stays in", color="orange")], marks=["none", "tick"]), cues=dict(c0="fingertips", c1="more heat stays", marks="your core")),
 dict(type="character_scene", params=dict(title="SOMETHING CLEVER", character=C("hand", mood="happy"), stamps=[S("VESSELS REOPEN", "suddenly open up", "teal"), S("FOR A FEW MINUTES", "few minutes", "yellow", 1420, 64)]), cues={}),
 dict(type="stat_stamp", params=dict(title="IT HAS A NAME", value="VASODILATION", caption="cold-induced: may protect fingers", character=C("hand", mood="happy"), stamps=[S("WHITE OR NUMB? SEE A GP", "see a G P", "teal", 1385, 56)]), cues=dict(value="cold induced vasodilation")),
 dict(type="outro_loop", params=dict(big="PROTECTING|YOUR CORE", prompt="ALWAYS COLD HANDS?", character=C("hand", mood="happy")), cues=dict(big="what matters most", prompt="hands always cold")),
])

B["33_see_breath"] = dict(loop_title=["YOU MADE", "A CLOUD"], caption_subs=[["zero degrees", "0°C"]], scenes=[
 dict(type="title_slam", params=dict(top="BREATHE OUT", big="YOU MADE|A CLOUD", character=C("blob", color="blue", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="YOUR BREATH", character=C("lungs"), labels=[dict(text="warm", cue="is warm", side="left", color="orange"), dict(text="water vapour", cue="water vapour", side="right", color="blue"), dict(text="invisible", cue="invisible gas", side="left", color="white", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="WHO HOLDS MORE?", cards=[dict(title="WARM AIR", value="lots", sub="holds more vapour", color="orange"), dict(title="COLD AIR", value="far less", sub="holds less vapour", color="blue")], marks=["tick", "none"]), cues=dict(c0="Warm air can hold", c1="Cold air can hold", marks="whole trick")),
 dict(type="chain_reaction", params=dict(title="THE CHILL", items=[C("gas", color="orange", label="warm breath"), C("blob", color="blue", label="freezing air", mood="shock"), C("drop", label="extra water")]), cues=dict(c0="warm breath", c1="cools in a flash", c2="more water")),
 dict(type="character_scene", params=dict(title="CONDENSATION!", character=C("drop", mood="happy"), orbit=dict(kind="drop", count=8, radius=270), orbit_cue="condenses", stamps=[S("TINY DROPLETS", "tiny liquid droplets"), S("WHITE MIST", "white mist", "teal", 1420, 70)]), cues={}),
 dict(type="stat_stamp", params=dict(title="JUST LIKE THE SKY", value="MINI CLOUD", caption="warm, damp air that cools", character=C("gas", color="white", mood="happy")), cues=dict(value="mini cloud")),
 dict(type="myth_x", params=dict(claim="Must be freezing", verdict="NOPE", verdict_color="red", character=C("blob", color="blue")), cues=dict(claim="need freezing weather", strike="cold, damp day", verdict="above zero")),
 dict(type="character_scene", params=dict(title="GONE IN SECONDS", character=C("gas", color="white", mood="chill"), stamps=[S("EVAPORATES", "evaporate back"), S("BACK TO GAS", "invisible gas", "teal", 1420, 70)]), cues={}),
 dict(type="outro_loop", params=dict(big="A CLOUD|YOU MADE", prompt="SEE YOUR BREATH?", character=C("blob", color="blue", mood="happy")), cues=dict(big="cloud you made", prompt="Can you see your breath")),
])

B["34_winter_colds"] = dict(loop_title=["WHY COLDS", "LOVE WINTER"], caption_subs=[["five degrees", "5°C"], ["forty percent", "40%"]], scenes=[
 dict(type="title_slam", params=dict(top="COLD ISN'T A COLD", big="WHY WINTER|COLDS?", character=C("blob", color="green", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="list_cards", params=dict(title="WINTER HABITS", items=[dict(label="indoors", kind="blob", color="orange"), dict(label="close together", kind="blob", color="pink"), dict(label="windows shut", kind="blob", color="blue")]), cues=dict(i0="indoors", i1="close together", i2="windows shut")),
 dict(type="compare_cards", params=dict(title="FLU LIKES IT COLD", citation="Lowen et al., PLoS Pathog (2007)", cards=[dict(title="COLD & DRY", value="more", sub="spreads easily", color="blue"), dict(title="WARM & HUMID", value="less", sub="spreads less", color="grey")], marks=["tick", "none"]), cues=dict(c0="Cold, dry air", c1="lab studies", marks="spread more easily")),
 dict(type="labelled_diagram", params=dict(title="NOSE DEFENCE", character=C("bubble"), labels=[dict(text="tiny bubbles", cue="tiny bubbles", side="left", color="teal"), dict(text="vesicles", cue="extracellular vesicles", side="right", color="yellow")]), cues={}),
 dict(type="chain_reaction", params=dict(title="DECOYS", items=[C("bubble", label="decoys"), C("gas", color="green", label="virus grabs", mood="worried"), C("blob", color="pink", label="swept away", mood="happy")]), cues=dict(c0="act like decoys", c1="latch onto them", c2="swept away")),
 dict(type="counter", params=dict(title="2022 STUDY", citation="Huang et al., JACI (2022)", **{"from": 0, "to": 5}, unit="°C", sub="cooler inside the nose", character=C("blob", color="pink", mood="worried")), cues=dict(start="breathed cold air", end="five degrees")),
 dict(type="stat_stamp", params=dict(title="LAB TEST", value="~40%", caption="fewer virus-fighting bubbles", character=C("bubble", mood="worried")), cues=dict(value="that drop cut")),
 dict(type="compare_cards", params=dict(title="COLD VIRUSES COPY", citation="Foxman et al., PNAS (2015)", cards=[dict(title="WARMER", value="slower", sub="deeper airways", color="teal"), dict(title="COOL NOSE", value="faster", sub="viruses thrive", color="red")], marks=["none", "none"]), cues=dict(c0="airway cells", c1="cooler temperatures")),
 dict(type="outro_loop", params=dict(big="VIRUSES GET A|HEAD START", prompt="COLD EVERY DECEMBER?", character=C("blob", color="green", mood="happy")), cues=dict(big="head start", prompt="catch a cold in December")),
])

B["35_sprouts_bitter"] = dict(loop_title=["HATE", "SPROUTS?"], caption_subs=[["tee, ay, ess, two, ar, thirty eight", "TAS2R38"]], scenes=[
 dict(type="title_slam", params=dict(top="SPROUT HATER?", big="IT'S IN|YOUR GENES", character=C("blob", color="green", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="BITTER RECEPTOR", character=C("blob", color="pink"), labels=[dict(text="bitter sensor", cue="taste receptors", side="left", color="teal"), dict(text="TAS2R38", cue="tee, ay, ess", side="right", color="yellow")]), cues={}),
 dict(type="list_cards", params=dict(title="GLUCOSINOLATES", items=[dict(label="sprouts", kind="blob", color="green"), dict(label="cabbage", kind="blob", color="teal"), dict(label="broccoli", kind="blob", color="green")]), cues=dict(i0="Sprouts", i1="cabbage", i2="broccoli")),
 dict(type="compare_cards", params=dict(title="GENE VERSIONS", cards=[dict(title="SENSITIVE", value="strong", sub="grabs bitterness", color="red"), dict(title="INSENSITIVE", value="weak", sub="barely reacts", color="teal")], marks=["none", "none"]), cues=dict(c0="grabs these bitter", c1="barely react")),
 dict(type="stat_stamp", params=dict(title="2006 STUDY", value="MORE BITTER", caption="with two sensitive copies", character=C("blob", color="green", mood="worried"), citation="Sandell & Breslin, Curr Biol (2006)"), cues=dict(value="more bitter")),
 dict(type="compare_cards", params=dict(title="SAME TABLE", cards=[dict(title="YOU", value="yuck!", sub="very bitter", color="red"), dict(title="THEM", value="fine", sub="barely bitter", color="teal")], marks=["none", "none"]), cues=dict(c0="two people", c1="very different")),
 dict(type="character_scene", params=dict(title="PLOT TWIST", character=C("blob", color="green", mood="happy"), stamps=[S("MILDER NOW", "sprouts are milder"), S("1990s DISCOVERY", "Dutch scientists", "teal", 1420, 64)]), cues={}),
 dict(type="chain_reaction", params=dict(title="BREEDING", citation="NPR (2019)", items=[C("blob", color="green", label="bitter", mood="worried"), C("blob", color="yellow", label="crossbred"), C("blob", color="green", label="tastier now", mood="happy")]), cues=dict(c0="Breeders", c1="milder varieties", c2="taste better")),
 dict(type="outro_loop", params=dict(big="IT'S JUST|YOUR DNA", prompt="TEAM SPROUTS?", character=C("blob", color="green", mood="happy")), cues=dict(big="your DNA", prompt="team sprouts")),
])

B["36_smell_memory"] = dict(loop_title=["SMELLS LIKE", "CHRISTMAS"], caption_subs=[["Proost", "Proust"]], scenes=[
 dict(type="title_slam", params=dict(top="ONE SNIFF", big="TIME|TRAVEL", character=C("brain", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="INSIDE YOUR NOSE", character=C("blob", color="pink"), labels=[dict(text="molecules", cue="scent molecules", side="left", color="teal"), dict(text="nerve cells", cue="nerve cells", side="right", color="yellow")]), cues={}),
 dict(type="labelled_diagram", params=dict(title="OLFACTORY BULB", character=C("brain"), labels=[dict(text="smell centre", cue="smell centre", side="right", color="yellow"), dict(text="above nose", cue="just above your nose", side="left", color="teal", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="THE SHORTCUT", cards=[dict(title="OTHER SENSES", value="relay", sub="via the thalamus", color="grey"), dict(title="SMELL", value="direct", sub="more of a shortcut", color="teal")], marks=["none", "tick"]), cues=dict(c0="Here's the key", c1="Smell takes", marks="shortcut")),
 dict(type="labelled_diagram", params=dict(title="WIRED TOGETHER", character=C("brain"), labels=[dict(text="amygdala", cue="amygdala", side="left", color="pink"), dict(text="emotion", cue="handles emotion", side="left", color="pink", dy=160), dict(text="hippocampus", cue="hippocampus", side="right", color="yellow"), dict(text="memory", cue="form memories", side="right", color="yellow", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="INSTANT LINK", items=[C("gas", color="purple", label="scent"), C("heart", label="feeling first"), C("brain", label="then memory", mood="shock")]), cues=dict(c0="smells and feelings", c1="hit you with a feeling", c2="before you know")),
 dict(type="stat_stamp", params=dict(title="SMELL MEMORIES", value="MORE EMOTIONAL", caption="often from childhood", character=C("brain", mood="happy"), citation="Willander & Larsson (2006)"), cues=dict(value="more emotional")),
 dict(type="character_scene", params=dict(title="THE PROUST EFFECT", character=C("blob", color="orange", mood="happy"), stamps=[S("FRENCH WRITER", "French writer"), S("CAKE + TEA", "cake dipped in tea", "teal", 1420, 70)]), cues={}),
 dict(type="outro_loop", params=dict(big="SMELLS LIKE|HOME", prompt="WHAT SMELL?", character=C("brain", mood="happy")), cues=dict(big="smell like home", prompt="What smell takes")),
])

B["37_funny_bone"] = dict(loop_title=["YOUR FUNNY BONE", "ISN'T A BONE"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="OUCH!", big="IT'S NOT|A BONE", character=C("hand", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="THE ULNAR NERVE", character=C("hand"), labels=[dict(text="from neck", cue="from your neck", side="left", color="teal", dy=-160), dict(text="down arm", cue="down your arm", side="right", color="yellow"), dict(text="into hand", cue="into your hand", side="left", color="pink", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="DEEP vs SHALLOW", cards=[dict(title="MOST NERVES", value="deep", sub="muscle & fat on top", color="teal"), dict(title="AT THE ELBOW", value="shallow", sub="near the surface", color="red")], marks=["tick", "cross"]), cues=dict(c0="buried deep", c1="at your elbow", marks="close to the surface")),
 dict(type="labelled_diagram", params=dict(title="THE GROOVE", character=C("blob", color="white"), labels=[dict(text="bony bump", cue="bony bump", side="left", color="white"), dict(text="inner elbow", cue="inner side", side="right", color="yellow"), dict(text="just skin", cue="just skin", side="left", color="pink", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE ZING", items=[C("blob", color="white", label="knock", mood="shock"), C("gas", color="yellow", label="squashed", mood="shock"), C("brain", label="signal burst", mood="shock")]), cues=dict(c0="knock that spot", c1="squash the nerve", c2="burst of signals")),
 dict(type="character_scene", params=dict(title="WRONG ADDRESS", character=C("brain", mood="worried"), stamps=[S("LITTLE FINGER", "little finger"), S("HALF RING FINGER", "half your ring finger", "teal", 1420, 64)]), cues={}),
 dict(type="character_scene", params=dict(title="BRAIN TRICKED", character=C("brain", mood="worried"), moods=[["been tricked", "shock"]], stamps=[S("TINGLE DOWN ARM", "tingling shoots"), S("TRICKED!", "been tricked", "red", 1420, 80)]), cues={}),
 dict(type="question", params=dict(text="WHY 'FUNNY'?", character=C("brain", mood="worried"), mood_after="happy", stamps=[S("HUMERUS PUN?", "pun on humerus", "teal")]), cues=dict(text="As for the name", react="popular idea")),
 dict(type="outro_loop", params=dict(big="NOT FUNNY.|NOT A BONE.", prompt="LAST TIME YOU HIT IT?", character=C("hand", mood="happy")), cues=dict(big="not a bone", prompt="When did you last")),
])

B["38_cold_pee"] = dict(loop_title=["COLD MAKES", "YOU PEE"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="NEED THE LOO?", big="BLAME|THE COLD", character=C("blob", color="yellow", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="IT HAS A NAME", value="COLD DIURESIS", caption="kidneys make more urine", character=C("drop", mood="shock")), cues=dict(value="cold diuresis")),
 dict(type="chain_reaction", params=dict(title="SAVE HEAT", items=[C("blob", color="blue", label="feeling cold", mood="worried"), C("blob", color="red", label="skin vessels"), C("blob", color="orange", label="heat saved", mood="happy")]), cues=dict(c0="stay warm", c1="blood vessels", c2="save heat")),
 dict(type="labelled_diagram", params=dict(title="BLOOD SHIFT", character=C("heart"), labels=[dict(text="into core", cue="into your core", side="left", color="yellow"), dict(text="more blood", cue="more blood around", side="right", color="red"), dict(text="big vessels", cue="big vessels", side="left", color="pink", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="EXTRA VOLUME", character=C("heart", mood="worried"), stamps=[S("SENSORS NOTICE", "notice that extra volume"), S("TOO MUCH FLUID?", "too much fluid", "red", 1420, 64)]), cues={}),
 dict(type="question", params=dict(text="WHICH HORMONES?", character=C("brain", mood="worried"), mood_after="chill", stamps=[S("DUMP SOME FLUID", "get rid of some", "teal", 1300, 80), S("STILL STUDIED", "still working out", "yellow", 1420, 64)]), cues=dict(text="which hormones", react="which hormones")),
 dict(type="chain_reaction", params=dict(title="THE RESULT", items=[C("blob", color="red", label="filtering"), C("drop", label="bladder fills"), C("blob", color="yellow", label="toilet!", mood="shock")]), cues=dict(c0="kidneys filter", c1="bladder fills", c2="need a toilet")),
 dict(type="list_cards", params=dict(title="ALSO IN COLD WATER", items=[dict(label="cold water", kind="blob", color="blue"), dict(label="swimmers", kind="drop"), dict(label="divers", kind="bubble")]), cues=dict(i0="cold water", i1="Swimmers", i2="divers")),
 dict(type="outro_loop", params=dict(big="BODY|PLUMBING", prompt="DOES COLD GET YOU?", character=C("blob", color="yellow", mood="happy")), cues=dict(big="rebalancing its plumbing", prompt="Does the cold get you")),
])

B["39_chapped_lips"] = dict(loop_title=["WHY LIPS", "CHAP"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="CRACKED LIPS?", big="THEY'RE MISSING|SOMETHING", character=C("blob", color="pink", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="compare_cards", params=dict(title="OIL GLANDS", cards=[dict(title="SKIN", value="plenty", sub="natural moisturiser", color="teal"), dict(title="LIPS", value="~none", sub="almost none", color="red")], marks=["tick", "cross"]), cues=dict(c0="oil glands", c1="red part of your lips", marks="almost none")),
 dict(type="labelled_diagram", params=dict(title="LIP SKIN", character=C("blob", color="pink"), labels=[dict(text="thinner", cue="much thinner", side="left", color="yellow"), dict(text="weak barrier", cue="weaker outer barrier", side="right", color="red"), dict(text="water escapes", cue="water escapes", side="left", color="blue", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="WHY LIPS LOOK RED", character=C("blob", color="pink", mood="happy"), stamps=[S("BLOOD SHOWING", "blood vessels showing", "pink")]), cues={}),
 dict(type="compare_cards", params=dict(title="WINTER DRYNESS", cards=[dict(title="OUTSIDE", value="dry", sub="cold air", color="blue"), dict(title="INSIDE", value="dry", sub="central heating", color="orange")], marks=["cross", "cross"]), cues=dict(c0="cold air outside", c1="central heating", marks="both very dry")),
 dict(type="list_cards", params=dict(title="MAKES IT WORSE", items=[dict(label="wind", kind="gas"), dict(label="sun", kind="blob", color="yellow"), dict(label="mouth breathing", kind="lungs")]), cues=dict(i0="Wind", i1="sun", i2="breathing through")),
 dict(type="myth_x", params=dict(claim="Licking helps", verdict="DRIER!", verdict_color="red", character=C("blob", color="pink")), cues=dict(claim="Licking your lips", strike="saliva evaporates", verdict="even drier")),
 dict(type="list_cards", params=dict(title="DERMATOLOGIST TIPS", items=[dict(label="plain lip balm", kind="blob", color="pink"), dict(label="fragrance free", kind="blob", color="white"), dict(label="stop licking", kind="blob", color="red")]), cues=dict(i0="simple", i1="fragrance free", i2="licking habit")),
 dict(type="outro_loop", params=dict(big="NO BUILT-IN|MOISTURISER", prompt="LIP LICKER?", character=C("blob", color="pink", mood="happy")), cues=dict(big="own moisturiser", prompt="lip licker")),
])

B["40_brain_energy"] = dict(loop_title=["YOUR HUNGRY", "BRAIN"], caption_subs=[["two percent", "2%"], ["one point four", "1.4"], ["twenty watts", "20 watts"], ["a hundred and twenty grams", "120 grams"], ["forty percent", "40%"]], scenes=[
 dict(type="title_slam", params=dict(top="2% OF YOUR WEIGHT", big="USES ~20%|OF YOUR ENERGY", character=C("brain", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="BRAIN WEIGHT", value="~1.4 KG", caption="a huge share for its size", character=C("brain", mood="shock")), cues=dict(value="one point four")),
 dict(type="stat_stamp", params=dict(title="POWER", value="~20 WATTS", caption="like a dim light bulb", character=C("brain", mood="sleepy"), stamps=[S("NEVER SWITCHES OFF", "never switches off", "teal", 1385, 60)]), cues=dict(value="twenty watts")),
 dict(type="labelled_diagram", params=dict(title="ION PUMPS", character=C("cell", color="purple"), labels=[dict(text="signals", cue="sending signals", side="left", color="teal"), dict(text="tiny pumps", cue="Tiny pumps", side="right", color="yellow"), dict(text="nonstop", cue="nonstop", side="left", color="pink", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="EVERY SIGNAL", items=[C("brain", label="signal fires"), C("gas", color="yellow", label="ions rush"), C("blob", color="purple", label="pumps reset", mood="worried")]), cues=dict(c0="Every signal", c1="rush back", c2="reset them")),
 dict(type="counter", params=dict(title="MAIN FUEL: GLUCOSE", citation="Berg, Biochemistry", **{"from": 0, "to": 120}, unit=" G", sub="of glucose a day", character=C("brain", mood="happy")), cues=dict(start="Textbooks", end="twenty grams")),
 dict(type="myth_x", params=dict(claim="Puzzles burn more", verdict="BARELY", verdict_color="red", character=C("brain", mood="chill")), cues=dict(claim="hard puzzle", strike="barely changes", verdict="background activity")),
 dict(type="stat_stamp", params=dict(title="AROUND AGE FIVE", value="40%+", caption="of a child's energy", character=C("brain", mood="happy"), citation="Kuzawa et al., PNAS (2014)"), cues=dict(value="forty percent")),
 dict(type="outro_loop", params=dict(big="THE HUNGRIEST|ORGAN", prompt="DID YOU KNOW?", character=C("brain", mood="happy")), cues=dict(big="hungriest organ", prompt="Did you know")),
])

# two-stamp scenes: keep both stamps clear of the captions
for b in B.values():
    for sc in b["scenes"]:
        st = sc["params"].get("stamps", [])
        if len(st) == 2 and st[1]["y"] >= 1400:
            st[0]["y"] = 1300; st[0]["size"] = min(st[0].get("size", 90), 80); st[1]["y"] = 1405; st[1]["size"] = min(st[1].get("size", 70), 64)
# --- validate every cue phrase against the VOICE text (same sentence, case-insensitive) ---
S_ = json.load(open("batch4_voice.json"))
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
