#!/bin/bash
# Makes a finished boss victory video from one clip: nothing cut, two-pass H.264, loudness matched, last 0.6 s faded out.
# Usage: finish.sh CLIP.mp4 OUT.mp4 [KBITS]   (KBITS default 1650, about 3.3 MB for 15 s)
set -e
IN=$1; OUT=$2; K=${3:-1650}; L=$(mktemp -d)
D=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$IN"); ST=$(python3 -c "print(round($D-0.6,3))")
m=$(ffmpeg -hide_banner -nostats -i "$IN" -vn -af loudnorm=print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$m" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
AF="loudnorm=I=-15.5:TP=-1.0:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset),atrim=0:$D,afade=t=out:st=$ST:d=0.6,aresample=44100"
VF="scale=1280:720,fade=t=out:st=$ST:d=0.6"
C="-c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -r 24 -b:v ${K}k -maxrate $((K*2))k -bufsize $((K*4))k -passlogfile $L/p"
ffmpeg -v error -y -i "$IN" -vf "$VF" $C -pass 1 -an -f null -
ffmpeg -v error -y -i "$IN" -map 0:v -map 0:a -vf "$VF" -af "$AF" $C -pass 2 -c:a aac -b:a 128k -ar 44100 -ac 2 -t "$D" -map_metadata -1 -movflags +faststart "$OUT"
rm -r "$L"; stat -c '%n %s bytes' "$OUT"
ffmpeg -hide_banner -nostats -i "$OUT" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:" | tail -2
