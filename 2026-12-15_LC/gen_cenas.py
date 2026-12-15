"""cenas.json do longo 2026-12-15_LC (9 projetos do governo dos EUA), 16:9, SEM cenario construido (virada 12/12).
Derivado de decupagem_cap00..06.json, REANCORADO nos tempos reais do timing.json EN (cada trecho acha a 1a palavra da sua fala).
Tipo A do motor: cada cena e' `fundo_foto` (mundo largo): foto real (midia16/<id>.jpg, 1920x1080 = foto nitida sobre ela mesma desfocada)
ou fundo escuro liso (midia16/_arquivo.png) com um CARTAO de arquivo (bloco + texto) no lugar do objeto 2D.
atalho: os 38 objetos 2D da decupagem (pacote, mapa, diagrama...) viram cartao de texto grande (bloco do kit) ou bicho/icone do kit
quando existe (pombo, gato, inseto); desenhar cada objeto e' trabalho de kit, fica para quando o canal subir o ritmo.
atalho: carimbo FAKE/REAL da Pipo nao existe no kit; a Pipo reage so' com sobrancelha, boca e olhar."""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
M16 = os.environ.get("LC_MIDIA16", "/tmp/lc/midia16")
TM = json.load(open(f"{HERE}/timing.json"))
CAPS = json.load(open(f"{HERE}/capitulos.json"))


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


PAL = [(norm(x), s) for ln in TM["lines"] for (w, s, d) in ln["words"] for x in w.split() if norm(x)]   # token do edge pode ter 2 palavras ("in 1902")
TOTAL = TM["total"]
TR = []
for c in CAPS["capitulos"]:
    for t in json.load(open(f"{HERE}/{c['arquivo']}"))["trechos"]:
        t["_cap"] = c["n"]
        TR.append(t)
# reancora: 1a palavra de cada trecho no fluxo de palavras do timing (busca monotona, 3 palavras seguidas)
pos = 0; starts = []
for k, t in enumerate(TR):
    ws = [norm(w) for w in t["fala"].split() if norm(w)][:3]
    if k == 0:
        starts.append(0.0); continue
    ach = None
    for i in range(pos, len(PAL) - len(ws) + 1):
        if all(PAL[i + j][0] == ws[j] for j in range(len(ws))):
            ach = i; break
    if ach is None:
        raise SystemExit(f"reancora: nao achei '{t['fala']}' ({t['id']}) apos a palavra {pos}")
    pos = ach + 1; starts.append(PAL[ach][1])
ends = starts[1:] + [TOTAL]

