#!/bin/sh
# Usage: sh master_audio.sh video_no_audio.mp4 mix.wav out.mp4 [LUFS]
# Two-pass loudnorm (works on ffmpeg 6+). Default -14 LUFS, -1 dBTP.
set -e
V="$1"; A="$2"; OUT="$3"; I="${4:--14}"
J=$(ffmpeg -hide_banner -i "$A" -af loudnorm=I=$I:TP=-1:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g() { echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$V" -i "$A" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 \
  -af "loudnorm=I=$I:TP=-1:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
  -shortest -movflags +faststart "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tail -2
