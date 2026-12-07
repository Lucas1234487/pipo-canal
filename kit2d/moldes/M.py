"""MOLDE do pilar M (assunto do momento): especialização do molde C para a COZINHA DE ADULTO à noite (ep023, 2026-12-01_M, golpe da voz clonada).
Mesma ideia do C (um lugar só do começo ao fim, câmera por cena, 3 planos, sombra de contato, `valida()`), com o que o M pede em cima:
  * mãe EM PÉ atrás do balcão em PLANO MÉDIO (cintura pra cima, ~50-60% da altura da tela); o balcão é o primeiro plano e só cobre até o quadril;
  * câmera calculada pelo balcão (`cam_balcao`): o tampo cai em y 0,64 da tela, o rosto da mãe fica acima da faixa da legenda (0,60 a 0,72) e a Pipo
    fica no PISO, na frente do armário do balcão (terço de baixo ocupado; o rosto dela cai abaixo da faixa; em cima do balcão cairia dentro dela);
  * celular com TELA desenhada (chamada, story, mensagens, agenda, filha, grupo), escala coerente com a cabeça da mãe;
  * dado GRANDE (`dado(...)`: número enorme + rótulo + fonte) e contador regressivo visível.
Uso:
    from moldes.M import MoldeM
    m = MoldeM(TM); c = m.cam_balcao(1.7, 0.5)
    m.cena(0, c, "frase da fala", fundo=[...], personagem=[m.mae(c, 470, 1.2, "surpreso", segura=True)], frente=[m.O(c, "cel", "celular_pe", 800, 1100, 1.4, sobre="balcao")], textos=[...])
    m.valida()   # SystemExit com: elemento cobrindo o rosto (>25%; permite_sobre_rosto=True se for abraço), mãe pequena, dado pequeno, flutuando, texto na legenda, celular fora de escala, terço de baixo vazio, lugar/liga_com
Teste: python3 kit2d/testes/molde_M/teste_molde.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from moldes import C as _C
from moldes.C import Molde, H, W, FAIXA_LEGENDA

PX, PY = 1080.0, 1920.0
BALCAO_TOPO = 1100          # y de mundo (px) do tampo do balcão
PISO_MAE = 1390             # y de mundo onde a mãe pisa (atrás do balcão)
PISO_FRENTE = 1478          # y de mundo onde a Pipo pisa (chão na frente do armário do balcão)
MAE_MIN = 1.8               # escala mínima da mãe NA TELA (zoom x escala): abaixo disso é "figura pequena atrás de móvel"
DADO_MIN_SOFA = 100         # na sala o dado tem mais caracteres ("30 ANOS E MEIO"): 100 px ainda é grande e cabe na largura
DADO_MIN = 120              # tamanho mínimo (px) do texto do dado grande

_C.LUGARES["cozinha_noite"] = dict(
    cenario="cozinha", luz="noite", paleta="noite", extras={}, chao_y=1430,
    descricao="cozinha de adulto à noite (geladeira com ímãs, azulejo, janela com cortininha, relógio, balcão em primeiro plano até o quadril, fruteira e panela)",
    superficies={"balcao": BALCAO_TOPO, "piso_atras": PISO_MAE, "piso_frente": PISO_FRENTE, "geladeira": 0})


_C.LUGARES["sala_sofa"] = dict(
    cenario="sala_sofa", luz="dia", paleta="noite", extras={}, chao_y=1250,
    descricao="sala de apartamento à noite (sofá verde-água com braços e almofadas, TV na parede com brilho azul, prateleira de discos e caixinha de som, janela com o prédio em frente, abajur, tapete e mesa de centro em primeiro plano)",
    superficies={"braco_esq": 1165, "braco_dir": 1165, "assento": 1285, "almofada": 1240, "mesa": 1715, "piso": 1530, "tapete": 1600})

# ---- lugar sala_sofa (ep026): geometria do sofá em px de mundo (a mesma de kit2d/sala_sofa.py)
SOFA_ASSENTO = 1285         # topo das almofadas do assento (o quadril de quem senta)
SOFA_BRACO = 1165           # topo do braço do sofá (onde a Pipo se apoia)
MESA_Y = 1715               # superfície da mesa de centro
PIPO_FACE_MAX = 0.74        # na sala: com os pés (base) acima disso o rosto da Pipo fica ACIMA da faixa da legenda (0,60); abaixo de 0,90 e acima de 0,74 ele cai na faixa
SOFA_APOIOS = ("braco_esq", "braco_dir", "almofada", "assento", "mesa")
HOMEM_MUNDO = (0.9, 1.15)   # escala de mundo de um adulto (175 cm = 672 px = escala 1,0, a mesma da porta de apartamento no molde H); criança abaixo
CRIANCA_MUNDO = (0.5, 0.8)



def _tx(v):
    """Texto de tela que pode vir por idioma ({"en", "pt"}, 07/12): o PT (mais longo, e o das regras antigas) para as checagens."""
    return (v.get("pt") or v.get("en") or "") if isinstance(v, dict) else (v or "")

class MoldeM(Molde):
    def __init__(self, timing, lugar="cozinha_noite"):
        super().__init__(lugar, timing)

    def texto(self, *a, volume=0.3, **kw):
        """Texto do molde C com o pop de entrada ABAIXO da voz (volume 0,3 por padrão; a voz é a dominante)."""
        el = super().texto(*a, **kw)
        if el["acoes"][0].get("som"):
            el["acoes"][0]["volume"] = volume
        return el

    # ---------------- câmera e conversões (mundo em px de 1080x1920)
    def cam_balcao(self, z=1.6, cx=0.5, topo=0.64):
        """Câmera que deixa o tampo do balcão em y `topo` da tela (0,64: cabeça da mãe acima da faixa da legenda e o piso da Pipo ainda no quadro)."""
        return self.cam(z, cx, round(BALCAO_TOPO / PY - (topo - 0.5) / z, 4))

    def at(self, c, wx, wy):
        return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z

    def O(self, c, id, tipo, wx, wy, s=1.0, **kw):
        """Objeto com o APOIO em (wx, wy) em px de MUNDO (ou o centro, com parede=True); s = escala de mundo."""
        sx, sy = self.at(c, wx, wy)
        return self.obj(c, id, tipo, sx, sy, s * c.z, **kw)

    def T(self, c, id, s, sx, sy, em, **kw):
        return self.texto(c, id, s, sx, sy, em, **kw)

    def dado(self, c, id, numero, rotulo, fonte, em, sy=0.13, tam=170):
        """Dado grande no terço de cima: número enorme + rótulo embaixo + fonte pequena. Devolve a lista de textos."""
        return [self.texto(c, id + "n", numero, 0.5, sy, em, tam=tam, cor="#FFD23F", som="pop2"),
                self.texto(c, id + "r", rotulo, 0.5, sy + 0.085, em + 0.12, tam=72, cor="#FFFFFF", som="pop"),
                self.texto(c, id + "f", fonte, 0.5, sy + 0.14, em + 0.3, tam=42, cor="#C9D2FF", som=None)]

    def mae(self, c, wx, s_mundo=1.2, expr="neutro", acoes=None, segura=True, tela="chamada", **kw):
        """Mãe em pé atrás do balcão (pés no piso, y 1390), 40 e poucos. `segura` pega o celular na mão com a `tela` desenhada."""
        d = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media", roupa="#8E4FD6", expressao=expr)
        if segura:
            d.update(segura="celular", olhar="celular", tela=tela)
        d.update(kw)
        sx, sy = self.at(c, wx, PISO_MAE)
        return self.humano(c, "mae", sx, sy, s_mundo * c.z, acoes=acoes or [], sobre="piso_atras", **d)

    def pipo_piso(self, c, wx, s=0.5, acoes=None, forma=None, olhar="esq", **kw):
        """Pipo em pé no piso, na frente do armário do balcão (pés em y 1478, com sombra de contato): o rosto dela fica fora da faixa da legenda."""
        sx, sy = self.at(c, wx, PISO_FRENTE)
        return self.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso_frente", sombra_larg=1.4, **kw)

    # ---------------- lugar sala_sofa (ep026): sofá, braço, almofada e mesa de centro
    def cam_sala(self, z=1.4, cx=0.5, cy=0.60):
        """Câmera da sala: z 1,4 e cy 0,60 deixam o rosto de quem senta em y ~0,27, o assento em ~0,60 e a mesa de centro em 0,85 a 1,0 (terço de baixo ocupado)."""
        return self.cam(z, cx, cy)

    def homem(self, c, wx, s_mundo=1.0, expr="neutro", acoes=None, id="homem", **kw):
        """Adulto SENTADO no sofá (quadril no assento, pés no chão na frente, a mesa de centro tapa a canela). Escala de mundo 1,0 = 175 cm."""
        d = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#E0653A", calca="#2B3A67", sapato="#F2F2F2", expressao=expr)
        d.update(kw)
        feet = SOFA_ASSENTO + 198 * s_mundo
        sx, sy = self.at(c, wx, feet)
        el = self.humano(c, id, sx, sy, s_mundo * c.z, acoes=acoes or [], sobre="piso", pose="sentado", assento=False, **d)
        self.meta[-1].update(rosto=None, quem="adulto", s_mundo=s_mundo, face_wy=feet - 338 * s_mundo - 170 * s_mundo, caixa_rosto=_C.caixa_rosto(sx, self.at(c, 0, feet - 338 * s_mundo - 170 * s_mundo)[1], s_mundo * c.z))
        return el

    def crianca(self, c, wx, wy=1500, s_mundo=0.6, expr="feliz", acoes=None, id="crianca", sentada=False, **kw):
        """Criança: em pé no tapete (pés em wy) ou, com `sentada=True`, SENTADA no sofá ao lado do adulto (rosto fora da faixa da legenda; em pé no tapete o rosto cai nela)."""
        d = dict(idade="crianca", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#8E4FD6", calca="#2B3A67", sapato="#E8452C", expressao=expr)
        d.update(kw)
        if sentada:
            feet = SOFA_ASSENTO + 198 * s_mundo
            sx, sy = self.at(c, wx, feet)
            el = self.humano(c, id, sx, sy, s_mundo * c.z, acoes=acoes or [], sobre="piso", pose="sentado", assento=False, **d)
            self.meta[-1].update(rosto=None, quem="crianca", s_mundo=s_mundo, face_wy=feet - 338 * s_mundo - 170 * s_mundo, caixa_rosto=_C.caixa_rosto(sx, self.at(c, 0, feet - 338 * s_mundo - 170 * s_mundo)[1], s_mundo * c.z))
            return el
        sx, sy = self.at(c, wx, wy)
        el = self.humano(c, id, sx, sy, s_mundo * c.z, acoes=acoes or [], sobre="tapete", **d)
        self.meta[-1].update(rosto=None, quem="crianca", s_mundo=s_mundo, face_wy=wy - 338 * s_mundo - 130 * s_mundo, caixa_rosto=_C.caixa_rosto(sx, self.at(c, 0, wy - 338 * s_mundo - 130 * s_mundo)[1], s_mundo * c.z))
        return el

    def pipo_sofa(self, c, wx, wy=SOFA_BRACO - 8, s=0.5, sobre="braco_dir", acoes=None, forma=None, olhar="esq", sombra_larg=1.9, **kw):
        """Pipo APOIADA no sofá (braço ou almofada), base em (wx, wy) de mundo, sombra de contato grande (sombra_larg 1,9)."""
        sx, sy = self.at(c, wx, wy)
        return self.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, sombra_larg=sombra_larg, **kw)

    # ---------------- validação (C + regras do Lucas de 30/11 para o M)
    def valida(self, aviso=False):
        if self.lugar == "sala_sofa":
            return self._valida_sofa(aviso)
        erros = []
        try:
            super().valida(aviso=False)
        except SystemExit as e:
            erros += [x.strip(" -") for x in str(e).split("\n")[1:] if x.strip()]
        por_cena = {}
        for m in self.meta:
            por_cena.setdefault(m["cena"], []).append(m)
        for i, cn in enumerate(self.cenas):
            ms = por_cena.get(i, [])
            z = cn.get("zoom", 1.0)
            topo = 0.5 + (BALCAO_TOPO / PY - cn.get("cy", 0.5)) * z
            if not 0.56 <= topo <= 0.86:
                erros.append(f"cena {i}: tampo do balcão em y {topo:.2f} da tela (esperado 0,56 a 0,86: balcão em primeiro plano, terço de baixo ocupado; use cam_balcao)")
            for m in ms:
                if m["id"] == "mae" and m["tipo"] == "humano" and m.get("rosto") and m["rosto"][1] < MAE_MIN:
                    erros.append(f"cena {i}: mãe pequena na tela (escala {m['rosto'][1]:.2f} < {MAE_MIN}): plano médio, não figura pequena atrás do balcão")
            em_cima = [m for m in ms if m.get("plano") != "texto" and not m.get("parede") and m.get("sy") is not None and m["sy"] >= 0.60]
            if not em_cima:
                erros.append(f"cena {i}: nada ocupa o terço de baixo (objeto ou personagem com apoio abaixo de y 0,60)")
            for m in ms:
                if m["tipo"] == "pipo" and m.get("sy") is not None and m["sy"] < 0.90:
                    erros.append(f"cena {i}: Pipo com os pés em y {m['sy']:.2f}: o rosto cai na faixa da legenda (0,60 a 0,72); ponha no piso (pipo_piso)")
            cel = [m for m in ms if m["tipo"] == "celular_pe" and m.get("ss")]
            mae = [m for m in ms if m["id"] == "mae" and m.get("rosto")]
            if cel and mae and not (0.35 * mae[0]["rosto"][1] <= cel[0]["ss"] <= 0.95 * mae[0]["rosto"][1]):
                erros.append(f"cena {i}: celular fora de escala com a mãe (celular {cel[0]['ss']:.2f} x mãe {mae[0]['rosto'][1]:.2f}; esperado 0,35 a 0,95 da mãe)")
        for cn in self.cenas:       # dado "N SEGUNDOS": tem que ser GRANDE
            for e in cn["elementos"]:
                if e.get("tipo") == "texto" and "SEGUNDOS" in _tx(e.get("texto")) and _tx(e.get("texto"))[:1].isdigit() and e.get("tam", 0) * cn.get("zoom", 1.0) < DADO_MIN:
                    erros.append(f"dado '{e['texto']}' pequeno (tam {e.get('tam', 0) * cn.get('zoom', 1.0):.0f} < {DADO_MIN})")
        if erros and not aviso:
            raise SystemExit("MOLDE M reprovou:\n - " + "\n - ".join(erros))
        return erros

    def _valida_sofa(self, aviso=False):
        """Sala de sofá: C (flutuando, texto na legenda, Pipo sem apoio/sombra...) + Pipo só em braço/almofada/assento/mesa com sombra grande e rosto fora da faixa da legenda,
        humano em escala real e com o rosto fora da faixa, dado grande, terço de baixo ocupado."""
        erros = []
        try:
            super().valida(aviso=False)
        except SystemExit as e:
            erros += [x.strip(" -") for x in str(e).split("\n")[1:] if x.strip()]
        por_cena = {}
        for m in self.meta:
            por_cena.setdefault(m["cena"], []).append(m)
        for i, cn in enumerate(self.cenas):
            ms = por_cena.get(i, [])
            z, cy = cn.get("zoom", 1.0), cn.get("cy", 0.5)
            for m in ms:
                if m["tipo"] == "pipo":
                    el = next((e for e in cn["elementos"] if e.get("id") == m["id"] and e.get("tipo") == "pipo"), {})
                    if not el.get("flutua") and m.get("sobre") not in SOFA_APOIOS:
                        erros.append(f"cena {i}: Pipo sem apoio de sofá (sobre={m.get('sobre')}; use braco_dir, braco_esq, almofada, assento ou mesa)")
                    if not el.get("flutua") and el.get("sombra_larg", 1.0) < 1.6:
                        erros.append(f"cena {i}: Pipo com sombra de contato pequena (sombra_larg {el.get('sombra_larg', 1.0)} < 1,6): no sofá a sombra tem que ser grande")
                    if m.get("sy") is not None and PIPO_FACE_MAX < m["sy"] < 0.90:
                        erros.append(f"cena {i}: Pipo com os pés em y {m['sy']:.2f}: o rosto cai na faixa da legenda (0,60 a 0,72); suba a câmera ou apoie mais alto")
                if m.get("quem"):
                    lo, hi = HOMEM_MUNDO if m["quem"] == "adulto" else CRIANCA_MUNDO
                    if not lo <= m["s_mundo"] <= hi:
                        erros.append(f"cena {i}: {m['quem']} fora de escala real (escala de mundo {m['s_mundo']:.2f}; esperado {lo} a {hi})")
                    fy = 0.5 + (m["face_wy"] / PY - cy) * z
                    meio = 98 * m["s_mundo"] * z / PY
                    if not (fy + meio < _C.FAIXA_LEGENDA[0] or fy - meio > _C.FAIXA_LEGENDA[1]):
                        erros.append(f"cena {i}: rosto de '{m['id']}' na faixa da legenda (y {fy:.2f})")
                    if m["quem"] == "adulto" and m["s_mundo"] * z < 1.0:
                        erros.append(f"cena {i}: adulto pequeno na tela (escala {m['s_mundo'] * z:.2f} < 1,0): plano médio, não figura pequena")
            baixo = [m for m in ms if m.get("plano") != "texto" and not m.get("parede") and m.get("sy") is not None and m["sy"] >= 0.70]
            if not baixo:
                erros.append(f"cena {i}: nada ocupa o terço de baixo (objeto ou personagem com apoio abaixo de y 0,70)")
        for cn in self.cenas:       # dado grande ("30 ANOS E MEIO", "6 EM CADA 10")
            for e in cn["elementos"]:
                if e.get("tipo") == "texto" and _tx(e.get("texto"))[:1].isdigit() and ("ANOS" in _tx(e.get("texto")) or "EM CADA" in _tx(e.get("texto"))) and e.get("tam", 0) * cn.get("zoom", 1.0) < DADO_MIN_SOFA:
                    erros.append(f"dado '{e['texto']}' pequeno (tam {e.get('tam', 0) * cn.get('zoom', 1.0):.0f} < {DADO_MIN_SOFA})")
        if erros and not aviso:
            raise SystemExit("MOLDE M (sala_sofa) reprovou:\n - " + "\n - ".join(erros))
        return erros
