"""DECUPAGEM do vídeo (pedido do Lucas, 06/12): o roteirista, numa 2ª passada com a história já aprovada pelo juiz,
escreve WORK/decupagem.json dizendo TUDO o que compõe a tela em cada trecho, para o produtor executar sem adivinhar.
Nasceu de: Pipo em cima do peito de personagem (C raptor, H "última frase"), caminhão e mãe menores que o Tiago, camadas trocadas.
Formato e regras: docs/sistema/roteiro/decupagem.md.

PROPORÇÃO POR RÉGUA ÚNICA (não em cadeia): "escala" de cada elemento é relativa ao ADULTO = 1,0 de altura; "plano" (frente/meio/fundo)
aplica a perspectiva; o pixel sai daqui (altura_px), batendo com a TABELA DE ALTURAS do fila/2026-12-06_C/gen_cenas.py
(1 m = 326 px; humano = 672 * escala do motor; adulto de referência = moça, escala de motor 0,80 = 537,6 px; Pipo 131 px = 0,244 da régua).

Uso:
  python -I kit/decupagem.py <WORK | decupagem.json>         # valida; saída 0 = passa, 1 = tem FALHA
  python -I kit/decupagem.py --px <escala> [plano] [zoom]       # converte régua -> px de mundo/tela
  python -I kit/decupagem.py --tabela [gen_cenas.py]            # mostra a tabela de alturas em px e em régua
Chamado por kit/gancho.py quando WORK/decupagem.json existe (aviso se faltar, FALHA se inválido).
"""
import ast, json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
GEN_CENAS_REF = os.path.join(RAIZ, "fila", "2026-12-06_C", "gen_cenas.py")

# ---------------------------------------------------------------- régua (bate com a tabela de ALTURAS do gen_cenas.py)
W, H = 1080.0, 1920.0
PX_POR_M = 326.0                      # gen_cenas.py: "1 m = 326 px"
HUMANO_PX = 672.0                     # o motor desenha o humano com 672 * escala px (kit2d/moldes/C.py, caixa_corpo)
PIPO_PX = 0.34 * H                    # Pipo espiga: 0,34 * 1920 * escala (kit2d/moldes/C.py, caixa_corpo)
ESC_ADULTO_MOTOR = 0.80               # ESC_MOCA do gen_cenas.py: o adulto de referência
REGUA_PX = HUMANO_PX * ESC_ADULTO_MOTOR   # 537,6 px = 1,0 na régua (~1,65 m)
PLANO = {"frente": 1.0, "meio": 0.75, "fundo": 0.5}      # perspectiva: quanto mais ao fundo, menor (o chão do lugar sobe junto)
ZOOM_PADRAO = {"geral": 1.0, "medio": 1.3, "close": 1.8}  # zoom da câmera quando a decupagem não diz (gen_cenas usa 1,0 a 1,55; MAE_MIN do molde M = 1,8)

# Cópia da TABELA DE ALTURAS do fila/2026-12-06_C/gen_cenas.py (px de mundo). tabela_alturas() relê o arquivo quando ele existe.
ALTURAS_PX = dict(moca=537.6, marie=524.16, bibliotecaria=551.04, pipo=131, mesa=245, bancada=290, balcao=300, carrinho=292,
                  estante=875, caixa=76, caderno_espiral=112, caderno_aberto=26, frasco=40, lixeira=112, ampulheta=104, medidor=62,
                  cartaz=350, calendario=250)

