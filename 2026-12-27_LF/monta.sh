set -e; cd /tmp/lf; P=/home/claude/pipo-canal/fila/2026-12-27_LF
X="-c:v libx264 -preset medium -b:v 1075k -maxrate 3800k -bufsize 7600k -aq-mode 3 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709"
ffmpeg -v error -y -f concat -safe 0 -i seg/lista.txt $X -pass 1 -passlogfile pl -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i seg/lista.txt -i final_pt.wav $X -pass 2 -passlogfile pl -map 0:v -map 1:a -c:a aac -b:a 160k -movflags +faststart -shortest $P/upload.mp4
echo FEITO
