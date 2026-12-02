#!/bin/bash
v=$1
ffmpeg -y -loglevel error -i Cellsplained_$v.mp4 -i covers/cover_$v.png -filter_complex "[0:v][1:v]overlay=0:0:enable='lt(n,2)',format=yuv420p" -c:v libx264 -preset veryfast -crf 18 -profile:v high -c:a copy -movflags +faststart final4/Cellsplained_$v.mp4 && echo "EMB $v"