# ---- cartoes (objeto 2D da decupagem -> cartao grande do kit): (linha1 en, pt, linha2 en, pt, cor do cartao, cor do texto)
PAPEL, ESC = "#F3E6C8", "#1A0F1F"
OBJ = {
    "contador_9_1": ("9 → 1", "9 → 1", "COUNTDOWN", "CONTAGEM REGRESSIVA", "#FFD23F", ESC),
    "etiqueta_parcel_post": ("PARCEL POST", "ENCOMENDA POSTAL", "#9 ON THE LIST", "Nº 9 DA LISTA", "#E8352A", "#FFF8EC"),
    "pacote_1913": ("THE PACKAGE", "O PACOTE", "STAMPS ON THE LABEL", "SELOS NA ETIQUETA", PAPEL, ESC),
    "bebe_com_etiqueta": ("A BABY, STAMPED", "UM BEBÊ, COM SELOS", "15¢ OF POSTAGE", "15¢ DE POSTAGEM", PAPEL, ESC),
    "estrada_carteiro": ("THE MAIL ROUTE", "A ROTA DO CARTEIRO", "ABOUT 1 MILE", "CERCA DE 1,6 KM", "#2A7DE1", "#FFF8EC"),
    "mapa_idaho": ("IDAHO", "IDAHO", "73 MILES BY MAIL", "117 KM PELO CORREIO", "#2A7DE1", "#FFF8EC"),
    "vagao_correio": ("THE MAIL CAR", "O VAGÃO DO CORREIO", "RAILWAY POST OFFICE", "CORREIO SOBRE TRILHOS", "#3DAA3A", "#FFF8EC"),
    "ordem_correio": ("THE ORDER", "A ORDEM", "NO HUMANS IN THE MAIL", "SEM GENTE NO CORREIO", PAPEL, ESC),
    "prato_jantar": ("DINNER: FREE", "JANTAR: DE GRAÇA", "IF YOU DARE", "SE TIVER CORAGEM", "#E8352A", "#FFF8EC"),
    "manteiga_borax": ("BUTTER + BORAX", "MANTEIGA + BÓRAX", "ON THE MENU", "NO CARDÁPIO", "#FFD23F", ESC),
    "placa_refeitorio": ("“NONE BUT THE BRAVE", "“SÓ OS CORAJOSOS", "CAN EAT THE FARE”", "COMEM ESTA COMIDA”", "#8B5A2B", "#FFF8EC"),
    "lei_1906": ("THE LAW OF 1906", "A LEI DE 1906", "PURE FOOD AND DRUG ACT", "LEI DE ALIMENTOS E DROGAS", PAPEL, ESC),
    "silhueta_camelo": ("CAMELS", "CAMELOS", "IN THE U.S. ARMY", "NO EXÉRCITO DOS EUA", "#C8863A", ESC),
    "livro_contabil": ("THE LEDGER", "O LIVRO-CAIXA", "$30,000 FOR CAMELS", "US$ 30 MIL EM CAMELOS", PAPEL, ESC),
    "mapa_sudoeste": ("THE SOUTHWEST", "O SUDOESTE", "TEXAS → CALIFORNIA", "TEXAS → CALIFÓRNIA", "#C8863A", ESC),
    "cartaz_leilao": ("AUCTION", "LEILÃO", "CAMELS FOR SALE", "CAMELOS À VENDA", PAPEL, ESC),
    "carta_verba": ("THE GRANT", "A VERBA", "$25,000", "US$ 25 MIL", PAPEL, ESC),
    "diagrama_cone_pombo": ("NOSE CONE", "CONE DO MÍSSIL", "3 PIGEONS INSIDE", "3 POMBOS DENTRO", "#2A7DE1", "#FFF8EC"),
    "linha_tempo_orcon": ("PROJECT ORCON", "PROJETO ORCON", "1948 → 1953", "1948 → 1953", "#2A7DE1", "#FFF8EC"),
    "cartoes_recap": ("RECAP", "RESUMO", "9 · 8 · 7 · 6 · 5 · 4 · 3", "9 · 8 · 7 · 6 · 5 · 4 · 3", "#FFD23F", ESC),
    "carta_casa_branca": ("A LETTER", "UMA CARTA", "TO THE WHITE HOUSE", "PARA A CASA BRANCA", PAPEL, ESC),
    "bilhete_roosevelt": ("“THIS MAN IS", "“ESTE HOMEM NÃO", "NOT A NUT.”", "É MALUCO.”", PAPEL, ESC),
    "pasta_xray": ("PROJECT X-RAY", "PROJETO X-RAY", "TOP SECRET", "ULTRASSECRETO", "#C8863A", ESC),
    "diagrama_gato": ("THE WIRING", "A FIAÇÃO", "MIC · BATTERY · ANTENNA", "MIC · BATERIA · ANTENA", "#2A7DE1", "#FFF8EC"),
    "memo_gatos": ("MEMO", "MEMORANDO", "VIEWS ON TRAINED CATS", "SOBRE GATOS TREINADOS", PAPEL, ESC),
    "planta_libelula": ("BLUEPRINT", "PROJETO TÉCNICO", "ONE ROBOT DRAGONFLY", "UMA LIBÉLULA ROBÔ", "#2A7DE1", "#FFF8EC"),
    "vitrine_museu": ("A MUSEUM CASE", "UMA VITRINE", "THE ONLY ONE LEFT", "A ÚNICA QUE SOBROU", "#8B5A2B", "#FFF8EC"),
    "lencol_gelo": ("THE ICE SHEET", "A CALOTA DE GELO", "GREENLAND", "GROENLÂNDIA", "#CFE8FF", ESC),
    "mapa_iceworm": ("PROJECT ICEWORM", "PROJETO ICEWORM", "600 MISSILES", "600 MÍSSEIS", "#CFE8FF", ESC),
    "camadas_neve": ("SNOW LAYERS", "CAMADAS DE NEVE", "PILING UP FOR 60 YEARS", "ACUMULANDO HÁ 60 ANOS", "#CFE8FF", ESC),
    "tela_final": ("NEXT", "A SEGUIR", "WHY DOES TIME SPEED UP?", "POR QUE O TEMPO ACELERA?", "#FFD23F", ESC),
}
# midia que NAO baixou (Wikimedia respondeu 429 / robot policy ao proxy da nuvem em 15/12): vira cartao do kit, registrado em meta.midia_substituida
MIDIA_CARTAO = {
    "m_camelo_1863": ("CAMELS · 1863", "CAMELOS · 1863", "U.S. ARMY CAMEL CORPS", "CORPO DE CAMELOS DO EXÉRCITO", "#C8863A", ESC),
    "m_placa_camelo": ("HISTORICAL MARKER", "PLACA HISTÓRICA", "INDIANOLA, TEXAS", "INDIANOLA, TEXAS", "#8B5A2B", "#FFF8EC"),
    "m_orion_arte": ("PROJECT ORION", "PROJETO ORION", "A SHIP PUSHED BY BLASTS", "NAVE EMPURRADA POR EXPLOSÕES", "#2A7DE1", "#FFF8EC"),
    "m_orion_pulso": ("PULSE UNIT", "UNIDADE DE PULSO", "ONE BLAST AT A TIME", "UMA EXPLOSÃO POR VEZ", "#E8352A", "#FFF8EC"),
    "m_orion_config": ("THE DESIGN", "O PROJETO", "PUSHER PLATE + SHOCK ABSORBERS", "PLACA + AMORTECEDORES", "#2A7DE1", "#FFF8EC"),
    "m_orion_maquete": ("THE MODEL", "A MAQUETE", "SCALE MODEL", "MODELO EM ESCALA", "#2A7DE1", "#FFF8EC"),
    "m_cc_trincheira": ("CAMP CENTURY", "CAMP CENTURY", "TRENCHES IN THE ICE", "TRINCHEIRAS NO GELO", "#CFE8FF", ESC),
    "m_cc_planta": ("THE LAYOUT", "A PLANTA", "TUNNELS UNDER THE ICE", "TÚNEIS SOB O GELO", "#CFE8FF", ESC),
    "m_cc_deformacao": ("THE ICE MOVES", "O GELO SE MEXE", "TUNNELS DEFORM", "OS TÚNEIS SE DEFORMAM", "#CFE8FF", ESC),
    "m_cc_reator": ("THE REACTOR", "O REATOR", "PORTABLE NUCLEAR PLANT", "USINA NUCLEAR PORTÁTIL", "#3DAA3A", "#FFF8EC"),
    "m_cc_radar": ("NASA RADAR", "RADAR DA NASA", "CAMP CENTURY · 2024", "CAMP CENTURY · 2024", "#FFD23F", ESC),
}
SUBST = set()
REMAP = {PAPEL: "#6B4A2B", "#CFE8FF": "#2F6DA8", "#FFD23F": "#C2571A", "#C8863A": "#8B5A2B"}   # texto do kit tem contorno escuro: so' legivel em branco sobre cartao escuro
def sem_seta(d):   # a Fredoka do kit nao tem a seta: vira "to"/"a"
    return {k: v.replace("→", "to" if k == "en" else "a") for k, v in d.items()}
