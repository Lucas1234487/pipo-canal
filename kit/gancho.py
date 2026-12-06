"""Checagem da ABERTURA A2 (os 2 primeiros segundos), experimento E3 de 02/12. Ver docs/sistema/specs/G2_roteiro.md "ABERTURA A2".

Base: 23 shorts lidos no YouTube Studio em 02/12 (dados/yt_retencao_2026-12-02.csv). Os que mais ficaram (60 a 68% "stayed to watch")
abriam com fala em 2ª pessoa sobre algo que a pessoa vive (seu ouvido, sua vó, sua filha, sua mãe) + uma contradição curta
("não é ataque. É uma cantada", "Só que não é ela"), com uma pessoa de rosto assustado ocupando a tela no quadro 0.
Os que menos ficaram (28 a 45%) abriam com número/dinheiro/data ("Em cinco dias, o seu décimo terceiro..."), ordem ("Tira print..."),
terceira pessoa desconhecida ("A tia comprou...") e quadro 0 de infográfico (moldura, tela de celular, painel), sem rosto.

Uso:
  python3 kit/gancho.py <pasta>             # pasta com roteiro.json (e cenas.json, se já existir) e meta.json (pilar)
  python3 kit/gancho.py <pasta> --pilar C   # sem meta.json
Saída 0 = passa; 1 = tem FALHA (o Diretor reescreve a 1ª fala ou o quadro 0 ANTES de mandar ao produtor/render).
Para H e C também cobra o bloco "pauta" do banco (kit/pauta.py, docs/sistema/09_BANCO_DE_PAUTAS.md).
Roteirista novo (06/12, docs/sistema/roteiro/): cobra o bloco "contrato" (gênero da lista fechada), o "loop" em todo pilar
e reprova verbo de pedido (comenta, curte, compartilha, marca, salva, manda pra quem, vota...) na fala final,
no texto de tela da última cena e no pedido_pipo (kit/contrato_roteiro.py).
Decupagem (06/12, docs/sistema/roteiro/decupagem.md): com WORK/decupagem.json, roda kit/decupagem.py (FALHA se inválida);
sem ele, AVISO (o roteirista entrega na 2ª passada, depois do juiz).
Rode duas vezes: com só o roteiro.json (antes do produtor) e de novo com o cenas.json (antes do render)."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contrato_roteiro  # noqa: E402  roteirista novo (06/12)
import decupagem  # noqa: E402  2ª passada do roteirista (06/12): decupagem.json

MAX_PALAVRAS_CM = 62        # E4 (ciclo 03): C/M de 18-26 s; ~2,7 palavras/s com rate +10% (lição 28/11)
FECHO_MORTO = ("se inscreve", "segue a pipo", "até a próxima", "tchau", "fui", "beijo")
MAX_PALAVRAS = 12            # 1ª fala; a do H da 702 (15 palavras) ficou em 52,7%
PROIBIDO_INICIO = ("você sabia", "parte ", "oi", "olá", "ola", "hoje eu", "hoje vamos", "neste vídeo", "nesse vídeo", "fala galera", "e aí")
SEGUNDA = re.compile(r"\b(você|voce|seu|sua|seus|suas|te|teu|tua)\b", re.I)
VIRADA = re.compile(r"\b(não|nao|só que|mas|nunca|ninguém|ninguem|errado|mentira)\b", re.I)
ABSTRATO = re.compile(r"^\s*(em \w+ dias|\d|r\$|dia \d|até (segunda|terça|quarta|quinta|sexta|sábado|domingo))", re.I)
CENARIO_INFOGRAFICO = {"chapado", "celular"}     # fundo liso ou tela de celular: o 13º (34,8%) e o print do preço (38,5%)
NEUTRAS = {"neutro", None, ""}


def _t(v, padrao=9.0):
    """'em' pode ser segundo ou âncora de palavra ('linha1'): âncora conta como 'depois do começo'."""
    return v if isinstance(v, (int, float)) else padrao


def _falas(r):
    out = []
    for l in r.get("lines", []):
        out.append((l.get("text") or l.get("texto") or "") if isinstance(l, dict) else str(l))
    return out


def checa(pasta, pilar=None):
    falhas, avisos, oks = [], [], []
    rp = os.path.join(pasta, "roteiro.json")
    if not os.path.exists(rp):
        return ["sem roteiro.json"], [], []
    r = json.load(open(rp, encoding="utf-8"))
    if not pilar:
        try:
            m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
            pilar = m.get("pilar")
        except Exception:
            pass
        pilar = pilar or os.path.basename(os.path.normpath(pasta))[-1:]
    pilar = (pilar or "").upper()
    falas = _falas(r)
    if not falas:
        return ["roteiro.json sem lines"], [], []
    f0 = falas[0].strip()
    frase0 = re.split(r"(?<=[.!?])\s+", f0)[0]
    n = len(frase0.split())
    (falhas if n > 14 else avisos if n > MAX_PALAVRAS else oks).append(f"1ª frase com {n} palavras (máx {MAX_PALAVRAS}): '{frase0}'")
    low = f0.lower()
    if low.startswith(PROIBIDO_INICIO):
        falhas.append(f"1ª fala começa com abertura morta ('{f0[:20]}...'): comece no conflito")
    if re.search(r"\bparte (um|dois|três|tres|1|2|3)\b", " ".join(falas[:2]).lower()):
        falhas.append("'parte N' falado nos primeiros segundos (lição 29/11): só pequeno na tela")
    abertura = " ".join(falas[:2])
    if SEGUNDA.search(abertura):
        oks.append("2ª pessoa na abertura")
    elif pilar in ("C", "M"):
        falhas.append("C/M sem 2ª pessoa na abertura (seu/sua/você): fale do corpo, da casa ou da família DE QUEM ASSISTE")
    else:
        avisos.append("H sem 2ª pessoa: ok se o quadro 0 já mostra a pessoa em perigo/conflito")
    (oks if VIRADA.search(abertura) else avisos).append(
        "contradição na abertura" if VIRADA.search(abertura) else "abertura sem contradição ('não é X, é Y', 'só que não é ela'): os 2 melhores tinham")
    if ABSTRATO.search(f0):
        avisos.append("1ª fala abre com número/data/dinheiro: os 3 piores abriam assim; ponha a pessoa antes do número")
    # E4 (ciclo 03, 02/12): C e M curtos e em loop
    if pilar in ("C", "M"):
        tot = sum(len(x.split()) for x in falas)
        (falhas if tot > MAX_PALAVRAS_CM + 8 else avisos if tot > MAX_PALAVRAS_CM else oks).append(
            f"E4: {tot} palavras na fala (alvo <= {MAX_PALAVRAS_CM}, ~18-26 s)")
        ult = falas[-1].strip().lower()
        if any(m in ult for m in FECHO_MORTO):
            falhas.append("E4: fecho morto na última fala (inscreve/tchau): corta, o vídeo acaba na resposta e emenda no começo")
    # Roteirista novo (06/12, decisão do Lucas; substitui o FECHO DA PIPO de 05/12): bloco "contrato",
    # loop em todo pilar e pedido da Pipo sem verbo de pedido na fala e na tela finais (docs/sistema/roteiro/)
    cp = os.path.join(pasta, "cenas.json")
    cenas = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else None
    cf, cw, co = contrato_roteiro.checa(r, cenas, pilar)
    falhas += cf; avisos += cw; oks += co
    # decupagem (06/12, pedido do Lucas): 2ª passada do roteirista; o produtor executa a partir dela
    if os.path.exists(os.path.join(pasta, "decupagem.json")):
        df, dw, do = decupagem.checa_pasta(pasta)
        falhas += [f"decupagem: {x}" for x in df]; avisos += [f"decupagem: {x}" for x in dw]; oks += [f"decupagem: {x}" for x in do]
    else:
        avisos.append("sem decupagem.json: o roteirista escreve na 2ª passada, com a história aprovada (docs/sistema/roteiro/decupagem.md)")
    # pauta forte do banco (H e C, pedido do Lucas 02/12; docs/sistema/09_BANCO_DE_PAUTAS.md)
    if pilar in ("H", "C"):
        import pauta as _pauta
        pf, pw, po = _pauta.checa_roteiro(r, pilar)
        falhas += pf; avisos += pw; oks += po
    # quadro 0
    if cenas:
        c0 = cenas["cenas"][0]
        els = c0.get("elementos", [])
        cen = c0.get("cenario") or ("foto" if c0.get("foto") or c0.get("imagem") or c0.get("fundo_foto") else "chapado")
        foto = cen == "foto"
        if cen in CENARIO_INFOGRAFICO:
            falhas.append(f"quadro 0 com cenário '{cen}' (infográfico/tela): use um lugar de verdade com a pessoa dentro")
        hum = [e for e in els if e.get("tipo") == "humano" or (e.get("ancora") and e.get("tipo") not in ("pipo", "texto"))]
        if not hum and foto:
            avisos.append("quadro 0 é foto: só passa se a foto mostra uma pessoa/rosto vivendo a situação (o sorvete, 60%, mostrava; o pombo, 49%, e o Natal do espaço, 47%, não)")
        elif not hum:
            falhas.append("quadro 0 sem pessoa (só Pipo, objeto ou texto): ponha um humano com rosto na tela")
        else:
            h = hum[0]
            ents = [_t(a.get("em"), 0.0) for a in h.get("acoes", []) if a.get("faz") == "entra"]
            if ents and min(ents) > 0.1:
                falhas.append(f"a pessoa do quadro 0 só entra em {min(ents)} s: ela tem que estar na tela no 1º quadro")
            exprs = [h.get("expressao")] + [a.get("para") for a in h.get("acoes", []) if a.get("faz") == "expressao" and _t(a.get("em")) <= 0.5]
            if all(x in NEUTRAS for x in exprs):
                avisos.append("pessoa do quadro 0 com cara neutra: use surpreso/assustado/nervoso/envergonhado até 0,5 s")
            else:
                oks.append(f"rosto com emoção no quadro 0 ({[x for x in exprs if x not in NEUTRAS][0]})")
            esc = (h.get("escala") or 0) * c0.get("zoom", 1.0)
            if esc and esc < 0.9:
                avisos.append(f"pessoa pequena no quadro 0 (escala na tela ~{esc:.2f}): chegue a câmera (zoom) até ela ocupar uns 40% da altura")
        for e in els:
            for a in e.get("acoes", []):
                if a.get("faz") == "entra" and a.get("jeito") in ("fade", "esmaece") and _t(a.get("em"), 0.0) < 0.5 and e.get("tipo") != "texto":
                    falhas.append(f"'{e.get('id')}' entra com fade no 1º meio segundo: tela lavada no começo (o print do preço, 38,5%)")
        if c0.get("transicao") in ("fade", "branco", "flash") or c0.get("entrada") in ("fade", "branco"):
            falhas.append("quadro 0 abre com fade/flash: corte seco")
        if r.get("lead", 0.15) > 0.3:
            falhas.append(f"voz só começa em {r.get('lead')} s (lead): máx 0,3")
        ult = cenas["cenas"][-1]
        if not any(e.get("tipo") == "pipo" for e in ult.get("elementos", [])):
            avisos.append("a última cena não tem a Pipo: o pedido dela (gesto ou pergunta, núcleo F3) acontece ali")
    else:
        avisos.append("sem cenas.json ainda: rode de novo antes do render")
    return falhas, avisos, oks


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    pilar = a[a.index("--pilar") + 1] if "--pilar" in a else None
    f, w, o = checa(a[0], pilar)
    for x in o: print("OK    ", x)
    for x in w: print("AVISO ", x)
    for x in f: print("FALHA ", x)
    print(f"ABERTURA A2: {'PASSA' if not f else 'REESCREVER'} ({len(f)} falha(s), {len(w)} aviso(s))")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
