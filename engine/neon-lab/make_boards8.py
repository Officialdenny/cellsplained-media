import json, re, sys
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
B = {}
GOLD = [1.0, 0.80, 0.25]

B["77_BOXING-DAY_bloated"] = dict(loop_title=["WHY YOU FEEL", "BLOATED"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BOXING DAY", top_color="green", big="WHY SO|BLOATED?", character=C("stomach", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="compare_cards", params=dict(title="1. STRETCH", cards=[dict(title="EMPTY", value="fist", sub="about fist-sized", color="teal"), dict(title="CHRISTMAS", value="HUGE", sub="stretches to fit", color="red")], marks=["none", "tick"]), cues=dict(c0="empty stomach", c1="can stretch", marks="and more")),
 dict(type="character_scene", params=dict(title="STRETCH SENSORS", character=C("stomach", mood="worried"), stamps=[S("I'M FULL!", "you're full", "yellow"), S("SENSORS SHOUTING", "sensors shouting", "red", 1420, 64)]), cues={}),
 dict(type="chain_reaction", params=dict(title="2. AIR", items=[C("blob", color="pink", label="eat fast"), C("gas", color="teal", label="swallow air"), C("stomach", label="trapped", mood="worried")]), cues=dict(c0="eat fast", c1="swallow extra air", c2="trapped in your gut")),
 dict(type="labelled_diagram", params=dict(title="3. GUT BACTERIA", character=C("blob", color="green", mood="happy"), labels=[dict(text="trillions", cue="Trillions", side="left", color="green"), dict(text="love fibre", cue="love fibre", side="right", color="yellow"), dict(text="sprouts", cue="sprouts", side="left", color="green", dy=160), dict(text="beans", cue="beans", side="right", color="orange", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="GAS!", character=C("blob", color="green", mood="happy"), orbit=dict(kind="gas", count=6, radius=270, color="green"), orbit_cue="release gas", stamps=[S("HOURS LATER", "hours after the meal", "yellow", 1385, 70)]), cues={}),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 4}, unit="HRS", character=C("stomach", mood="sleepy"), mood_end="chill", stamps=[S("IT VARIES", "for a while", "teal", 1425, 64)]), cues=dict(start="a few hours", end="hang around")),
 dict(type="list_cards", params=dict(title="WHAT HELPS", items=[dict(label="eat slowly", kind="blob", color="teal"), dict(label="less air", kind="gas", color="teal"), dict(label="gentle walk", kind="blob", color="green"), dict(label="gas moves", kind="stomach", color="pink")]), cues=dict(i0="Eating slowly", i1="less air", i2="gentle walk", i3="gas move")),
 dict(type="outro_loop", params=dict(big="STRETCH, AIR|& BACTERIA", prompt="HOW BLOATED ARE YOU?", character=C("stomach", mood="happy")), cues=dict(big="stretch, air and bacteria", prompt="How bloated")),
])

