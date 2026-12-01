import json
C = lambda kind, **kw: dict(kind=kind, **kw)
S = lambda text, cue, color="yellow", y=1330, size=None: dict(text=text, cue=cue, color=color, y=y, **({"size": size} if size else {}))
boards = {}

boards["09_cant_tickle"] = dict(loop_title=["YOU CAN'T", "TICKLE YOURSELF"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY IT NOW", big="YOU CAN'T|TICKLE YOURSELF", character=C("hand", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="character_scene", params=dict(title="YOUR BRAIN PREDICTS", character=C("brain"), moods=[["predicts", "happy"]], stamps=[S("BEFORE IT HAPPENS", "before it even happens", "teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="THE PREDICTION", items=[C("brain", label="cerebellum"), C("gas", label="copy of command"), C("hand", label="muscles move", mood="happy")]), cues=dict(c0="cerebellum", c1="copy of the command", c2="your muscles")),
 dict(type="stat_stamp", params=dict(title="EXPECTED TOUCH", value="TURNED DOWN", caption="a built-in spoiler alert", character=C("brain", mood="chill")), cues=dict(value="turns the feeling down")),
 dict(type="compare_cards", params=dict(title="TICKLING = SURPRISE", cards=[dict(title="YOU", value="predictable", sub="no tickle", color="teal"), dict(title="SOMEONE ELSE", value="surprise", sub="can't predict it", color="pink")], marks=["cross", "tick"]), cues=dict(c0="runs on surprise", c1="someone else", marks="can't predict")),
 dict(type="character_scene", params=dict(title="THE ROBOT TEST", character=C("hand", mood="chill"), stamps=[S("ROBOT COPIES YOU", "copied their movement", "teal"), S("BARELY TICKLES", "barely tickled", "yellow", 1420, 70)], citation="Blakemore et al. (1999)"), cues={}),
 dict(type="stat_stamp", params=dict(title="ADD A TINY DELAY", value="MORE TICKLISH", caption="the very same touch", character=C("hand", mood="shock"), citation="Blakemore et al. (1999)", boom="much more ticklish"), cues=dict(value="much more ticklish")),
 dict(type="question", params=dict(text="WHY BOTHER?", character=C("brain", mood="worried"), mood_after="happy", stamps=[S("SPIDER ALERT!", "spider", "red", 1330, 100)]), cues=dict(text="why would", react="aren't you")),
 dict(type="outro_loop", params=dict(big="SPOILER|ALERT", prompt="ARE YOU TICKLISH?", character=C("hand", mood="happy")), cues=dict(big="read the script", prompt="plot twist")),
])

boards["10_taller_morning"] = dict(loop_title=["YOU'RE TALLER", "IN THE MORNING"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="MORNING FACT", big="YOU'RE TALLER|RIGHT NOW", character=C("blob", color="teal", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="labelled_diagram", params=dict(title="SPINE DISCS", character=C("blob", color="blue"), labels=[dict(text="spine bones", cue="bones of your spine", side="left", color="white"), dict(text="water cushion", cue="packed with water", side="right", color="teal")]), cues={}),
 dict(type="chain_reaction", params=dict(title="ALL DAY LONG", items=[C("blob", color="grey", label="gravity"), C("blob", color="orange", label="your weight"), C("blob", color="blue", label="discs squish", mood="worried")]), cues=dict(c0="gravity", c1="body weight", c2="they squish")),
 dict(type="character_scene", params=dict(title="LOSING WATER", character=C("blob", color="blue", mood="worried"), orbit=dict(kind="drop", count=6, radius=300), orbit_cue="lose a little water", stamps=[S("ADD IT UP", "add that up")]), cues={}),
 dict(type="stat_stamp", params=dict(title="BY THE EVENING", value="1–2 CM", caption="shorter than this morning", character=C("blob", color="teal", mood="shock"), stamps=[S("REAL SHRINKAGE", "real shrinkage", "white", 1420, 60)], citation="Tyrrell et al., Spine (1985)"), cues=dict(value="two centimetres")),
 dict(type="character_scene", params=dict(title="LIGHTS OUT", character=C("blob", color="blue", mood="sleepy"), moods=[["soak water back", "happy"]], orbit=dict(kind="drop", count=6, radius=300), orbit_cue="soak water back", stamps=[S("PRESSURE OFF", "pressure comes off", "teal")]), cues={}),
 dict(type="stat_stamp", params=dict(title="BY MORNING", value="FULL HEIGHT", caption="your spine resets every day", character=C("blob", color="teal", mood="happy")), cues=dict(value="full height")),
 dict(type="stat_stamp", params=dict(title="IN SPACE", value="+ A FEW CM", caption="no gravity, no squish", character=C("blob", color="purple", mood="shock"), citation="NASA"), cues=dict(value="few centimetres")),
 dict(type="outro_loop", params=dict(big="MEASURE IT|IN THE MORNING", prompt="HOW TALL ARE YOU?", character=C("blob", color="teal", mood="happy")), cues=dict(big="first thing in the morning", prompt="tallest")),
])

