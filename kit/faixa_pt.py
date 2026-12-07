"""Faixa de áudio em PORTUGUÊS (virada para o inglês, decisão do Lucas 07/12): o inverso do kit/faixa_en.py.

Desde 08/12 o vídeo nasce em inglês (roteiro.json + timing.json mestres em EN). O YouTube recebe esta faixa PT
como áudio adicional, e a versão PT do vídeo (Instagram/Facebook) usa a mesma voz:

  python3 kit/faixa_pt.py WORK            -> WORK/faixa_pt.mp3 + WORK/aud_pt/l*.wav + WORK/timing_pt.json
  PIPO_LANG=pt python3 kit2d/render2d.py WORK --lang   -> WORK/frames_pt/ (só as cenas com texto desenhado)
  python3 kit/compose.py WORK pt WORK/final_pt.mp4      -> versão PT (legenda PT, pílulas PT, voz PT)

Precisa de WORK/roteiro_pt.json: {"lines": ["fala 0 em PT", ...]} com UMA fala PT para cada fala EN do timing.json,
na mesma ordem. LOCALIZADA, não traduzida: mesmo fato e fonte, unidades em métrico/°C/R$ (na fala PT nunca pés,
milhas, °F ou US$). A voz é "voz_pt" do roteiro.json (ou "voz"/"voice" do roteiro_pt.json), da lista de kit/idioma.py.
O português é mais longo: escreva a fala PT mais curta que a EN (localização livre) em vez de contar com a
aceleração; cada fala é acelerada até 1,3x para caber na janela da fala EN. Saída 3 = alguma fala ESTOURA:
encurte essa fala no roteiro_pt.json e rode de novo.
Rede: o edge-tts usa WebSocket; se falhar, grave "faixa_pt_motivo" no meta.json (o guardrails avisa em vez de falhar)
e deixe o roteiro_pt.json na pasta para outra sessão gerar.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faixa_en  # noqa: E402  o mesmo motor, com os papéis trocados

TETO = 1.3


def main(W):
    return faixa_en.main(W, "pt", TETO)


if __name__ == "__main__":
    sys.exit(3 if main(sys.argv[1]) else 0)