B["78_why_eyebrows"] = dict(loop_title=["WHY YOU HAVE", "EYEBROWS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="NOT JUST LOOKS", big="WHY|EYEBROWS?", character=C("blob", color="orange", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="JOB 1: RAIN", items=[C("drop", label="sweat & rain"), C("blob", color="orange", label="forehead"), C("blob", color="teal", label="eyebrows", mood="happy")]), cues=dict(c0="sweat or get caught", c1="down your forehead", c2="Job one")),
 dict(type="labelled_diagram", params=dict(title="BUILT-IN GUTTER", character=C("blob", color="orange", mood="happy"), labels=[dict(text="arch shape", cue="arch shape", side="left", color="yellow"), dict(text="hair direction", cue="direction the hairs grow", side="right", color="teal"), dict(text="to the sides", cue="to the sides", side="left", color="green", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="WHY IT MATTERS", character=C("drop", mood="worried"), stamps=[S("SALTY = STINGS", "salty and stings", "red"), S("SPOT DANGER", "spot danger", "yellow", 1420, 64)]), cues={}),
 dict(type="stat_stamp", params=dict(title="JOB 2", value="FACE TALK", caption="eyebrows say a lot", character=C("blob", color="orange", mood="happy")), cues=dict(value="talking without words")),
 dict(type="list_cards", params=dict(title="EYEBROW LANGUAGE", items=[dict(label="surprised", kind="blob", color="yellow"), dict(label="angry", kind="blob", color="red"), dict(label="hello!", kind="hand", color="pink"), dict(label="no words", kind="brain", color="pink")]), cues=dict(i0="look surprised", i1="look angry", i2="say hello", i3="say hello")),
 dict(type="compare_cards", params=dict(title="THE STUDY", citation="Sadr et al., Perception (2003)", cards=[dict(title="NO EYES", value="easier", sub="still recognised", color="teal"), dict(title="NO BROWS", value="harder", sub="hard to recognise", color="red")], marks=["none", "tick"]), cues=dict(c0="famous faces", c1="eyebrows removed", marks="eyes removed")),
 dict(type="character_scene", params=dict(title="IT'S YOU!", character=C("blob", color="orange", mood="happy"), stamps=[S("FRAME YOUR FACE", "frame your whole face", "yellow", 1385, 70)]), cues={}),
 dict(type="outro_loop", params=dict(big="RAIN SHIELDS|& MESSAGES", prompt="ONE EYEBROW UP?", character=C("blob", color="orange", mood="happy")), cues=dict(big="rain shields", prompt="raise just one")),
])

B["79_bruise_colours"] = dict(loop_title=["WHY BRUISES", "CHANGE COLOUR"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="RED. PURPLE. GREEN.", top_color="pink", big="RAINBOW|BRUISE?", character=C("blob", color="purple", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="THE BUMP", items=[C("hand", label="bump!"), C("blob", color="red", label="vessels pop"), C("drop", label="blood leaks", mood="worried")]), cues=dict(c0="bump yourself", c1="capillaries break", c2="leak blood")),
 dict(type="compare_cards", params=dict(title="DAY ONE", cards=[dict(title="FRESH", value="red", sub="oxygen-rich", color="red"), dict(title="SOON", value="purple", sub="loses oxygen", color="purple")], marks=["none", "tick"]), cues=dict(c0="red at first", c1="loses oxygen", marks="blue or purple")),
 dict(type="character_scene", params=dict(title="CLEAN-UP CREW", character=C("blob", color="teal", mood="happy"), orbit=dict(kind="drop", count=6, radius=270, color="red"), orbit_cue="breaking down haemoglobin", stamps=[S("HAEMOGLOBIN", "haemoglobin", "red")]), cues={}),
 dict(type="stat_stamp", params=dict(title="STAGE 2", value="GREEN", color="green", caption="biliverdin", character=C("blob", color="green", mood="shock")), cues=dict(value="greenish colour")),
 dict(type="stat_stamp", params=dict(title="STAGE 3", value="YELLOW", color="yellow", caption="bilirubin", character=C("blob", color="yellow", mood="happy")), cues=dict(value="bilirubin")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 4}, unit="WEEKS", character=C("blob", color="yellow", mood="happy"), mood_end="happy", stamps=[S("CAN TAKE LONGER", "four weeks", "teal", 1425, 64)]), cues=dict(start="Most bruises", end="two to four weeks")),
 dict(type="character_scene", params=dict(title="BRUISE EASILY?", character=C("hand", mood="worried"), stamps=[S("THINNER SKIN", "thinner with age", "yellow", 1385, 70)]), cues={}),
 dict(type="outro_loop", params=dict(big="ONE COLOUR|AT A TIME", prompt="WORST BRUISE?", character=C("blob", color="purple", mood="happy")), cues=dict(big="one colour at a time", prompt="worst bruise")),
])