boards["11_sun_sneeze"] = dict(loop_title=["THE SUN MAKES", "YOU SNEEZE?"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="BRIGHT LIGHT", big="SUNLIGHT|MAKES ME SNEEZE", character=C("blob", color="yellow", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="PHOTIC SNEEZE REFLEX", value="1 IN 4", caption="people, roughly", character=C("blob", color="yellow", mood="happy")), cues=dict(value="one in four")),
 dict(type="title_slam", params=dict(top="ITS NICKNAME", big="ACHOO|SYNDROME", big_color="yellow", character=C("gas", mood_after="happy")), cues=dict(top="joke name", big="achoo", char="medical phrase")),
 dict(type="question", params=dict(text="WHY THOUGH?", character=C("brain", mood="worried"), mood_after="chill", stamps=[S("CROSSED WIRES", "wires crossed")]), cues=dict(text="full answer", react="leading idea")),
 dict(type="chain_reaction", params=dict(title="STEP 1", items=[C("blob", color="yellow", label="bright light"), C("brain", label="optic nerve"), C("blob", color="purple", label="pupils shrink", mood="shock")]), cues=dict(c0="bright light", c1="optic nerve", c2="pupils shrink")),
 dict(type="labelled_diagram", params=dict(citation="Eriksson et al., PLoS Genetics (2010)", title="NEXT-DOOR NERVES", character=C("brain"), labels=[dict(text="optic nerve", cue="signal passes", side="left", color="yellow"), dict(text="trigeminal nerve", cue="trigeminal", side="right", color="teal"), dict(text="nose tickle", cue="tickle inside", side="left", color="pink", dy=160)]), cues={}),
 dict(type="character_scene", params=dict(title="SIGNAL SPILLS OVER", character=C("brain", mood="shock"), boom="spills over", stamps=[S("ACHOO!", "tickling your nose", "yellow", 1330, 120)]), cues={}),
 dict(type="chain_reaction", params=dict(title="RUNS IN FAMILIES", items=[C("blob", color="orange", label="parent"), C("blob", color="teal", label="you"), C("gas", label="achoo!", mood="happy")]), cues=dict(c0="runs in families", c1="one of your parents", c2="you will too")),
 dict(type="outro_loop", params=dict(big="CROSSED|WIRES", prompt="DO YOU SUN-SNEEZE?", character=C("blob", color="yellow", mood="happy")), cues=dict(big="bless you", prompt="wires are crossed")),
])

