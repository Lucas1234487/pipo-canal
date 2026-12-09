"""MOLDE do pilar C (conhecimento) do PipoPop: um LUGAR só do começo ao fim, câmera por cena, 3 PLANOS, chão em perspectiva e sombra de contato prontos.
Extraído do gen_cenas.py do ep020 (2026-11-30_C, quarto à noite) usado no ep022 (2026-12-01_C, sala de vó) e no ep025 (2026-12-02_C, festa de firma: 3º lugar, `festa_firma`). Troca de lugar = trocar o nome em LUGARES.

Os 3 planos de cada cena (a ordem de desenho do motor é fundo -> personagem -> frente do cenário -> primeiro plano):
  fundo        coisas da parede/chão do lugar (estante, armário, relógio, cama...): camada "meio", atrás de quem atua.
  personagem   humano/pipo/bicho com os PÉS no chão (sombra de contato automática no render).
  frente       primeiro plano que TAPA: o cenário já traz a sua (mesa de centro, escrivaninha, camada de frente) e aqui entram os objetos em cima dela
               (camada "topo", apoiados na superfície `sobre`).
Coordenadas de TELA (0 a 1) em tudo: o molde converte para o mundo pela câmera da cena. y é sempre o APOIO (pés/base) do objeto, nunca o centro.
Uso:
    from moldes.C import Molde
    m = Molde("sala_vo", TM)                              # TM = timing.json do tts
    c = m.cam(1.3, 0.55, 0.5)
    m.cena(0, c, liga="Sua vó é a única...", fundo=[m.obj(c, "est", "estante", 0.4, 0.69, 1.0)],
           personagem=[m.pipo(c, 0.7, 0.60, 0.5)], frente=[m.obj(c, "bolo", "bolo", 0.5, 0.88, 1.0, sobre="mesa")],
           textos=[m.texto(c, "t1", "SÓ ELA NÃO SENTE", 0.5, 0.15, 0.0)])
    cfg = m.monta(sfx=[...], musica="misterio", silencios=[...]); m.salva(cfg, WORK)
    m.valida()   # levanta SystemExit com a lista de problemas (flutuando, texto na legenda, plano faltando, lugar/liga_com vazios)
"""
import json, math, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "kit"))
import legenda as LEG  # noqa: E402  posição da legenda por trecho (07/12)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import formato as FM  # noqa: E402  formato 9:16 (padrão) ou 16:9 (09/12)

H = 1920.0
W = 1080.0
# Faixa da legenda: desde 07/12 a posição vem POR TRECHO do decupagem.json (kit/legenda.py). FAIXA_LEGENDA é só a do PADRÃO
# ("baixo", y 0,76), para quem não tem decupagem; as checagens usam Molde.faixas_legenda(i), a faixa REAL de cada cena.
FAIXA_LEGENDA = LEG.faixa(LEG.Y_PADRAO) if FM.FORMATO == "9:16" else (FM.ZONA["legenda"]["y0"], FM.ZONA["legenda"]["y1"])          # y de tela onde não pode haver texto nem rosto
MARGEM_TETO = 0.06                    # nada pendurado acima disso (nem no teto)

# ---------------------------------------------------------------- lugares prontos
LUGARES = {
    "quarto_noite": dict(
        cenario="quarto", luz="noite", paleta="noite", extras=dict(quarto_v2=True, hora_despertador="2:47"), chao_y=1380,
        descricao="quarto à noite (cama, abajur, janela com lua, criado-mudo com despertador, vaso com flor no parapeito)",
        superficies={"cama": 1090, "criado": 1080, "parapeito": 616}),
    "sala_vo": dict(
        cenario="sala_vo", luz="dia", paleta="mostarda", extras={}, chao_y=1330,
        descricao="sala de vó (porta aberta, estante de livros velhos, armário, relógio de parede, poltrona, tapete e mesa de centro com toalhinha de crochê)",
        superficies={"mesa": 1706, "colo": 1260, "poltrona": 1172, "armario": 0, "balao": 0, "tapete": 1560}),
    "cozinha_maquete": dict(
        cenario="cozinha", luz="noite", paleta="mostarda", extras={}, chao_y=1500,
        descricao="cozinha de casa à noite em dezembro em maquete (porta da sala com a luz azul da TV, bancada, geladeira, piso de ladrilho)",
        superficies={"bancada": 788, "balanca": 1474, "banco": 0}),
    "festa_firma": dict(
        cenario="festa_firma", luz="noite", paleta="uva", extras={}, chao_y=1420,
        descricao="confraternização de firma à noite (bandeirinhas, balões, globo de luz, caixa de som, mesa do bufê com toalha em primeiro plano com salgadinhos, refri e amigo secreto)",
        superficies={"mesa": 1706, "balcao": 1706, "balao": 0, "caixa": 0}),
}


