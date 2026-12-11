import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pronuncia as p


def test_igual_sem_suspeita():
    assert p.suspeitas("Your grandma can't smell her own house.", "your grandma can't smell her own house") == []


def test_numero_por_extenso():
    assert p.suspeitas("It took 3 days", "it took three days") == []


def test_palavra_trocada():
    s = p.suspeitas("That meme is everywhere", "that mimi is everywhere")
    assert ("meme", "mimi") in s


def test_palavra_sumiu():
    s = p.suspeitas("The Voynich manuscript", "the manuscript")
    assert ("voynich", "") in s


def test_acento_pt():
    assert p.suspeitas("Você não sabia", "voce nao sabia") == []
