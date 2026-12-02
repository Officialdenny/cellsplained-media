# Cellsplained storyboard format (story.py)

    python3 story.py STORY.json preview 0:2.5 3:4.0   # frames -> sp_<i>_<t>.png
    python3 story.py STORY.json events                # -> <name>_events.json (pop, whoosh, ding, chime, tick, riser, buzz, boom, beep, total)
    python3 story.py STORY.json render 0 1 2 ...      # -> scenes_<name>/s<i>.mp4
Audio: reuse audio3.py with the events file + voice wav. Mux as before.

## Top level
| key | meaning |
|---|---|
| name | output prefix |
| vo | timing json from split2.py (number of lines must equal number of scenes) |
| caption_subs | [["a hundred and fifty","150"], ...] text swaps for captions only |
| loop_title | ["LINE 1","LINE 2"] shown by outro_loop's final flash |
| scenes | list of {"type", "params", "cues"} |

Cues: `{"key": "phrase spoken in this scene's line"}` (timed from the real voiceover) or a number (seconds into the scene). A missing phrase fails loudly at load.

## Params every scene accepts
- `title` (+ `title_size`, `title_color`): top stamp at y≈430 (auto-hides when counter/stat/list value appears). Optional cue `title`.
- `stamps`: [{"text","cue","color","y"(default 1330),"size","rot","hold","x"}]
- `citation`: small grey text at the bottom.
- `boom`: cue → flash + burst + boom SFX + big punch zoom.
- `riser`: [cue_from, cue_to] rising tension sound.
- `zoom`: [[cue, z], ...] extra camera zoom keyframes (1.0 = normal).
Colours: yellow, teal, pink, white, red, green, muted, blue, grey, orange, purple, or [r,g,b] 0-1.

## Characters (`{"kind", "color", "label", "mood", "mood_after", "wrinkly", "letter"}`)
kinds: fat (fat cell), blob/cell (any colour), bubble, drop, gas, co2, o2, lungs, brain, hand (wrinkly 0-1 adds fingertip wrinkles), onion, icecream, ear, stomach, heart (beats), atom (letter C/H/O).
moods: happy, chill, worried, shock, sleepy.

## Scene types
| type | params | cues |
|---|---|---|
| title_slam | top, big (use `|` for 2 lines), big_color, top_color, character, sub | top, big, char |
| question | text, size, color, character, mood_after | text, react |
| poll | answers[], highlight (index), highlight_label, people[characters], sub | answers, highlight |
| myth_x | claim, verdict, verdict_color, character | claim, strike, verdict |
| character_scene | character, size, moods [[cue,mood]], orbit {kind,count,radius,color,mood}, orbit_cue | (free) |
| chain_reaction | items [2-3 characters with label], arrow_color | c0, c1, c2 |
| labelled_diagram | character, size, labels [{text,cue,side left/right,dy,color}] max 4 | (free) |
| counter | from, to, decimals, prefix, unit, sub, color, size, character | start, end |
| compare_cards | cards [{title,value,sub,color}] x2, marks [tick/cross/none] | c0, c1, marks |
| list_cards | stat, stat_sub, stat_color, items [{label,kind,color}] max 4 | stat, i0..i3 |
| stat_stamp | value, caption, color, size, character, stream {kind,count} | value |
| timer_ring | from, to, unit, label, character, mood_end | start, end |
| outro_loop | big, big_color, prompt, character | big, prompt (then auto flash to loop_title) |

Layout rules baked in: text auto-shrinks to fit 960-980 px; content stays between y≈330 and y≈1440; captions own y≈1480-1640.
Example: story_demo.json (video 02 rebuilt as a storyboard).