# Faixas plausíveis de "escala" (régua: adulto = 1,0) por tipo e idade.
FAIXA = {
    ("personagem", "adulto"): (0.85, 1.15), ("personagem", "idoso"): (0.80, 1.10), ("personagem", "adolescente"): (0.80, 1.05),
    ("personagem", "crianca"): (0.45, 0.85), ("personagem", "bebe"): (0.25, 0.50), ("personagem", None): (0.25, 1.20),
    ("bicho", None): (0.05, 1.60), ("pipo", None): (0.18, 0.35),
    ("objeto", None): (0.01, 3.0), ("cenario", None): (0.05, 40.0),
}
TIPOS = ("personagem", "objeto", "cenario")
ENQUADRAMENTOS = ("close", "medio", "geral")
CAMERAS = ("parada", "zoom", "pan", "acompanha")
TERCO = {"esq": 1 / 6, "centro": 0.5, "dir": 5 / 6, "alto": 1 / 6, "meio": 0.5, "baixo": 5 / 6}
LARGURA_SOBRE_ALTURA = {"humano": 200 / 672, "pipo": 2 * 0.16 * 1.15 * W / PIPO_PX, "bicho": 490 / 358}   # caixas do molde C
TOL_TEMPO = 0.06              # s: buraco/sobreposição entre trechos acima disso é FALHA
TOL_CAST = 0.08               # mesma pessoa = mesma escala (±8%) em todos os trechos
SOBRE_PIPO_MAX = 0.05         # fração da caixa da Pipo que pode encostar na caixa do corpo de outro personagem
CAMPOS_TRECHO = ("id", "inicio", "fim", "fala", "enquadramento", "camera", "lugar", "luz", "elementos", "liga_com", "foco_espectador", "pipo")
CAMPOS_ELEMENTO = ("id", "tipo", "escala", "plano", "camada", "posicao")


def _sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s or "")) if unicodedata.category(c) != "Mn").lower().strip()


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


# ---------------------------------------------------------------- tabela existente e conversão régua -> px
def _avalia(no, nomes):
    """Avalia só aritmética simples (números, nomes já conhecidos, + - * /, round()): nada do arquivo é executado."""
    if isinstance(no, ast.Constant) and _num(no.value):
        return no.value
    if isinstance(no, ast.Name) and no.id in nomes:
        return nomes[no.id]
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
        return -_avalia(no.operand, nomes)
    if isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Mult, ast.Add, ast.Sub, ast.Div)):
        a, b = _avalia(no.left, nomes), _avalia(no.right, nomes)
        if isinstance(no.op, ast.Div):
            return a / b
        return {ast.Mult: a * b, ast.Add: a + b, ast.Sub: a - b}[type(no.op)]
    if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "round":
        return round(*[_avalia(x, nomes) for x in no.args])
    raise ValueError("expressão fora da tabela")


def tabela_alturas(caminho=None):
    """Lê a TABELA DE ALTURAS (ESC_* e ALT = dict(...)) de um gen_cenas.py sem executá-lo. Sem arquivo: a cópia ALTURAS_PX."""
    caminho = caminho or GEN_CENAS_REF
    if not os.path.exists(caminho):
        return dict(ALTURAS_PX)
    arv = ast.parse(open(caminho, encoding="utf-8").read())
    nomes, alt = {}, None
    for no in arv.body:
        if not isinstance(no, ast.Assign):
            continue
        alvos = no.targets[0]
        try:
            if isinstance(alvos, ast.Tuple) and isinstance(no.value, ast.Tuple):
                for t, v in zip(alvos.elts, no.value.elts):
                    nomes[t.id] = _avalia(v, nomes)
            elif isinstance(alvos, ast.Name) and alvos.id == "ALT" and isinstance(no.value, ast.Call):
                alt = {k.arg: float(_avalia(k.value, nomes)) for k in no.value.keywords}
            elif isinstance(alvos, ast.Name) and alvos.id.startswith("ESC"):
                nomes[alvos.id] = _avalia(no.value, nomes)
        except (ValueError, KeyError, AttributeError, TypeError):
            continue
    return alt or dict(ALTURAS_PX)


def regua_da_tabela(caminho=None):
    """A tabela existente em unidades da régua (adulto = 1,0)."""
    return {k: round(v / REGUA_PX, 3) for k, v in tabela_alturas(caminho).items()}


def altura_px(escala, plano="frente", zoom=1.0):
    """Régua -> altura em px. zoom=1 dá px de MUNDO (o que vai na tabela de ALTURAS); zoom da câmera dá px de TELA."""
    if plano not in PLANO:
        raise ValueError(f"plano '{plano}' fora de {list(PLANO)}")
    return round(float(escala) * REGUA_PX * PLANO[plano] * float(zoom), 1)


def escala_motor(escala, plano="frente", especie="humano"):
    """Régua -> 'escala' que o kit2d espera (de mundo, sem o zoom da câmera): humano 672 px = 1; Pipo 0,34*1920 px = 1."""
    base = {"humano": HUMANO_PX, "pipo": PIPO_PX}.get(especie)
    if not base:
        raise ValueError(f"sem base de motor para '{especie}': use altura_px")
    return round(altura_px(escala, plano) / base, 4)