BICHOS = {"pombo_piloto": "pombo", "gato_banco": "gato"}   # bicho do kit (kit2d/bicho.py)
EXPR = {"cetica": dict(boca="reta", sobrancelha=0.9, olhar="esq"),
        "curiosa": dict(boca="reta", sobrancelha=0.3, olhar="esq"),
        "espantada": dict(boca="o", sobrancelha=0.1, olhar="esq")}
PX, PY = 0.9, 0.58          # Pipo no canto: pes ~y 0,72 da tela, acima da faixa da legenda (0,80)
BG = f"{M16}/_arquivo.png"


def tx(i, en, pt, y=0.16, tam=230, em=0.15):
    return dict(id=i, tipo="texto", x=0.5, y=y, texto=sem_seta({"en": en, "pt": pt}), tam=tam, cor="#FFFFFF", fundo="#14141C", max_w=2900,
                acoes=[dict(em=em, faz="entra", jeito="pop")], pode_sobrepor=True)


def cartao(t, o, k):
    """objeto 2D -> elementos do kit (cartao grande, centro da tela)."""
    oid = o["id"]
    if oid in BICHOS:
        return [dict(id=f"{t['id']}_b", tipo="bicho", especie=BICHOS[oid], x=0.5, y=0.56, escala=2.2, camada="meio", acoes=[dict(em=0.2, faz="entra", jeito="pop")])]
    c = MIDIA_CARTAO[oid] if oid in MIDIA_CARTAO else OBJ[oid] if oid != "libelula_robo" else ("ROBOT DRAGONFLY", "LIBÉLULA ROBÔ", "INSECTOTHOPTER", "INSECTOTHOPTER", "#3DAA3A", "#FFF8EC")
    en1, pt1, en2, pt2, cor, ct = c
    cor, ct = REMAP.get(cor, cor), "#FFFFFF"
    en1, pt1, en2, pt2 = (x.replace("→", "to" if i % 2 == 0 else "a") for i, x in enumerate((en1, pt1, en2, pt2)))
    els = [dict(id=f"{t['id']}_c", tipo="bloco", x=0.45, y=0.47, escala=1.0, largura=2150, altura=1000, cor=cor, camada="meio", raio=60,
                acoes=[dict(em=0.1, faz="entra", jeito="pop")]),
           dict(id=f"{t['id']}_l1", tipo="texto", x=0.45, y=0.40, texto={"en": en1, "pt": pt1}, tam=250, cor=ct, fundo=False, max_w=2000, camada="topo", acoes=[dict(em=0.25, faz="entra", jeito="pop")]),
           dict(id=f"{t['id']}_l2", tipo="texto", x=0.45, y=0.56, texto={"en": en2, "pt": pt2}, tam=150, cor=ct, fundo=False, max_w=2000, camada="topo", acoes=[dict(em=0.45, faz="entra", jeito="pop")])]
    for e in els[1:]:
        e.pop("fundo", None)
    return els


