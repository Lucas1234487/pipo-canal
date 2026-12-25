set -e; cd /home/claude/pipo-canal/fila/2026-12-30_LD; rm -f /tmp/ld30/seg/*; python3 render.py video; FB=1 python3 render.py fb; mkdir -p /tmp/ld30/ts; cd /tmp/ld30; P=/home/claude/pipo-canal/fila/2026-12-30_LD
C="-c:v libx264 -preset medium -profile:v high -level 4.1 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 1340k -maxrate 5200k -bufsize 10400k -aq-mode 3 -x264-params stitchable=1"
export C; one(){ n=$(basename $1 .mkv); ffmpeg -v error -y -i $1 $C -threads 1 -pass 1 -passlogfile ts/$n -an -f null /dev/null; ffmpeg -v error -y -i $1 $C -threads 1 -pass 2 -passlogfile ts/$n -an -f mpegts ts/$n.ts; echo cod $n; }; export -f one
ls -S seg/*.mkv | xargs -P 2 -I{} bash -c 'one {}'
U=$(ls seg/p*_fb.mkv | xargs -n1 basename | sed 's/_fb.mkv//')
for v in pt fb; do : > l_$v.txt; for f in $(ls seg/p??.mkv); do n=$(basename $f .mkv); [ $n = $U ] && [ $v = fb ] && n=${U}_fb; echo "file '/tmp/ld30/ts/$n.ts'" >> l_$v.txt; done; O=upload.mp4; [ $v = fb ] && O=upload_fb.mp4; ffmpeg -v error -y -f concat -safe 0 -i l_$v.txt -i final_$v.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart $P/$O; done; touch longo.ok; echo FEITO
