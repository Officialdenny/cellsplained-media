"""Cover images for Cellsplained shorts.
python3 covers.py            -> covers/cover_<id>.png (1080x1920) for every entry in COVERS
Everything important sits inside y 300-1600 so it survives Instagram's 3:4 grid crop (y 240-1680)
and TikTok/Shorts overlays."""
import math, os, cairo
import story as S
import story_base as B
from story_base import W, H, glow_circle, rrect, stext, font

YEL, WHITE, TEAL, PINK = S.YEL, S.WHITE, S.TEAL, S.PINK

# id: (line1, line2 (highlighted), character spec, mood, kicker)
COVERS = {
    "01_Knuckle_Crack": ("DOES CRACKING KNUCKLES", "CAUSE ARTHRITIS?", {"kind": "hand"}, "shock", "YOUR MUM LIED"),
    "02_Breathe_Out_Fat": ("WHERE DOES", "FAT GO?", {"kind": "fat"}, "happy", "YOU BREATHE IT OUT"),
    "03_wrinkly_fingers": ("WHY DO FINGERS", "GO WRINKLY?", {"kind": "hand", "wrinkly": 1}, "shock", "IT'S ON PURPOSE"),
    "04_goosebumps": ("WHY DO WE GET", "GOOSEBUMPS?", {"kind": "blob", "color": "yellow"}, "shock", "BLAME YOUR ANCESTORS"),
    "05_onions_cry": ("WHY DO ONIONS", "MAKE YOU CRY?", {"kind": "onion"}, "shock", "IT'S A CHEMICAL ATTACK"),
    "06_brain_freeze": ("WHAT IS", "BRAIN FREEZE?", {"kind": "icecream"}, "shock", "YOUR BRAIN ISN'T FROZEN"),
    "07_voice_recording": ("WHY DOES YOUR VOICE", "SOUND WEIRD?", {"kind": "ear"}, "shock", "ON RECORDINGS"),
    "08_stomach_growl": ("WHY DOES YOUR", "STOMACH GROWL?", {"kind": "stomach"}, "shock", "IT'S A CLEANING CYCLE"),
    "09_cant_tickle": ("WHY CAN'T YOU", "TICKLE YOURSELF?", {"kind": "hand"}, "shock", "BLAME YOUR BRAIN"),
    "10_taller_morning": ("YOU'RE TALLER", "IN THE MORNING", {"kind": "blob", "color": "teal"}, "shock", "BY UP TO 2 CM"),
    "11_sun_sneeze": ("WHY DOES THE SUN", "MAKE YOU SNEEZE?", {"kind": "blob", "color": "yellow"}, "shock", "1 IN 4 PEOPLE DO"),
    "12_nasal_cycle": ("YOU BREATHE THROUGH", "ONE NOSTRIL", {"kind": "blob", "color": "pink"}, "shock", "TRY IT RIGHT NOW"),
    "13_stomach_acid": ("WHY DOESN'T YOUR STOMACH", "DIGEST ITSELF?", {"kind": "stomach"}, "shock", "IT HAS A SLIME SHIELD"),
    "14_pins_needles": ("WHAT ARE", "PINS & NEEDLES?", {"kind": "blob", "color": "orange"}, "shock", "YOUR LEG ISN'T ASLEEP"),
    "15_bones_rebuild": ("YOUR BONES ARE", "REBUILDING NOW", {"kind": "blob", "color": "white"}, "shock", "10% EVERY YEAR"),
    "16_eye_twitch": ("WHY DOES YOUR", "EYE TWITCH?", {"kind": "blob", "color": "teal"}, "worried", "DON'T PANIC"),
    "17_yawn": ("TRY NOT TO", "YAWN", {"kind": "blob", "color": "teal"}, "sleepy", "BET YOU CAN'T"),
    "18_hiccups": ("WHAT ACTUALLY", "CAUSES HICCUPS?", {"kind": "lungs"}, "shock", "68 YEARS STRAIGHT"),
    "19_blind_spot": ("THERE'S A HOLE", "IN YOUR VISION", {"kind": "blob", "color": "blue"}, "shock", "TRY THE TEST"),
    "20_ears_pop": ("WHY DO YOUR", "EARS POP?", {"kind": "ear"}, "shock", "A HIDDEN TUBE"),
    "21_hypnic_jerk": ("THAT FALLING JOLT", "AS YOU SLEEP", {"kind": "blob", "color": "purple"}, "shock", "IT HAS A NAME"),
    "22_cant_hum": ("PINCH YOUR NOSE", "AND HUM", {"kind": "blob", "color": "pink"}, "shock", "YOU CAN'T"),
    "23_sneeze_eyes": ("CAN YOU SNEEZE", "WITH EYES OPEN?", {"kind": "blob", "color": "yellow"}, "shock", "EYES WON'T POP OUT"),
    "24_heart_beats": ("YOUR HEART", "NEVER STOPS", {"kind": "heart"}, "happy", "100,000 BEATS A DAY"),
    "25_head_rush": ("STOOD UP", "TOO FAST?", {"kind": "blob", "color": "red"}, "shock", "WHY YOU SEE STARS"),
    "26_side_stitch": ("WHAT IS A", "SIDE STITCH?", {"kind": "blob", "color": "orange"}, "worried", "STILL A MYSTERY"),
    "27_earwax": ("STOP CLEANING", "YOUR EARS", {"kind": "ear"}, "shock", "EARWAX HELPS YOU"),
    "28_sore_muscles": ("IT'S NOT", "LACTIC ACID", {"kind": "blob", "color": "orange"}, "worried", "WHY YOU'RE SO SORE"),
    "29_shivering": ("WHY DO YOU", "SHIVER?", {"kind": "blob", "color": "blue"}, "shock", "YOUR MUSCLES ARE A HEATER"),
    "30_cold_runny_nose": ("WHY DOES COLD AIR", "MAKE YOUR NOSE RUN?", {"kind": "blob", "color": "blue"}, "worried", "YOU'RE NOT ILL"),
    "31_turkey_sleep": ("DOES TURKEY", "MAKE YOU SLEEPY?", {"kind": "stomach"}, "sleepy", "THE TURKEY IS INNOCENT"),
    "32_cold_hands": ("WHY ARE YOUR", "HANDS SO COLD?", {"kind": "hand"}, "worried", "IT'S A SACRIFICE"),
    "33_see_breath": ("WHY CAN YOU", "SEE YOUR BREATH?", {"kind": "blob", "color": "blue"}, "shock", "YOU MADE A CLOUD"),
    "34_winter_colds": ("WHY DO COLDS", "LOVE WINTER?", {"kind": "blob", "color": "green"}, "worried", "YOUR NOSE HOLDS THE ANSWER"),
    "35_sprouts_bitter": ("HATE SPROUTS?", "IT'S YOUR GENES", {"kind": "blob", "color": "green"}, "shock", "YOU'RE NOT FUSSY"),
    "36_smell_memory": ("WHY SMELLS ARE", "TIME TRAVEL", {"kind": "brain"}, "happy", "THE PROUST EFFECT"),
    "37_funny_bone": ("YOUR FUNNY BONE", "ISN'T A BONE", {"kind": "hand"}, "shock", "IT'S A NERVE"),
    "38_cold_pee": ("WHY DOES COLD", "MAKE YOU PEE?", {"kind": "blob", "color": "yellow"}, "shock", "IT HAS A NAME"),
    "39_chapped_lips": ("WHY DO LIPS", "CHAP IN WINTER?", {"kind": "blob", "color": "pink"}, "worried", "THEY'RE MISSING SOMETHING"),
    "40_brain_energy": ("YOUR BRAIN USES", "20% OF YOUR ENERGY", {"kind": "brain"}, "shock", "THE HUNGRIEST ORGAN"),
    "41_red_nose_cold": ("WHY DOES YOUR NOSE", "GO RED?", {"kind": "blob", "color": "red"}, "shock", "IT'S ON PURPOSE"),
    "42_winter_sleepy": ("WHY ARE YOU SO", "SLEEPY IN WINTER?", {"kind": "blob", "color": "purple"}, "sleepy", "BLAME THE DARK"),
    "43_XMAS-EVE_cant_sleep": ("WHY CAN'T YOU SLEEP", "ON CHRISTMAS EVE?", {"kind": "brain"}, "shock", "CHRISTMAS EVE", (0.85, 0.15, 0.2)),
    "44_XMAS-EVE_mistletoe_kiss": ("WHAT HAPPENS", "INSIDE A KISS?", {"kind": "heart"}, "happy", "MISTLETOE SCIENCE", (0.1, 0.6, 0.3)),
    "45_XMAS-DAY_gift_joy": ("WHY GIVING", "FEELS SO GOOD", {"kind": "heart"}, "happy", "MERRY CHRISTMAS", (0.85, 0.15, 0.2)),
    "46_XMAS-DAY_stomach_stretch": ("HOW FAR CAN YOUR", "STOMACH STRETCH?", {"kind": "stomach"}, "shock", "CHRISTMAS DINNER", (0.1, 0.6, 0.3)),
    "47_BOXING-DAY_stiff_sofa": ("WHY DOES THE SOFA", "MAKE YOU STIFF?", {"kind": "blob", "color": "orange"}, "worried", "BOXING DAY", (0.1, 0.6, 0.3)),
    "48_BOXING-DAY_contagious_laugh": ("WHY ARE LAUGHS", "SO CATCHING?", {"kind": "blob", "color": "yellow"}, "happy", "BOXING DAY", (0.85, 0.15, 0.2)),
    "49_static_shock": ("WHY DO DOORKNOBS", "SHOCK YOU?", {"kind": "hand"}, "shock", "WINTER SCIENCE"),
    "50_cold_clumsy_fingers": ("WHY DO COLD FINGERS", "GO CLUMSY?", {"kind": "hand", "color": "blue"}, "worried", "WINTER SCIENCE"),
    "51_frosty_tingle": ("WHY DO COLD FINGERS", "BURN INDOORS?", {"kind": "hand", "color": "red"}, "shock", "WINTER SCIENCE"),
    "77_BOXING-DAY_bloated": ("WHY DO YOU FEEL", "SO BLOATED?", {"kind": "stomach"}, "shock", "3 THINGS GOING ON"),
    "78_why_eyebrows": ("WHY DO WE HAVE", "EYEBROWS?", {"kind": "blob", "color": "orange"}, "shock", "NOT JUST FOR LOOKS"),
    "79_bruise_colours": ("WHY DO BRUISES", "CHANGE COLOUR?", {"kind": "blob", "color": "purple"}, "shock", "RED TO YELLOW"),
    "80_why_blush": ("WHY DO WE", "BLUSH?", {"kind": "blob", "color": "pink"}, "shock", "THE MOST HUMAN THING"),
    "81_fingerprints": ("WHY DO WE HAVE", "FINGERPRINTS?", {"kind": "hand"}, "shock", "EVEN TWINS DIFFER"),
    "82_breathe_swallow": ("CAN YOU BREATHE", "AND SWALLOW?", {"kind": "blob", "color": "teal"}, "shock", "TRY IT NOW"),
    "83_why_snore": ("WHY DO PEOPLE", "SNORE?", {"kind": "blob", "color": "purple"}, "sleepy", "IT'S NOT THE NOSE"),
    "84_belly_button": ("WHAT IS YOUR", "BELLY BUTTON?", {"kind": "blob", "color": "orange"}, "shock", "YOUR FIRST SCAR"),
    "85_chilli_hot": ("WHY DOES CHILLI", "FEEL HOT?", {"kind": "blob", "color": "red"}, "shock", "NOTHING IS BURNING"),
    "86_eye_sleep": ("WHAT IS THE SLEEP", "IN YOUR EYES?", {"kind": "blob", "color": "yellow"}, "sleepy", "IT HAS A NAME"),
    "87_nails_grow": ("WHY DO FINGERNAILS", "GROW FASTER?", {"kind": "hand"}, "shock", "2X FASTER THAN TOES"),
    "88_NEWYEAR_exercise_feel_good": ("WHY DOES EXERCISE", "FEEL SO GOOD?", {"kind": "heart"}, "happy", "NEW YEAR, NEW YOU"),
}