B["80_why_blush"] = dict(loop_title=["WHY YOU", "BLUSH"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="AWKWARD...", top_color="pink", big="WHY DO|WE BLUSH?", character=C("blob", color="pink", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="EMBARRASSED", items=[C("brain", label="oh no!", mood="shock"), C("drop", color="red", label="adrenaline"), C("heart", label="alarm on", mood="worried")]), cues=dict(c0="feel embarrassed", c1="releases adrenaline", c2="handles stress")),
 dict(type="character_scene", params=dict(title="VESSELS WIDEN", character=C("blob", color="red", mood="shock"), stamps=[S("MORE BLOOD", "More blood flows", "red"), S("RED + WARM", "feel warm", "yellow", 1420, 64)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="WHY CHEEKS?", character=C("blob", color="pink", mood="worried"), labels=[dict(text="packed vessels", cue="packed with blood vessels", side="left", color="red"), dict(text="near surface", cue="close to the surface", side="right", color="yellow")]), cues={}),
 dict(type="myth_x", params=dict(claim="Just stop it", verdict="WORSE!", verdict_color="red", character=C("blob", color="red", mood="worried"), stamps=[S("EARS, NECK TOO", "ears, neck", "yellow", 1385, 64)]), cues=dict(claim=0.1, strike="trying to stop", verdict="make it worse")),
 dict(type="stat_stamp", params=dict(title="DARWIN SAID", value="MOST HUMAN", size=150, caption="of all expressions", character=C("blob", color="pink", mood="happy"), citation="Darwin (1872)"), cues=dict(value="most human")),
 dict(type="character_scene", params=dict(title="WHY BLUSH?", character=C("blob", color="pink", mood="worried"), moods=[["silent apology", "happy"]], stamps=[S("SILENT SORRY", "silent apology", "yellow")]), cues={}),
 dict(type="compare_cards", params=dict(title="THE STUDY", citation="Dijk et al. (2011)", cards=[dict(title="NO BLUSH", value="less", sub="less trusted", color="grey"), dict(title="BLUSHED", value="trusted", sub="more trustworthy", color="pink")], marks=["none", "tick"]), cues=dict(c0="blushed after a mistake", c1="more trustworthy", marks="didn't")),
 dict(type="outro_loop", params=dict(big="BLUSHING|HELPS YOU", prompt="DO YOU BLUSH EASILY?", character=C("blob", color="pink", mood="happy")), cues=dict(big="helping you", prompt="blush easily")),
])

B["81_fingerprints"] = dict(loop_title=["WHY YOU HAVE", "FINGERPRINTS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="LOOK CLOSER", big="ONE OF|A KIND", character=C("hand", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="counter", params=dict(title="IN THE WOMB", **{"from": 10, "to": 17}, unit=" WEEKS", sub="prints are finished", character=C("blob", color="pink", mood="happy")), cues=dict(start="ten weeks", end="seventeen weeks")),
 dict(type="chain_reaction", params=dict(title="HOW THEY FORM", items=[C("blob", color="pink", label="skin layers"), C("gas", color="teal", label="signals"), C("blob", color="yellow", label="ridge waves", mood="happy")]), cues=dict(c0="grows in layers", c1="chemical signals", c2="in waves")),
 dict(type="list_cards", params=dict(title="THE PATTERN", items=[dict(label="genes", kind="blob", color="teal"), dict(label="randomness", kind="blob", color="yellow"), dict(label="womb position", kind="blob", color="pink"), dict(label="growth speed", kind="hand", color="orange")]), cues=dict(i0="your genes", i1="random things", i2="position in the womb", i3="how fast")),
 dict(type="compare_cards", params=dict(title="IDENTICAL TWINS", cards=[dict(title="GENES", value="same", sub="identical DNA", color="teal"), dict(title="PRINTS", value="different", sub="never match", color="yellow")], marks=["none", "tick"]), cues=dict(c0="identical twins", c1="different prints", marks="different prints")),
 dict(type="myth_x", params=dict(claim="Just for grip", verdict="DEBATED", verdict_color="yellow", character=C("hand", mood="confused"), stamps=[S("STILL DEBATING", "still debating", "teal", 1385, 64)]), cues=dict(claim=0.1, strike="don't always improve", verdict="smooth surfaces")),
 dict(type="character_scene", params=dict(title="BETTER TOUCH?", character=C("hand", mood="happy"), stamps=[S("FEEL VIBRATIONS", "tiny vibrations", "yellow"), S("FEEL TEXTURE", "texture", "teal", 1420, 64)]), cues={}),
 dict(type="stat_stamp", params=dict(title="FOR LIFE", value="SAME PATTERN", size=140, caption="they grow back the same", character=C("hand", mood="happy")), cues=dict(value="whole life")),
 dict(type="outro_loop", params=dict(big="ONLY YOURS", prompt="LOOPS OR WHORLS?", character=C("hand", mood="happy")), cues=dict(big="no one else", prompt="loops, whorls")),
])