# ---------------------------------------------------------------- caixas estimadas (fração da tela)
def _pos(p):
    """posicao {'x': 'esq'|'centro'|'dir'|0..1, 'y': 'alto'|'meio'|'baixo'|0..1}: (x, y) do APOIO (pés/base) em fração da tela."""
    if not isinstance(p, dict):
        return None
    out = []
    for k in ("x", "y"):
        v = p.get(k)
        v = TERCO.get(_sem_acento(v)) if isinstance(v, str) else v
        if not _num(v) or not -0.5 <= v <= 1.5:
            return None
        out.append(float(v))
    return tuple(out)


def caixa(el, especie, zoom, pos=None):
    """Caixa (x0, y0, x1, y1) em fração da tela: base em `pos`, altura = altura_px na tela, largura pela proporção do molde C."""
    pos = pos or _pos(el.get("posicao"))
    if pos is None or not _num(el.get("escala")) or el.get("plano") not in PLANO:
        return None
    h = altura_px(el["escala"], el["plano"], zoom)
    w = h * LARGURA_SOBRE_ALTURA.get(especie, 0.3)
    return (pos[0] - w / 2 / W, pos[1] - h / H, pos[0] + w / 2 / W, pos[1])


def _inter(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def _area(a):
    return (a[2] - a[0]) * (a[3] - a[1])


# ---------------------------------------------------------------- validação
def _zoom(t):
    cam = t.get("camera") if isinstance(t.get("camera"), dict) else {}
    for k in ("para", "de"):
        z = (cam.get(k) or {}).get("zoom") if isinstance(cam.get(k), dict) else None
        if _num(z):
            return float(z)
    if _num(cam.get("zoom")):
        return float(cam["zoom"])
    return ZOOM_PADRAO.get(_sem_acento(t.get("enquadramento")), 1.0)


def _falas_timing(pasta):
    if not pasta:
        return None
    tp = os.path.join(pasta, "timing.json")
    if not os.path.exists(tp):
        return None
    tm = json.load(open(tp, encoding="utf-8"))
    ls = tm.get("lines") or []
    fim_fala = max((l.get("start", 0) + l.get("dur", 0) for l in ls), default=0.0)
    return dict(total=float(tm.get("total") or fim_fala), fim_fala=fim_fala, textos=[_sem_acento(l.get("text")) for l in ls])


def _especie(el, cast):
    c = cast.get(el.get("id"), {})
    if el.get("id") == "pipo" or c.get("especie") == "pipo":
        return "pipo"
    return c.get("especie") or el.get("especie") or "humano"


def valida(d, pasta=None):
    """d = decupagem.json carregado. Devolve (falhas, avisos, oks)."""
    F, A, O = [], [], []
    if not isinstance(d, dict):
        return ["decupagem.json não é um objeto JSON"], [], []
    # --- cast
    cast = {}
    for i, c in enumerate(d.get("cast") or []):
        cid = c.get("id") if isinstance(c, dict) else None
        if not cid:
            F.append(f"cast[{i}] sem id"); continue
        cast[cid] = c
        if not _num(c.get("escala_base")):
            F.append(f"cast '{cid}' sem escala_base (régua: adulto = 1,0)")
        if not str(c.get("roupa") or "").strip():
            F.append(f"cast '{cid}' sem roupa/cor")
        fp = str(c.get("folha_poses") or "").strip()
        if not fp:
            F.append(f"cast '{cid}' sem folha_poses (caminho da folha de poses/modelos)")
        elif pasta and not any(os.path.exists(os.path.join(b, fp)) for b in (pasta, RAIZ)):
            A.append(f"cast '{cid}': folha_poses '{fp}' ainda não existe (gere antes do render)")
    if not cast:
        F.append('sem "cast" no topo do arquivo')
    if "pipo" not in cast:
        F.append("a Pipo (id 'pipo') não está no cast")
    trechos = d.get("trechos")
    if not isinstance(trechos, list) or not trechos:
        return F + ['sem "trechos"'], A, O
    # --- schema de cada trecho
    ids = [t.get("id") for t in trechos if isinstance(t, dict)]
    if len(set(ids)) != len(ids):
        F.append("ids de trecho repetidos")
    usados = set()
    for t in trechos:
        if not isinstance(t, dict):
            F.append("trecho que não é objeto"); continue
        tid = t.get("id", "?")
        falt = [k for k in CAMPOS_TRECHO if k not in t or t[k] in (None, "", [])]
        if falt:
            F.append(f"trecho {tid}: falta {', '.join(falt)}")
        if not (_num(t.get("inicio")) and _num(t.get("fim")) and t["fim"] > t["inicio"]):
            F.append(f"trecho {tid}: inicio/fim inválidos (fim > inicio, em s)")
        if t.get("enquadramento") and _sem_acento(t["enquadramento"]) not in ENQUADRAMENTOS:
            F.append(f"trecho {tid}: enquadramento '{t['enquadramento']}' fora de {ENQUADRAMENTOS}")
        cam = t.get("camera")
        if cam is not None:
            tipo = _sem_acento(cam.get("tipo")) if isinstance(cam, dict) else None
            if tipo not in CAMERAS:
                F.append(f"trecho {tid}: camera.tipo fora de {CAMERAS}")
            elif tipo != "parada" and not (cam.get("de") and cam.get("para")):
                F.append(f"trecho {tid}: câmera '{tipo}' sem de/para")
            elif tipo == "acompanha" and not cam.get("alvo"):
                F.append(f"trecho {tid}: câmera 'acompanha' sem alvo (id do elemento)")
        z = _zoom(t)
        corpos, pipo_el = [], None
        camadas = {}
        for el in t.get("elementos") or []:
            eid = el.get("id", "?")
            fe = [k for k in CAMPOS_ELEMENTO if el.get(k) in (None, "")]
            if fe:
                F.append(f"trecho {tid}, '{eid}': falta {', '.join(fe)}"); continue
            tp = _sem_acento(el["tipo"])
            if tp not in TIPOS:
                F.append(f"trecho {tid}, '{eid}': tipo '{el['tipo']}' fora de {TIPOS}"); continue
            if el["plano"] not in PLANO:
                F.append(f"trecho {tid}, '{eid}': plano '{el['plano']}' fora de {list(PLANO)}"); continue
            if not _num(el["camada"]):
                F.append(f"trecho {tid}, '{eid}': camada tem que ser número (z; maior fica na frente)")
            if _pos(el["posicao"]) is None:
                F.append(f"trecho {tid}, '{eid}': posicao inválida (x/y = terço esq|centro|dir, alto|meio|baixo, ou 0 a 1)")
            esc = el["escala"]
            if not _num(esc):
                F.append(f"trecho {tid}, '{eid}': escala não numérica"); continue
            esp = _especie(el, cast) if tp == "personagem" else None
            if tp == "personagem":
                usados.add(eid)
                if eid not in cast:
                    F.append(f"trecho {tid}: personagem '{eid}' fora do cast")
                for k in ("expressao", "olhar"):
                    if not el.get(k):
                        F.append(f"trecho {tid}, '{eid}': falta {k}")
                if not (el.get("pose") or el.get("acao")):
                    F.append(f"trecho {tid}, '{eid}': falta pose/acao")
                base = cast.get(eid, {}).get("escala_base")
                if _num(base) and base > 0 and abs(esc / base - 1) > TOL_CAST:
                    F.append(f"trecho {tid}, '{eid}': escala {esc} difere da escala_base {base} do cast (mesma pessoa = mesma escala; perto/longe é o 'plano')")
            if tp == "objeto" and not el.get("estado"):
                F.append(f"trecho {tid}, objeto '{eid}': falta estado (aberto, cheio, ligado...)")
            chave = ("pipo", None) if esp == "pipo" else ("bicho", None) if esp == "bicho" else \
                (tp, _sem_acento(cast.get(eid, {}).get("idade")) or None) if tp == "personagem" else (tp, None)
            lo, hi = FAIXA.get(chave, FAIXA.get((chave[0], None)))
            if not lo <= esc <= hi:
                F.append(f"trecho {tid}, '{eid}': escala {esc} fora da faixa {lo}-{hi} para {chave[0]}{' ' + chave[1] if chave[1] else ''} (régua: adulto = 1,0)")
            mv = el.get("movimento")
            if mv:
                fm = [k for k in ("de", "para", "velocidade", "easing") if not mv.get(k)] if isinstance(mv, dict) else ["tudo"]
                if fm:
                    F.append(f"trecho {tid}, '{eid}': movimento sem {', '.join(fm)}")
            if _num(el["camada"]):
                camadas.setdefault(el["camada"], []).append(eid)
            if esp == "pipo":
                pipo_el = el
            elif tp == "personagem":
                corpos.append((el, esp))
        # adulto nunca menor que criança no mesmo trecho (mãe menor que o Tiago)
        alturas = [(altura_px(e["escala"], e["plano"]), _sem_acento(cast.get(e["id"], {}).get("idade")), e["id"]) for e, _ in corpos if e["plano"] in PLANO]
        for ha, ia, na in alturas:
            for hc, ic, nc in alturas:
                if ia in ("adulto", "idoso") and ic in ("crianca", "bebe") and ha < hc:
                    F.append(f"trecho {tid}: adulto '{na}' ({ha:.0f} px) menor que a criança '{nc}' ({hc:.0f} px) na tela")
        # Pipo nunca sobre o corpo de ninguém (mesma posição/camada ou caixas sobrepostas)
        if pipo_el is not None:
            posicoes = [_pos(pipo_el["posicao"])]
            mv = pipo_el.get("movimento") if isinstance(pipo_el.get("movimento"), dict) else {}
            posicoes += [_pos(mv.get(k)) for k in ("de", "para") if isinstance(mv.get(k), dict)]
            for el, esp in corpos:
                cps = [_pos(el["posicao"])] + [_pos((el.get("movimento") or {}).get(k)) for k in ("para",) if isinstance((el.get("movimento") or {}).get(k), dict)]
                bateu = False
                for pp in [p for p in posicoes if p]:
                    cb = caixa(pipo_el, "pipo", z, pp)
                    for cp in [p for p in cps if p]:
                        ob = caixa(el, esp, z, cp)
                        if cb and ob and _inter(cb, ob) > SOBRE_PIPO_MAX * _area(cb):
                            bateu = True
                    if _pos(el["posicao"]) == pp and pipo_el.get("camada") == el.get("camada"):
                        bateu = True
                if bateu:
                    F.append(f"trecho {tid}: a Pipo fica sobre o corpo de '{el['id']}' (caixas estimadas se sobrepõem): Pipo ao lado, no chão ou num móvel, nunca no corpo")
        for zc, quem in camadas.items():
            if len(quem) > 1:
                A.append(f"trecho {tid}: camada {zc} repetida ({', '.join(map(str, quem))}): diga quem fica na frente")
        pb = t.get("pipo")
        if isinstance(pb, dict):
            if not pb.get("onde") or not (pb.get("reacao") or pb.get("reação")):
                F.append(f"trecho {tid}: bloco pipo sem onde/reacao")
        elif pb is not None:
            F.append(f"trecho {tid}: pipo tem que ser objeto {{onde, reacao}}")
    for cid in cast:
        if cid not in usados:
            A.append(f"cast '{cid}' não aparece em nenhum trecho")
    # --- cobertura do tempo: sem buraco nem sobreposição, do 0 ao fim da fala
    tm = _falas_timing(pasta)
    ts = sorted([t for t in trechos if isinstance(t, dict) and _num(t.get("inicio")) and _num(t.get("fim"))], key=lambda t: t["inicio"])
    if ts:
        if ts[0]["inicio"] > TOL_TEMPO:
            F.append(f"buraco no começo: o 1º trecho começa em {ts[0]['inicio']} s (tem que ser 0)")
        for a, b in zip(ts, ts[1:]):
            dt = b["inicio"] - a["fim"]
            if dt > TOL_TEMPO:
                F.append(f"buraco de {dt:.2f} s entre {a.get('id')} (fim {a['fim']}) e {b.get('id')} (início {b['inicio']})")
            elif dt < -TOL_TEMPO:
                F.append(f"sobreposição de {-dt:.2f} s entre {a.get('id')} e {b.get('id')}")
        fim = ts[-1]["fim"]
        alvo = tm["total"] if tm else d.get("duracao_s")
        if tm and fim + TOL_TEMPO < tm["fim_fala"]:
            F.append(f"a fala vai até {tm['fim_fala']:.2f} s e o último trecho acaba em {fim} s")
        if _num(alvo) and abs(fim - alvo) > 0.3:
            F.append(f"o último trecho acaba em {fim} s e o vídeo tem {alvo:.2f} s")
        elif not _num(alvo):
            A.append("sem timing.json nem duracao_s: cobertura do fim não conferida")
        if ts[0] is not trechos[0] or ts[-1] is not trechos[-1]:
            A.append("trechos fora de ordem no arquivo")
    if tm:
        tudo = " ".join(tm["textos"])
        for t in trechos:
            f = _sem_acento(t.get("fala")).strip(" .,!?:;\"'")
            if f and f not in tudo:
                A.append(f"trecho {t.get('id')}: fala âncora '{t.get('fala')}' não está no timing.json")
    # --- último trecho: gesto da Pipo e loop emendando no primeiro
    ult, pri = trechos[-1], trechos[0]
    if isinstance(ult, dict):
        pb = ult.get("pipo") if isinstance(ult.get("pipo"), dict) else {}
        if not pb.get("gesto_final"):
            F.append(f"último trecho ({ult.get('id')}) sem pipo.gesto_final (o pedido da Pipo, dentro do loop, núcleo F3)")
        if not any(_especie(e, cast) == "pipo" for e in ult.get("elementos") or [] if isinstance(e, dict)):
            F.append(f"último trecho ({ult.get('id')}): a Pipo não está nos elementos")
        lp = ult.get("loop") if isinstance(ult.get("loop"), dict) else {}
        if not lp:
            F.append(f'último trecho ({ult.get("id")}) sem "loop" {{volta_para, como}}')
        else:
            if lp.get("volta_para") != pri.get("id"):
                F.append(f"loop.volta_para = '{lp.get('volta_para')}': tem que emendar no 1º trecho ('{pri.get('id')}')")
            if not lp.get("como"):
                F.append("loop sem 'como' (o que do último quadro casa com o quadro 0)")
    if not F:
        O.append(f"decupagem: {len(trechos)} trechos, {len(cast)} no cast, régua adulto = {REGUA_PX:.1f} px")
    return F, A, O


def checa_pasta(pasta_ou_arquivo):
    """(falhas, avisos, oks) de WORK/decupagem.json (ou do arquivo dado)."""
    if os.path.isdir(pasta_ou_arquivo):
        pasta, arq = pasta_ou_arquivo, os.path.join(pasta_ou_arquivo, "decupagem.json")
    else:
        arq, pasta = pasta_ou_arquivo, os.path.dirname(os.path.abspath(pasta_ou_arquivo))
    if not os.path.exists(arq):
        return [f"sem {arq}"], [], []
    try:
        d = json.load(open(arq, encoding="utf-8"))
    except ValueError as e:
        return [f"decupagem.json não é JSON válido: {e}"], [], []
    return valida(d, pasta)


def main():
    try:
        sys.stdout.reconfigure(errors="replace")
    except Exception:
        pass
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    if a[0] == "--px":
        esc, plano = float(a[1]), (a[2] if len(a) > 2 else "frente")
        zoom = float(a[3]) if len(a) > 3 else 1.0
        print(f"escala {esc} no plano {plano}, zoom {zoom}: {altura_px(esc, plano, zoom)} px "
              f"(motor humano {escala_motor(esc, plano)}; Pipo {escala_motor(esc, plano, 'pipo')})")
        sys.exit(0)
    if a[0] == "--tabela":
        cam = a[1] if len(a) > 1 else None
        px, rg = tabela_alturas(cam), regua_da_tabela(cam)
        for k in px:
            print(f"{k:18s} {px[k]:7.1f} px  régua {rg[k]:.3f}")
        sys.exit(0)
    f, w, o = checa_pasta(a[0])
    for x in o: print("OK    ", x)
    for x in w: print("AVISO ", x)
    for x in f: print("FALHA ", x)
    print(f"DECUPAGEM: {'PASSA' if not f else 'CORRIGIR'} ({len(f)} falha(s), {len(w)} aviso(s))")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