def rays(cr, x, y, n, r0, r1, c, a):
    for k in range(n):
        th = 2 * math.pi * k / n
        cr.move_to(x + r0 * math.cos(th - .07), y + r0 * math.sin(th - .07))
        cr.line_to(x + r1 * math.cos(th), y + r1 * math.sin(th))
        cr.line_to(x + r0 * math.cos(th + .07), y + r0 * math.sin(th + .07))
        cr.close_path()
    cr.set_source_rgba(*c, a); cr.fill()


def cover(cid, out):
    l1, l2, ch, mood, kick = COVERS[cid][:5]
    kcol = COVERS[cid][5] if len(COVERS[cid]) > 5 else PINK
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
    B.background(cr, 4.0)
    cx, cy = W / 2, 1200
    rays(cr, cx, cy, 18, 200, 900, YEL, .07)
    glow_circle(cr, cx, cy, 420, YEL, .18)
    S.character(cr, ch, cx, cy + (45 if ch.get("kind") == "onion" else 0), 225, 1.3, mood)
    # brand tag
    txt = "@cellsplained"; font(cr, 38, True); tw = cr.text_extents(txt).x_advance
    w = tw + 88; x0 = (W - w) / 2; y0 = 300
    rrect(cr, x0, y0, w, 64, 32); cr.set_source_rgba(0, 0, 0, .45); cr.fill()
    cr.new_path(); cr.arc(x0 + 34, y0 + 32, 11, 0, 2 * math.pi); cr.set_source_rgb(*TEAL); cr.fill()
    stext(cr, txt, x0 + 56, y0 + 45, 38, WHITE, sw=0, align="l")
    # headline
    S.big_text(cr, l1, W / 2, 520, 92, WHITE, rot=-0.02, maxw=960)
    S.big_text(cr, l2, W / 2, 680, 132, YEL, rot=-0.04, maxw=980)
    # kicker sticker
    font(cr, 50, True); kw = cr.text_extents(kick).x_advance + 90
    cr.save(); cr.translate(W / 2, 1585); cr.rotate(0.03)
    rrect(cr, -kw / 2, -55, kw, 110, 55); cr.set_source_rgb(*kcol); cr.fill()
    stext(cr, kick, 0, 18, 50, WHITE, sw=0); cr.restore()
    surf.write_to_png(out)


if __name__ == "__main__":
    os.makedirs("covers", exist_ok=True)
    import sys
    for cid in (sys.argv[1:] or COVERS):
        cover(cid, f"covers/cover_{cid}.png"); print("cover", cid)