B["82_breathe_swallow"] = dict(loop_title=["WHY YOU CAN'T", "BREATHE & SWALLOW"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY THIS", big="SWALLOW|+ BREATHE", character=C("blob", color="teal", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="SHARED TUBE", character=C("blob", color="teal", mood="happy"), labels=[dict(text="food", cue="food", side="left", color="orange"), dict(text="air", cue="air", side="right", color="teal"), dict(text="same tube", cue="same tube", side="left", color="yellow", dy=160)]), cues={}),
 dict(type="compare_cards", params=dict(title="THEN IT SPLITS", cards=[dict(title="FOOD PIPE", value="stomach", sub="for food", color="orange"), dict(title="WINDPIPE", value="lungs", sub="for air", color="teal")], marks=["none", "none"]), cues=dict(c0="your stomach", c1="your lungs")),
 dict(type="stat_stamp", params=dict(title="THE GUARD", value="EPIGLOTTIS", size=140, caption="a tiny flap", character=C("blob", color="pink", mood="happy")), cues=dict(value="epiglottis")),
 dict(type="chain_reaction", params=dict(title="EVERY SWALLOW", items=[C("blob", color="pink", label="voice box up"), C("blob", color="teal", label="flap down"), C("lungs", label="lid on!", mood="happy")]), cues=dict(c0="voice box lifts", c1="folds down", c2="like a lid")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 1}, unit="SEC", character=C("lungs", mood="chill"), mood_end="happy", stamps=[S("AUTOMATIC", "automatic", "teal", 1425, 64)]), cues=dict(start="breathing pauses", end="about a second")),
 dict(type="character_scene", params=dict(title="WRONG WAY!", character=C("blob", color="teal", mood="happy"), moods=[["timing can slip", "shock"]], stamps=[S("LAUGH + EAT", "laugh or talk", "yellow"), S("WRONG WAY", "wrong way", "red", 1420, 64)]), cues={}),
 dict(type="character_scene", params=dict(title="COUGH!", character=C("lungs", mood="shock"), boom="powerful cough", stamps=[S("PROTECTING LUNGS", "protecting your lungs", "teal", 1385, 64)]), cues={}),
 dict(type="outro_loop", params=dict(big="TRAFFIC|CONTROL", prompt="DID YOU TRY IT?", character=C("blob", color="teal", mood="happy")), cues=dict(big="traffic control", prompt="try it")),
])

