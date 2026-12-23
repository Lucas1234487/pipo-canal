"""Roteirista novo (06/12): bloco "contrato" e pedido da Pipo sem verbo de pedido (kit/contrato_roteiro.py, via kit/gancho.py).
Rodar: python -I kit/testes/test_contrato_roteiro.py   (ou python -m pytest -q kit/testes, se houver pytest)
"""
import json, os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import contrato_roteiro as cr  # noqa: E402
import gancho  # noqa: E402

BOM = {"genero": cr.generos()[0][0], "modificador": None, "pra_quem_manda": "a mãe que pergunta se você já comeu",
       "pedido_pipo": "Pipo, de boca cheia, olha a câmera: 'Viu o prato no canto?'", "detalhe_rever": "o prato enche sozinho no fundo"}


def _r(**kw):
    r = {"lines": [{"text": "Sua mãe não pergunta se você comeu. Ela fiscaliza."}, {"text": "Viu o prato no canto? E é por isso que"}],
         "loop": ["E é por isso que", "Sua mãe não pergunta se você comeu."], "contrato": dict(BOM)}
    r.update(kw)
    return r


def _falhas(r, cenas=None, pilar="M"):
    return cr.checa(r, cenas, pilar)[0]


def test_roteiro_bom_passa():
    assert _falhas(_r()) == []


def test_sem_contrato_falha():
    r = _r(); del r["contrato"]
    assert any('bloco "contrato"' in x for x in _falhas(r))


def test_contrato_incompleto_falha():
    c = dict(BOM); del c["pra_quem_manda"]; c["detalhe_rever"] = " "
    f = _falhas(_r(contrato=c))
    assert any("pra_quem_manda" in x and "detalhe_rever" in x for x in f), f


def test_genero_fora_da_lista_falha():
    c = dict(BOM, genero="terror")
    assert any("fora da lista" in x for x in _falhas(_r(contrato=c)))


def test_todos_os_slugs_do_indice_aceitos():
    # 07/12: a lista vem de docs/sistema/roteiro/cartoes/INDICE.md (vai trocar para a lista EUA), não de um número fixo
    gerais, so_h, todos = cr.generos()
    assert len(todos) >= 10 and len(set(todos)) == len(todos)
    for g in gerais:
        if g == "spot-the-clue":      # tem trava própria (A4), testada abaixo
            continue
        assert not _falhas(_r(contrato=dict(BOM, genero=g)), pilar="C"), g


def test_genero_narrativo_so_no_h():
    so_h = cr.generos()[1]
    if not so_h:
        return
    c = dict(BOM, genero=so_h[0])
    assert any("só do H" in x for x in _falhas(_r(contrato=c), pilar="M"))
    assert not _falhas(_r(contrato=c), pilar="H")


def test_modificador_so_um_e_de_ritmo():
    assert any("no máximo 1" in x for x in _falhas(_r(contrato=dict(BOM, modificador=["endorfina", "visual"]))))
    assert any("não é de ritmo" in x for x in _falhas(_r(contrato=dict(BOM, modificador="melancolico"))))
    assert not _falhas(_r(contrato=dict(BOM, modificador="endorfina")))


def test_verbos_proibidos_na_fala_final():
    for fala in ("Comenta aqui se a sua mãe faz isso!", "Manda pra quem tem uma mãe assim.", "Curte se você já viveu isso.",
                 "Compartilha com a sua família.", "Marca a sua mãe.", "Salva esse vídeo.", "Vota: 1 ou 2?",
                 "E aí, deixa o like.", "Segue a Pipo!", "Se inscreve no canal.", "Manda esse vídeo pra sua tia.",
                 "Deixa um emoji de prato."):
        r = _r(lines=[{"text": "Sua mãe não pergunta se você comeu."}, {"text": fala}])
        assert any("verbo de pedido" in x for x in _falhas(r)), fala


def test_pedidos_permitidos_passam():
    for fala in ("Viu o grão no canto? E é por isso que", "Me ajuda: eu abro ou não?", "Eu sei. E você?",
                 "Adivinha antes de rodar de novo.", "A marca do biscoito mudou, e é por isso que",
                 "Minha mãe manda em tudo, e é por isso que", "uma vida curta demais pra comer frio."):
        r = _r(lines=[{"text": "Sua mãe não pergunta se você comeu."}, {"text": fala}])
        assert not _falhas(r), (fala, _falhas(r))