boards["12_nasal_cycle"] = dict(loop_title=["ONE NOSTRIL", "AT A TIME"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TRY THIS", big="ONE NOSTRIL|AT A TIME", character=C("blob", color="pink", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="compare_cards", params=dict(title="LEFT VS RIGHT", cards=[dict(title="ONE SIDE", value="clear", sub="doing the work", color="teal"), dict(title="OTHER SIDE", value="stuffy", sub="resting", color="pink")], marks=["tick", "none"]), cues=dict(c0="clearer", c1="not a cold", marks="nasal cycle")),
 dict(type="character_scene", params=dict(title="SPONGY TISSUE", character=C("blob", color="pink", size=1.1), moods=[["swell", "shock"]], stamps=[S("FILLS WITH BLOOD", "swell with blood", "red")]), cues={}),
 dict(type="chain_reaction", params=dict(citation="Pendolino et al., Rhinology Online (2018)", title="TAKING TURNS", items=[C("blob", color="pink", label="one side swells"), C("blob", color="teal", label="other side opens"), C("gas", label="airflow", mood="happy")]), cues=dict(c0="one side swells", c1="other side opens", c2="more of the work")),
 dict(type="stat_stamp", params=dict(title="EVERY FEW HOURS", value="SWAP!", caption="you rarely notice", character=C("blob", color="pink", mood="happy")), cues=dict(value="they swap")),
 dict(type="labelled_diagram", params=dict(title="ON AUTOPILOT", character=C("brain"), labels=[dict(text="nasal cycle", cue="autonomic", side="left", color="teal"), dict(text="heartbeat", cue="heart beating", side="right", color="red")]), cues={}),
 dict(type="character_scene", params=dict(title="REST AND RECOVER", character=C("blob", color="pink", mood="sleepy"), orbit=dict(kind="drop", count=5, radius=300), orbit_cue="stay moist", stamps=[S("NO DRY NOSE", "dry out", "teal")]), cues={}),
 dict(type="character_scene", params=dict(title="LIE ON YOUR SIDE", character=C("blob", color="pink", mood="worried"), stamps=[S("LOWER SIDE BLOCKS", "lower side")]), cues={}),
 dict(type="outro_loop", params=dict(big="YOUR NOSE|WORKS SHIFTS", prompt="WHICH SIDE IS CLEAR?", character=C("blob", color="pink", mood="happy")), cues=dict(big="works in shifts", prompt="taking its break")),
])

boards["13_stomach_acid"] = dict(loop_title=["YOUR STOMACH", "VS ITS OWN ACID"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="ACID INSIDE YOU", big="WHY DOESN'T IT|DIGEST ITSELF?", character=C("stomach", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="stat_stamp", params=dict(title="HYDROCHLORIC ACID", value="1–2 LITRES", caption="of digestive juice a day", character=C("stomach", mood="worried")), cues=dict(value="litre or two")),
 dict(type="character_scene", params=dict(title="THE SLIME SHIELD", character=C("stomach", mood="happy"), orbit=dict(kind="bubble", count=7, radius=300), orbit_cue="layer of mucus", stamps=[S("MUCUS!", "layer of mucus", "teal", 1330, 110)]), cues={}),
 dict(type="chain_reaction", params=dict(citation="Allen & Flemström, Am J Physiol (2005)", title="THE NEUTRALISER", items=[C("blob", color="teal", label="bicarbonate"), C("blob", color="red", label="acid"), C("blob", color="green", label="neutralised", mood="happy")]), cues=dict(c0="bicarbonate", c1="neutralises", c2="reach the wall")),
 dict(type="compare_cards", params=dict(title="ENZYME SAFETY SWITCH", cards=[dict(title="STORED", value="OFF", sub="safe inside cells", color="blue"), dict(title="IN THE ACID", value="ON", sub="starts digesting", color="red")], marks=["none", "tick"]), cues=dict(c0="switched off", c1="turns on", marks="out in the acid")),
 dict(type="stat_stamp", params=dict(title="LINING CELLS LAST", value="A FEW DAYS", caption="then new ones take over", character=C("stomach", mood="chill")), cues=dict(value="few days")),
 dict(type="character_scene", params=dict(title="ALWAYS A FRESH LAYER", character=C("stomach", mood="happy", size=1.1), stamps=[S("NEW CELLS INCOMING", "fresh layer", "teal")]), cues={}),
 dict(type="character_scene", params=dict(title="SHIELD DOWN", character=C("stomach", mood="worried"), boom="trouble starts", stamps=[S("ULCERS", "ulcers", "red", 1330, 110)]), cues={}),
 dict(type="outro_loop", params=dict(big="REBUILDS|FASTER", prompt="DID YOU KNOW THIS?", character=C("stomach", mood="happy")), cues=dict(big="rebuilds its armour", prompt="can win")),
])