B["83_why_snore"] = dict(loop_title=["WHY PEOPLE", "SNORE"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="ZZZZRRRK!", big="NOT THE|NOSE", character=C("blob", color="purple", mood="sleepy", mood_after="sleepy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="character_scene", params=dict(title="AWAKE", character=C("blob", color="teal", mood="happy"), stamps=[S("AIRWAY OPEN", "nice and open", "teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="ASLEEP", items=[C("brain", label="sleep", mood="sleepy"), C("blob", color="pink", label="relax", mood="sleepy"), C("blob", color="purple", label="narrows", mood="worried")]), cues=dict(c0="fall asleep", c1="muscles relax", c2="airway narrows")),
 dict(type="character_scene", params=dict(title="FLAP FLAP", character=C("gas", color="teal", mood="shock"), orbit=dict(kind="gas", count=6, radius=270, color="teal"), orbit_cue="rushes past", stamps=[S("SQUEEZE", "smaller gap", "yellow"), S("VIBRATE", "vibrate", "red", 1420, 70)]), cues={}),
 dict(type="labelled_diagram", params=dict(title="THE CULPRITS", character=C("blob", color="pink", mood="worried"), labels=[dict(text="soft palate", cue="soft palate", side="left", color="pink"), dict(text="roof of mouth", cue="roof of your mouth", side="right", color="yellow"), dict(text="uvula", cue="uvula", side="left", color="red", dy=160)]), cues={}),
 dict(type="myth_x", params=dict(claim="Sleep on back", verdict="WORSE", verdict_color="red", character=C("blob", color="purple", mood="sleepy"), stamps=[S("GRAVITY", "gravity", "teal", 1385, 64)]), cues=dict(claim=0.1, strike="makes it worse", verdict="gravity")),
 dict(type="chain_reaction", params=dict(title="GOT A COLD?", items=[C("blob", color="green", label="blocked", mood="worried"), C("gas", color="teal", label="mouth air"), C("blob", color="purple", label="snore!", mood="sleepy")]), cues=dict(c0="blocked nose", c1="through your mouth", c2="worse too")),
 dict(type="character_scene", params=dict(title="WHEN TO CHECK", character=C("blob", color="purple", mood="worried"), stamps=[S("REALLY COMMON", "really common", "teal"), S("GASPING? SEE A DOCTOR", "seeing a doctor", "yellow", 1420, 56)]), cues={}),
 dict(type="outro_loop", params=dict(big="FLOPPY|THROAT", prompt="LOUDEST SNORER?", character=C("blob", color="purple", mood="sleepy")), cues=dict(big="floppy throat", prompt="snores loudest")),
])

B["84_belly_button"] = dict(loop_title=["WHAT YOUR BELLY", "BUTTON IS"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="YOUR FIRST", big="SCAR", character=C("blob", color="orange", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="list_cards", params=dict(title="THE CORD", items=[dict(label="food", kind="blob", color="orange"), dict(label="oxygen", kind="gas", color="teal"), dict(label="waste out", kind="drop", color="purple"), dict(label="lifeline", kind="heart", color="red")]), cues=dict(i0="carried food", i1="oxygen", i2="took waste away", i3="umbilical cord")),
 dict(type="character_scene", params=dict(title="BUILT HERE", character=C("blob", color="pink", mood="happy"), stamps=[S("SUPPLY LINE", "supplies sent", "yellow")]), cues={}),
 dict(type="chain_reaction", params=dict(title="BORN!", items=[C("blob", color="pink", label="baby!", mood="happy"), C("lungs", label="breathes", mood="happy"), C("stomach", label="feeds", mood="happy")]), cues=dict(c0="were born", c1="breathe", c2="feed on your own")),
 dict(type="myth_x", params=dict(claim="Cutting hurts", verdict="PAINLESS", verdict_color="teal", character=C("blob", color="pink", mood="happy")), cues=dict(claim=0.1, strike="doesn't hurt", verdict="no nerves")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 14}, unit="DAYS", character=C("blob", color="orange", mood="chill"), mood_end="happy", stamps=[S("STUMP FALLS OFF", "fell off", "yellow", 1425, 64)]), cues=dict(start="small stump", end="belly button")),
 dict(type="compare_cards", params=dict(title="INNIE OR OUTIE?", cards=[dict(title="INNIE", value="most", sub="most people", color="teal"), dict(title="OUTIE", value="some", sub="fewer people", color="orange")], marks=["tick", "none"], stamps=[S("NOT THE CUT", "isn't down to how", "red", 1395, 64)]), cues=dict(c0="innie", c1="outie", marks="Most people")),
 dict(type="character_scene", params=dict(title="HOW IT HEALED", character=C("blob", color="orange", mood="happy"), stamps=[S("SKIN + SCAR TISSUE", "scar tissue", "yellow", 1385, 64)]), cues={}),
 dict(type="outro_loop", params=dict(big="FIRST|LIFELINE", prompt="INNIE OR OUTIE?", character=C("blob", color="orange", mood="happy")), cues=dict(big="first lifeline", prompt="Innie or outie")),
])

