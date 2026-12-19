"""19/12 (Lucas, 13:03): "quando falou Empire State ficou ruim... ficou Imperi State"."""
from kit import pronuncia


def test_troca_termo_estrangeiro():
    assert pronuncia.falada("O Empire State tem 102 andares.") == "O Émpaier Stêit tem 102 andares."


def test_termo_mais_longo_primeiro():
    assert "Bíldin" in pronuncia.falada("o Empire State Building")


def test_nao_troca_pedaco_de_palavra():
    assert pronuncia.falada("Zeusinho") == "Zeusinho"


def test_legenda_volta_para_o_roteiro():
    ws = [("O", 0.0, 0.1), ("Émpaier", 0.1, 0.3), ("Stêit", 0.4, 0.3)]
    assert [w for w, _, _ in pronuncia.volta_palavras(ws, "O Empire State")] == ["O", "Empire", "State"]


def test_contagem_diferente_mantem():
    ws = [("Iutúbi", 0.0, 0.3)]
    assert pronuncia.volta_palavras(ws, "o YouTube") == ws