boards["14_pins_needles"] = dict(loop_title=["YOUR LEG", "ISN'T ASLEEP"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="PINS AND NEEDLES?", big="WHAT'S REALLY|HAPPENING", character=C("blob", color="orange", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="title_slam", params=dict(top="MEDICAL NAME", big="PARAESTHESIA", big_color="yellow", character=C("brain", mood_after="worried")), cues=dict(top="medical name", big="paraesthesia", char="glitching")),
 dict(type="labelled_diagram", params=dict(title="SQUASHED", character=C("blob", color="orange", mood="worried"), labels=[dict(text="nerves", cue="nerves running", side="left", color="yellow"), dict(text="blood vessels", cue="blood vessels", side="right", color="red")]), cues={}),
 dict(type="chain_reaction", params=dict(title="CUT THE SUPPLY", items=[C("blob", color="red", label="less blood"), C("o2", label="less oxygen"), C("brain", label="signals scrambled", mood="worried")]), cues=dict(c0="steady supply", c1="oxygen", c2="scrambled")),
 dict(type="character_scene", params=dict(title="GOING QUIET", character=C("blob", color="orange", mood="sleepy"), stamps=[S("NUMB", "numb", "teal", 1330, 120)]), cues={}),
 dict(type="character_scene", params=dict(title="THE REBOOT", character=C("brain", mood="shock"), boom="pressure lifts", orbit=dict(kind="gas", count=8, radius=320), orbit_cue="fire at once", stamps=[S("ALL AT ONCE", "fire at once")]), cues={}),
 dict(type="list_cards", params=dict(title="WHAT YOU FEEL", items=[dict(label="tingling", kind="blob", color="yellow"), dict(label="buzzing", kind="gas"), dict(label="prickling", kind="blob", color="pink")]), cues=dict(i0="tingling", i1="buzzing", i2="prickling")),
 dict(type="stat_stamp", params=dict(citation="NHS: Pins and needles", title="THE GOOD NEWS", value="1–2 MIN", caption="and it fades", character=C("brain", mood="happy"), stamps=[S("KEEPS HAPPENING? SEE A DOCTOR", "see a doctor", "white", 1360, 46)]), cues=dict(value="minute or two")),
 dict(type="outro_loop", params=dict(big="NERVES|REBOOTING", prompt="WHERE DO YOU GET IT?", character=C("blob", color="orange", mood="happy")), cues=dict(big="rebooted", prompt="loading screen")),
])

boards["15_bones_rebuild"] = dict(loop_title=["YOUR SKELETON", "KEEPS REBUILDING"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="NEW SKELETON", big="YOUR BONES|REBUILD THEMSELVES", character=C("blob", color="white", mood_after="shock")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="myth_x", params=dict(claim="Bones are dead and dry", verdict="ALIVE!", verdict_color="green", character=C("blob", color="white")), cues=dict(claim="dead and dry", strike="living tissue", verdict="blood vessels")),
 dict(type="compare_cards", params=dict(title="TWO CREWS", cards=[dict(title="OSTEOCLASTS", value="break down", sub="old bone", color="red"), dict(title="OSTEOBLASTS", value="build up", sub="new bone", color="teal")], marks=["none", "none"]), cues=dict(c0="osteoclasts", c1="osteoblasts", marks="build new bone")),
 dict(type="chain_reaction", params=dict(title="NONSTOP RENOVATION", items=[C("blob", color="red", label="demolish"), C("blob", color="orange", label="rebuild"), C("blob", color="teal", label="renovated", mood="happy")]), cues=dict(c0="demolition", c1="construction", c2="renovating")),
 dict(type="counter", params=dict(citation="Parfitt, J Cell Biochem (1994)", **{"from": 0, "to": 10}, unit="%", sub="of the skeleton, every year", character=C("blob", color="white", mood="shock")), cues=dict(start="in adults", end="ten percent")),
 dict(type="timer_ring", params=dict(**{"from": 0, "to": 10}, unit="YRS", label="a big chunk rebuilt", character=C("blob", color="white", mood="chill"), mood_end="happy"), cues=dict(start="some parts", end="big chunk")),
 dict(type="chain_reaction", params=dict(title="HOW BREAKS HEAL", items=[C("blob", color="white", label="break", mood="worried"), C("blob", color="red", label="clear damage"), C("blob", color="teal", label="fresh bone", mood="happy")]), cues=dict(c0="broken bone", c1="clear away", c2="fresh bone")),
 dict(type="compare_cards", params=dict(title="USE IT OR LOSE IT", cards=[dict(title="EXERCISE", value="stronger", sub="bones get built up", color="teal"), dict(title="SPACE", value="bone loss", sub="no gravity", color="purple")], marks=["tick", "cross"]), cues=dict(c0="exercise", c1="in space", marks="lose bone fast")),
 dict(type="outro_loop", params=dict(big="A SITE THAT|NEVER CLOSES", prompt="DID YOU KNOW THIS?", character=C("blob", color="white", mood="happy")), cues=dict(big="building site", prompt="never closes")),
])

