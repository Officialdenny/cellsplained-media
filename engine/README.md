# Cellsplained video engine

Python + pycairo + ffmpeg pipeline that renders 1080x1920 30fps animated shorts.

- `render3.py` — video 01 (knuckle crack): shared engine (palette, characters, camera, captions, CELLSPLAINED tag, grain) + 9 scene classes. Usage: `python3 render3.py preview 0:2.5`, `python3 render3.py events`, `python3 render3.py 0 1 2 ...`
- `render_fat.py` — video 02 (breathe out fat), same engine, new scenes. Reads `VO_JSON` (default vo_fat.json).
- `split2.py MINGAP lines.json voice.wav out.json` — splits an ElevenLabs voiceover into timed sentences by pauses (use MINGAP 0.3).
- `audio3.py` / `audio_fat.py` — synthesised lo-fi beat + SFX from the events json, ducked under the voice.
- `brand.py` — profile picture + YouTube banner.

Deps: `pip install pycairo numpy soundfile pillow` and ffmpeg. Font: Poppins.
Final mux: concat scenes with `-c copy`, add audio with `loudnorm=I=-15:TP=-2,alimiter=limit=0.79:level=disabled`.