B["85_chilli_hot"] = dict(loop_title=["WHY CHILLI", "FEELS HOT"], caption_subs=[["two thousand and twenty one", "2021"]], scenes=[
 dict(type="title_slam", params=dict(top="MOUTH ON FIRE?", top_color="red", big="NOTHING'S|BURNING", character=C("blob", color="red", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="THE CULPRIT", value="CAPSAICIN", size=140, color="red", caption="hotter chilli = more of it", character=C("blob", color="red", mood="happy")), cues=dict(value="capsaicin")),
 dict(type="character_scene", params=dict(title="HEAT SENSORS", character=C("blob", color="orange", mood="worried"), stamps=[S("DANGER: HOT", "dangerously hot", "red"), S("SCALDING DRINK", "scalding drink", "yellow", 1420, 64)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE TRICK", items=[C("blob", color="red", label="capsaicin"), C("blob", color="orange", label="sensor on"), C("brain", label="BURNING!", mood="shock")]), cues=dict(c0="Capsaicin switches", c1="like a key", c2="says burning")),
 dict(type="stat_stamp", params=dict(title="NOBEL PRIZE", value="2021", size=170, color=GOLD, caption="for finding heat sensors", character=C("brain", mood="happy"), citation="Nobel Prize in Physiology or Medicine (2021)"), cues=dict(value="Nobel Prize")),
 dict(type="list_cards", params=dict(title="BODY REACTS", items=[dict(label="sweat", kind="drop", color="teal"), dict(label="runny nose", kind="blob", color="green"), dict(label="watery eyes", kind="drop", color="blue"), dict(label="overheating!", kind="blob", color="red")]), cues=dict(i0="sweat", i1="nose might run", i2="eyes might water", i3="overheating")),
 dict(type="myth_x", params=dict(claim="Drink water", verdict="NOPE", verdict_color="red", character=C("drop", mood="worried"), stamps=[S("SPREADS IT", "spreads it around", "yellow", 1385, 70)]), cues=dict(claim=0.1, strike="doesn't help much", verdict="spreads it around")),
 dict(type="compare_cards", params=dict(title="TRY INSTEAD", cards=[dict(title="WATER", value="meh", sub="spreads it", color="blue"), dict(title="MILK", value="better", sub="washes it away", color="yellow")], marks=["none", "tick"]), cues=dict(c0="Milk or yoghurt", c1="fats and proteins", marks="wash the capsaicin")),
 dict(type="outro_loop", params=dict(big="HEAT|TRICK", prompt="SPICIEST FOOD?", character=C("blob", color="red", mood="happy")), cues=dict(big="trick played", prompt="spiciest food")),
])

B["86_eye_sleep"] = dict(loop_title=["WHAT'S THE SLEEP", "IN YOUR EYES?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="GOOD MORNING", big="EYE|CRUST?", character=C("blob", color="yellow", mood="sleepy", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="ITS REAL NAME", value="RHEUM", size=170, caption="pronounced 'room'", character=C("blob", color="yellow", mood="happy")), cues=dict(value="called rheum")),
 dict(type="list_cards", params=dict(title="WHAT'S IN IT", items=[dict(label="mucus", kind="drop", color="green"), dict(label="eyelid oils", kind="drop", color="yellow"), dict(label="skin cells", kind="blob", color="pink"), dict(label="dust", kind="gas", color="grey")]), cues=dict(i0="mucus", i1="oils", i2="skin cells", i3="dust")),
 dict(type="character_scene", params=dict(title="DAYTIME", character=C("blob", color="teal", mood="happy"), stamps=[S("BLINK = SWEEP", "every time you blink", "teal"), S("DRAINS AWAY", "drains with your tears", "yellow", 1420, 64)]), cues={}),
 dict(type="character_scene", params=dict(title="NIGHT TIME", character=C("blob", color="purple", mood="sleepy"), stamps=[S("NO BLINKING", "don't blink", "red"), S("COLLECTS IN CORNERS", "corners of your eyes", "yellow", 1420, 60)]), cues={}),
 dict(type="chain_reaction", params=dict(title="OVERNIGHT", items=[C("drop", label="wet gunk"), C("gas", color="teal", label="water leaves"), C("blob", color="yellow", label="crusty!", mood="shock")]), cues=dict(c0="Overnight", c1="evaporates", c2="crusty")),
 dict(type="myth_x", params=dict(claim="The sandman", verdict="MYTH", verdict_color="purple", character=C("blob", color="purple", mood="sleepy")), cues=dict(claim=0.1, strike="sprinkled sand", verdict="nickname")),
 dict(type="compare_cards", params=dict(title="NORMAL OR NOT?", cards=[dict(title="A LITTLE", value="normal", sub="every morning", color="teal"), dict(title="LOTS + SORE", value="check", sub="pharmacist or GP", color="red")], marks=["tick", "none"]), cues=dict(c0="A little crust", c1="lots of sticky", marks="is normal")),
 dict(type="outro_loop", params=dict(big="LAST NIGHT'S|CLEANING", prompt="DO YOU GET IT?", character=C("blob", color="yellow", mood="happy")), cues=dict(big="last night's cleaning", prompt="wake up with it")),
])

B["87_nails_grow"] = dict(loop_title=["WHY FINGERNAILS", "GROW FASTER"], caption_subs=[["three and a half millimetres", "3.5 mm"], ["one and a half millimetres", "1.5 mm"]], scenes=[
 dict(type="title_slam", params=dict(top="FINGERS vs TOES", big="2X|FASTER", character=C("hand", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="compare_cards", params=dict(title="PER MONTH", cards=[dict(title="FINGERNAILS", value="3.5mm", sub="about a month", color="teal"), dict(title="TOENAILS", value="1.5mm", sub="much slower", color="orange")], marks=["tick", "none"]), cues=dict(c0="Fingernails grow", c1="Toenails", marks="one and a half")),
 dict(type="labelled_diagram", params=dict(title="THE NAIL FACTORY", character=C("hand", mood="happy"), labels=[dict(text="hidden base", cue="hidden under the skin", side="left", color="yellow"), dict(text="nail matrix", cue="nail matrix", side="right", color="teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="HOW IT GROWS", items=[C("blob", color="pink", label="new cells"), C("hand", label="push out"), C("blob", color="yellow", label="harden", mood="happy")]), cues=dict(c0="New cells", c1="push the older ones", c2="harden")),
 dict(type="list_cards", params=dict(title="WHY HANDS WIN", items=[dict(label="more blood", kind="heart", color="red"), dict(label="more use", kind="hand", color="pink"), dict(label="faster cells", kind="blob", color="teal"), dict(label="speed!", kind="blob", color="yellow")]), cues=dict(i0="blood flow", i1="use", i2="grow faster", i3="grow faster")),
 dict(type="character_scene", params=dict(title="FAVOURITE HAND?", character=C("hand", mood="happy"), stamps=[S("DOMINANT HAND", "dominant hand", "yellow"), S("NOT PROVEN", "don't all agree", "teal", 1420, 64)]), cues={}),
 dict(type="compare_cards", params=dict(title="WHOLE NEW NAIL", cards=[dict(title="FINGER", value="4-6 mo", sub="months", color="teal"), dict(title="BIG TOE", value="1 yr+", sub="or longer", color="orange")], marks=["none", "none"]), cues=dict(c0="four to six months", c1="a year")),
 dict(type="character_scene", params=dict(title="AGE MATTERS", character=C("hand", mood="chill"), stamps=[S("FASTER WHEN YOUNG", "when you're young", "yellow", 1385, 64)]), cues={}),
 dict(type="outro_loop", params=dict(big="CELL|FACTORY", prompt="FINGERS OR TOES?", character=C("hand", mood="happy")), cues=dict(big="cell factory", prompt="fingers or toes")),
])

B["88_NEWYEAR_exercise_feel_good"] = dict(loop_title=["WHY EXERCISE", "FEELS GOOD"], caption_subs=[["NHS", "NHS"]], scenes=[
 dict(type="title_slam", params=dict(top="NEW YEAR", top_color="green", big="POST-WORKOUT|GLOW", big_color=GOLD, character=C("heart", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="character_scene", params=dict(title="HAPPY CHEMICALS", character=C("brain", mood="happy"), orbit=dict(kind="drop", count=6, radius=270, color="yellow"), orbit_cue="releases chemicals", stamps=[S("ENDORPHINS", "endorphins", "yellow")]), cues={}),
 dict(type="labelled_diagram", params=dict(title="ENDORPHINS", character=C("brain", mood="chill"), labels=[dict(text="painkillers", cue="natural painkillers", side="left", color="yellow"), dict(text="dull aches", cue="dull aches", side="right", color="teal"), dict(text="calm", cue="calm", side="left", color="green", dy=160)]), cues={}),
 dict(type="stat_stamp", params=dict(title="PLOT TWIST", value="ENDOCANNABINOIDS", size=110, caption="may matter more for the buzz", character=C("brain", mood="shock")), cues=dict(value="endocannabinoids")),
 dict(type="chain_reaction", params=dict(title="BLOOD FLOW", items=[C("heart", label="pumps more", mood="happy"), C("drop", color="red", label="more oxygen"), C("brain", label="brain boost", mood="happy")]), cues=dict(c0="boosts blood flow", c1="more oxygen", c2="brain and muscles")),
 dict(type="list_cards", params=dict(title="REGULAR EXERCISE", items=[dict(label="better mood", kind="brain", color="pink"), dict(label="less stress", kind="heart", color="red"), dict(label="better sleep", kind="blob", color="purple"), dict(label="feel good", kind="blob", color="yellow")]), cues=dict(i0="lift your mood", i1="reduce stress", i2="sleep better", i3="sleep better")),
 dict(type="myth_x", params=dict(claim="Need a marathon", verdict="NOPE", verdict_color="green", character=C("blob", color="green", mood="happy"), stamps=[S("BRISK WALK WORKS", "brisk walk", "yellow", 1385, 64)]), cues=dict(claim=0.1, strike="don't need", verdict="brisk walk")),
 dict(type="counter", params=dict(title="NHS GUIDE", citation="NHS physical activity guidelines", **{"from": 0, "to": 150}, unit=" MIN", sub="moderate activity a week", character=C("heart", mood="happy")), cues=dict(start="NHS suggests", end="twenty minutes a day")),
 dict(type="outro_loop", params=dict(big="BRAIN|REWARD", prompt="YOUR FITNESS GOAL?", character=C("heart", mood="happy")), cues=dict(big="rewarding you", prompt="fitness goal")),
])
# two-stamp scenes: keep both stamps clear of the captions
for b in B.values():
    for sc in b["scenes"]:
        st = sc["params"].get("stamps", [])
        if len(st) == 2 and st[1]["y"] >= 1400:
            st[0]["y"] = 1300; st[0]["size"] = min(st[0].get("size", 90), 80); st[1]["y"] = 1405; st[1]["size"] = min(st[1].get("size", 70), 64)
# --- validate every cue phrase against the VOICE text (same sentence, case-insensitive) ---
S_ = json.load(open("batch8_scripts.json"))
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
