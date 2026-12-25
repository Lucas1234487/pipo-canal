# Junta as partes e o encerramento, 2 passes, cabe em 95 MB: bash junta.sh -> upload.mp4, upload_fb.mp4, faixa_en.mp3
set -e; P=/home/claude/pipo-canal/fila/2027-01-01_LA; B=/tmp/la01; cd $B; C="-c:v libx264 -preset medium -profile:v high -level 4.1 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 1310k -maxrate 6000k -bufsize 12000k -aq-mode 3"
for k in 0 1 2 3 4 5 6 7 8; do echo "file '$B/lp/p0$k.mkv'"; done > corpo.txt
for v in "" _fb; do [ -s fecho/f$v.mkv ] || ffmpeg -v error -y -i fecho/fecho$v.mp4 -an -r 30 -frames:v 330 -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p fecho/f$v.mkv; (cat corpo.txt; echo "file '$B/fecho/f$v.mkv'") > l$v.txt; done
for v in "" _fb; do m=pt; [ "$v" = _fb ] && m=fb
 [ -s v$v.ok ] || { ffmpeg -v error -y -f concat -safe 0 -i l$v.txt $C -pass 1 -passlogfile 2p$v -an -f null /dev/null; ffmpeg -v error -y -f concat -safe 0 -i l$v.txt $C -pass 2 -passlogfile 2p$v -an video$v.mp4; echo ok > v$v.ok; }
 ffmpeg -v error -y -i video$v.mp4 -i mix_$m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $P/upload$v.mp4; done
ffmpeg -v error -y -i mix_en.wav -b:a 160k $P/faixa_en.mp3; ls -la $P/upload*.mp4 $P/faixa_en.mp3; echo FEITO