def test_texto_de_tela_final_com_verbo_falha():
    cenas = {"cenas": [{"elementos": [{"tipo": "texto", "texto": "Comenta aí!"}]},
                       {"elementos": [{"tipo": "pipo"}, {"tipo": "texto", "texto": "Manda pra tua mãe"}]}]}
    assert any("texto de tela final" in x for x in _falhas(_r(), cenas))
    cenas["cenas"][-1]["elementos"][1]["texto"] = "Viu o prato?"
    assert not _falhas(_r(), cenas)     # o "Comenta" da 1ª cena não é o final


def test_tela_final_do_roteiro_e_pedido_pipo():
    assert any("texto de tela final" in x for x in _falhas(_r(tela_final="Salva pra depois")))
    c = dict(BOM, pedido_pipo="Pipo pede: compartilha com a sua mãe")
    assert any("pedido_pipo" in x for x in _falhas(_r(contrato=c)))


def test_sem_loop_falha_em_todo_pilar():
    r = _r(); del r["loop"]
    for p in ("M", "C", "H"):
        assert any('sem "loop"' in x for x in _falhas(r, pilar=p)), p


def test_gancho_chama_a_checagem():
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "2026-12-07_M"); os.makedirs(w)
        r = _r(lines=[{"text": "Sua mãe não pergunta se você comeu."}, {"text": "Comenta se a sua é assim."}])
        json.dump(r, open(os.path.join(w, "roteiro.json"), "w", encoding="utf-8"))
        json.dump({"pilar": "M"}, open(os.path.join(w, "meta.json"), "w", encoding="utf-8"))
        f, _, _ = gancho.checa(w)
        assert any("verbo de pedido" in x for x in f), f
        sl = [{"em_jogo": "o prato", "grande_pergunta": "por que enche?", "finta": "a mãe", "novo_gancho": "E é por isso que"}]   # B5: story_loop é FALHA desde 12/12
        json.dump(_r(story_loop=sl), open(os.path.join(w, "roteiro.json"), "w", encoding="utf-8"))
        f, _, _ = gancho.checa(w)
        assert not any("contrato" in x or "verbo" in x or "loop" in x for x in f), f


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")


# ---- A4: spot-the-clue imparcial (cartão spot-the-clue.md)
def _stc(linhas=None, suspeitos=None, pista="farinha", cenas=None):
    c = dict(BOM, genero="spot-the-clue", suspeitos=suspeitos or {"A": 5.0, "B": 5.5, "C": 4.8}, pista_decisiva=pista)
    r = _r(contrato=c)
    if linhas:
        r["lines"] = [{"text": t} for t in linhas]
    return _falhas(r, cenas, pilar="H")


def test_spot_the_clue_imparcial_passa():
    assert _stc() == []


def test_spot_the_clue_narrador_nao_conduz():
    for frase in ("You'll think it's Nina.", "Look closer at the apron.", "Olhe melhor o avental.", "Você vai achar que foi o Leo."):
        assert any("narrador conduz" in x for x in _stc(linhas=[frase, "Quem mentiu?"])), frase


def test_spot_the_clue_tempo_dos_suspeitos():
    assert any("desigual" in x for x in _stc(suspeitos={"A": 5.0, "B": 8.0, "C": 5.0}))
    assert any("declare o tempo" in x for x in _stc(suspeitos={"A": 5.0, "B": 5.0}))
    assert _stc(suspeitos={"A": 5.0, "B": 6.0, "C": 5.0}) == []          # 20% de diferença ainda passa


def test_spot_the_clue_pista_uma_vez():
    assert any("aparece 2 vezes" in x for x in _stc(linhas=["Flour on the apron.", "More flour on the floor."], pista="flour"))
    assert any("pista_decisiva vazia" in x for x in _stc(pista=""))
    assert _stc(linhas=["Flour on one apron.", "Who is lying?"], pista="flour") == []


def test_fecho_do_longo_pode_pedir_mas_o_corpo_nao():
    import contrato_roteiro as k
    pede = "Se você gostou, curta o vídeo e siga o PipoPop."
    corpo = [{"text": "Era uma quinta-feira."}] * 3
    f = lambda linhas: [x for x in k.checa_longo({"lines": linhas, "contrato_longo": {"tipo": "curta"}})[0] if x.startswith("fala com verbo")]
    assert f(corpo + [{"text": pede}]) == []
    assert f([{"text": pede}] + corpo) != []
    assert f([{"text": "Ela junta a luz do Sol na folha e manda uma parte de volta por onde veio."}] + corpo) == []
    assert f([{"text": "Gostou? Manda pra alguém e manda uma mensagem."}] + corpo) != []