def pipo(t, e, rel):
    x = EXPR[e.get("expressao", "curiosa")]
    acs = [dict(em=0.3, faz="pula", altura=0.01, som=None)] if e.get("expressao") == "espantada" else []
    return dict(id="pipo", tipo="pipo", x=PX, y=PY, escala=1.0, camada="topo", acoes=acs, **x)


def cenas_do_trecho(t, a, b):
    dur = b - a
    meds = [e for e in t["elementos"] if e["tipo"] == "midia"]
    obs = [e for e in t["elementos"] if e["tipo"] == "objeto"]
    pe = next((e for e in t["elementos"] if e["tipo"] == "personagem"), None)
    top = t["texto_tela"][0]["texto"] if t["texto_tela"] else None
    out = []
    n = max(1, len(meds))
    # colagem: 1 sub-cena por midia (>= 1,2 s cada); o objeto 2D (cartoes_recap) so' entra quando nao ha' midia
    for m_ in meds:   # midia ausente na pasta: se o trecho tem objeto 2D usa-o; senao, cartao da midia
        if not os.path.exists(f"{M16}/{m_['id']}.jpg"):
            SUBST.add(m_["id"])
    meds_ok = [m_ for m_ in meds if m_["id"] not in SUBST]
    if meds and not meds_ok:
        if not obs:
            obs = [dict(id=m_["id"]) for m_ in meds[:1]]
        meds = []
    else:
        meds = meds_ok
    n = max(1, len(meds))
    sub = [meds[i % len(meds)] for i in range(n)] if meds else [None]
    mov = (t["camera"]["de"], t["camera"]["para"])
    for i, m in enumerate(sub):
        em = a + dur * i / len(sub)
        c = {"em": round(em, 3), "trecho": t["id"], "cap": t["_cap"], "estilo": "real", "parallax": False, "nitida": True, "vinheta": 0.25}
        if m:
            c["fundo_foto"] = f"{M16}/{m['id']}.jpg"
            d, p = (m.get("movimento") or {}).get("de", mov[0]), (m.get("movimento") or {}).get("para", mov[1])
        else:
            c["fundo_foto"] = BG; d, p = mov
        flip = i % 2   # alterna o sentido do zoom/pan quando ha' varias midias no trecho
        z0, z1 = (d["zoom"], p["zoom"]) if not flip else (p["zoom"], d["zoom"])
        x0, x1 = (d["x"], p["x"]) if not flip else (p["x"], d["x"])
        y0, y1 = (d["y"], p["y"]) if not flip else (p["y"], d["y"])
        c["kb_de"] = [round(max(1.0, z0), 3), x0, y0]; c["kb_para"] = [round(max(1.0, z1 + 0.04), 3), x1, y1]
        c["zoom"] = 1.0; c["cx"] = 0.5; c["cy"] = 0.5
        els = []
        if not m:
            for o in obs:
                els += cartao(t, o, i)
        if top and i == 0:
            if not (obs and not m and OBJ.get(obs[0]["id"], ("",) * 3)[2] == top["en"].replace("→", "to")):
                els.append(tx(f"{t['id']}_t", top["en"], top["pt"]))
        if pe:
            els.append(pipo(t, pe, em))
        c["elementos"] = els
        out.append(c)
    return out


