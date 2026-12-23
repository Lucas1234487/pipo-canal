# codifica cada segmento em 2 passes (retomável) e cola; pt e fb só diferem no último. bash monta.sh
set -e; cd /tmp/lf; P=/home/claude/pipo-canal/fila/2026-12-27_LF; mkdir -p ts
C="-c:v libx264 -preset medium -profile:v high -level 4.1 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 1250k -maxrate 4200k -bufsize 8400k -aq-mode 3 -x264-params stitchable=1"
for f in seg/p0*.mkv; do n=$(basename $f .mkv); [ -f ts/$n.ts ] && continue
[ -f ts/$n.p1 ] || { ffmpeg -v error -y -i $f $C -pass 1 -passlogfile ts/$n -an -f null /dev/null; touch ts/$n.p1; }; ffmpeg -v error -y -i $f $C -pass 2 -passlogfile ts/$n -an -f mpegts ts/$n.part; mv ts/$n.part ts/$n.ts; echo $n; done
for v in pt fb; do : > l_$v.txt; for i in 0 1 2 3 4 5 6 7; do n=p0$i; [ $i = 7 ] && [ $v = fb ] && n=p07_fb; echo "file '/tmp/lf/ts/$n.ts'" >> l_$v.txt; done
O=$P/upload.mp4; [ $v = fb ] && O=$P/upload_fb.mp4
ffmpeg -v error -y -f concat -safe 0 -i l_$v.txt -i final_$v.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart $O; done; echo FEITO
