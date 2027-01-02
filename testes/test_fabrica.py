"""Fabrica de personagens: juiz e busca de marca recorrente, com dados inventados."""
import math
import os
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "docs/diretor/fabrica"))
import juiz  # noqa: E402


def test_um_episodio_nunca_decide():
    assert juiz.decide([math.log(20)]) == "mais um"


def test_dobra_acerto_e_mata_fraco():
    assert juiz.decide([math.log(6), math.log(5), math.log(4)]) == "dobrar"
    assert juiz.decide([0.0] * 6) == "matar"


def test_tombo_de_distribuicao_tem_piso():
    assert juiz.chance([math.log(0.01), 0.0]) == juiz.chance([juiz.PISO, 0.0])


def test_le_csv_junta_redes(tmp_path):
    p = tmp_path / "e.csv"
    p.write_text("personagem,episodio,rede,views,base\nA,1,yt,2000,1000\nA,1,ig,500,1000\n", encoding="utf-8")
    assert abs(juiz.le(p)["A"][0]) < 1e-9


def test_marca_recorrente_so_le_partes_0_a_3(tmp_path):
    casa = tmp_path / "estouro"
    casa.mkdir()
    rng = np.random.default_rng(0)
    au, fin, fold, D = [], [], [], []
    for canal in range(10):
        for i in range(30):
            au.append(canal)
            fold.append(4 if canal == 9 else canal % 4)
            ep = i >= 20
            nome = {0: "zubirela", 9: "trancadinho"}.get(canal, f"unico{chr(97 + canal) * 3}")
            erro = "ziburela" if canal == 0 and i in (11, 12) else ""   # palavra rara antes do nome
            D.append(f"video comum {nome if ep else ''} {erro}")
            fin.append(1000 * (6 if ep and canal == 0 else 1) * rng.uniform(0.9, 1.1))
    n = len(au)
    np.savez(casa / "chave.npz", ids=np.arange(n), au=np.array(au), ct=np.zeros(n, "datetime64[s]"), du=np.zeros(n), o=np.arange(n))
    np.savez(casa / "seg_dia.npz", ua=np.arange(10), G=np.zeros((10, 306)))
    np.savez(casa / "alvo.npz", fin=np.array(fin), fold=np.array(fold))
    pickle.dump((np.array(D, object), np.array([""] * n, object), np.array([()] * n + [None], object)[:n]), open(casa / "txt.pkl", "wb"))
    script = RAIZ / "docs/diretor/modelo_receita/codigo/pc/personagem_recorrente.py"
    codigo = (f"import sys,runpy; sys.path.insert(0,r'{script.parent}'); import personagem_recorrente as p; "
              f"p.SAIDA=r'{tmp_path / 'r.json'}'; p.main()")
    r = subprocess.run([sys.executable, "-c", codigo], env={**os.environ, "PIPO_ML": str(tmp_path)},
                       capture_output=True, text=True, check=True)
    assert "zubirela" in r.stdout and "trancadinho" not in r.stdout
    assert '"canais": 9' in r.stdout and '"pegou_3x": 0.111' in r.stdout
    assert '"eventos": 10' in r.stdout
