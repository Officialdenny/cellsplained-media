#!/bin/bash
set -e
v=$1; shift; b=board_$v.json; n=cs$v
python3 story.py $b events >/dev/null
python3 audio_$v.py >/dev/null
python3 story.py $b render "$@" >/dev/null
ffmpeg -y -loglevel error -f concat -safe 0 -i list_$v.txt -c copy v_$v.mp4
ffmpeg -y -loglevel error -i v_$v.mp4 -i mix_$v.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.79:level=disabled" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart Cellsplained_$v.mp4
echo "REBUILT $v"
