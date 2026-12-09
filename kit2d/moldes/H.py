"""MOLDE do pilar H (história inspirada) no PRÉDIO: especialização do molde C/M. UM prédio, vários lugares (corredor, hall, elevador, salão de festas, portaria), mesmas regras visuais.
Escala real: pessoa 175 cm = 672 px com escala 1 (3,84 px/cm); porta de apartamento 2 m (760 px) SEMPRE com a base no chão, na mesma escala da pessoa; panela, pedra, concha, saleiro,
prato, tigela, cenouras com o tamanho real (predio_h.REAL_CM). Objeto desenhado, nunca bloco com texto. Pipo e todos com apoio e sombra de contato.
Uso:
    from moldes.H import MoldeH
    m = MoldeH(TM); c = m.cam(1.3, 0.5, 0.62)
    m.cena(0, "corredor", c, "frase da fala", fundo=[m.porta(c, "702", 800)], personagem=[m.pessoa(c, "homem", 400, idade="adulto"), m.pipo_em(c, 120, "sapateira", ...)], frente=[...], textos=[...])
    m.valida()   # SystemExit: elemento cobrindo o rosto de um humano (>25%; permite_sobre_rosto=True num abraço de propósito), porta flutuando/na altura errada, objeto fora de escala real, pessoa/Pipo sem apoio, texto na legenda, nada no terço de baixo, lugar/liga_com vazios
Teste: python3 kit2d/testes/molde_H/teste_molde.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from moldes import C as _C
from moldes.C import Molde, H, W, FAIXA_LEGENDA, MARGEM_TETO, LEG, erros_sobreposicao, erros_rosto_pixel
import predio_h as PH

LUG = {
    "corredor": dict(cenario="corredor", luz="dia", paleta="mostarda", descricao="corredor de prédio residencial à noite (portas numeradas de madeira, rodapé, granito em perspectiva, arandelas)", sup={"piso": 0, "sapateira": 0}),
    "hall": dict(cenario="hall", luz="dia", paleta="mostarda", descricao="hall do prédio (escaninhos de correio numerados, elevador, prateleira de mármore em primeiro plano)", sup={"piso": 0, "prateleira": 1600, "sapateira": 0}),
    "elevador": dict(cenario="elevador", luz="dia", paleta="petroleo", descricao="elevador por dentro (paredes de aço, corrimão, painel de andares)", sup={"piso": 0}),
    "salao": dict(cenario="salao", luz="dia", paleta="mostarda", descricao="salão de festas do condomínio (porta, azulejo, fogão de duas bocas, bancada com pia, mesa comprida com toalha em primeiro plano)",
                  sup={"piso": 0, "fogao": 1090, "mesa": 1700, "bancada": 960}),
    "quarto_bebe": dict(cenario="quarto_bebe", luz="dia", paleta="noite", descricao="quarto do bebê no apto 303 à noite (berço branco, cômoda com abajur de lua, janela, tapete, forro de gesso com rachadura)", sup={"piso": 0, "comoda": 1010}),
    "portaria": dict(cenario="portaria", luz="noite", paleta="noite", descricao="portaria do prédio à noite (fachada, porta de vidro, guarita, calçada, meio-fio, rua com carro estacionado)", sup={"piso": 0, "rua": 0, "guarita": 1230}),
}
# 3 lugares do H 04/12 (Mary Celeste, kit2d/navio.py): chão = linha dos pés
NAVIO = {
    "conves": dict(cenario="nv_conves", luz="dia", paleta="noite", chao=1135, descricao="convés do veleiro (mar desfocado ao fundo; 1º plano de barril, rolo de corda ou escotilha)", sup={"piso": 0, "barril": 0}),
    "cabine": dict(cenario="nv_cabine", luz="dia", paleta="noite", chao=1225, descricao="cabine do capitão (vigia redonda, porta, prateleira de mapas, mesa)", sup={"piso": 0, "prateleira": 1008, "mesa": 1450}),
    "escritorio_1884": dict(cenario="nv_escritorio", luz="noite", paleta="noite", chao=1150, descricao="escritório de 1884 (janela com chuva, estante, lampião, escrivaninha alta)", sup={"piso": 0, "mesa": 0}),
}
for k, v in NAVIO.items():
    LUG[k] = v
    PH.CHAO[k] = v["chao"]
for k, v in LUG.items():
    _C.LUGARES["pred_" + k] = dict(cenario=v["cenario"], luz=v["luz"], paleta=v["paleta"], extras={}, chao_y=PH.CHAO[k], descricao=v["descricao"], superficies=v["sup"])
HUMANO_MIN, HUMANO_MAX = 0.62, 1.7     # escala de tela da pessoa (zoom x escala): pequena demais = figura de longe


class MoldeH(Molde):
    def __init__(self, timing):
        super().__init__("pred_corredor", timing)
        self.cena_lugar = []
        self.cena_cam = []
        self.excecoes = {}

    def texto(self, cam, *a, volume=0.3, **kw):
        el = super().texto(cam, *a, **kw)
        self.meta[-1]["cam"] = (cam.z, cam.cx, cam.cy)         # câmera usada p/ posicionar: tem de ser a da cena (valida)
        if el["acoes"][0].get("som"):
            el["acoes"][0]["volume"] = volume
        return el

    def pipo(self, cam, sx, sy_pes, s, *a, **kw):
        el = super().pipo(cam, sx, sy_pes, s, *a, **kw)
        self.meta[-1].update(psx=sx, pss=s, larga=bool(kw.get("forma")) or any(x.get("faz") == "estoura" for x in (kw.get("acoes") or [])))                    # posição/escala NA TELA, para a checagem de borda e de legenda
        return el

    def pipo_tela(self, cam, sx, sy, s=0.55, sobre="piso", acoes=None, forma=None, olhar="dir", **kw):
        """Pipo posicionada em coordenadas de TELA (sx, sy dos pés), escala de tela s: não depende do zoom e não corta na borda."""
        return self.pipo(cam, sx, sy, s, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, sombra_larg=1.2, **kw)

    def at(self, c, wx, wy):
        return 0.5 + (wx / 1080.0 - c.cx) * c.z, 0.5 + (wy / 1920.0 - c.cy) * c.z * _C.FM.ky()

    def camw(self, z, wx, wy):
        """Câmera centrada no ponto de MUNDO (wx, wy)."""
        return self.cam(z, round(wx / 1080.0, 4), round(wy / 1920.0, 4))

    def O(self, c, id, tipo, wx, wy, s=1.0, **kw):
        sx, sy = self.at(c, wx, wy)
        return self.obj(c, id, tipo, sx, sy, s * c.z, **kw)

    def T(self, c, id, s, sx, sy, em, **kw):
        return self.texto(c, id, s, sx, sy, em, **kw)

    def porta(self, c, num, wx, abre=0.0, olho=0.0, luz=False, s=1.0, lugar="corredor", **kw):
        """Porta de apartamento NO CHÃO do lugar (base em y do chão), 2 m de altura na escala da pessoa."""
        return self.O(c, "porta" + num, "porta_apto", wx, PH.CHAO[lugar], s, num=num, abre=abre, olho=olho, luz=luz, **kw)

    def pessoa(self, c, id, wx, lugar, s=1.0, dy=60, acoes=None, **kw):
        """Pessoa de pé no chão do lugar (dy = quanto à frente da parede, px de mundo), com sombra de contato."""
        sx, sy = self.at(c, wx, PH.CHAO[lugar] + dy)
        return self.humano(c, id, sx, sy, s * c.z, acoes=acoes or [], sobre="piso", **kw)

    def pipo_em(self, c, wx, wy, s=0.5, sobre="piso", acoes=None, forma=None, olhar="dir", **kw):
        """Pipo com os pés em (wx, wy) de MUNDO, apoiada em `sobre` (piso, sapateira, prateleira, mesa, bancada), com sombra de contato."""
        sx, sy = self.at(c, wx, wy)
        return self.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, sombra_larg=1.2, **kw)

    def cao(self, c, id, wx, lugar="corredor", s=1.0, dy=60, acoes=None, **kw):
        """Cachorro (bicho `cachorro`, vira-lata caramelo ~50 cm) com os pés no chão do lugar (dy = à frente da parede) e sombra de contato."""
        sx, sy = self.at(c, wx, PH.CHAO[lugar] + dy)
        return self.obj(c, id, "bicho", sx, sy, s * c.z, acoes=acoes or [], plano="frente", especie="cachorro", **kw)

    def forro(self, c, id, wx=540, **kw):
        """Forro de gesso do quarto (rachadura, pó, queda das placas): é o teto do lugar, único objeto permitido no alto."""
        sx, sy = self.at(c, wx, 60)
        el = self.obj(c, id, "forro_cai", sx, sy, c.z, parede=True, plano="fundo", **kw)
        self.meta[-1].update(ancorado=True, parede=False, base=False)
        return el

    def cena(self, em, lugar, cam, liga, fundo=(), personagem=(), frente=(), textos=(), excecao=None, **kw):
        """excecao = motivo escrito (ex.: 'quarto VAZIO de propósito'): dispensa a regra de ter personagem humano na cena."""
        if excecao:
            self.excecoes[len(self.cenas)] = excecao
        d = super().cena(em, cam, liga, fundo, personagem, frente, textos, **kw)
        d.update(cenario=LUG[lugar]["cenario"], luz=LUG[lugar]["luz"], paleta=kw.get("paleta") or LUG[lugar]["paleta"], lugar=LUG[lugar]["descricao"])
        self.cena_lugar.append(lugar)
        self.cena_cam.append((cam.z, cam.cx, cam.cy))
        return d

    def valida(self, aviso=False):
        erros = []
        por_cena = {}
        for m in self.meta:
            por_cena.setdefault(m["cena"], []).append(m)
        for i, c in enumerate(self.cenas):
            lug = self.cena_lugar[i]; chao = PH.CHAO[lug]; sup = LUG[lug]["sup"]; ms = por_cena.get(i, [])
            if not c.get("lugar") or not c.get("liga_com"):
                erros.append(f"cena {i}: falta lugar/liga_com")
            tag0 = f"cena {i} ({c.get('liga_com', '')[:28]})"
            hum = [m for m in ms if m["tipo"] == "humano" and m.get("rosto")]
            if not hum and i not in self.excecoes:
                erros.append(f"{tag0}: sem personagem (humano)")
            if not [m for m in ms if m.get("plano") != "texto" and not m.get("parede") and m.get("sy") is not None and m["sy"] >= 0.60]:
                erros.append(f"{tag0}: nada ocupa o terço de baixo (apoio abaixo de y 0,60)")
            sh = hum[0]["rosto"][1] if hum else None
            fx = self.faixas_legenda(i)                               # faixa REAL da legenda nesta cena (decupagem, 07/12)
            fxt = " / ".join(f"{a:.2f}-{b:.2f}" for a, b in fx)
            erros += erros_sobreposicao(i, ms, c["elementos"])        # bebê/bicho/objeto em cima do rosto de um humano (H de 02/12)
            for m in ms:
                tag = f"cena {i} '{m['id']}'"
                if m.get("plano") == "texto":
                    if LEG.na_faixa(m["sy"], m["sy"], fx):
                        erros.append(f"{tag}: texto na faixa da legenda (y {m['sy']}; legenda em {fxt})")
                    if m.get("cam") and tuple(m["cam"]) != tuple(self.cena_cam[i]):
                        erros.append(f"{tag}: texto posicionado com a câmera de OUTRA cena (sai deslocado da zona segura)")
                    hw = m["nchar"] * m["tam"] * 0.5 / W / 2       # meia-largura estimada (px de tela / largura)
                    if m["sx"] - hw < 0.05 or m["sx"] + hw > 0.95 or m["sy"] - 0.03 < 0.07 or m["sy"] + 0.03 > 0.84:
                        erros.append(f"{tag}: texto fora da zona segura (x {m['sx'] - hw:.2f}-{m['sx'] + hw:.2f}, y {m['sy']}); encurte, reduza o tam ou mova")
                    continue
                if m["tipo"] == "pipo" and m.get("psx") is not None:   # Pipo cortada na borda / sob a legenda (o que o qa_check reprova)
                    hw, alt = (0.27 if m.get("larga") else 0.16) * m["pss"] * 1.15, 0.34 * m["pss"]          # caixa da Pipo na tela (medida nos qa_scene), largura com folga para pulo/estouro
                    x0, x1, y1 = m["psx"] - hw, m["psx"] + hw, m["sy"]; y0 = y1 - alt
                    if x0 < 0.0 or x1 > 1.0:
                        erros.append(f"{tag}: Pipo cortada na borda do quadro (x {x0:.2f}-{x1:.2f})")
                    if y1 > 1.0:
                        erros.append(f"{tag}: Pipo sai por baixo do quadro (pés em y {y1:.2f})")
                    corpo, rosto = LEG.cobre((x0, y0, x1, y1), fx), LEG.cobre((x0, y0, x1, y1), fx, 0.55)
                    if corpo > 0.2 or rosto > 0.1:
                        erros.append(f"{tag}: legenda cobre a Pipo (corpo {corpo:.0%}, rosto {rosto:.0%}): suba ou desça a Pipo da faixa y {fxt} ou mude a legenda do trecho")
                if m["tipo"] == "humano" and m.get("rosto") and not (HUMANO_MIN <= m["rosto"][1] <= HUMANO_MAX * 2.2):
                    erros.append(f"{tag}: pessoa fora de escala na tela ({m['rosto'][1]:.2f})")
                if m["tipo"] == "humano" and m.get("rosto"):          # rosto fora da faixa da legenda
                    base = m["sy"] * H; s_ = m["rosto"][1]; f0 = base - (338 + 334) * s_; f1 = base - (338 + 138) * s_
                    if LEG.na_faixa(f0 / H, f1 / H, fx):
                        erros.append(f"{tag}: rosto na faixa da legenda ({fxt})")
                if m.get("parede"):
                    if m["wy"] / H < MARGEM_TETO:
                        erros.append(f"{tag}: pendurado perto do teto (y {m['wy'] / H:.2f})")
                    continue
                if m.get("ancorado"):
                    continue
                if m.get("base") and not m.get("sobre"):
                    if abs(m["wy"] - chao) > 520 and m["tipo"] != "carro_rua" or m["wy"] < chao - 6:
                        erros.append(f"{tag} ({m['tipo']}) flutua: base em y {m['wy']:.0f} sem apoio (chão {chao}); declare sobre=<superfície>")
                elif m.get("sobre"):
                    if m["sobre"] not in sup:
                        erros.append(f"{tag}: superfície '{m['sobre']}' não existe em {lug} ({', '.join(sup)})")
                    elif sup[m["sobre"]] and abs(m["wy"] - sup[m["sobre"]]) > 140:
                        erros.append(f"{tag} fora da superfície '{m['sobre']}' (base {m['wy']:.0f}, superfície ~{sup[m['sobre']]})")
                if m["tipo"] == "porta_apto":                          # porta: base NO CHÃO e 2 m na escala da pessoa
                    if abs(m["wy"] - chao) > 8:
                        erros.append(f"{tag}: porta fora do chão (base {m['wy']:.0f}, chão {chao})")
                    if sh and not (0.85 <= m["ss"] / sh <= 1.2):
                        erros.append(f"{tag}: porta fora de escala com a pessoa (porta {m['ss']:.2f} x pessoa {sh:.2f}; 2 m x 1,75 m pede 0,85 a 1,2)")
                if sh and m["tipo"] in PH.REAL_CM and m["tipo"] != "porta_apto" and m.get("ss"):
                    px, cm = PH.REAL_CM[m["tipo"]]
                    r = (px * m["ss"]) / (cm * PH.PX_CM * sh)
                    if not 0.7 <= r <= 1.5:
                        erros.append(f"{tag} ({m['tipo']}): fora de escala real (razão {r:.2f} com a pessoa; {cm} cm)")
            for i_, el in enumerate(c["elementos"]):                    # Pipo: apoio e sombra de contato
                if el.get("tipo") == "pipo" and not el.get("flutua"):
                    mp = next((m for m in ms if m["id"] == el["id"] and m["tipo"] == "pipo"), None)
                    if mp is None or not mp.get("base") or not (mp.get("sobre") or mp["wy"] >= chao - 6):
                        erros.append(f"cena {i}: Pipo sem apoio")
                    elif el.get("sombra") is False or not self._sombra_global:
                        erros.append(f"cena {i}: Pipo sem sombra de contato")
        erros += erros_rosto_pixel(self.cenas, self.TM, None, self._sombra_global, erros)       # por pixel (02/12): qualquer coisa na frente do rosto, não só humano/Pipo/bicho
        if erros and not aviso:
            raise SystemExit("MOLDE H reprovou:\n - " + "\n - ".join(erros))
        return erros
