#!/bin/sh
# Usage: sh add_end_card.sh short.mp4 out.mp4 [end_card.mp4]
# Crossfades (0.25 s) a 1.5 s end card (made with make_end_card.py) onto the end of a 1080x1920 Short, then re-masters to -14 LUFS.
set -e
IN="$1"; OUT="$2"; EC="${3:-$(dirname "$0")/end_card.mp4}"
X=0.25
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
OFF=$(python3 -c "print(round($D-$X,3))")
ffmpeg -v error -y -i "$IN" -i "$EC" -filter_complex \
"[0:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]xfade=transition=fade:duration=$X:offset=$OFF[v];\
[0:a]aresample=48000[x];[1:a]aresample=48000[y];[x][y]acrossfade=d=$X,loudnorm=I=-14:TP=-1:LRA=11[au]" \
-map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
echo "done: $OUT"
