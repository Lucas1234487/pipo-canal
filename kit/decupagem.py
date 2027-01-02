"""DECUPAGEM do vídeo (pedido do Lucas, 06/12): o roteirista, numa 2ª passada com a história já aprovada pelo juiz,
escreve WORK/decupagem.json dizendo TUDO o que compõe a tela em cada trecho, para o produtor executar sem adivinhar.
Nasceu de: Pipo em cima do peito de personagem (C raptor, H "última frase"), caminhão e mãe menores que o Tiago, camadas trocadas.
Formato e regras: docs/sistema/roteiro/decupagem.md.

PROPORÇÃO POR RÉGUA ÚNICA (não em cadeia): "escala" de cada elemento é relativa ao ADULTO = 1,0 de altura; "plano" (frente/meio/fundo)
aplica a perspectiva; o pixel sai daqui (altura_px), batendo com a TABELA DE ALTURAS do fila/2026-12-06_C/gen_cenas.py
(1 m = 326 px; humano = 672 * escala do motor; adulto de referência = moça, escala de motor 0,80 = 537,6 px; Pipo 131 px = 0,244 da régua).

Uso:
  python -I kit/decupagem.py <WORK | decupagem.json>         # valida; saída 0 = passa, 1 = tem FALHA
                                                                # WORK de LONGO (capitulos.json + decupagem_capNN.json, juiz_longo.md):
                                                                # valida índice, cada capítulo, continuidade, cast e cortes_candidatos
  python -I kit/decupagem.py --px <escala> [plano] [zoom]       # converte régua -> px de mundo/tela
  python -I kit/decupagem.py --tabela [gen_cenas.py]            # mostra a tabela de alturas em px e em régua
Chamado por kit/gancho.py quando WORK/decupagem.json existe (aviso se faltar, FALHA se inválido).
"""
import ast, json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)   # roda com python -I (sem a pasta do script no path)
import legenda as LEG  # noqa: E402  legenda por trecho e cores por vídeo (07/12)
RAIZ = os.path.dirname(AQUI)
GEN_CENAS_REF = os.path.join(RAIZ, "fila", "2026-12-06_C", "gen_cenas.py")

# ---------------------------------------------------------------- régua (bate com a tabela de ALTURAS do gen_cenas.py)
W, H = 1080.0, 1920.0
# Longo (07/12, docs/sistema/longos/motor_16x9.md): a ALTURA do mundo fica 1920 px nos dois formatos (a régua em px não muda);
# no 16:9 o mundo fica mais largo (1920 * 16/9 = 3413 px) e a tela de saída 1920x1080 mostra o mundo inteiro com zoom 1.
FORMATOS = {"9:16": (1080.0, 1920.0), "16:9": (1920.0, 1080.0)}       # quadro de saída (tela)
MUNDO_W = {"9:16": W, "16:9": round(H * 16 / 9, 1)}                    # largura do mundo em px (altura = H nos dois)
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

# ---------------------------------------------------------------- longo (juiz_longo.md, "Decupagem por capítulo")
TIPOS_LONGO = {"oC": "16:9", "oH": "16:9", "comp": "9:16",   # grade antiga: terça, sexta, domingo (compilado vertical)
               # grade de 19/12 (Lucas): quarta dark, sexta animação séria, sábado 3D, domingo curta cinematográfico
               "dark": "16:9", "animacao": "16:9", "3d": "16:9", "curta": "16:9"}
DUR_LONGO = (480.0, 630.0)        # 19/12 (Lucas): "no mínimo 8 minutos a todos... de 8 a 10 e meio" (12/12 era 6 a 9 min)
CAPS_CONTEUDO = (4, 6)            # LC1: 4 a 6 capítulos (fora o cap00 e um capítulo "final" separado)
CAPS_LISTA = (5, 12)              # formato lista ("lista": true no capitulos.json): cada item é um capítulo (longos/README, L-LISTA)
TRECHO_LONGO_S = (3.0, 8.0)       # LN2: a tela muda a cada ~3 a 8 s (fora disso é aviso)
CAMPOS_TRECHO_LONGO = tuple(k for k in CAMPOS_TRECHO if k != "pipo")   # a Pipo é trama secundária: não está em todo trecho
CAMPOS_MIDIA = ("id", "arquivo", "licenca_id", "plano", "camada")
CAMPOS_INDICE = ("tipo", "genero", "capitulos_ligados", "promessa_0_10", "loop_grande", "capitulos")
CAMPOS_CAP = ("n", "titulo", "inicio", "fim", "arquivo")
CAMPOS_CORTE = ("de", "ate", "revisor", "por_que")
REVISORES = ("longo", "short")
CORTE_S = (15.0, 60.0)            # corte vira short: fora disso é aviso (o corte ganha abertura e gesto próprios depois)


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


