#!/bin/bash
# Joins boss video clips with short dissolves into one lossless .mov, then use finish.sh on it.
# Usage: join.sh OUT.mov A.mp4 GAINdB DISSOLVE_S B.mp4 GAINdB [DISSOLVE_S C.mp4 GAINdB ...]   All clips 1280 x 720, 24 fps, with sound.
set -e
OUT=$1; shift; IN=(-i "$1"); G=("$2"); X=(); shift 2
while [ $# -ge 3 ]; do X+=("$1"); IN+=(-i "$2"); G+=("$3"); shift 3; done
f=""; n=${#G[@]}
for ((i=0;i<n;i++)); do f+="[$i:v]fps=24,scale=1280:720,setsar=1,format=yuv420p,settb=1/24,setpts=PTS-STARTPTS[v$i];[$i:a]aresample=48000,volume=${G[i]}dB,asetpts=PTS-STARTPTS[a$i];"; done
V=v0; A=a0; T=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "${IN[1]}")
for ((i=1;i<n;i++)); do d=${X[i-1]}; o=$(python3 -c "print(round($T-$d,4))")
  f+="[$V][v$i]xfade=transition=fade:duration=$d:offset=$o[vx$i];[$A]atrim=0:$T[at$i];[at$i][a$i]acrossfade=d=$d:c1=tri:c2=tri[ax$i];"; V=vx$i; A=ax$i
  T=$(python3 -c "print(round($o+$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "${IN[2*i+1]}"),4))"); done
ffmpeg -v error -y "${IN[@]}" -filter_complex "${f%;}" -map "[$V]" -map "[$A]" -t "$T" -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le "$OUT"
echo "$OUT $T s"
