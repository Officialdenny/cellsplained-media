import json, re, sys
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
B = {}

B["17_yawn"] = dict(loop_title=["DID YOU", "JUST YAWN?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY NOT TO YAWN", big="YOU'RE ABOUT|TO YAWN", character=C("blob", color="teal", mood_after="sleepy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="ANATOMY OF A YAWN", character=C("lungs"), labels=[dict(text="deep breath in", cue="deep breath in", side="left", color="teal"), dict(text="jaw wide open", cue="jaw wide open", side="right", color="yellow"), dict(text="quick breath out", cue="quick breath out", side="left", color="pink", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="EVEN BEFORE BIRTH", character=C("blob", color="pink", mood="sleepy"), stamps=[S("YAWNING IN THE WOMB", "in the womb", "pink", 1330, 80)]), cues={}),
 dict(type="question", params=dict(text="BUT WHY?", character=C("brain", mood="worried"), mood_after="chill", stamps=[S("STILL DEBATED", "still argue")]), cues=dict(text="But why", react="popular idea")),
 dict(type="chain_reaction", params=dict(title="THE BRAIN COOLER IDEA", citation="Gallup & Gallup (2007)", items=[C("blob", color="blue", label="cool air in"), C("heart", label="more blood flow"), C("brain", label="cooler brain", mood="happy")]), cues=dict(c0="cooler air", c1="blood flow", c2="fan for your brain")),
 dict(type="list_cards", params=dict(title="IT'S CONTAGIOUS", items=[dict(label="seeing", kind="blob", color="yellow"), dict(label="hearing", kind="ear"), dict(label="reading", kind="brain")]), cues=dict(i0="Seeing", i1="hearing", i2="reading about")),
 dict(type="compare_cards", params=dict(title="WHO YOU CATCH IT FROM", citation="Norscia & Palagi, PLoS ONE (2011)", cards=[dict(title="FAMILY & FRIENDS", value="more likely", sub="close to you", color="teal"), dict(title="STRANGERS", value="less likely", sub="still possible", color="grey")], marks=["tick", "none"]), cues=dict(c0="close to you", c1="stranger", marks="more likely")),
 dict(type="character_scene", params=dict(title="EVEN DOGS", character=C("blob", color="orange", mood="happy"), stamps=[S("DOGS CATCH IT TOO?", "catch yawns", "yellow", 1300, 78), S("NOT BOREDOM", "doesn't mean you're bored", "teal", 1420, 66)]), cues={}),
 dict(type="outro_loop", params=dict(big="DID YOU|YAWN?", prompt="TELL ME BELOW", character=C("blob", color="teal", mood="sleepy")), cues=dict(big="did you yawn", prompt="comments")),
])

B["18_hiccups"] = dict(loop_title=["WHAT CAUSES", "HICCUPS?"], caption_subs=[["sixty eight", "68"]], scenes=[
 dict(type="title_slam", params=dict(top="HIC!", big="WHAT CAUSES|HICCUPS?", character=C("lungs", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="THE DIAPHRAGM", character=C("lungs"), labels=[dict(text="lungs", cue="under your lungs", side="left", color="white"), dict(text="diaphragm", cue="diaphragm", side="right", color="pink")]), cues={}),
 dict(type="character_scene", params=dict(title="SPASM!", character=C("lungs", mood="shock"), boom="suddenly spasms", stamps=[S("SUDDEN GULP OF AIR", "quick breath")]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE HIC", items=[C("lungs", label="spasm"), C("gas", label="air rushes in"), C("blob", color="red", label="cords slam", mood="shock")]), cues=dict(c0="split second", c1="stop that air", c2="hic sound")),
 dict(type="list_cards", params=dict(title="COMMON TRIGGERS", items=[dict(label="eating fast", kind="stomach"), dict(label="fizzy drinks", kind="bubble"), dict(label="full stomach", kind="blob", color="orange"), dict(label="excitement", kind="heart")]), cues=dict(i0="eating too fast", i1="fizzy drinks", i2="full stomach", i3="excitement")),
 dict(type="counter", params=dict(citation="Guinness World Records", **{"from": 0, "to": 68}, unit=" YRS", sub="one man's hiccups", character=C("lungs", mood="shock")), cues=dict(start="Most bouts", end="sixty eight years")),
 dict(type="question", params=dict(text="WHY DO WE HIC?", character=C("brain", mood="worried"), mood_after="chill", stamps=[S("BABIES HIC IN THE WOMB", "Babies even hiccup", "pink", 1330, 64)]), cues=dict(text="Nobody is completely sure", react="Babies even hiccup")),
 dict(type="compare_cards", params=dict(title="DO CURES WORK?", citation="NHS: Hiccups", cards=[dict(title="HOLD BREATH", value="maybe", sub="for some people", color="yellow"), dict(title="COLD WATER", value="maybe", sub="evidence is thin", color="teal")], marks=["none", "none"]), cues=dict(c0="holding your breath", c1="cold water", marks="evidence is thin")),
 dict(type="outro_loop", params=dict(big="DIAPHRAGM|MISFIRE", prompt="YOUR WEIRDEST CURE?", character=C("lungs", mood="happy")), cues=dict(big="diaphragm misfiring", prompt="weirdest cure")),
])

B["19_blind_spot"] = dict(loop_title=["THERE'S A HOLE", "IN YOUR VISION"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="LOOK CLOSER", big="THERE'S A HOLE|IN YOUR VISION", character=C("blob", color="blue", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="THE RETINA", character=C("blob", color="pink"), labels=[dict(text="retina", cue="the retina", side="left", color="pink"), dict(text="rods", cue="rods", side="right", color="teal"), dict(text="cones", cue="cones", side="right", color="yellow", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE WIRING", items=[C("blob", color="yellow", label="light cells"), C("gas", label="wires bundle"), C("brain", label="optic nerve")]), cues=dict(c0="those cells", c1="bundles together", c2="optic nerve")),
 dict(type="stat_stamp", params=dict(title="NO RODS. NO CONES.", value="BLIND SPOT", caption="light here isn't detected", character=C("blob", color="blue", mood="worried")), cues=dict(value="your blind spot")),
 dict(type="compare_cards", params=dict(title="TWO EYES, ONE VIEW", cards=[dict(title="LEFT EYE", value="covers", sub="the right's gap", color="teal"), dict(title="RIGHT EYE", value="covers", sub="the left's gap", color="pink")], marks=["tick", "tick"]), cues=dict(c0="dark hole", c1="two eyes", marks="cover each other")),
 dict(type="character_scene", params=dict(title="PHOTOSHOP BRAIN", character=C("brain", mood="happy"), stamps=[S("FILLS IN THE GAP", "fills in the gap", "teal"), S("MADE UP!", "makes up", "yellow", 1420, 90)]), cues={}),
 dict(type="list_cards", params=dict(title="TRY THE TEST", items=[dict(label="cross, dot on right", kind="blob", color="white"), dict(label="close left eye", kind="blob", color="blue"), dict(label="move closer", kind="blob", color="teal")]), cues=dict(i0="Draw a cross", i1="Close your left eye", i2="move the paper")),
 dict(type="character_scene", params=dict(title="NO BLIND SPOT", character=C("blob", color="purple", mood="happy"), stamps=[S("OCTOPUS EYES", "Octopuses"), S("WIRED THE OTHER WAY", "other way round", "teal", 1420, 66)]), cues={}),
 dict(type="outro_loop", params=dict(big="YOUR BRAIN|EDITS REALITY", prompt="DID THE DOT VANISH?", character=C("brain", mood="happy")), cues=dict(big="edits reality", prompt="dot vanish")),
])

B["20_ears_pop"] = dict(loop_title=["WHY DO YOUR", "EARS POP?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="POP!", big="WHY DO YOUR|EARS POP?", character=C("ear", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="THE MIDDLE EAR", character=C("ear"), labels=[dict(text="eardrum", cue="eardrum", side="left", color="pink"), dict(text="air pocket", cue="air-filled space", side="right", color="teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE HIDDEN TUBE", items=[C("ear", label="middle ear"), C("blob", color="pink", label="back of nose"), C("gas", label="Eustachian tube")]), cues=dict(c0="connected", c1="back of your nose", c2="Eustachian tube")),
 dict(type="compare_cards", params=dict(title="PRESSURE MISMATCH", cards=[dict(title="OUTSIDE", value="changes fast", sub="plane climbs", color="blue"), dict(title="BEHIND EARDRUM", value="lags behind", sub="trapped air", color="red")], marks=["none", "cross"]), cues=dict(c0="outside changes", c1="behind your eardrum", marks="lags behind")),
 dict(type="character_scene", params=dict(title="MUFFLED", character=C("ear", mood="worried"), stamps=[S("PUSH & PULL", "pushes or pulls", "red"), S("SOUNDS MUFFLED", "muffled", "yellow", 1420, 70)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE POP", items=[C("blob", color="teal", label="swallow or yawn"), C("gas", label="air moves"), C("ear", label="pressure evens", mood="happy")]), cues=dict(c0="Swallowing", c1="Air rushes", c2="pressure evens up")),
 dict(type="list_cards", params=dict(title="FLIGHT HACKS", citation="NHS", items=[dict(label="chew gum", kind="blob", color="pink"), dict(label="suck a sweet", kind="blob", color="yellow"), dict(label="keep swallowing", kind="blob", color="teal")]), cues=dict(i0="chewing gum", i1="sucking a sweet", i2="keeps you swallowing")),
 dict(type="compare_cards", params=dict(title="HARDER FOR SOME", citation="NHS", cards=[dict(title="BABIES", value="feed them", sub="take-off & landing", color="pink"), dict(title="A COLD", value="blocks it", sub="tube gets stuck", color="red")], marks=["tick", "cross"]), cues=dict(c0="Babies", c1="a cold", marks="harder")),
 dict(type="outro_loop", params=dict(big="BALANCING|THE AIR", prompt="DO YOUR EARS HURT?", character=C("ear", mood="happy")), cues=dict(big="balancing the air", prompt="ears hurt")),
])

B["21_hypnic_jerk"] = dict(loop_title=["THAT JOLT AS", "YOU FALL ASLEEP"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="FALLING?!", big="THAT JOLT AS|YOU FALL ASLEEP", character=C("blob", color="purple", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="title_slam", params=dict(top="IT HAS A NAME", big="HYPNIC JERK", big_color="yellow", character=C("brain", mood_after="shock")), cues=dict(top="called", big="hypnic jerk", char="involuntary twitch")),
 dict(type="stat_stamp", params=dict(title="SUPER COMMON", value="UP TO 7 IN 10", caption="people have had one", character=C("blob", color="purple", mood="happy")), cues=dict(value="seven in ten")),
 dict(type="chain_reaction", params=dict(title="THE HANDOVER", items=[C("blob", color="purple", label="muscles relax", mood="sleepy"), C("brain", label="waking brain"), C("brain", color="purple", label="sleeping brain", mood="sleepy")]), cues=dict(c0="muscles relax", c1="waking brain", c2="sleeping brain")),
 dict(type="character_scene", params=dict(title="A GLITCHY SWITCH", character=C("brain", mood="shock"), boom="fire all at once", stamps=[S("NERVE BURST", "burst of nerve activity")]), cues={}),
 dict(type="character_scene", params=dict(title="AM I FALLING?", character=C("blob", color="purple", mood="worried"), moods=[["catch yourself", "shock"]], stamps=[S("CATCH YOURSELF!", "catch yourself", "red", 1330, 90)]), cues={}),
 dict(type="list_cards", params=dict(title="MORE LIKELY WITH", citation="Sleep Foundation", items=[dict(label="caffeine", kind="drop"), dict(label="stress", kind="blob", color="red"), dict(label="tiredness", kind="blob", color="purple"), dict(label="late exercise", kind="blob", color="orange")]), cues=dict(i0="caffeine", i1="stress", i2="tiredness", i3="exercising late")),
 dict(type="stat_stamp", params=dict(title="THE GOOD NEWS", value="HARMLESS", caption="for almost everyone", character=C("blob", color="purple", mood="happy")), cues=dict(value="harmless")),
 dict(type="outro_loop", params=dict(big="YOUR BRAIN|SWITCHING OFF", prompt="HAD ONE?", character=C("blob", color="purple", mood="sleepy")), cues=dict(big="switching off", prompt="Have you had one")),
])

B["22_cant_hum"] = dict(loop_title=["PINCH YOUR NOSE", "AND HUM"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY THIS NOW", big="PINCH YOUR NOSE|AND HUM", character=C("blob", color="pink", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="HOW HUMMING WORKS", items=[C("blob", color="red", label="cords buzz"), C("gas", label="air flows past"), C("blob", color="yellow", label="no air, no hum", mood="worried")]), cues=dict(c0="Humming is", c1="air flows", c2="No airflow")),
 dict(type="labelled_diagram", params=dict(title="ONE WAY OUT", character=C("blob", color="pink"), labels=[dict(text="mouth closed", cue="mouth closed", side="left", color="white"), dict(text="out through nose", cue="through your nose", side="right", color="teal")]), cues={}),
 dict(type="character_scene", params=dict(title="EXIT BLOCKED", character=C("blob", color="pink", mood="worried"), stamps=[S("NOWHERE TO GO", "nowhere to go", "red")]), cues={}),
 dict(type="character_scene", params=dict(title="PRESSURE BUILDS", character=C("blob", color="pink", mood="shock"), orbit=dict(kind="gas", count=6, radius=300), orbit_cue="pressure quickly builds", stamps=[S("PUFFED CHEEKS", "cheeks puff")]), cues={}),
 dict(type="compare_cards", params=dict(title="AIR STOPS", boom="hum dies", cards=[dict(title="ABOVE CORDS", value="builds up", sub="trapped air", color="red"), dict(title="BELOW CORDS", value="from lungs", sub="pushing up", color="blue")], marks=["none", "none"]), cues=dict(c0="pressure above", c1="pressure below", marks="air stops moving")),
 dict(type="chain_reaction", params=dict(title="LET IT OUT", items=[C("blob", color="teal", label="open up"), C("gas", label="air escapes"), C("blob", color="yellow", label="hum is back", mood="happy")]), cues=dict(c0="Open your mouth", c1="escape route", c2="comes straight back")),
 dict(type="list_cards", params=dict(title="NOSE SOUNDS", items=[dict(label="blocked nose", kind="blob", color="red"), dict(label="M sound", kind="blob", color="pink"), dict(label="N sound", kind="blob", color="teal")]), cues=dict(i0="blocked nose", i1="like M", i2="and N")),
 dict(type="outro_loop", params=dict(big="IT NEEDS|YOUR NOSE", prompt="DID YOURS STOP?", character=C("blob", color="pink", mood="happy")), cues=dict(big="needs your nose", prompt="Did yours stop")),
])

B["23_sneeze_eyes"] = dict(loop_title=["SNEEZE WITH", "EYES OPEN?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY IT", big="SNEEZE WITH|EYES OPEN", character=C("blob", color="yellow", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="chain_reaction", params=dict(title="THE SNEEZE REFLEX", items=[C("gas", label="irritant"), C("blob", color="pink", label="nose lining"), C("brain", label="brainstem takes over", mood="shock")]), cues=dict(c0="irritates", c1="lining of your nose", c2="brainstem")),
 dict(type="list_cards", params=dict(title="IN A SPLIT SECOND", boom="air blasts", items=[dict(label="deep breath in", kind="lungs"), dict(label="chest tightens", kind="blob", color="red"), dict(label="BLAST!", kind="gas")]), cues=dict(i0="breathe in deeply", i1="chest tightens", i2="air blasts")),
 dict(type="stat_stamp", params=dict(title="THE SNEEZE CLOUD", value="SEVERAL METRES", caption="across a room", character=C("gas", mood="shock"), citation="Bourouiba, JAMA (2020)"), cues=dict(value="several metres")),
 dict(type="character_scene", params=dict(title="EYES SHUT AUTOMATICALLY", character=C("blob", color="yellow", mood="sleepy"), stamps=[S("SAME REFLEX", "same reflex", "teal"), S("BLINK!", "eyelids to close", "yellow", 1420, 90)]), cues={}),
 dict(type="myth_x", params=dict(claim="Eyes pop out", verdict="FALSE", verdict_color="red", character=C("blob", color="yellow")), cues=dict(claim="pop out", strike="That's false", verdict="doesn't push")),
 dict(type="character_scene", params=dict(title="SOME PEOPLE CAN", character=C("blob", color="yellow", mood="happy"), stamps=[S("EYES OPEN = FINE", "nothing bad happens", "teal")]), cues={}),
 dict(type="question", params=dict(text="WHY CLOSE THEM?", character=C("brain", mood="worried"), mood_after="happy", stamps=[S("GERM SHIELD?", "protects your eyes", "teal")]), cues=dict(text="completely sure", react="One guess")),
 dict(type="outro_loop", params=dict(big="THE SNEEZE|PACKAGE", prompt="CAN YOU DO IT?", character=C("blob", color="yellow", mood="happy")), cues=dict(big="sneeze package", prompt="Can you sneeze")),
])

B["24_heart_beats"] = dict(loop_title=["YOUR HEART", "NEVER STOPS"], caption_subs=[["a hundred thousand", "100,000"]], scenes=[
 dict(type="title_slam", params=dict(top="HAND ON CHEST", big="YOUR HEART|NEVER STOPS", character=C("heart", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="counter", params=dict(citation="British Heart Foundation", **{"from": 0, "to": 100000}, unit="", sub="beats every day", character=C("heart")), cues=dict(start="Your heart beats", end="hundred thousand")),
 dict(type="question", params=dict(text="WHO SAYS 'BEAT'?", character=C("brain", mood="worried"), mood_after="shock", stamps=[S("BUILT-IN PACEMAKER", "pacemaker")]), cues=dict(text="doesn't wait", react="own built-in")),
 dict(type="labelled_diagram", params=dict(title="THE SINOATRIAL NODE", character=C("heart"), labels=[dict(text="SA node", cue="sinoatrial node", side="left", color="yellow"), dict(text="electric spark", cue="electrical signal", side="right", color="teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="EVERY BEAT", items=[C("gas", color="yellow", label="spark spreads"), C("heart", label="top squeezes"), C("heart", label="bottom squeezes", mood="happy")]), cues=dict(c0="spark spreads", c1="top chambers", c2="bottom chambers")),
 dict(type="compare_cards", params=dict(title="THE BRAIN'S JOB", cards=[dict(title="SCARED", value="faster", sub="speeds it up", color="red"), dict(title="RELAXED", value="slower", sub="calms it down", color="teal")], marks=["none", "none"]), cues=dict(c0="scared", c1="relaxing", marks="doesn't start")),
 dict(type="character_scene", params=dict(title="HEART IN A BOX", character=C("heart", mood="happy"), stamps=[S("BEATING OUTSIDE THE BODY", "outside the body", "teal", 1330, 60)]), cues={}),
 dict(type="stat_stamp", params=dict(title="EVERY MINUTE", value="~5 LITRES", caption="of blood pumped", character=C("heart"), stream=dict(kind="drop", count=6), citation="British Heart Foundation"), cues=dict(value="five litres")),
 dict(type="outro_loop", params=dict(big="RUNNING ON|ITS OWN POWER", prompt="CAN YOU FEEL IT?", character=C("heart", mood="happy")), cues=dict(big="own electricity", prompt="feel it")),
])

B["25_head_rush"] = dict(loop_title=["STOOD UP", "TOO FAST?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="STOOD UP TOO FAST?", big="WHY YOUR|VISION GOES FUZZY", character=C("blob", color="red", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="GRAVITY WINS", value="~0.5 LITRES", caption="of blood shifts down", character=C("blob", color="red", mood="worried")), cues=dict(value="half a litre")),
 dict(type="chain_reaction", params=dict(title="PRESSURE DROP", items=[C("heart", label="less blood back"), C("heart", label="pumps less", mood="worried"), C("brain", label="pressure drops", mood="worried")]), cues=dict(c0="Less blood returns", c1="pumps out less", c2="head drops")),
 dict(type="list_cards", params=dict(title="WHAT YOU FEEL", items=[dict(label="dizzy", kind="brain"), dict(label="light-headed", kind="blob", color="purple"), dict(label="seeing stars", kind="blob", color="yellow")]), cues=dict(i0="dizzy", i1="light-headed", i2="see stars")),
 dict(type="labelled_diagram", params=dict(title="PRESSURE SENSORS", character=C("heart"), labels=[dict(text="neck sensors", cue="in your neck", side="left", color="teal"), dict(text="chest sensors", cue="chest", side="right", color="yellow"), dict(text="baroreceptors", cue="baroreceptors", side="left", color="pink", dy=160)]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE FIX", items=[C("heart", label="beats faster"), C("blob", color="red", label="vessels tighten"), C("brain", label="pressure back", mood="happy")]), cues=dict(c0="beat faster", c1="tighten", c2="back up")),
 dict(type="title_slam", params=dict(top="DOCTORS CALL IT", big="INITIAL ORTHOSTATIC|HYPOTENSION", big_color="yellow", character=C("blob", color="red", mood_after="chill")), cues=dict(top="Doctors call", big="orthostatic", char="dehydrated")),
 dict(type="list_cards", params=dict(title="WHAT HELPS", citation="NHS: Low blood pressure", items=[dict(label="stand up slowly", kind="blob", color="teal"), dict(label="drink water", kind="drop"), dict(label="faint? see a doctor", kind="blob", color="red")]), cues=dict(i0="Standing up slowly", i1="drinking enough water", i2="see a doctor")),
 dict(type="outro_loop", params=dict(big="BLOOD PLAYING|CATCH UP", prompt="HAPPEN TO YOU?", character=C("blob", color="red", mood="happy")), cues=dict(big="catch up", prompt="Does it happen")),
])

B["26_side_stitch"] = dict(loop_title=["WHAT IS A", "SIDE STITCH?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="RUNNER'S PAIN", big="WHAT IS A|SIDE STITCH?", character=C("blob", color="orange", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="title_slam", params=dict(top="PROPER NAME", big="TRANSIENT|ABDOMINAL PAIN", big_color="yellow", character=C("brain", mood_after="shock")), cues=dict(top="proper name", big="transient abdominal pain", char="don't fully know")),
 dict(type="stat_stamp", params=dict(title="SUPER COMMON", value="7 IN 10", caption="runners in a year", character=C("blob", color="orange"), citation="Morton & Callister, Sports Med (2015)"), cues=dict(value="seven in ten")),
 dict(type="myth_x", params=dict(claim="Diaphragm cramp", verdict="UNLIKELY", verdict_color="red", verdict_size=110, character=C("lungs")), cues=dict(claim="blamed the diaphragm", strike="doesn't fit", verdict="evidence")),
 dict(type="labelled_diagram", params=dict(title="THE LEADING THEORY", citation="Morton & Callister, Sports Med (2015)", character=C("stomach"), labels=[dict(text="peritoneum", cue="peritoneum", side="left", color="pink"), dict(text="irritated", cue="irritated", side="right", color="red")]), cues={}),
 dict(type="list_cards", params=dict(title="MAKES IT WORSE", items=[dict(label="jolting", kind="blob", color="orange"), dict(label="big meal", kind="stomach"), dict(label="sugary drink", kind="drop")]), cues=dict(i0="Jolting", i1="big meal", i2="sugary drink")),
 dict(type="compare_cards", params=dict(title="WHO GETS IT", cards=[dict(title="RUNNERS & RIDERS", value="common", sub="lots of jolting", color="red"), dict(title="CYCLISTS", value="less common", sub="smoother ride", color="teal")], marks=["none", "tick"]), cues=dict(c0="runners", c1="cycling", marks="less common")),
 dict(type="list_cards", params=dict(title="HOW TO EASE IT", items=[dict(label="slow down", kind="blob", color="teal"), dict(label="breathe deeply", kind="lungs"), dict(label="press the spot", kind="hand")]), cues=dict(i0="slowing down", i1="breathing deeply", i2="pressing")),
 dict(type="outro_loop", params=dict(big="STILL A|MYSTERY", prompt="WHEN DO YOU GET IT?", character=C("blob", color="orange", mood="happy")), cues=dict(big="partly a mystery", prompt="When do you get")),
])

B["27_earwax"] = dict(loop_title=["EARWAX IS", "ON YOUR SIDE"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="STOP CLEANING", big="EARWAX IS|ON YOUR SIDE", character=C("ear", mood_after="happy")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="list_cards", params=dict(title="WHAT EARWAX IS", items=[dict(label="oils", kind="drop"), dict(label="sweat", kind="drop"), dict(label="dead skin", kind="blob", color="white")]), cues=dict(i0="oils", i1="sweat", i2="dead skin")),
 dict(type="character_scene", params=dict(title="BUILT-IN SECURITY", character=C("ear", mood="happy"), orbit=dict(kind="gas", count=6, radius=300), orbit_cue="traps dust", stamps=[S("TRAPS DIRT", "traps dust"), S("BLOCKS GERMS", "germs", "teal", 1420, 70)]), cues={}),
 dict(type="character_scene", params=dict(title="THE CONVEYOR BELT", character=C("ear", mood="shock"), stamps=[S("SELF-CLEANING", "cleans itself", "teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="OUT IT GOES", items=[C("blob", color="yellow", label="old wax"), C("ear", label="moves outwards"), C("blob", color="white", label="falls out", mood="happy")]), cues=dict(c0="old wax", c1="towards the opening", c2="falls out")),
 dict(type="myth_x", params=dict(claim="Cotton buds help", verdict="DEEPER!", verdict_color="red", character=C("ear")), cues=dict(claim="cotton buds", strike="opposite", verdict="shove wax deeper")),
 dict(type="compare_cards", params=dict(title="TWO TYPES", cards=[dict(title="WET", value="sticky", sub="brownish", color="orange"), dict(title="DRY", value="flaky", sub="greyish", color="grey")], marks=["none", "none"]), cues=dict(c0="wet", c1="dry", marks="single gene")),
 dict(type="character_scene", params=dict(title="FEELING BLOCKED?", character=C("ear", mood="worried"), citation="NHS: Earwax build-up", stamps=[S("ASK A PHARMACIST", "pharmacist", "teal"), S("DON'T GO DIGGING", "digging", "red", 1420, 70)]), cues={}),
 dict(type="outro_loop", params=dict(big="LEAVE IT|ALONE", prompt="COTTON BUDS?", character=C("ear", mood="happy")), cues=dict(big="leave your earwax alone", prompt="use cotton buds")),
])

B["28_sore_muscles"] = dict(loop_title=["WHY YOU'RE", "SO SORE"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="2 DAYS LATER...", big="WHY YOU'RE|SO SORE", character=C("blob", color="orange", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="myth_x", params=dict(claim="It's lactic acid", verdict="MYTH", verdict_color="red", character=C("blob", color="orange")), cues=dict(claim="lactic acid", strike="But that's", verdict="a myth")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 60}, unit="MIN", label="lactate cleared", character=C("blob", color="orange"), mood_end="happy"), cues=dict(start="produce lactate", end="about an hour")),
 dict(type="title_slam", params=dict(top="THE REAL CULPRIT", big="DOMS", big_color="yellow", character=C("blob", color="orange", mood_after="shock")), cues=dict(top="long gone", big="its own name", char="DOMS")),
 dict(type="stat_stamp", params=dict(title="DELAYED SORENESS", value="DAY 1–3", caption="when it usually peaks", character=C("blob", color="orange", mood="worried"), citation="Cheung et al., Sports Med (2003)"), cues=dict(value="one to three days")),
 dict(type="character_scene", params=dict(title="MICRO-DAMAGE", character=C("blob", color="red", mood="shock"), stamps=[S("TINY DAMAGE", "tiny damage", "red"), S("NEW MOVES", "new exercises", "yellow", 1420, 70)]), cues={}),
 dict(type="list_cards", params=dict(title="CLASSIC TRIGGERS", items=[dict(label="walking downhill", kind="blob", color="orange"), dict(label="lowering weights", kind="hand"), dict(label="repair + inflammation", kind="blob", color="red")]), cues=dict(i0="walking downhill", i1="lowering a heavy weight", i2="inflammation")),
 dict(type="compare_cards", params=dict(title="THE GOOD NEWS", cards=[dict(title="FIRST TIME", value="very sore", sub="new workout", color="red"), dict(title="NEXT TIME", value="much milder", sub="muscles adapted", color="teal")], marks=["none", "tick"]), cues=dict(c0="muscles adapt", c1="same workout again", marks="much milder")),
 dict(type="outro_loop", params=dict(big="NOT ACID.|REBUILDING.", prompt="WHAT WRECKS YOU?", character=C("blob", color="orange", mood="happy")), cues=dict(big="not acid", prompt="What workout")),
])

# two-stamp scenes: keep both stamps clear of the captions
for b in B.values():
    for sc in b["scenes"]:
        st = sc["params"].get("stamps", [])
        if len(st) == 2 and st[1]["y"] >= 1400:
            st[0]["y"] = 1300; st[0]["size"] = min(st[0].get("size", 90), 80); st[1]["y"] = 1405; st[1]["size"] = min(st[1].get("size", 70), 64)
# --- validate every cue phrase against the script (same sentence, case-insensitive) ---
S_ = json.load(open("batch3_scripts.json"))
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
print("bad", bad)
if bad and "--force" not in sys.argv: sys.exit(1)
for vid, b in B.items():
    b.update(name=f"cs{vid}", vo=f"vo_{vid}.json")
    json.dump(b, open(f"board_{vid}.json", "w"), indent=1)
print("written", len(B))
