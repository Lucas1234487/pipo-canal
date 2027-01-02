"""Fabrica de personagens: juiz e busca de marca recorrente, com dados inventados."""
import json
import math
import os
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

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


@pytest.mark.skipif(not (RAIZ / "docs/diretor/modelo_receita/codigo/pc/personagem_recorrente.py").exists(),
                    reason="o teste do PC mora no ramo claude/project-thread-q31kxi")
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


sys.path.insert(0, str(RAIZ / "kit"))
import fabrica  # noqa: E402


def ficha(nome="Rosângela", **muda):
    base = dict(nome=nome, traco="carimbo maior que o braço", lugar="cartório de bairro", acao="carimba a mentira na testa",
                narrador="estagiário", segredo="nunca errou",
                episodios=[{"titulo": f"t{i}", "desfecho": f"d{i}"} for i in range(5)])
    return {**base, **muda}


def test_corta_o_que_e_objetivo(monkeypatch):
    registrados = [p for p in fabrica.existentes() if p["nome"] in ("Dona Celma", "Brito", "Jurema")]
    monkeypatch.setattr(fabrica, "existentes", lambda: registrados)
    fichas = [
        ficha(),
        ficha("Rosângela Dois", traco="trena sem fim", lugar="obra", acao="mede tudo"),
        ficha("Nivaldo", traco="cuia na cabeça", lugar="obra", acao="mede tudo"),
        ficha("Cleide", traco="headset", lugar="sala", acao="abre protocolo", episodios=[{"titulo": f"t{i}", "desfecho": "ri"} for i in range(5)]),
        ficha("Val", traco="pochete amarela do tamanho de uma mala", lugar="feira", acao="troca pedidos"),
        ficha("Zeca", traco="x", lugar="y", acao="z", segredo=""),
    ]
    passou, caiu = fabrica.cortar(fichas)
    assert [p["nome"] for p in passou] == ["Rosângela"]
    motivos = dict(caiu)
    assert "nome" in motivos["Rosângela Dois"] and "cuia" in motivos["Nivaldo"] and "desfecho" in motivos["Cleide"]
    assert "Brito" in motivos["Val"] and "segredo" in motivos["Zeca"]


def grava(caminho, linhas):
    caminho.write_text("".join(json.dumps(l) + "\n" for l in linhas), encoding="utf-8")


def met(video, rede, campo, valor, janela="24h"):
    return {"video": video, "rede": rede, "janela": janela, "metricas": {campo: valor}}


def test_sombra_compara_com_o_normal_e_nao_reescreve(tmp_path):
    videos = [{"video": f"2027-01-0{i}_A"} for i in range(1, 7)] + [{"video": "2027-01-12_T1", "personagem": "Dona Celma"}]
    metricas = [met(v["video"], "youtube", "views", 1000) for v in videos[:6]]
    metricas += [met("2027-01-12_T1", "youtube", "views", 3000), met("2027-01-12_T1", "tiktok", "views", 99999)]
    grava(tmp_path / "videos.jsonl", videos)
    grava(tmp_path / "metricas.jsonl", metricas)
    quadro, novas = fabrica.sombra(str(tmp_path))
    assert novas == 1 and quadro[0]["vezes_o_normal"] == 3.0 and quadro[0]["redes"] == [["youtube"]]
    grava(tmp_path / "metricas.jsonl", metricas + [met("2027-01-12_T1", "youtube", "views", 9000)])
    _, novas = fabrica.sombra(str(tmp_path))
    linhas = (tmp_path / "personagens_sombra.jsonl").read_text(encoding="utf-8").splitlines()
    assert novas == 0 and len(linhas) == 1 and json.loads(linhas[0])["vezes_o_normal"] == 3.0


def test_registro_guarda_o_personagem(tmp_path):
    import dados
    pasta = tmp_path / "2027-01-12_T1"
    pasta.mkdir()
    (pasta / "meta.json").write_text(json.dumps({"personagem": "Brito", "episodio": "B1", "semeado": False}), encoding="utf-8")
    c = dados.caracteristicas(str(pasta))
    assert (c["personagem"], c["episodio"], c["semeado"]) == ("Brito", "B1", False)
