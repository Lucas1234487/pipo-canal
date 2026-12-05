"""Teste padrao de estilo (cada kit2d/testes/estilo_<id>/teste.py chama testar(id)): gera a previa sem erro, confere 720x1280,
que a Pipo esta no quadro (caixa dentro da tela + pixels da Pipo), que a musica nao cobre a voz e que o estilo cumpre o contrato."""
import os, sys, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
import numpy as np
from PIL import Image
import previa as P
import estilos as ES


def testar(id):
    pasta = os.path.join(P.RAIZ, "kit2d", "testes", f"estilo_{id}")
    mod = ES.carregar(id)
    for k in ("PALETA", "FONTE", "fundo", "pos_camada", "TRILHA", "SFX", "ACESSORIO_PIPO"):
        assert hasattr(mod, k), f"falta {k}"
    r = P.gerar_previa(id, pasta)
    im = Image.open(r["jpg"]); assert im.size == (720, 1280), im.size
    assert os.path.getsize(r["mp4"]) > 20000
    cx = r["boxes"].get("pipo|corpo")
    assert cx, "a Pipo nao esta no quadro (sem caixa)"
    x0, y0, x1, y1 = cx[0]
    assert 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1, f"Pipo fora do quadro {cx[0]}"
    a = np.asarray(im.convert("RGB")).astype(int)
    reg = a[int(y0 * 1280):int(y1 * 1280), int(x0 * 720):int(x1 * 720)]
    amarelo = ((reg[..., 0] > 220) & (reg[..., 1] > 150) & (reg[..., 2] < 90)).mean()
    assert amarelo > 0.04, f"pixels da Pipo (milho) nao aparecem: {amarelo:.3f}"
    assert r["audio"]["musica_menos_voz_db"] <= -20, r["audio"]
    print(f"PASSOU estilo {id}: previa 720x1280, Pipo em {[round(v, 2) for v in cx[0]]}, milho {amarelo:.0%}, musica {r['audio']['musica_menos_voz_db']} dB abaixo da voz")


if __name__ == "__main__":
    testar(sys.argv[1])
