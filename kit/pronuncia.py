"""Pronúncia da narração (19/12, Lucas, 13:03): o roteiro é escrito para a voz. Nomes estrangeiros saem errados em
português ("Empire State" virou "Imperi State"). Antes do TTS, o texto falado troca esses termos por uma grafia que a
voz lê certo; a legenda continua com a grafia original (as palavras do TTS voltam para o texto do roteiro quando a
contagem bate). Uma fala também pode trazer "fala" no roteiro.json, que vence tudo.

Para acrescentar termos: PT abaixo (termo como aparece no roteiro -> como a voz em português deve ler)."""
import re

PT = {
    "Empire State": "Émpaier Stêit",
    "Empire State Building": "Émpaier Stêit Bíldin",
    "Real Madrid": "Reál Madríd",
    "Manchester City": "Mânchester Síti",
    "New York": "Niu Iórque",
    "Nova York": "Nova Iórque",
    "YouTube": "Iutúbi",
    "Shorts": "Chórts",
    "Netflix": "Nétiflix",
    "Google": "Gúgol",
    "NASA": "Nása",
    "SpaceX": "Spêis Éks",
    "Hubble": "Râbol",
    "James Webb": "Djêims Uébi",
    "Big Bang": "Bigue Bêng",
    "Halloween": "Ralouín",
    "iPhone": "Ai Fôni",
    "Wi-Fi": "Uai Fai",
    "Zeus": "Zêus",
    "Smith": "Esmíth",              # H 22/12 (celacanto): o professor J.L.B. Smith
    "Latimeria chalumnae": "Latimêria chalúmnê",
}

# Falas EN (faixa_en.py): termos que a voz en-US costuma errar. Grafia falada, sem mudar o roteiro.
EN = {
    # "coelacanth": o Andrew ja le certo (testado 22/12: "seelakanth" ficou PIOR no Whisper); so nomes cientificos longos entram aqui
    "Latimeria chalumnae": "Luh-tih-MEER-ee-uh chuh-LUM-nee",
}

_TABELAS = {"pt": PT, "en": EN}


def falada(texto, lg="pt"):
    """Texto que a voz lê: troca termos da tabela, o mais longo primeiro, palavra inteira, sem diferenciar maiúscula."""
    tab = _TABELAS.get((lg or "pt")[:2], {})
    for termo in sorted(tab, key=len, reverse=True):
        texto = re.sub(r"(?<!\w)" + re.escape(termo) + r"(?!\w)", tab[termo], texto, flags=re.IGNORECASE)
    return texto


def volta_palavras(ws, original):
    """As palavras com tempo (texto, início, duração) voltam para a grafia do roteiro quando a contagem bate."""
    orig = original.split()
    if not ws or len(ws) != len(orig):
        return ws
    return [(o, a, b) for o, (_, a, b) in zip(orig, ws)]
