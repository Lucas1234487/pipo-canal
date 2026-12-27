# Junta os pedacos em 2 passes, cabe em 95 MB: bash junta.sh -> upload.mp4, upload_fb.mp4, faixa_en.mp3
set -e; P=/home/claude/pipo-canal/fila/2027-01-03_LF; B=/tmp/pf; cd $B; C="-vf scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -profile:v high -level 4.1 -pix_fmt yuv420p -g 150 -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 1310k -maxrate 6000k -bufsize 12000k -aq-mode 3"
python3 - <<'X'
import json
L=json.load(open('/tmp/pf/lp/lista.json')); F={a:f for f,a,b in json.load(open('/tmp/pf/lp/lista_fb.json'))}
open('/tmp/pf/l.txt','w').write(''.join(f"file '{f}'\n" for f,a,b in L)); open('/tmp/pf/l_fb.txt','w').write(''.join(f"file '{F.get(a,f)}'\n" for f,a,b in L))
X
for v in ${1:-pt _fb}; do [ "$v" = pt ] && v=""; m=pt; [ "$v" = _fb ] && m=fb
 ffmpeg -v error -y -f concat -safe 0 -i l$v.txt $C -pass 1 -passlogfile 2p$v -an -f null /dev/null; ffmpeg -v error -y -f concat -safe 0 -i l$v.txt $C -pass 2 -passlogfile 2p$v -an video$v.mp4
 ffmpeg -v error -y -i video$v.mp4 -i som_$m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $P/upload$v.mp4; done
ffmpeg -v error -y -i som_en.wav -b:a 160k $P/faixa_en.mp3; ls -la $P/upload*.mp4 $P/faixa_en.mp3; echo FEITO
