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
    m.valida()   # SystemExit com: mãe pequena, dado pequeno, flutuando, texto na legenda, celular fora de escala, terço de baixo vazio, lugar/liga_com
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
DADO_MIN = 120              # tamanho mínimo (px) do texto do dado grande

_C.LUGARES["cozinha_noite"] = dict(
    cenario="cozinha", luz="noite", paleta="noite", extras={}, chao_y=1430,
    descricao="cozinha de adulto à noite (geladeira com ímãs, azulejo, janela com cortininha, relógio, balcão em primeiro plano até o quadril, fruteira e panela)",
    superficies={"balcao": BALCAO_TOPO, "piso_atras": PISO_MAE, "piso_frente": PISO_FRENTE, "geladeira": 0})


class MoldeM(Molde):
    def __init__(self, timing):
        super().__init__("cozinha_noite", timing)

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

    # ---------------- validação (C + regras do Lucas de 30/11 para o M)
    def valida(self, aviso=False):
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
                if e.get("tipo") == "texto" and "SEGUNDOS" in e.get("texto", "") and e["texto"][0].isdigit() and e.get("tam", 0) * cn.get("zoom", 1.0) < DADO_MIN:
                    erros.append(f"dado '{e['texto']}' pequeno (tam {e.get('tam', 0) * cn.get('zoom', 1.0):.0f} < {DADO_MIN})")
        if erros and not aviso:
            raise SystemExit("MOLDE M reprovou:\n - " + "\n - ".join(erros))
        return erros
