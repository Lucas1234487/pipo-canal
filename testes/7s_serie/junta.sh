#!/bin/sh
# junta desenho e som no arquivo final. sh junta.sh <cena> <saida.mp4>   (usa /tmp/p8/<cena>.mkv e /tmp/p8/som_<cena>.wav)
ffmpeg -y -v error -i /tmp/p8/$1.mkv -i /tmp/p8/som_$1.wav -map 0:v -map 1:a -vf "scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 15 -r 30 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -af "aresample=192000,alimiter=limit=0.62:level=0:attack=1:release=50,aresample=48000" -c:a aac -b:a 192k -ar 48000 -t 6.6 -movflags +faststart $2
