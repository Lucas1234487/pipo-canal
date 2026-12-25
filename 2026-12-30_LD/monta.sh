# Retomável: refaz só a parte sem .ok em /tmp/ld30/ok. bash monta.sh [partes...]; "junta" no fim. Para refazer uma parte: rm /tmp/ld30/ok/pNN.
set -e; P=/home/claude/pipo-canal/fila/2026-12-30_LD; cd $P; mkdir -p /tmp/ld30/ts /tmp/ld30/ok
C="-c:v libx264 -preset medium -profile:v high -level 4.1 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 1340k -maxrate 5200k -bufsize 10400k -aq-mode 3 -x264-params stitchable=1"
for n in "$@"; do
 if [ $n = junta ]; then cd /tmp/ld30
  for v in pt fb; do : > l_$v.txt; for k in 00 01 02 03 04 05 06 07; do f=p$k; [ $k = 07 ] && [ $v = fb ] && f=p07_fb; [ -f ok/p$k ] && [ -s ts/$f.ts ]; echo "file '/tmp/ld30/ts/$f.ts'" >> l_$v.txt; done; O=upload.mp4; [ $v = fb ] && O=upload_fb.mp4
   ffmpeg -v error -y -f concat -safe 0 -i l_$v.txt -i final_$v.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart $P/$O; done; touch longo.ok; echo FEITO; continue; fi
 [ -f /tmp/ld30/ok/$n ] && continue
 python3 $P/render.py video $((10#${n#p})) | grep -i aviso || true; cd /tmp/ld30
 ffmpeg -v error -y -i seg/$n.mkv $C -threads 1 -pass 1 -passlogfile ts/$n -an -f null /dev/null; ffmpeg -v error -y -i seg/$n.mkv $C -threads 1 -pass 2 -passlogfile ts/$n -an -f mpegts ts/$n.new.ts; mv ts/$n.new.ts ts/$n.ts; touch ok/$n; echo cod $n; cd $P
done
