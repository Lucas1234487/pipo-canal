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
# 19/12 (aprovado pelo Lucas): voz Kokoro-82M, Apache 2.0, na CPU. Pacote do PyPI (kokoro-onnx traz o espeak-ng embutido)
# e pesos da release do kokoro-onnx no GitHub (o Hugging Face fica bloqueado pelo proxy da nuvem). Falha não trava: o kit/tts.py cai para o edge-tts.
python3 -c "import kokoro_onnx, soundfile" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx soundfile || echo "AVISO: kokoro-onnx não instalou (voz: reserva edge-tts)"
KDIR="${PIPO_KOKORO_DIR:-$HOME/.pipo/kokoro}"; mkdir -p "$KDIR"
KURL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for par in "kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5" "voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"; do
  set -- $par
  if ! echo "$2  $KDIR/$1" | sha256sum -c --status 2>/dev/null; then
    curl -sSfL -o "$KDIR/$1.part" "$KURL/$1" && echo "$2  $KDIR/$1.part" | sha256sum -c --status && mv "$KDIR/$1.part" "$KDIR/$1" \
      || { rm -f "$KDIR/$1.part"; echo "AVISO: peso $1 do Kokoro não baixou ou não confere (voz: reserva edge-tts)"; }
  fi
done
which ffmpeg >/dev/null
echo "KIT pronto em $KIT"