def _bases():
    """y local do apoio de cada tipo (o mesmo que o render usa para a sombra de contato)."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import render2d
    b = {k: v[0] for k, v in render2d.BASE_SOMBRA.items()}
    b.update({"humano": 338, "pipo": 285, "bicho": 205})
    return b


class Cam:
    """Câmera da cena: converte tela -> mundo e devolve zoom/cx/cy para o cenas.json."""
    def __init__(self, z=1.0, cx=0.5, cy=0.5):
        self.z, self.cx, self.cy = z, cx, cy

    def mundo(self, sx, sy):
        return round(self.cx + (sx - 0.5) / self.z, 4), round(self.cy + (sy - 0.5) / self.z, 4)

    def d(self):
        return dict(zoom=self.z, cx=self.cx, cy=self.cy, deriva=0.0)



# ---------------- SOBREPOSIÇÃO (H de 02/12: o bebê saiu grudado na cara da mãe e ninguém viu antes de ir ao ar)
SOBRE_ROSTO_MAX = 0.25     # fração da área do rosto que outro elemento em primeiro plano pode cobrir antes de virar erro


def caixa_rosto(sx, cy, s):
    """Caixa do rosto (x0, y0, x1, y1) em fração da tela: centro (sx, cy), escala de tela s. Medida no humano2: ~190 px de largura e ~196 de altura com escala 1."""
    return (sx - 95 * s / W, cy - 98 * s / H, sx + 95 * s / W, cy + 98 * s / H)


def caixa_corpo(m):
    """Caixa aproximada (fração da tela) de quem pode cobrir um rosto: humano, Pipo e bicho. Outros objetos: None (tamanho desconhecido)."""
    if m.get("sx") is None or not m.get("ss"):
        return None
    sx, sy, s = m["sx"], m["sy"], m["ss"]
    if m["tipo"] == "humano":
        return (sx - 100 * s / W, sy - 672 * s / H, sx + 100 * s / W, sy)
    if m["tipo"] == "pipo":
        hw = (0.27 if m.get("larga") else 0.16) * s * 1.15
        return (sx - hw, sy - 0.34 * s, sx + hw, sy)
    if m["tipo"] == "bicho":
        return (sx - 245 * s / W, sy - 358 * s / H, sx + 245 * s / W, sy)
    return None


def _inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0.0, w) * max(0.0, h)


def erros_sobreposicao(i, ms, elementos):
    """Em cada cena: o elemento desenhado POR CIMA que cobre mais de SOBRE_ROSTO_MAX do rosto de um humano é erro.
    Quem fica por cima: camada 'topo' depois de 'meio'; na mesma camada, o que vem depois na lista da cena. Exceção declarada: permite_sobre_rosto=True."""
    ordem = {}
    for k, e in enumerate(elementos):
        ordem[e.get("id")] = (1 if e.get("camada", "meio" if e.get("tipo") in ("pipo", "humano", "bicho", "porta") else "topo") == "topo" else 0, k)
    erros = []
    for b in ms:
        cb = b.get("caixa_rosto")
        if b["tipo"] != "humano" or not cb:
            continue
        area = (cb[2] - cb[0]) * (cb[3] - cb[1])
        for a in ms:
            if a is b or a.get("permite_sobre_rosto") or a.get("plano") == "texto" or a["id"] == b["id"]:
                continue
            ca = caixa_corpo(a)
            if ca is None or ordem.get(a["id"], (0, 0)) < ordem.get(b["id"], (0, 0)):
                continue                  # fica atrás de quem tem o rosto: não cobre
            frac = _inter(ca, cb) / area
            if frac > SOBRE_ROSTO_MAX:
                erros.append(f"cena {i} '{a['id']}' cobre o rosto de '{b['id']}' ({frac:.0%} do rosto; limite {SOBRE_ROSTO_MAX:.0%}): afaste os dois ou declare permite_sobre_rosto=True se for abraço de propósito")
    return erros


def erros_rosto_pixel(cenas, TM, paleta=None, sombra=True, ja_acusados=(), estilo=None):
    """Checagem por PIXEL (render2d.Filme.rosto_coberto): qualquer coisa desenhada depois de um personagem (objeto, móvel, balão, texto, outro personagem ou o
    primeiro plano do cenário) que cubra 30% ou mais da elipse do rosto dele, em 3 quadros por cena (de 15% a 30% só imprime aviso). Não depende de caixa declarada nem de tipo conhecido.
    Exceção: permite_sobre_rosto=True no que cobre ou em quem é coberto. `ja_acusados`: erros que já saíram da checagem por caixa (não repete o par)."""
    try:
        import copy, render2d
    except Exception as e:                       # sem cairo/numpy: avisa alto, não passa em silêncio
        return [f"checagem de rosto coberto por pixel NÃO rodou ({type(e).__name__}: {e}); rode onde o render2d funciona"]
    cfg = dict(paleta=paleta, cenas=copy.deepcopy(cenas), sombra_contato=sombra)
    if estilo:
        cfg["estilo"] = estilo      # com estilo ligado o primeiro plano do cenário não é desenhado (06/12)
    for c in cfg["cenas"]:
        c.setdefault("paleta", paleta)
    filme = render2d.Filme(None, cfg=cfg, timing=TM)
    erros = []
    for r in filme.rosto_coberto():
        if any(f"'{r['cobre']}' cobre o rosto de '{r['rosto']}'" in e for e in ja_acusados):
            continue
        dica = ("ou declare permite_sobre_rosto=True se for abraço de propósito" if not r["cobre"].startswith("cenário") else
                f"ou, se for de propósito, ponha 'permite_sobre_rosto': ['{r['rosto']}'] na cena; senão tire o personagem de trás do primeiro plano do cenário")
        msg = f"cena {r['cena']}: '{r['cobre']}' cobre {r['frac']:.0%} do rosto de '{r['rosto']}' (t={r['t']}s; limite {render2d.LIMITE_ROSTO_ERRO:.0%}): afaste, ponha atrás {dica}"
        if r["frac"] >= render2d.LIMITE_ROSTO_ERRO:
            erros.append(msg)
        else:                                    # 15-30%: aviso, não trava a produção
            print(f"AVISO rosto: {msg}")
    return erros


class Molde:
    def __init__(self, lugar, timing):
        if lugar not in LUGARES:
            raise SystemExit(f"lugar '{lugar}' não existe no molde C. Lugares: {', '.join(LUGARES)}")
        self.lugar = lugar; self.L = LUGARES[lugar]; self.TM = timing
        self.cenas = []; self.meta = []; self.BASE = _bases()
        self._cena = None; self._sombra_global = True

    # ---------------- legenda (07/12): a faixa REAL da cena, pela decupagem do vídeo
    def usa_decupagem(self, decup):
        """decup = dict ou caminho (WORK ou decupagem.json). Sem chamar: valida() procura WORK/decupagem.json sozinho (kit/legenda.carrega_auto)."""
        self.decupagem = decup if isinstance(decup, dict) or decup is None else LEG.carrega(decup)
        return self

    def faixas_legenda(self, i):
        """Faixas (y0, y1) da tela que a legenda ocupa durante a cena i (do 'em' dela ao 'em' da próxima)."""
        if not hasattr(self, "decupagem"):
            self.decupagem = LEG.carrega_auto()
        t0 = float(self.cenas[i].get("em", 0) or 0) if i < len(self.cenas) else 0.0
        t1 = float(self.cenas[i + 1].get("em", t0 + 0.1)) if i + 1 < len(self.cenas) else t0 + 60.0
        return LEG.faixas_no_intervalo(self.decupagem, t0, max(t1, t0 + 0.01))

    # ---------------- tempo (palavras do timing.json)
    def tw(self, linha, palavra, n=1):
        k = 0
        for w, s, d in self.TM["lines"][linha]["words"]:
            if w.strip(".,:;!?").lower() == palavra.lower():
                k += 1
                if k == n:
                    return round(s, 2)
        raise SystemExit(f"palavra {palavra} (linha {linha}) não achada")

    def lin(self, i):
        return round(self.TM["lines"][i]["start"], 2)

    def lfim(self, i):
        l = self.TM["lines"][i]
        return round(l["start"] + l["dur"], 2)

    def cam(self, z=1.0, cx=0.5, cy=0.5):
        return Cam(z, cx, cy)

    # ---------------- elementos (tudo em coordenadas de TELA)
    def _reg(self, el, **info):
        self.meta.append(dict(info, id=el["id"], tipo=el["tipo"], cena=len(self.cenas)))
        return el

    def texto(self, cam, id, s, sx, sy, em, tam=66, cor="#FFD23F", sai=None, som="pop2", jeito="pop", extra=None, dur=None):
        x, y = cam.mundo(sx, sy)
        a = dict(em=em, faz="entra", jeito=jeito)
        if som:
            a["som"] = som
        if dur:
            a["dur"] = dur
        acoes = [a] + ([dict(em=sai, faz="sai", jeito="pop")] if sai else [])
        d = dict(id=id, tipo="texto", x=x, y=y, texto=s, tam=round(tam / cam.z), cor=cor, acoes=acoes, pode_sobrepor=True)
        if extra:
            d.update(extra)
        return self._reg(d, plano="texto", sx=sx, sy=sy, tam=tam, nchar=max(map(len, s.values())) if isinstance(s, dict) else len(s))   # {en, pt}: mede a mais longa (07/12)

    def obj(self, cam, id, tipo, sx, sy, s, acoes=None, plano="fundo", sobre=None, parede=False, **kw):
        """Objeto desenhado. (sx, sy) = onde o APOIO (base) toca: chão, `sobre` uma superfície do lugar (mesa, cama...) ou, com `parede=True`, o CENTRO de algo pendurado
        na parede (relógio, quadro). plano: fundo (atrás de quem atua) ou frente (primeiro plano, por cima da frente do cenário)."""
        perm = kw.pop("permite_sobre_rosto", False)
        x, yb = cam.mundo(sx, sy)
        e = round(s / cam.z, 4)
        if parede:
            y = yb
        else:
            if tipo not in self.BASE:
                raise SystemExit(f"tipo '{tipo}' sem base de apoio registrada (BASE_SOMBRA): use parede=True ou registre a base em render2d")
            y = round(yb - self.BASE[tipo] * e / H, 4)
        d = dict(id=id, tipo=tipo, x=x, y=y, escala=e, camada="meio" if plano == "fundo" else "topo", acoes=acoes or [])
        d.update(kw)
        if perm:
            d["permite_sobre_rosto"] = True
        return self._reg(d, plano=plano, sx=sx, sy=sy, ss=s, sobre=sobre, parede=parede, wy=yb * H, base=not parede, permite_sobre_rosto=perm)

    def pipo(self, cam, sx, sy_pes, s, acoes=None, forma=None, olhar="esq", sobre=None, camada="topo", **kw):
        """Pipo com os PÉS em (sx, sy_pes) da tela. `forma: "pipoca"` depois do estouro."""
        perm = kw.pop("permite_sobre_rosto", False)
        x, yb = cam.mundo(sx, sy_pes)
        e = round(s / cam.z, 4)
        y = round(yb - (200 if forma else 285) * e / H, 4)
        d = dict(id="pipo", tipo="pipo", x=x, y=y, escala=e, olhar=olhar, camada=camada, acoes=acoes or [])
        if forma:
            d["forma"] = forma
        d.update(kw)
        if perm:
            d["permite_sobre_rosto"] = True
        return self._reg(d, plano="personagem", sx=sx, sy=sy_pes, ss=s, sobre=sobre, wy=yb * H, base=True, permite_sobre_rosto=perm)

    def humano(self, cam, id, sx, sy_pes, s, acoes=None, sobre=None, **kw):
        """Humano de pé com os pés em (sx, sy_pes). Para sentado numa âncora do lugar use `ancorado`.
        `permite_sobre_rosto=True` declara que este personagem cobre o rosto de outro DE PROPÓSITO (abraço, beijo): dispensa a checagem de sobreposição do valida()."""
        perm = kw.pop("permite_sobre_rosto", False)
        x, yb = cam.mundo(sx, sy_pes)
        e = round(s / cam.z, 4)
        d = dict(id=id, tipo="humano", x=x, y=round(yb - 338 * e / H, 4), escala=e, camada="meio", acoes=acoes or [])
        d.update(kw)
        if perm:
            d["permite_sobre_rosto"] = True
        de_pe = d.get("pose", "em_pe") in ("em_pe", "mao_na_cintura", "bracos_cruzados", "acenando", "apontando", "comemorando", "muque", "maos_na_cabeca", "maos_nas_orelhas")
        return self._reg(d, plano="personagem", sx=sx, sy=sy_pes, ss=s, sobre=sobre, wy=yb * H, base=True, rosto=(sy_pes, s), permite_sobre_rosto=perm,
                         caixa_rosto=caixa_rosto(sx, sy_pes - 574 * s / H, s) if de_pe else None)

    def ancorado(self, cam, id, tipo, ancora, s=None, acoes=None, **kw):
        """Personagem sentado/apoiado numa âncora do cenário (poltrona, porta, cadeira...): o motor resolve x, y; `s` = escala NA TELA."""
        d = dict(id=id, tipo=tipo, ancora=ancora, camada="meio", acoes=acoes or [])
        if s:
            d["escala"] = round(s / cam.z, 4)
        d.update(kw)
        return self._reg(d, plano="personagem", ancorado=True)

    # ---------------- cena
    def cena(self, em, cam, liga, fundo=(), personagem=(), frente=(), textos=(), lugar=None, acoes=None, paleta=None, **kw):
        """Uma cena do lugar do molde: câmera + 3 planos + textos. `liga` = a frase/elemento da fala que a cena mostra."""
        d = dict(em=em, cenario=self.L["cenario"], luz=self.L["luz"], paleta=paleta or self.L["paleta"], lugar=lugar or (self.L["descricao"]), liga_com=liga)
        d.update(self.L["extras"]); d.update(cam.d())
        d["elementos"] = list(fundo) + list(personagem) + list(frente) + list(textos)
        if acoes:
            d["acoes"] = acoes
        d.update(kw)
        self.cenas.append(d)
        return d

    def monta(self, sfx=(), musica="misterio", silencios=(), musica_inicio=0, whoosh_nos_cortes=False, volume_whoosh=0.12, cauda=0.08, **kw):
        cfg = dict(paleta=self.L["paleta"], musica=musica, musica_inicio=musica_inicio, whoosh_nos_cortes=whoosh_nos_cortes, volume_whoosh=volume_whoosh,
                   cauda=cauda, silencios=[list(s) for s in silencios], sombra_contato=True, cenas=self.cenas, sfx=[list(s) for s in sfx])
        cfg.update(kw)
        self._sombra_global = cfg.get("sombra_contato", True) is not False
        self.estilo = cfg.get("estilo")
        return cfg

    def salva(self, cfg, work):
        json.dump(cfg, open(os.path.join(work, "cenas.json"), "w"), ensure_ascii=False, indent=1)

    # ---------------- validação (as regras visuais do docs/sistema/08 §2, antes do render)
    def valida(self, aviso=False):
        erros = []
        chao = self.L["chao_y"]; sup = self.L["superficies"]
        por_cena = {}
        for m in self.meta:
            por_cena.setdefault(m["cena"], []).append(m)
        # ABERTURA A2 (02/12, E3): o quadro 0 tem uma pessoa com rosto (os shorts que mais seguraram abriam assim). Ver kit/gancho.py.
        if self.cenas and not [m for m in por_cena.get(0, []) if m["tipo"] == "humano" or (m.get("ancorado") and m["tipo"] not in ("pipo", "texto"))]:
            erros.append("cena 0: sem pessoa (ABERTURA A2: humano com rosto e emoção no 1º quadro; ver kit/gancho.py)")
        for i, c in enumerate(self.cenas):
            if not c.get("lugar") or not c.get("liga_com"):
                erros.append(f"cena {i}: falta lugar/liga_com")
            ms = por_cena.get(i, [])
            fx = self.faixas_legenda(i)
            fxt = " / ".join(f"{a:.2f}-{b:.2f}" for a, b in fx)
            planos = {m.get("plano") for m in ms}
            if "personagem" not in planos:
                erros.append(f"cena {i} ({c['liga_com'][:30]}): sem personagem")
            if not (c.get("frente", True) is not False) and "frente" not in planos:
                erros.append(f"cena {i}: sem primeiro plano")
            for m in ms:
                tag = f"cena {i} '{m['id']}'"
                if m.get("plano") == "texto":
                    y = m["sy"]
                    if LEG.na_faixa(y, y, fx):
                        erros.append(f"{tag}: texto na faixa da legenda (y {y}; legenda em {fxt}): mova o texto ou a legenda do trecho")
                    continue
                if m.get("ancorado"):
                    continue
                if m.get("parede"):
                    if m["wy"] / H < MARGEM_TETO:
                        erros.append(f"{tag}: pendurado perto do teto (y {m['wy'] / H:.2f})")
                    continue
                if m.get("base") and not m.get("sobre"):
                    if m["wy"] < chao - 6:
                        erros.append(f"{tag} ({m['tipo']}) flutua: base em y {m['wy']:.0f} acima do chão ({chao}); declare sobre=<superfície> ou parede=True")
                elif m.get("sobre"):
                    if m["sobre"] not in sup:
                        erros.append(f"{tag}: superfície '{m['sobre']}' não existe em {self.lugar} ({', '.join(sup)})")
                    elif sup[m["sobre"]] and abs(m["wy"] - sup[m["sobre"]]) > 140:
                        erros.append(f"{tag} fora da superfície '{m['sobre']}' (base {m['wy']:.0f}, superfície ~{sup[m['sobre']]})")
                if m.get("rosto") and m["tipo"] == "humano" and m["rosto"][1]:
                    s_ = m["rosto"][1]
                    base = m["sy"] * H; f0 = base - (338 + 334) * s_; f1 = base - (338 + 138) * s_
                    if LEG.na_faixa(f0 / H, f1 / H, fx):
                        erros.append(f"{tag}: rosto na faixa da legenda ({fxt}): mude a legenda do trecho (decupagem) ou o enquadramento")
                if m["tipo"] == "pipo" and m.get("ss"):   # o qa_check reprova >35% do corpo
                    cb = caixa_corpo(m)
                    corpo, rosto = LEG.cobre(cb, fx), LEG.cobre(cb, fx, 0.55)
                    if corpo > 0.35 or rosto > 0.25:
                        erros.append(f"{tag}: legenda ({fxt}) cobre a Pipo (corpo {corpo:.0%}, rosto {rosto:.0%}): mude a legenda do trecho ou a Pipo de altura")
        for i, c in enumerate(self.cenas):
            erros += erros_sobreposicao(i, por_cena.get(i, []), c["elementos"])
        erros += erros_rosto_pixel(self.cenas, self.TM, self.L["paleta"], self._sombra_global, erros, getattr(self, 'estilo', None))     # por pixel (02/12): cadeira/carteira na frente do rosto
        # achado REPETIDO do QA (ep023 M e C de 01/12): Pipo pairando, sem apoio nem sombra de contato. Vale para C e M.
        for i, c in enumerate(self.cenas):
            for el in c["elementos"]:
                if el.get("tipo") != "pipo" or el.get("flutua"):
                    continue          # "flutua": "motivo" declara que ela paira de propósito
                mp = next((m for m in por_cena.get(i, []) if m["id"] == el["id"] and m["tipo"] == "pipo"), None)
                if mp is None or not mp.get("base") or not (mp.get("sobre") or mp["wy"] >= chao - 6):
                    erros.append(f"cena {i}: Pipo sem apoio (sobre=<superfície> ou pés no chão {chao}) nem 'flutua' declarado: parece pairar")
                elif el.get("sombra") is False or not self._sombra_global:
                    erros.append(f"cena {i}: Pipo sem sombra de contato (sombra=False / sombra_contato=False) e sem 'flutua' declarado: parece pairar")
        # achados repetidos do QA (ep022): texto por cima de objeto de parede (relógio) e bicho/objeto cortado na borda da tela
        for i, ms in por_cena.items():
            for r_ in [m for m in ms if m["tipo"] == "relogio_parede" and m.get("sx") is not None]:
                rx, ry = 96 * r_["ss"] / W, 175 * r_["ss"] / H
                for tx in [m for m in ms if m.get("plano") == "texto" and m.get("sx") is not None]:
                    hx, hy = tx["nchar"] * tx["tam"] * 0.30 / W, tx["tam"] * 0.6 / H
                    if abs(tx["sx"] - r_["sx"]) < rx + hx and abs(tx["sy"] - r_["sy"]) < ry + hy:
                        erros.append(f"cena {i}: texto '{tx['id']}' cobre o relógio de parede (mova um dos dois)")
            for m in ms:
                if m["tipo"] == "bicho" and m.get("sx") is not None and not (0.06 <= m["sx"] <= 0.94):
                    erros.append(f"cena {i} '{m['id']}': bicho cortado na borda da tela (sx {m['sx']:.2f})")
        if erros and not aviso:
            raise SystemExit("MOLDE C reprovou:\n - " + "\n - ".join(erros))
        return erros
