#!/bin/bash
# emenda.sh <origem.mp4> <corte_s (quadro-chave)> <final.mp4> <ganho_final_db> <nivel> <cor:sim|nao> <saida.mp4>
set -e
S=$1; K=$2; F=$3; G=$4; L=$5; C=$6; O=$7; W=$(mktemp -d)
N=$(python3 -c "print(round($K*30))")
[ "$C" = sim ] && COR="-color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709" || COR=""
[ "$C" = nao ] && VF="-vf setparams=range=unknown:color_primaries=unknown:color_trc=unknown:colorspace=unknown" || VF=""
ffmpeg -v error -y -i "$S" -an -c copy -frames:v $N -video_track_timescale 15360 $W/a.mp4
ffmpeg -v error -y -i $W/a.mp4 -c copy -bsf:v h264_mp4toannexb -frames:v 5 $W/a.h264
ffmpeg -v error -y -i "$F" -an $VF -r 30 -c:v libx264 -preset medium -crf 24 -maxrate 2600k -bufsize 4000k -profile:v high -level $L -pix_fmt yuv420p $COR -x264-params stitchable=1:keyint=60:min-keyint=6 -bsf:v "filter_units=remove_types=6" -video_track_timescale 15360 $W/b.mp4
ffmpeg -v error -y -i $W/b.mp4 -c copy -bsf:v h264_mp4toannexb -frames:v 5 $W/b.h264
python3 - $W/a.h264 $W/b.h264 <<'P'
import sys,re
def nal(p):
    d=open(p,'rb').read(400000); r={}
    for x in re.split(b'\x00\x00\x00?\x01',d):
        if x and (x[0]&31) in(7,8): r.setdefault(x[0]&31,x.rstrip(b'\0'))
    return r
a,b=nal(sys.argv[1]),nal(sys.argv[2])
print('SPS igual',a[7]==b[7],'PPS igual',a[8]==b[8]); print(a[7].hex(),b[7].hex(),a[8].hex(),b[8].hex())
P
printf "file a.mp4\nfile b.mp4\n" > $W/l.txt
FO=$(python3 -c "print($K-0.35)")
ffmpeg -v error -y -i "$S" -i "$F" -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:$K,asetpts=PTS-STARTPTS,afade=t=out:st=$FO:d=0.35,apad=whole_dur=$K[x];[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${G}dB[y];[x][y]concat=n=2:v=0:a=1[a]" -map "[a]" -c:a aac -b:a 112k $W/a.m4a
ffmpeg -v error -y -f concat -safe 0 -i $W/l.txt -i $W/a.m4a -map 0:v -map 1:a -c copy -movflags +faststart "$O"
rm -rf $W; ffprobe -v error -show_entries stream=codec_name,duration,nb_frames -of csv=p=0 "$O"; ls -l "$O"

ffprobe -v error -select_streams v -show_entries packet=pts -of csv=p=0 "$O" | tr -d ',' | sort -n | awk 'NR>1{d=$1-p; if(d!=512)b++} {p=$1} END{print NR" quadros, saltos ruins: "b+0}'
