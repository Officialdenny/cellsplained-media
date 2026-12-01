#!/bin/bash
set -e
v=$1; b=board_$v.json; n=cs$v
python3 story.py $b events >/dev/null
sed -e "s/events3.json/${n}_events.json/; s/liam.wav/vo_$v.wav/; s/mix3.wav/mix_$v.wav/" audio3.py > audio_$v.py
python3 audio_$v.py >/dev/null
python3 story.py $b render 0 1 2 3 4 5 6 7 8 >/dev/null
printf "file 'scenes_$n/s%d.mp4'\n" 0 1 2 3 4 5 6 7 8 > list_$v.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list_$v.txt -c copy v_$v.mp4
ffmpeg -y -loglevel error -i v_$v.mp4 -i mix_$v.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.79:level=disabled" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart Cellsplained_$v.mp4
echo "DONE $v $(ffprobe -v error -show_entries format=duration -of csv=p=0 Cellsplained_$v.mp4)"
