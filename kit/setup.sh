#!/bin/bash
# Prepara o ambiente de producao do canal (rodar 1x por sessao). Uso: bash setup.sh
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"
ldconfig -p | grep -q libEGL.so.1 || (apt-get install -y -q libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxrender1 libxxf86vm1 libxfixes3 >/dev/null 2>&1 || (apt-get update -q >/dev/null && apt-get install -y -q libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxrender1 libxxf86vm1 libxfixes3 >/dev/null))   # bpy aborta sem libEGL
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q bpy
python3 -c "import edge_tts" 2>/dev/null || pip install --break-system-packages -q edge-tts
python3 -c "import numpy, PIL" 2>/dev/null || pip install --break-system-packages -q numpy pillow
python3 -c "import cairo" 2>/dev/null || pip install --break-system-packages -q pycairo   # kit2d (04/12)
[ -d "$KIT/sfx" ] || python3 "$KIT/sfx_procedural.py" "$KIT/sfx"
# 11/12 (aprovado pelo Lucas): efeitos por código e checagem de pronúncia. Versão do Earshot lida na quarentena; falha não trava a produção.
python3 -c "import earshot" 2>/dev/null || pip install --break-system-packages -q "earshot @ git+https://github.com/Leonxlnx/earshot@7a7f7c5c70d4a763a1eca4b3666af7c77e313f97" || echo "AVISO: earshot não instalou (efeitos novos: CC0 de fora)"
python3 -c "import faster_whisper" 2>/dev/null || pip install --break-system-packages -q faster-whisper || echo "AVISO: faster-whisper não instalou (kit/pronuncia.py sai com 3)"
which ffmpeg >/dev/null
echo "KIT pronto em $KIT"
