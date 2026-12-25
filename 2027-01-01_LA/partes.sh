# Renderiza as partes do longo que faltam (pula as prontas em /tmp/la01/lp). bash partes.sh 0 3 7 4 & bash partes.sh 1 2 5 6 8
cd /home/claude/pipo-canal/fila/2027-01-01_LA
export NUMBA_NUM_THREADS=1 OPENCV_FOR_THREADS_NUM=1 OMP_NUM_THREADS=1
for p in "$@"; do python3 longo.py parte $p 2>&1 | grep -v -i "muxer\|muxing\|trailer\|broken" ; done
