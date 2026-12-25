#!/bin/bash
# Uso: monta.sh CAMADAS TRABALHO SAIDA.mp4   (10 pedaços, 2 por vez; pedaço pronto não é refeito)
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$2"
seq 0 9 | xargs -P 2 -I{} bash -c 'a=$(({}*75)); f="'"$2"'/p{}.mkv"; [ -f "$f" ] || { nice python3 "'"$D"'/filme.py" "'"$1"'" video $a $((a+75)) "$f.tmp.mkv" && mv "$f.tmp.mkv" "$f"; }'
for i in $(seq 0 9); do echo "file '$2/p$i.mkv'"; done > "$2/l.txt"
[ "$(ls "$2"/p?.mkv | wc -l)" = 10 ] && ffmpeg -y -v error -f concat -safe 0 -i "$2/l.txt" -c:v libvpx-vp9 -i "$D/../../assets/marca/marca_animada_eco.webm" -i /tmp/sol/som/som.wav -filter_complex "[1]scale=210:-1[m];[0][m]overlay=W-w-33:177:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -b:v 8200k -maxrate 11000k -bufsize 14000k -c:a aac -b:a 192k -t 25 -movflags +faststart "$3" && echo PRONTO