cenas = []
for t, a, b in zip(TR, starts, ends):
    cenas += cenas_do_trecho(t, a, b)
# fim: nada alem do ultimo trecho (a tela final ja e' cena); duracao total do video = timing total
cfg = {"formato": "16:9", "paleta": "noite", "whoosh_nos_cortes": False, "sombra_contato": False, "cenas": cenas,
       "capitulos": [dict(n=c["n"], titulo=c["titulo"], inicio=next(s for t, s in zip(TR, starts) if t["_cap"] == c["n"]),
                          fim=(next(s for t, s in zip(TR, starts) if t["_cap"] == c["n"] + 1) if c["n"] < len(CAPS["capitulos"]) - 1 else TOTAL))
                     for c in CAPS["capitulos"]]}
json.dump(cfg, open(f"{HERE}/cenas.json", "w"), ensure_ascii=False, indent=1)
json.dump(sorted(SUBST), open(f"{HERE}/midia_substituida.json", "w"))
print("midia substituida por cartao:", sorted(SUBST))
print(len(cenas), "cenas;", len(TR), "trechos; total", round(TOTAL, 2), "s; reancorado, 1o corte", [round(s, 2) for s in starts[:4]])

# ---- reancora a decupagem nos tempos reais e troca a midia que nao baixou por objeto 2D (cartao), para o portao do longo
caps_t = {c["n"]: c for c in cfg["capitulos"]}
for c in CAPS["capitulos"]:
    n = c["n"]; c["inicio"] = round(caps_t[n]["inicio"], 2); c["fim"] = round(caps_t[n]["fim"], 2)
    arq = f"{HERE}/{c['arquivo']}"; d = json.load(open(arq))
    for t in d["trechos"]:
        k = next(i for i, x in enumerate(TR) if x["id"] == t["id"])
        t["inicio"], t["fim"] = round(starts[k], 2), round(ends[k], 2)
        for e in t["elementos"]:
            if e["tipo"] == "midia" and e["id"] in SUBST:
                e.update(tipo="objeto", estado="CRIADO no kit 2D (cartao de texto; a midia livre nao baixou, Wikimedia 429): " + e["id"])
                for kk in ("arquivo", "licenca_id", "recorte", "movimento"):
                    e.pop(kk, None)
                e["escala"] = 0.7; e["posicao"] = {"x": 0.5, "y": 0.48}
    d["duracao_s"] = round(TOTAL, 2)
    json.dump(d, open(arq, "w"), ensure_ascii=False, indent=1)
CAPS["duracao_estimada_s"] = round(TOTAL, 2); CAPS["tempos"] = "REAIS (timing.json EN, 15/12)"
json.dump(CAPS, open(f"{HERE}/capitulos.json", "w"), ensure_ascii=False, indent=1)
