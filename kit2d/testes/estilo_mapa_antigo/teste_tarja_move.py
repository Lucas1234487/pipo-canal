"""A tarja do texto de tela (mapa_lugares.tarjas) segue o `move` do texto (câmera em zoom/pan, H 17/12). Uso: python3 kit2d/testes/estilo_mapa_antigo/teste_tarja_move.py"""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path[:0] = [os.path.join(REPO, "kit2d")]
from estilos import mapa_lugares as ML
el = dict(x=0.5, y=0.2, acoes=[dict(em=1.0, faz="move", para=[0.5, 0.3], dur=2.0)])
assert ML.pos_texto(el, 0.5) == (0.5, 0.2)
assert abs(ML.pos_texto(el, 2.0)[1] - 0.25) < 1e-6          # meio do caminho (curva simétrica)
assert abs(ML.pos_texto(el, 5.0)[1] - 0.3) < 1e-6
print("PASSOU")