def caixa(el, especie, zoom, pos=None, mw=W):
    """Caixa (x0, y0, x1, y1) em fração da tela: base em `pos`, altura = altura_px na tela, largura pela proporção do molde C."""
    pos = pos or _pos(el.get("posicao"))
    if pos is None or not _num(el.get("escala")) or el.get("plano") not in PLANO:
        return None
    h = altura_px(el["escala"], el["plano"], zoom)
    w = h * LARGURA_SOBRE_ALTURA.get(especie, 0.3)
    return (pos[0] - w / 2 / mw, pos[1] - h / H, pos[0] + w / 2 / mw, pos[1])


def _inter(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def _area(a):
    return (a[2] - a[0]) * (a[3] - a[1])


# ---------------------------------------------------------------- legenda (07/12, kit/legenda.py)
FACE_TOPO = {"humano": (672 - 476) / 672, "pipo": 0.55, "bicho": 0.45}   # fração de cima da caixa do corpo que é o rosto


def _valida_legenda(t, tid, z, mw, corpos, pipo_el, F, A):
    """legenda {"y": 0,13-0,77 | "topo" | "baixo", "motivo"}: faixa permitida, não cai no rosto/corpo de quem está no trecho
    (caixas estimadas), não bate no texto_tela, e avisa se ficar no meio da tela (0,40-0,65) sem "motivo"."""
    leg = t.get("legenda")
    try:
        y = LEG.y_valor(leg)
    except ValueError as e:
        F.append(f"trecho {tid}: {e}"); return
    fx = [LEG.faixa(y)]
    cx = LEG.x_centro(y); lx = (cx - LEG.LARG_MAX / 2, cx + LEG.LARG_MAX / 2)   # pior caso: bloco de largura máxima
    nome = f"y {y:.2f}" + ("" if leg is not None else " (padrão 'baixo')")
    if LEG.MEIO[0] <= y <= LEG.MEIO[1] and not (isinstance(leg, dict) and str(leg.get("motivo") or "").strip()):
        A.append(f"trecho {tid}: legenda no meio da tela ({nome}) sem \"motivo\": o Lucas pediu fora do meio (07/12); use topo/baixo ou explique o espaço vazio")
    quem = [(el, esp) for el, esp in corpos] + ([(pipo_el, "pipo")] if pipo_el is not None else [])
    for el, esp in quem:
        posicoes = [_pos(el.get("posicao"))]
        mv = el.get("movimento") if isinstance(el.get("movimento"), dict) else {}
        posicoes += [_pos(mv.get(k)) for k in ("de", "para") if isinstance(mv.get(k), dict)]
        for pp in [p for p in posicoes if p]:
            cb = caixa(el, esp, z, pp, mw)
            if not cb or cb[2] < lx[0] or cb[0] > lx[1]:
                continue
            rosto, corpo = LEG.cobre(cb, fx, FACE_TOPO.get(esp, 0.3)), LEG.cobre(cb, fx)
            if rosto > 0.25:   # sem a chave (vídeo antigo ou esquecida) é AVISO: não trava a fila; declarada no lugar errado é FALHA
                (F if leg is not None else A).append(f"trecho {tid}: legenda ({nome}) cai sobre o rosto de '{el.get('id')}' ({rosto:.0%} do rosto, caixa estimada): "
                                                     + ("mude" if leg is not None else "declare") + " \"legenda\" do trecho no espaço vazio")
                break
            if corpo > 0.35:
                A.append(f"trecho {tid}: legenda ({nome}) cobre {corpo:.0%} do corpo de '{el.get('id')}' (caixa estimada): prefira o espaço vazio")
                break
    for tx in t.get("texto_tela") or []:
        p = _pos(tx.get("posicao")) if isinstance(tx, dict) else None
        if not p:
            continue
        txt = tx.get("texto")
        txt = next(iter(txt.values()), "") if isinstance(txt, dict) else str(txt or "")
        meia = 0.03 * (txt.count(chr(10)) + 1)              # ~0,06 de altura por linha de texto de tela
        if LEG.na_faixa(p[1] - meia, p[1] + meia, fx):
            A.append(f"trecho {tid}: legenda ({nome}) bate no texto de tela '{txt[:24]}' (y {p[1]:.2f}): separe os dois")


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


def _licencas(pasta):
    """ids de WORK/licencas.json (lista de itens ou {"itens": [...]}), ou None se o arquivo não existe."""
    p = os.path.join(pasta, "licencas.json") if pasta else None
    if not p or not os.path.exists(p):
        return None
    try:
        j = json.load(open(p, encoding="utf-8"))
    except ValueError:
        return set()
    itens = j.get("itens", []) if isinstance(j, dict) else j
    return {str(i.get("id")) for i in itens if isinstance(i, dict) and i.get("id")}


BORDA_SEMPRE = ("vinheta", "cortina", "moldura")      # proibidos em qualquer posição (escurecem/fecham as bordas)
BORDA_NAS_BORDAS = ("barra", "faixa", "tarja", "bloco")  # proibidos quando colados nas laterais (x <= 0,2 ou >= 0,8; 'esq'/'dir' valem)


def checa_bordas(t):
    """A3 (decupagem.md, 'Centro livre, sem barras laterais'): FALHA para elemento tipo barra, faixa, cortina, moldura ou
    vinheta nas bordas. Olha id/nome/estado/pose/descricao de cada elemento (não olha texto_tela: a barra de progresso do C
    é texto/contador, não elemento de borda). 'barra de progresso/título' fica de fora."""
    F = []
    for e in t.get("elementos") or []:
        if not isinstance(e, dict) or e.get("tipo") == "personagem":
            continue
        txt = _sem_acento(" ".join(str(e.get(k) or "") for k in ("id", "nome", "estado", "pose", "descricao", "tipo_visual")))
        pal = set(re.findall(r"[a-z]+", txt))
        if pal & {"progresso", "titulo"}:
            continue
        achou = [w for w in BORDA_SEMPRE if w in pal]
        if not achou:
            pp = _pos(e.get("posicao"))
            x = pp[0] if pp else None
            if any(w in pal for w in BORDA_NAS_BORDAS) and (x is None or x <= 0.2 or x >= 0.8):
                achou = [w for w in BORDA_NAS_BORDAS if w in pal]
        if achou:
            F.append(f"trecho {t.get('id')}: elemento '{e.get('id')}' é {achou[0]} nas bordas (centro livre, sem barras laterais, 13/12)")
    return F


def lugares_da_biblioteca():
    """Conjunto de nomes de lugar da biblioteca fixa (lido de kit2d/ pelo kit/biblioteca.py, sem executar o kit2d)."""
    import biblioteca
    return {n for nomes in biblioteca.catalogo().values() for n in nomes}


def _lugares_novos(trechos, lib):
    """{lugar: motivo} dos trechos cujo lugar não está na biblioteca e que declaram lugar_novo_motivo."""
    out = {}
    for t in trechos:
        if isinstance(t, dict) and t.get("lugar") and t["lugar"] not in lib and str(t.get("lugar_novo_motivo") or "").strip():
            out[t["lugar"]] = t["lugar_novo_motivo"]
    return out


def checa_lugares(trechos, pasta=None, lib=None):
    """Devolve FALHAS: lugar fora da biblioteca sem lugar_novo_motivo; mais de 1 lugar novo na semana (esta pasta + pastas
    irmãs com data até 6 dias antes ou depois, lendo o decupagem.json delas)."""
    lib = lib if lib is not None else lugares_da_biblioteca()
    F = []
    for t in trechos:
        if not isinstance(t, dict) or not t.get("lugar"):
            continue
        if t["lugar"] not in lib and not str(t.get("lugar_novo_motivo") or "").strip():
            F.append(f"trecho {t.get('id')}: lugar '{t['lugar']}' não está em docs/sistema/BIBLIOTECA.md e não tem lugar_novo_motivo")
    novos = set(_lugares_novos(trechos, lib))
    if len(novos) > 1:
        F.append(f"{len(novos)} lugares novos no mesmo vídeo ({', '.join(sorted(novos))}): máx. 1 por semana no canal")
    if pasta and novos:
        base = os.path.abspath(pasta if os.path.isdir(pasta) else os.path.dirname(pasta))
        m = re.match(r"(\d{4}-\d{2}-\d{2})", os.path.basename(base))
        pai = os.path.dirname(base)
        if m and os.path.isdir(pai):
            import datetime as _dt
            dia = _dt.date.fromisoformat(m.group(1))
            for irmao in sorted(os.listdir(pai)):
                mm = re.match(r"(\d{4}-\d{2}-\d{2})", irmao)
                caminho = os.path.join(pai, irmao)
                if not mm or os.path.abspath(caminho) == base or not os.path.isdir(caminho):
                    continue
                try:
                    if abs((_dt.date.fromisoformat(mm.group(1)) - dia).days) > 6:
                        continue
                    outros = json.load(open(os.path.join(caminho, "decupagem.json"), encoding="utf-8"))
                except Exception:
                    continue
                extra = set(_lugares_novos(outros.get("trechos") or [], lib)) - novos
                if extra:
                    F.append(f"já houve lugar novo na semana em {irmao} ({', '.join(sorted(extra))}): máx. 1 por semana")
    return F


def assinatura_pipo(ult):
    """A1 (backlog 15/12, núcleo F6): o último trecho tem a ASSINATURA da Pipo: gesto `pula` + `pisca` e o som `estouro`
    (nos últimos ~1,5 s do trecho). Devolve a lista de FALHAS."""
    F = []
    pb = ult.get("pipo") if isinstance(ult.get("pipo"), dict) else {}
    g = _sem_acento(pb.get("gesto_final"))
    if pb.get("gesto_final") and not ("pula" in g and "pisca" in g):
        F.append(f"último trecho ({ult.get('id')}): pipo.gesto_final sem a assinatura F6 (`pula` + `pisca`)")
    fim = ult.get("fim")
    estouro = [x for x in (ult.get("sfx") or []) if isinstance(x, dict) and "estouro" in _sem_acento(x.get("som"))]
    if not estouro:
        F.append(f"último trecho ({ult.get('id')}): sfx sem o som `estouro` da assinatura F6")
    elif _num(fim) and not any(_num(x.get("em")) and x["em"] >= fim - 1.5 - TOL_TEMPO for x in estouro):
        F.append(f"último trecho ({ult.get('id')}): o `estouro` tem que tocar no último ~1,5 s (fim {fim} s)")
    return F


def valida(d, pasta=None, cap=None):
    """d = decupagem.json carregado. Devolve (falhas, avisos, oks).
    cap = entrada do capítulo no capitulos.json + {"final": bool, "formato": "16:9"|"9:16", "usa_timing": bool} (longo,
    juiz_longo.md); None = short, comportamento de sempre."""
    F, A, O = [], [], []
    if not isinstance(d, dict):
        return ["decupagem.json não é um objeto JSON"], [], []
    longo = cap is not None
    cap = cap or {}
    mw = MUNDO_W.get(cap.get("formato") or d.get("formato") or "9:16", W)
    lic = _licencas(pasta) if longo else None
    if longo and not cap.get("usa_timing", True):
        pasta_tm = None
    else:
        pasta_tm = pasta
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
    F += LEG.valida_cores(d.get("legenda_cores"))         # cores da legenda do vídeo (07/12): hex válido e contraste WCAG >= 4,5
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
        if longo:
            if not re.fullmatch(rf"C{cap.get('n')}T\d+", str(tid)):
                F.append(f"trecho {tid}: id tem que ser C{cap.get('n')}T<k> (prefixo do capítulo, único no longo)")
            if t.get("loop"):
                F.append(f"trecho {tid}: longo não tem loop (LF3)")
            if _num(t.get("inicio")) and _num(t.get("fim")) and not t.get("bloco_short"):
                dur = t["fim"] - t["inicio"]
                if not TRECHO_LONGO_S[0] - 0.05 <= dur <= TRECHO_LONGO_S[1] + 0.05:
                    A.append(f"trecho {tid}: {dur:.1f} s (no longo a tela muda a cada ~3 a 8 s, LN2)")
            if t.get("bloco_short"):
                # compilado (ELK): trecho que é um short reaproveitado, já cortado (sem loop e sem pedido final)
                ct = t.get("corte")
                if not (isinstance(ct, list) and len(ct) == 2 and all(_num(x) for x in ct) and ct[1] > ct[0]):
                    F.append(f"trecho {tid}: bloco_short sem corte [inicio_s, fim_s] no short de origem")
                elif _num(t.get("inicio")) and _num(t.get("fim")) and abs((ct[1] - ct[0]) - (t["fim"] - t["inicio"])) > 0.1:
                    F.append(f"trecho {tid}: corte do short ({ct[1] - ct[0]:.2f} s) não bate com fim - inicio do trecho")
                if not (_num(t.get("inicio")) and _num(t.get("fim")) and t["fim"] > t["inicio"]):
                    F.append(f"trecho {tid}: inicio/fim inválidos (fim > inicio, em s)")
                continue
        falt = [k for k in (CAMPOS_TRECHO_LONGO if longo else CAMPOS_TRECHO) if k not in t or t[k] in (None, "", [])]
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
            if longo and _sem_acento(el.get("tipo")) == "midia":
                # mídia pronta PD/CC0/CC BY (LM1-LM2): sem licenca_id = falha; com WORK/licencas.json, o id tem que estar lá
                fm = [k for k in CAMPOS_MIDIA if el.get(k) in (None, "")]
                if fm:
                    F.append(f"trecho {tid}, mídia '{eid}': falta {', '.join(fm)}")
                elif lic is not None and str(el["licenca_id"]) not in lic:
                    F.append(f"trecho {tid}, mídia '{eid}': licenca_id '{el['licenca_id']}' não está em licencas.json")
                if el.get("plano") not in (None, "") and el["plano"] not in PLANO:
                    F.append(f"trecho {tid}, mídia '{eid}': plano '{el['plano']}' fora de {list(PLANO)}")
                if _num(el.get("camada")):
                    camadas.setdefault(el["camada"], []).append(eid)
                continue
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
                    cb = caixa(pipo_el, "pipo", z, pp, mw)
                    for cp in [p for p in cps if p]:
                        ob = caixa(el, esp, z, cp, mw)
                        if cb and ob and _inter(cb, ob) > SOBRE_PIPO_MAX * _area(cb):
                            bateu = True
                    if _pos(el["posicao"]) == pp and pipo_el.get("camada") == el.get("camada"):
                        bateu = True
                if bateu:
                    F.append(f"trecho {tid}: a Pipo fica sobre o corpo de '{el['id']}' (caixas estimadas se sobrepõem): Pipo ao lado, no chão ou num móvel, nunca no corpo")
        for zc, quem in camadas.items():
            if len(quem) > 1:
                A.append(f"trecho {tid}: camada {zc} repetida ({', '.join(map(str, quem))}): diga quem fica na frente")
        if mw == W:
            _valida_legenda(t, tid, z, mw, corpos, pipo_el, F, A)
        pb = t.get("pipo")
        if isinstance(pb, dict):
            if not pb.get("onde") or not (pb.get("reacao") or pb.get("reação")):
                F.append(f"trecho {tid}: bloco pipo sem onde/reacao")
            if longo and not pb.get("arco"):
                F.append(f"trecho {tid}: bloco pipo sem arco (passo do mini-arco dela, LP1)")
        elif pb is not None:
            F.append(f"trecho {tid}: pipo tem que ser objeto {{onde, reacao}}")
        elif longo and pipo_el is not None:
            F.append(f"trecho {tid}: a Pipo está em cena e falta o bloco pipo {{onde, reacao, arco}}")
    for cid in cast:
        if cid not in usados:
            A.append(f"cast '{cid}' não aparece em nenhum trecho")
    # --- cobertura do tempo: sem buraco nem sobreposição, do 0 ao fim da fala
    tm = _falas_timing(pasta_tm)
    if longo and not cap.get("final"):
        tm_fim = None                 # só o capítulo final confere o fim da fala e a duração do vídeo
    else:
        tm_fim = tm
    ts = sorted([t for t in trechos if isinstance(t, dict) and _num(t.get("inicio")) and _num(t.get("fim"))], key=lambda t: t["inicio"])
    if ts:
        ini = float(cap.get("inicio") or 0.0) if longo else 0.0
        if longo and abs(ts[0]["inicio"] - ini) > TOL_TEMPO:
            F.append(f"buraco no começo do capítulo: o 1º trecho começa em {ts[0]['inicio']} s (tem que ser o inicio do capítulo, {ini})")
        elif not longo and ts[0]["inicio"] > TOL_TEMPO:
            F.append(f"buraco no começo: o 1º trecho começa em {ts[0]['inicio']} s (tem que ser 0)")
        for a, b in zip(ts, ts[1:]):
            dt = b["inicio"] - a["fim"]
            if dt > TOL_TEMPO:
                F.append(f"buraco de {dt:.2f} s entre {a.get('id')} (fim {a['fim']}) e {b.get('id')} (início {b['inicio']})")
            elif dt < -TOL_TEMPO:
                F.append(f"sobreposição de {-dt:.2f} s entre {a.get('id')} e {b.get('id')}")
        fim = ts[-1]["fim"]
        if longo and _num(cap.get("fim")) and abs(fim - cap["fim"]) > TOL_TEMPO:
            F.append(f"o último trecho acaba em {fim} s e o capítulo acaba em {cap['fim']} s")
        if not longo or cap.get("final"):
            alvo = tm_fim["total"] if tm_fim else d.get("duracao_s")
            if tm_fim and fim + TOL_TEMPO < tm_fim["fim_fala"]:
                F.append(f"a fala vai até {tm_fim['fim_fala']:.2f} s e o último trecho acaba em {fim} s")
            if _num(alvo) and abs(fim - alvo) > 0.3:
                F.append(f"o último trecho acaba em {fim} s e o vídeo tem {alvo:.2f} s")
            elif not _num(alvo) and not longo:
                A.append("sem timing.json nem duracao_s: cobertura do fim não conferida")
        if ts[0] is not trechos[0] or ts[-1] is not trechos[-1]:
            A.append("trechos fora de ordem no arquivo")
    if tm:
        tudo = " ".join(tm["textos"])
        for t in trechos:
            if not isinstance(t, dict) or t.get("bloco_short"):
                continue
            f = _sem_acento(t.get("fala")).strip(" .,!?:;\"'")
            if f and f not in tudo:
                A.append(f"trecho {t.get('id')}: fala âncora '{t.get('fala')}' não está no timing.json")
    # --- A3 (backlog 15/12, decisão do Lucas 12/12/13/12): centro livre, sem barras laterais
    for t in trechos:
        if isinstance(t, dict):
            F += checa_bordas(t)
    # --- A2 (backlog 15/12, decisão do Lucas 12/12): lugar da BIBLIOTECA.md; novo só com lugar_novo_motivo, máx. 1 por semana
    if not longo:
        F += checa_lugares(trechos, pasta)
    # --- último trecho: gesto da Pipo e loop emendando no primeiro (short); no longo, gesto só no fim do capítulo final, sem loop
    ult, pri = trechos[-1], trechos[0]
    if longo:
        for t in (trechos[:-1] if cap.get("final") else trechos):
            if isinstance(t, dict) and isinstance(t.get("pipo"), dict) and t["pipo"].get("gesto_final"):
                F.append(f"trecho {t.get('id')}: pipo.gesto_final só no último trecho do capítulo final (LF2)")
        if cap.get("final") and isinstance(ult, dict):
            pb = ult.get("pipo") if isinstance(ult.get("pipo"), dict) else {}
            if not pb.get("gesto_final"):
                F.append(f"último trecho do longo ({ult.get('id')}) sem pipo.gesto_final (gesto da tela final para o elemento de vídeo, LF2)")
            if not any(_especie(e, cast) == "pipo" for e in ult.get("elementos") or [] if isinstance(e, dict)):
                F.append(f"último trecho do longo ({ult.get('id')}): a Pipo não está nos elementos")
        if not F:
            O.append(f"capítulo {cap.get('n')}: {len(trechos)} trechos, {cap.get('formato') or '9:16'}, mundo {mw:.0f}x{H:.0f} px")
        return F, A, O
    if isinstance(ult, dict):
        pb = ult.get("pipo") if isinstance(ult.get("pipo"), dict) else {}
        if not pb.get("gesto_final"):
            F.append(f"último trecho ({ult.get('id')}) sem pipo.gesto_final (o pedido da Pipo, dentro do loop, núcleo F3)")
        if not any(_especie(e, cast) == "pipo" for e in ult.get("elementos") or [] if isinstance(e, dict)):
            F.append(f"último trecho ({ult.get('id')}): a Pipo não está nos elementos")
        F += assinatura_pipo(ult)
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


def valida_capitulos(ci):
    """capitulos.json do longo (juiz_longo.md). Devolve (falhas, avisos, oks, caps): caps = entradas aumentadas com
    final/formato/usa_timing, na ordem, prontas para valida(d, pasta, cap)."""
    F, A, O, caps = [], [], [], []
    if not isinstance(ci, dict):
        return ["capitulos.json não é um objeto JSON"], [], [], []
    falt = [k for k in CAMPOS_INDICE if ci.get(k) in (None, "", [])]
    if falt:
        F.append(f"capitulos.json: falta {', '.join(falt)}")
    tipo = ci.get("tipo")
    if tipo not in TIPOS_LONGO:
        F.append(f"capitulos.json: tipo '{tipo}' fora de {list(TIPOS_LONGO)}")
    if "capitulos_ligados" in ci and not isinstance(ci["capitulos_ligados"], bool):
        F.append("capitulos.json: capitulos_ligados tem que ser true/false (LC6)")
    formato = ci.get("formato") or TIPOS_LONGO.get(tipo, "16:9")
    if formato not in FORMATOS:
        F.append(f"capitulos.json: formato '{formato}' fora de {list(FORMATOS)}")
    elif tipo in TIPOS_LONGO and formato != TIPOS_LONGO[tipo]:
        F.append(f"capitulos.json: tipo {tipo} é {TIPOS_LONGO[tipo]} (README dos longos), não {formato}")
    lista = ci.get("capitulos") if isinstance(ci.get("capitulos"), list) else []
    for i, c in enumerate(lista):
        if not isinstance(c, dict):
            F.append(f"capitulos[{i}] não é objeto"); continue
        fc = [k for k in CAMPOS_CAP if c.get(k) in (None, "")]
        if fc:
            F.append(f"capítulo {c.get('n', i)}: falta {', '.join(fc)}")
        if not (_num(c.get("inicio")) and _num(c.get("fim")) and c["fim"] > c["inicio"]):
            F.append(f"capítulo {c.get('n', i)}: inicio/fim inválidos"); continue
        if c.get("n") != 0 and not c.get("final") and not c.get("pergunta"):
            A.append(f"capítulo {c.get('n')}: sem pergunta (LC1)")
        caps.append(dict(c, formato=formato, usa_timing=tipo != "comp", final=c.get("final") is True))
    if not caps:
        return F + ["capitulos.json sem capítulos válidos"], A, O, []
    if abs(caps[0]["inicio"]) > TOL_TEMPO or caps[0].get("n") != 0:
        F.append("o 1º capítulo tem que ser o n 0 (cold open + mapa) começando em 0")
    ns = [c.get("n") for c in caps]
    if len(set(map(str, ns))) != len(ns):
        F.append("números de capítulo repetidos")
    for a, b in zip(caps, caps[1:]):
        dt = b["inicio"] - a["fim"]
        if abs(dt) > TOL_TEMPO:
            F.append(f"capítulos {a.get('n')} e {b.get('n')} não estão colados ({'buraco' if dt > 0 else 'sobreposição'} de {abs(dt):.2f} s)")
    explicito = [c for c in caps if c.get("final") is True]
    fin = explicito[-1] if explicito else caps[-1]
    fin["final"] = True
    if fin is not caps[-1]:
        F.append("o capítulo final (payoff + tela final) tem que ser o último da lista")
    conteudo = [c for c in caps if c.get("n") != 0 and not (explicito and c is fin)]
    faixa = CAPS_LISTA if ci.get("lista") is True else CAPS_CONTEUDO
    if not faixa[0] <= len(conteudo) <= faixa[1]:
        F.append(f"{len(conteudo)} capítulos de conteúdo: tem que ter {faixa[0]} a {faixa[1]} (LC1)")
    total = caps[-1]["fim"]
    if not DUR_LONGO[0] <= total <= DUR_LONGO[1]:
        F.append(f"o longo tem {total:.0f} s: tem que ter {DUR_LONGO[0]:.0f} a {DUR_LONGO[1]:.0f} s (8 a 10,5 min, Lucas 19/12)")
    if not F:
        O.append(f"capitulos.json: {tipo}, {formato}, {len(conteudo)} capítulos de conteúdo, {total / 60:.1f} min")
    return F, A, O, caps


CORTES_MIN_NOVO = 6                  # 19/12: cada longo marca 6 candidatos (3 publicados + reserva desde 02/01/2027; kit/cortes.py MARCADOS)
TIPOS_CORTE_JOGO = ("quiz", "detetive")
SUF_LONGO_NOVO = re.compile(r"_(LD|LA|L3|LF)$")


def eh_corte_jogo(c):
    """Candidato marcado como quiz ou detetive (R86): "quiz": {...} ou "tipo": "quiz" | "detetive"."""
    return isinstance(c, dict) and (bool(c.get("quiz")) or bool(c.get("detetive")) or str(c.get("tipo") or "").lower() in TIPOS_CORTE_JOGO)


def _cortes(ci, ordem, novo=False):
    """cortes_candidatos (item 20, docs/sistema/longos/cortes.md). ordem = {id do trecho: (índice global, inicio, fim)}.
    novo = longo da grade de 19/12 (pasta _LD/_LA/_L3/_LF): 22/12 exige 6 candidatos (FALHA); quiz/detetive é opcional (R86)."""
    F, A = [], []
    cs = ci.get("cortes_candidatos")
    if novo:
        n = len(cs) if isinstance(cs, list) else 0
        if n < CORTES_MIN_NOVO:
            F.append(f"cortes_candidatos: {n} marcado(s); o longo novo marca {CORTES_MIN_NOVO} (3 publicados, o resto é reserva)")
        # quiz/detetive (R86) é opcional desde 22/12 11:02 ("só quando e se fizer sentido"): sem aviso de falta
    if cs in (None, []):
        return F, A
    if not isinstance(cs, list):
        return ["cortes_candidatos tem que ser lista"], A
    revs, ids = set(), []
    for i, c in enumerate(cs):
        nome = c.get("id", f"#{i}") if isinstance(c, dict) else f"#{i}"
        if not isinstance(c, dict):
            F.append(f"corte {nome}: não é objeto"); continue
        fc = [k for k in CAMPOS_CORTE if not str(c.get(k) or "").strip()]
        if fc:
            F.append(f"corte {nome}: falta {', '.join(fc)}")
        if c.get("id"):
            ids.append(c["id"])
        if c.get("revisor") and c["revisor"] not in REVISORES:
            F.append(f"corte {nome}: revisor '{c['revisor']}' fora de {REVISORES}")
        revs.add(c.get("revisor"))
        de, ate = ordem.get(c.get("de")), ordem.get(c.get("ate"))
        for k, v in (("de", de), ("ate", ate)):
            if c.get(k) and v is None:
                F.append(f"corte {nome}: trecho '{c.get(k)}' ({k}) não existe nas decupagens")
        if de and ate:
            if de[0] > ate[0]:
                F.append(f"corte {nome}: '{c['de']}' vem depois de '{c['ate']}'")
            else:
                dur = ate[2] - de[1]
                if not CORTE_S[0] <= dur <= CORTE_S[1]:
                    A.append(f"corte {nome}: {dur:.1f} s (um short tem ~{CORTE_S[0]:.0f} a {CORTE_S[1]:.0f} s)")
    if len(set(ids)) != len(ids):
        F.append("ids de corte repetidos")
    if not set(REVISORES) <= revs:
        A.append(f"cortes marcados só por {sorted(r for r in revs if r)}: a marcação é dos DOIS revisores (longo e short)")
    return F, A


def valida_longo(pasta):
    """WORK de longo: capitulos.json + um decupagem_capNN.json por capítulo (juiz_longo.md). (falhas, avisos, oks)."""
    p = os.path.join(pasta, "capitulos.json")
    try:
        ci = json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"capitulos.json ilegível: {e}"], [], []
    F, A, O, caps = valida_capitulos(ci)
    ordem, cast0, k = {}, {}, 0
    for c in caps:
        arq = os.path.join(pasta, str(c.get("arquivo") or ""))
        pre = f"cap{int(c['n']):02d}" if isinstance(c.get("n"), int) else f"cap{c.get('n')}"
        try:
            d = json.load(open(arq, encoding="utf-8"))
        except (OSError, ValueError) as e:
            F.append(f"{pre}: {c.get('arquivo')} ilegível ({type(e).__name__})"); continue
        f, a, o = valida(d, pasta, c)
        F += [f"{pre}: {x}" for x in f]; A += [f"{pre}: {x}" for x in a]; O += [f"{pre}: {x}" for x in o]
        for cc in d.get("cast") or []:
            if isinstance(cc, dict) and cc.get("id"):
                b = cast0.setdefault(cc["id"], cc.get("escala_base"))
                if _num(b) and _num(cc.get("escala_base")) and abs(cc["escala_base"] - b) > 1e-6:
                    F.append(f"{pre}: cast '{cc['id']}' com escala_base {cc['escala_base']} (nos capítulos anteriores, {b}): mesmo cast em todos")
        for t in d.get("trechos") or []:
            if isinstance(t, dict) and t.get("id"):
                if t["id"] in ordem:
                    F.append(f"{pre}: id de trecho '{t['id']}' repetido no longo")
                ordem[t["id"]] = (k, t.get("inicio") or 0.0, t.get("fim") or 0.0); k += 1
    fc, ac = _cortes(ci, ordem, novo=bool(SUF_LONGO_NOVO.search(os.path.basename(os.path.normpath(pasta)))))
    F += fc; A += ac
    return F, A, O


def checa_pasta(pasta_ou_arquivo):
    """(falhas, avisos, oks) de WORK/decupagem.json (ou do arquivo dado). WORK de longo (capitulos.json, sem decupagem.json): valida_longo."""
    if os.path.isdir(pasta_ou_arquivo) and not os.path.exists(os.path.join(pasta_ou_arquivo, "decupagem.json")) \
            and os.path.exists(os.path.join(pasta_ou_arquivo, "capitulos.json")):
        return valida_longo(pasta_ou_arquivo)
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