boards["16_eye_twitch"] = dict(loop_title=["EYE TWITCH?", "DON'T PANIC"], caption_subs=[], scenes=[
 dict(type="title_slam", params=dict(top="TWITCH... TWITCH", big="EYE TWITCHING?|DON'T PANIC", character=C("blob", color="teal", mood_after="worried")), cues=dict(top=0.0, big=0.0, char=0.0)),
 dict(type="title_slam", params=dict(top="IT HAS A NAME", big="MYOKYMIA", big_color="yellow", character=C("blob", color="teal", mood_after="shock")), cues=dict(top="called", big="myokymia", char="over and over")),
 dict(type="labelled_diagram", params=dict(title="THE BLINK MUSCLE", character=C("blob", color="teal"), labels=[dict(text="ring muscle", cue="ring of muscle", side="left", color="pink"), dict(text="blink", cue="blink", side="right", color="yellow")]), cues={}),
 dict(type="chain_reaction", params=dict(title="A JUMPY NERVE", items=[C("brain", label="nerve"), C("gas", label="random signals"), C("blob", color="teal", label="twitch!", mood="shock")]), cues=dict(c0="nerve controlling", c1="bursts", c2="never asked")),
 dict(type="list_cards", params=dict(title="USUAL SUSPECTS", items=[dict(label="stress", kind="blob", color="red"), dict(label="no sleep", kind="blob", color="purple"), dict(label="caffeine", kind="drop"), dict(label="screens", kind="blob", color="blue")]), cues=dict(i0="stress", i1="sleep", i2="caffeine", i3="screens")),
 dict(type="compare_cards", params=dict(title="THE GOOD NEWS", cards=[dict(title="TO YOU", value="HUGE", sub="how it feels", color="red"), dict(title="TO OTHERS", value="tiny", sub="often can't see it", color="teal")], marks=["none", "tick"]), cues=dict(c0="feels huge", c1="anyone else", marks="notice")),
 dict(type="stat_stamp", params=dict(title="HOW LONG?", value="DAYS–WEEKS", caption="most fade on their own", character=C("blob", color="teal", mood="happy")), cues=dict(value="within days")),
 dict(type="list_cards", params=dict(citation="NHS: Twitching eyes and muscles", title="SEE A DOCTOR IF IT", items=[dict(label="lasts 2+ weeks", kind="blob", color="red"), dict(label="spreads", kind="blob", color="orange"), dict(label="shuts your eye", kind="blob", color="pink")]), cues=dict(i0="two weeks", i1="spreads", i2="fully closes")),
 dict(type="outro_loop", params=dict(big="GO TO BED|EARLIER", prompt="DOES YOURS TWITCH?", character=C("blob", color="teal", mood="happy")), cues=dict(big="bed earlier", prompt="tonight")),
])

for vid, b in boards.items():
    b.update(name=f"cs{vid}", vo=f"vo_{vid}.json")
    json.dump(b, open(f"board_{vid}.json", "w"), indent=1)
print("written", len(boards))
