"""Motor 2D do PipoPop.
Uso:
  python3 kit2d/render2d.py WORK               # grava WORK/frames/fNNNN.png, WORK/events.json e WORK/qa_scene.json
  python3 kit2d/render2d.py WORK --previa      # só uma folha de contato (WORK/previa.jpg), 1 quadro a cada 1,5 s
  python3 kit2d/render2d.py WORK --quadros 1,45,200   # só esses quadros, em WORK/prev/
  PIPO_LANG=pt python3 kit2d/render2d.py WORK --lang   # 2ª passada (virada para o inglês, 07/12): só as cenas com texto
                                                       # por idioma, em WORK/frames_pt/ (o compose pt usa estes e o resto de frames/)
Lê WORK/cenas.json (formato em kit2d/CENAS.md) e WORK/timing.json (gerado pelo kit/tts.py; sempre o do idioma mestre).
Texto de tela por idioma (kit/idioma.py): "texto": {"en": "...", "pt": "..."} ou "@chave" de WORK/textos.json,
resolvido pelo PIPO_LANG (padrão en). Elemento texto aceita "sub" (unidade convertida, menor e apagada, ao lado).
"""
import json, math, os, sys, time, unicodedata
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formato as FM
if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
    FM.ativa_de_work(sys.argv[1])    # 16:9 nos longos (campo "formato" do cenas.json); sem o campo tudo fica como sempre
import cairo
import numpy as np
from PIL import Image
import estilo as E
from estilo import W, H, TW, TH, FPS, clamp, ease_out_back, ease_in_back, ease_out, ease_in_out, hexc
import biblioteca as B
import cenarios2 as C2
import fundos as F
import misto_cen as MC
import estilos as ES
from estilos import acessorios as ACC

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "kit"))
import idioma as IDI  # noqa: E402  texto de tela por idioma (07/12)
import legenda as LEG  # noqa: E402  faixa da legenda POR TRECHO (decupagem.json, 07/12)
CAUDA = 0.6   # segundos depois da última palavra

SONS = {   # apelidos -> arquivos CC0 de assets/ (ver assets/LICENCAS.md)
    "pop": "assets/sfx/pop-sounds/pop1.ogg", "pop2": "assets/sfx/pop-sounds/pop4.ogg", "pop3": "assets/sfx/pop-sounds/pop7.ogg",
    "pops": "assets/sfx/3-pop-sounds/3pops.ogg", "estouro": "assets/sfx/3-pop-sounds/pop2.ogg",
    "whoosh": "assets/sfx/air-whoosh/whoosh_1passada.ogg", "slide": "assets/sfx/a-slide-pop-sound/slidepop_0.mp3",
    "impacto": "assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_03.ogg", "impacto2": "assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg",
    "vidro": "assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_glass_breaking_02.ogg", "queda": "assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_falling_01.ogg",
    "metal": "assets/sfx/100-cc0-sfx-2/sfx100v2_metal_hit_01.ogg", "madeira": "assets/sfx/100-cc0-sfx-2/sfx100v2_wood_hit_01.ogg",
    "carimbo": "assets/sfx/100-cc0-sfx-2/sfx100v2_hit_02.ogg", "tique": "assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg",
    "porta": "assets/sfx/100-cc0-sfx-2/sfx100v2_door_01.ogg", "passos": "assets/sfx/100-cc0-sfx-2/sfx100v2_footstep_wood_01.ogg",
    "mastiga": "assets/sfx/80-cc0-creature-sfx/eat_02.ogg", "mastiga2": "assets/sfx/80-cc0-creature-sfx/eat_04.ogg",
    "arroto": "assets/sfx/80-cc0-creature-sfx/burp_02.ogg", "ooh": "assets/sfx/80-cc0-creature-sfx/ooh.ogg",
    "fofo": "assets/sfx/80-cc0-creature-sfx/cute_02.ogg", "coracao": "assets/sfx/heartbeat-sounds/heartbeat_fast_0.wav",
}
# sons de meme (assets/sfx/memes/, CC0 do Freesound via Openverse + "fa"/"fa2" gerados por nós; ver memes/proveniencia.tsv)
SONS.update({k: f"assets/sfx/memes/{k}.ogg" for k in (
    "boom", "disco", "violino_triste", "badumtss", "palhaco", "riser", "dundun", "ohh", "risada", "grilo",
    "certo", "errado", "dinheiro", "glitch", "gongo", "apito_sobe", "apito_desce", "boing", "fa", "fa2")})

# reações de meme (ação de câmera "reacao"): duração padrão, som padrão e recorte do som [dur, fade] (None = inteiro)
REACOES = {
    "boom":      {"dur": 0.9, "som": "boom", "corte": None},
    "disco":     {"dur": 1.0, "som": "disco", "corte": None},
    "triste":    {"dur": 1.2, "som": "violino_triste", "corte": (2.6, 0.8)},
    "dramatico": {"dur": 1.2, "som": "dundun", "corte": (2.2, 0.7)},
    "ohh":       {"dur": 0.9, "som": "ohh", "corte": (2.0, 0.8)},
    "grilo":     {"dur": 1.2, "som": "grilo", "corte": None},
    "fa":        {"dur": 0.7, "som": "fa", "corte": None},
}
MUSICAS = {
    "percussao": "assets/musica/cinematic-percussion-loop/Cinematic%20percussion%20loop%202.wav",
    "misterio": "assets/musica/cc0-mystery/mystery%20exploration.mp3",
    "viagem": "assets/musica/a-mystery-travel/mystery_travel.mp3",
    "aventura": "assets/musica/adventure-intro-title-cinematic-epic/Adventure%20Theme%20Intro.wav",
}


SFX_ESTILO = {}   # eventos de som do estilo ligado (Filme.__init__): "tesoura" etc. valem como apelidos


def som(nome):
    if isinstance(nome, str) and nome in SFX_ESTILO:
        nome = SFX_ESTILO[nome]
    if isinstance(nome, str) and nome.startswith("procedural:"):
        return nome
    p = SONS.get(nome, MUSICAS.get(nome, nome))
    if not os.path.exists(os.path.join(REPO, p)):
        raise SystemExit(f"som '{nome}' nao existe ({p}). Apelidos: {', '.join(SONS)}")
    return p


# ======================= tempo amarrado às palavras =======================
def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(c for c in s if c.isalnum() and unicodedata.category(c) != "Mn")


class Relogio:
    def __init__(self, timing):
        self.pal = []
        for l in timing["lines"]:
            for w, s, d in l["words"]:
                self.pal.append((norm(w), s, s + d, l["i"]))
        self.fim = max(p[2] for p in self.pal)

    def t(self, ref, desde=0.0, fim=False):
        """ref: número (segundos) | 'palavra' | 'palavra#2' (2a ocorrência no vídeo todo) | 'linha3' (início da linha 3)."""
        if ref is None:
            return desde
        if isinstance(ref, (int, float)):
            return float(ref)
        ref = str(ref).strip()
        if ref.startswith("linha") and ref[5:].isdigit():
            ls = [p for p in self.pal if p[3] == int(ref[5:])]
            if not ls:
                raise SystemExit(f"'{ref}': essa linha não existe no timing.json")
            return ls[-1][2] if fim else ls[0][1]
        n = None
        if "#" in ref:
            ref, n = ref.split("#"); n = int(n)
        alvo = norm(ref)
        hits = [p for p in self.pal if p[0] == alvo]
        if not hits:
            raise SystemExit(f"palavra '{ref}' não está na narração. Palavras: {' '.join(p[0] for p in self.pal)}")
        if n:
            if n > len(hits):
                raise SystemExit(f"'{ref}#{n}': a palavra só aparece {len(hits)} vez(es)")
            h = hits[n - 1]
        else:
            h = next((p for p in hits if p[1] >= desde - 0.05), hits[0])
        return h[2] if fim else h[1]


# ======================= trilhas de propriedades =======================
class Trilha:
    def __init__(self, base):
        self.base = base; self.tw = []

    def add(self, t0, dur, para, ease=ease_in_out):
        self.tw.append((t0, max(1e-3, dur), para, ease)); self.tw.sort(key=lambda x: x[0])

    def __call__(self, t):
        v = self.base
        for t0, d, para, ease in self.tw:
            if t < t0:
                break
            if not isinstance(para, (int, float)) or not isinstance(v, (int, float)):
                v = para; continue
            k = clamp((t - t0) / d)
            v = v + (para - v) * ease(k)
        return v


CURVAS = {"suave": ease_in_out, "rapido": ease_out, "elastico": lambda x: ease_out_back(x, 1.6), "linear": lambda x: x}
PERSONAGENS = ("pipo", "humano", "bicho")
LIMITE_ROSTO = 0.15     # fração do rosto (elipse da cabeça) coberta por algo desenhado depois a partir da qual vira aviso (Filme.rosto_coberto)
LIMITE_ROSTO_ERRO = 0.30   # a partir daqui reprova (03/12: faixas finas de som cobriam 15-20% e travariam a produção da madrugada)
# Sombra de contato automática (ep020): elipse escura suave na base de quem está apoiado, desenhada ANTES do personagem.
# Desliga no cenas.json com "sombra_contato": false (global) ou "flutua": "motivo" (no elemento); constante abaixo = padrão global.
SOMBRA_CONTATO = True
SOMBRA_ALPHA = 0.55
BASE_SOMBRA = {"humano": (352, 175), "pipo": (290, 130), "bicho": (208, 150),            # tipo: (y local dos pés/base, meia-largura em px)
               "ventilador_chao": (372, 180), "flor_vaso": (86, 100), "despertador": (96, 150), "pernilongo": (128, 150), "ovos": (78, 125)}
import escrivaninha as _ESC
import sala_vo as _SV
import cozinha_m as _CM
import predio_h as _PH
import festa_firma as _FF
import sala_sofa as _SS
import quarto_bebe as _QB
import oxigenio as _OX
import cozinha_c as _CC
import midas as _MI
_MI.registra(B, C2, BASE_SOMBRA)   # Rei Midas (H 03/12): cenários midas_* e elementos mi_*
import navio as _NV
_NV.registra(B, C2, BASE_SOMBRA)   # Mary Celeste (H 04/12): cenários e elementos nv_*
import pulseiras_h as _PUL
_PUL.registra(B, C2, BASE_SOMBRA)   # pulseiras (H 05/12): cenários ph_ponte, ph_quarto, ph_mesa e elementos ph_*
BASE_SOMBRA.update(_CM.BASE_SOMBRA)
import ceia_m as _CE
BASE_SOMBRA.update(_CE.BASE_SOMBRA)
import natal_m as _NA
_NA.registra(B, BASE_SOMBRA)   # nó do pisca-pisca (M 04/12): fio_luz, bolo_luz, arvore_pelada, caixa_enfeites, folha_mes
import gato_arvore as _GAT
_GAT.registra(B, BASE_SOMBRA)   # gato na árvore (M 10/12): olhos_verdes, rabo_gato, bolinha, galhos_frente, patas_galho, sala_de_cima
import natal_cartaz as _NC
_NC.registra(B, BASE_SOMBRA)   # cartazes e cartão-postal do M 13/12: cartaz_barra, cartaz_casas, cartao_postal
import correio_m as _CO
_CO.registra(B, BASE_SOMBRA)   # gorjeta do carteiro (M 14/12): caixa_correio, nota_20, cartao_cafe, cartao_visa
import tregua_h as _TR
_TR.registra(B, BASE_SOMBRA)   # Trégua de Natal (H 16/12): bola_couro, bone_chao, lanterna_chao, fileira_luzes, soldados_miudos, foto_sepia, jornal_antigo, cartas_barbante, guardanapo_placar, barra_choco, lata_cigarros
import central_h as _CH
_CH.registra(B, BASE_SOMBRA)   # sala de defesa aérea (H 17/12): telefone_preto, fone_preto, treno_pin, radar, recorte_casa, icones_toque, linha_telefone
import correio_h as _COH
_COH.registra(B, BASE_SOMBRA)   # agência de correio 1914 (H 20/12): balanca_prato, saco_correio, carimbo_borracha, folha_selos, selo, cartaz_papel
import ceia_c as _CEC
_CEC.registra(B, BASE_SOMBRA)   # mito do peru (C 20/12): frango_assado, parmesao, taca_vinho, lua_sono
import biscoitos_m as _BM
_BM.registra(B, BASE_SOMBRA)   # Papai Noel (M 20/12): prato_biscoitos, farelo_trilha
import pista_h as _PH2
_PH2.registra(B, BASE_SOMBRA)   # spot the clue ep. 2 (H 21/12): bola_vidro, cacos, saco_gelo, cadeira_pano, pano_ombro, presente_etiqueta, embrulho, relogio_hora
import pista_c as _PC2
_PC2.registra(B, BASE_SOMBRA)   # spot the clue ep. 2 parte 2 (C 22/12): balao_alibi, interrogacao, ponta_asa, fila_padaria, circulo_marca
import verao_c as _VC
_VC.registra(B, BASE_SOMBRA)   # mito do verão (C 21/12): sol_perto, globo_neve, isopor, neve_cai, orbita_areia, bola_terra, fumaca_areia
import fogos_m as _FM
_FM.registra(B, BASE_SOMBRA)   # rojão no quintal (M 22/12): bateria_fogos, caixa_luz, leques_fogos, chuva_prata, carimbo_multa, mesinha_plastico, tampa_panela, abafador
import celacanto_h as _CH2
_CH2.registra(B, BASE_SOMBRA)   # museu do celacanto (H 22/12): celacanto, aquario_vitrine, placa_fossil, carrinho_mao, desenho_lapis, trilha_farelo
BASE_SOMBRA.update(_OX.BASE_SOMBRA)   # objetos do ep028 (oxigênio)
BASE_SOMBRA.update(_CC.BASE_SOMBRA)   # panela e colher da cozinha do gato (04/12)
import schrodinger_c as _SC
_SC.registra(B, BASE_SOMBRA)   # gato de Schrödinger (C 05/12): caixa_papelao, retrato, atomo, puf, balao_caixa, regua
import cozinha_raptor as _CR
_CR.registra(B, BASE_SOMBRA)   # raptor-peru (C 06/12): balanca_chao, peru_ceia, fita_metrica, desenho_crianca, lupa_m, balde_pipoca, pipoca_chuva, pipoca_chao
BASE_SOMBRA.update(_PH.BASE_SOMBRA)
BASE_SOMBRA.update(_QB.BASE_SOMBRA)   # carrinho de bebê (ep027)
BASE_SOMBRA.update(_SS.BASE_SOMBRA)   # objetos da sala de sofá (almofada, fone, caixinha, lp, notebook, brinquedos)
import gta_m as _GT
_GT.registra(B, BASE_SOMBRA, C2)   # GTA VI (M 05/12): controle, mala, folha_dia, monte_notas, pilha_notas, tv_grande, luz_tv e o cenário sala_noite_m
BASE_SOMBRA.update(_FF.BASE_SOMBRA)   # objetos da festa de firma (travessa, refri, copo, presente, caixa de som, capa)
BASE_SOMBRA.update(_SV.BASE_SOMBRA)   # objetos da sala de vó (poltrona, estante, armário, novelo, bolo...)
BASE_SOMBRA.update(_ESC.BASE_SOMBRA)   # objetos da escrivaninha (tênis, prato, livro, caneca, prancheta, controle)
ATRAS_DA_FRENTE = PERSONAGENS + ("porta", "arvore_natal", "casa")   # desenhados antes da camada da frente do cenário (o resto fica por cima)
NUMERICAS = ("x", "y", "escala", "rot", "alpha")


class Elemento:
    def __init__(self, d, cena, rel, idx):
        self.d = d; self.id = d.get("id", f"e{idx}"); self.tipo = d["tipo"]; self.cena = cena
        self.seed = (sum(map(ord, self.id)) * 31 + idx * 7) % 100000
        self.tr = {}
        self.efeitos = []   # (tipo, t0, params)
        self.t_entra = cena.t0; self.t_sai = None; self.estouro = None
        self.sons = []
        tem_entra = False
        for a in d.get("acoes", []):
            tem_entra |= a.get("faz") == "entra"
        if tem_entra:
            self.tr_get("_vis").base = 0
        if self.tipo == "split":   # tela dividida: cada painel é uma mini-cena com cenário e elementos próprios
            self.paineis = []
            ps = d.get("paineis", [])
            if not 2 <= len(ps) <= 3:
                raise SystemExit(f"split {self.id}: 'paineis' precisa ter 2 ou 3 painéis")
            for i, p in enumerate(ps):
                pd = dict(p, em=cena.t0); pd.setdefault("paleta", cena.d.get("paleta"))
                if pd.get("cenario") in F.PADROES:   # "cenario": "bokeh" = chapado com esse padrão
                    pd["padrao"] = pd["cenario"]; pd["cenario"] = "chapado"
                pd.setdefault("cenario", "chapado")
                self.paineis.append(Cena(pd, rel, cena.t0, cena.idx * 100 + 50 + idx * 3 + i))
        for a in d.get("acoes", []):
            self.acao(a, rel)

    def tr_get(self, k):
        if k not in self.tr:
            base = {"_vis": 1, "_pop": 1, "_dx": 0, "_dy": 0}.get(k, self.d.get(k, {"escala": 1, "rot": 0, "alpha": 1, "x": 0.5, "y": 0.5}.get(k, 0)))
            self.tr[k] = Trilha(base)
        return self.tr[k]

    def acao(self, a, rel):
        faz = a.get("faz")
        t0 = rel.t(a.get("em"), self.cena.t0) + a.get("depois", 0)
        dur = a.get("dur")
        if a.get("ate") is not None:
            dur = max(0.1, rel.t(a["ate"], t0, fim=True) - t0)
        curva = CURVAS.get(a.get("curva", "suave"), ease_in_out)
        if a.get("som"):
            self.sons.append([som(a["som"]), round(t0 + a.get("som_atraso", 0), 3), a.get("volume", 0.7)])
        if faz == "entra":
            j = a.get("jeito", "pop"); d = dur or (0.35 if j in ("pop", "carimba") else 0.45)
            self.tr_get("_vis").add(t0, 1e-3, 1)
            if j == "pop":
                self.tr_get("_pop").base = 0; self.tr_get("_pop").add(t0, d, 1, lambda x: ease_out_back(x, 2.2))
            elif j == "carimba":
                self.tr_get("_pop").base = 2.4; self.tr_get("_pop").add(t0, d * 0.5, 1, lambda x: x * x)
                self.efeitos.append(("treme_cam", t0 + d * 0.5, {"dur": 0.25, "forca": 14}))
            elif j in ("desliza_esq", "desliza_dir"):
                self.tr_get("_dx").base = -self.cena.cw * 1.1 if j == "desliza_esq" else self.cena.cw * 1.1
                self.tr_get("_dx").add(t0, d, 0, lambda x: ease_out_back(x, 1.2))
            elif j in ("sobe", "desce", "cai"):
                self.tr_get("_dy").base = self.cena.ch * 0.7 if j == "sobe" else -self.cena.ch * 0.7
                self.tr_get("_dy").add(t0, d, 0, (lambda x: 1 - abs(math.cos(x * math.pi * 1.5)) * (1 - x)) if j == "cai" else (lambda x: ease_out_back(x, 1.3)))
            elif j == "aparece":
                self.tr_get("alpha").base = 0; self.tr_get("alpha").add(t0, d, 1)
        elif faz == "sai":
            j = a.get("jeito", "pop"); d = dur or 0.25
            if j == "pop":
                self.tr_get("_pop").add(t0, d, 0, ease_in_back)
            elif j in ("desliza_esq", "desliza_dir"):
                self.tr_get("_dx").add(t0, d, -self.cena.cw * 1.2 if j == "desliza_esq" else self.cena.cw * 1.2, lambda x: x * x)
            else:
                self.tr_get("alpha").add(t0, d, 0)
            self.tr_get("_vis").add(t0 + d, 1e-3, 0)
        elif faz == "move":
            if isinstance(a["para"], str):   # "para": "porta" (âncora do cenário)
                x, y, _ = C2.posiciona(self.cena.d.get("cenario", "chapado"), dict(self.d, ancora=a["para"], dx=a.get("dx", 0), dy=a.get("dy", 0)))
            else:
                x, y = a["para"]
            self.tr_get("x").add(t0, dur or 0.5, x, curva); self.tr_get("y").add(t0, dur or 0.5, y, curva)
        elif faz in ("escala", "gira"):
            self.tr_get("escala" if faz == "escala" else "rot").add(t0, dur or 0.4, a["para"], curva)
        elif faz in ("muda", "conta", "cresce"):
            prop = a.get("prop", "valor")
            self.tr_get(prop).add(t0, dur if dur is not None else (0.8 if faz != "muda" else 0.35), a["para"], CURVAS.get(a.get("curva", "rapido" if faz != "muda" else "suave")))
        elif faz in ("olha", "sobrancelha", "boca", "palpebra", "tela", "segura", "expressao", "pose"):
            prop = {"olha": "olhar"}.get(faz, faz)
            self.tr_get(prop).add(t0, dur or 0.2, a["para"])
        elif faz == "estoura":
            self.estouro = t0
        elif faz in ("squash", "pula", "treme", "pisca", "mastiga", "soco"):
            self.efeitos.append((faz, t0, dict(a, dur=dur)))
        else:
            raise SystemExit(f"elemento {self.id}: ação desconhecida '{faz}'")

    def estado(self, t):
        st = dict(self.d)
        for k, v in (("x", 0.5), ("y", 0.5), ("escala", 1), ("rot", 0), ("alpha", 1), ("_vis", 1), ("_pop", 1), ("_dx", 0), ("_dy", 0)):
            st.setdefault(k, v)
        for k, tr in self.tr.items():
            st[k] = tr(t)
            if isinstance(st[k], str):   # troca de texto (pose, expressao...): valor anterior e hora, para o desenho suavizar
                tws = [tw[0] for tw in tr.tw if tw[0] <= t]
                if tws:
                    st["_troca_" + k] = (tr(tws[-1] - 1e-4), tws[-1])
        st["_t"] = t; st["_estouro"] = self.estouro
        return st


class Cena:
    def __init__(self, d, rel, desde, idx):
        self.d = d; self.idx = idx
        self.mundo = FM.mundo_da_cena(d); self.cw, self.ch = FM.mundo_dims(self.mundo); self.base = FM.escala_base(self.mundo)
        if self.mundo != "coluna":
            d["_mundo_dims"] = (self.cw, self.ch)    # o fundo_foto (fundos.py) cobre o mundo largo, não a coluna
        self.t0 = rel.t(d.get("em", 0), desde)
        self.pal = E.paleta(d.get("paleta"))
        self.cam = {k: Trilha(v) for k, v in (("zoom", d.get("zoom", 1.0)), ("cx", d.get("cx", 0.5)), ("cy", d.get("cy", 0.5)), ("rot", 0.0), ("brilho", d.get("brilho", 1.0)))}
        self.efeitos = []; self.congela = []; self.sons = []; self.reacoes = []
        ocup = set()
        for e in d.get("elementos", []):   # âncoras: "ancora": "sofa_assento" no lugar de x, y
            if e.get("ancora"):
                e["x"], e["y"], s = C2.posiciona(d.get("cenario", "chapado"), e)
                if s:
                    e["escala"] = s
                if e.get("tipo") in PERSONAGENS:
                    ocup.add(e["ancora"])
            for a in e.get("acoes", []):
                if a.get("faz") == "move" and isinstance(a.get("para"), str) and e.get("tipo") in PERSONAGENS:
                    ocup.add(a["para"])
        d["_ocupadas"] = sorted(ocup)
        self.els = [Elemento(e, self, rel, i) for i, e in enumerate(d.get("elementos", []))]
        for a in d.get("acoes", []):
            t0 = rel.t(a.get("em"), self.t0) + a.get("depois", 0)
            dur = a.get("dur")
            if a.get("ate") is not None:
                dur = max(0.1, rel.t(a["ate"], t0, fim=True) - t0)
            if a["faz"] == "reacao":
                self.reacao(a, t0, dur, idx); continue
            if a.get("som"):
                self.sons.append([som(a["som"]), round(t0 + a.get("som_atraso", 0), 3), a.get("volume", 0.7)])
            faz = a["faz"]
            if faz == "zoom":
                self.cam["zoom"].add(t0, dur or 0.5, a["para"], CURVAS.get(a.get("curva", "suave")))
            elif faz == "pan":
                self.cam["cx"].add(t0, dur or 0.6, a["para"][0], CURVAS.get(a.get("curva", "suave")))
                self.cam["cy"].add(t0, dur or 0.6, a["para"][1], CURVAS.get(a.get("curva", "suave")))
            elif faz == "inclina":
                self.cam["rot"].add(t0, dur or 0.4, a["para"])
            elif faz == "brilho":   # escurece (0) / clareia (2) cenário e personagens; textos e cartões não mudam
                self.cam["brilho"].add(t0, dur or 0.5, a["para"], CURVAS.get(a.get("curva", "suave")))
            elif faz in ("soco", "treme", "flash"):
                self.efeitos.append((faz, t0, dict(a, dur=dur)))
            elif faz == "congela":
                self.congela.append((t0, dur or 0.5))
            else:
                raise SystemExit(f"cena {idx}: ação de câmera desconhecida '{faz}'")

    def reacao(self, a, t0, dur, idx):
        """Reação de meme: câmera + cor + som num pacote só (kit2d/CENAS.md, "Reações de meme")."""
        est = a.get("estilo", "boom")
        if est not in REACOES:
            raise SystemExit(f"cena {idx}: reação '{est}' não existe. Estilos: {', '.join(REACOES)}")
        cfg = REACOES[est]
        dur = clamp(dur or cfg["dur"], 0.4, 1.2)
        alvo = a.get("alvo")
        if alvo is None:   # padrão: o primeiro personagem da cena
            alvo = next((e.id for e in self.els if e.tipo in PERSONAGENS), [0.5, 0.4])
        el = None
        if isinstance(alvo, str):
            el = next((e for e in self.els if e.id == alvo), None)
            if el is None:
                raise SystemExit(f"cena {idx}: reação '{est}': alvo '{alvo}' não é id de elemento desta cena")
            st = el.estado(t0)
            px, py = st["x"] + st["_dx"] / self.cw, st["y"] + st["_dy"] / self.ch
            if el.tipo in PERSONAGENS:   # mira no rosto, não na barriga
                py -= {"pipo": 145, "humano": 255, "bicho": 90}[el.tipo] * st.get("escala", 1) / self.ch
        else:
            px, py = alvo
        r = {"estilo": est, "t0": t0, "dur": dur, "alvo": (px, py), "el": el.id if el else None,
             "forca": a.get("forca", 1.0), "texto": a.get("texto", "*para tudo*"), "texto_y": a.get("texto_y", 0.1)}
        self.reacoes.append(r)
        if est == "boom":
            self.congela.append((t0 + 0.12, 0.4))
        elif est in ("disco", "grilo"):
            self.congela.append((t0, dur))
        nome = a.get("som", cfg["som"])
        if nome:
            corte = cfg["corte"] if "som" not in a else None
            if a.get("som_dur"):
                corte = (a["som_dur"], 0.3)
            spec = [som(nome), 0, corte[0], corte[1]] if corte else som(nome)
            self.sons.append([spec, round(t0 + a.get("som_atraso", 0), 3), a.get("volume", 0.8)])


# ======================= efeitos transitórios =======================
def efeitos_el(el, t):
    sx = sy = 1.0; dx = dy = 0.0; alpha = 1.0; extra = {}
    for tipo, t0, p in el.efeitos:
        u = t - t0
        if u < 0:
            continue
        if tipo == "squash" and u < 0.45:
            f = p.get("forca", 0.25) * math.exp(-u * 9) * math.cos(u * 32)
            sx *= 1 + f; sy *= 1 - f
        elif tipo == "soco" and u < 0.35:
            f = p.get("forca", 0.25) * math.exp(-u * 12)
            sx *= 1 + f; sy *= 1 + f
        elif tipo == "pula" and u < 0.45:
            dy -= p.get("altura", 120) * math.sin(math.pi * u / 0.45)
        elif tipo == "treme" and u < (p.get("dur") or 0.4):
            f = p.get("forca", 14) * (1 - u / (p.get("dur") or 0.4))
            dx += math.sin(u * 95) * f; dy += math.cos(u * 77) * f * 0.6
        elif tipo == "pisca" and p.get("brilho"):   # em vez de sumir: halo pulsando
            d = p.get("dur") or 99
            if u < d - 1e-3:
                k = 0.5 - 0.5 * math.cos(math.pi * u / p.get("ritmo", 0.25))
                k *= clamp(u / 0.1) * clamp((d - u) / 0.15)
                if k > extra.get("_brilho", 0):
                    extra["_brilho"] = k; extra["_cor_brilho"] = p.get("cor")
                sx *= 1 + 0.045 * k; sy *= 1 + 0.045 * k
        elif tipo == "pisca":
            d = p.get("dur") or 99
            if u < d - 1e-3 and int(u / p.get("ritmo", 0.25) + 1e-6) % 2 == 1:
                alpha = 0.0
        elif tipo == "mastiga" and u < (p.get("dur") or 1.0):
            extra["boca_abre"] = 0.5 + 0.5 * math.sin(u * 2 * math.pi * p.get("ritmo", 4))
            f = 0.06 * math.sin(u * 2 * math.pi * p.get("ritmo", 4))
            sx *= 1 + f; sy *= 1 - f
    return sx, sy, dx, dy, alpha, extra


def reacao_ativa(c, tr):
    for r in c.reacoes:
        if r["t0"] <= tr < r["t0"] + r["dur"]:
            return r, tr - r["t0"]
    return None, 0.0


def reacao_cam(r, u):
    """(multiplicador de zoom, peso do centro no alvo, tremor dx, dy, flash) da reação no instante u (s desde o início)."""
    e, f, d = r["estilo"], r["forca"], r["dur"]
    zm, w, sx, sy, fl = 1.0, 0.0, 0.0, 0.0, 0.0
    if e == "boom":
        k = ease_out(clamp(u / 0.12)); zm = 1 + 0.8 * f * k; w = k
        if u < 0.55:
            g = 9 * f * (1 - u / 0.55); sx = math.sin(u * 90) * g; sy = math.cos(u * 73) * g
    elif e == "triste":
        k = ease_in_out(clamp(u / d)); zm = 1 + 0.18 * f * k; w = k * 0.8
    elif e == "dramatico":
        n = 0 if u < d * 0.42 else (1 if u < d * 0.875 else 2)   # 3 cortes secos, no ritmo do "dun dun dunnn"
        zm = (1.3, 1.8, 2.5)[n] ** f; w = 1.0
    elif e == "ohh":
        zm = 1 + 0.14 * f * math.exp(-u * 7) * clamp(u / 0.03); w = 0.5
    elif e == "grilo":
        k = ease_in_out(clamp(u / d)); zm = 1 + 0.07 * f * k; w = k * 0.6
    elif e == "fa":
        zm = 1 + 0.45 * f; w = 1.0
        if u < 0.5:
            g = 24 * f * (1 - u / 0.5); sx = math.sin(u * 97 + 1) * g; sy = math.cos(u * 81) * g
        fl = max(0.0, 1 - u / 0.14)
    return zm, w, sx, sy, fl


def visivel(c, z):
    """Fração do mundo da cena que a câmera mostra (largura, altura) com o zoom z. No 9:16 é 1/z nos dois eixos, como sempre."""
    k = z * c.base
    return min(1.0, TW / (k * c.cw)), min(1.0, TH / (k * c.ch))


def camera(c, t, tr=None):
    tr = t if tr is None else tr
    z = c.cam["zoom"](t) * (1 + c.d.get("deriva", 0.025) * clamp((t - c.t0) / 4))
    cx, cy, rot = c.cam["cx"](t), c.cam["cy"](t), c.cam["rot"](t)
    dx = dy = 0.0; flash = 0.0
    r, u = reacao_ativa(c, tr)
    if r:
        zm, w, dx, dy, flash = reacao_cam(r, u)
        z *= zm
        vx, vy = visivel(c, z)
        px = clamp(r["alvo"][0], vx / 2, 1 - vx / 2); py = clamp(r["alvo"][1], vy / 2, 1 - vy / 2)   # não mostra fora do cenário
        cx += (px - cx) * w; cy += (py - cy) * w
    for tipo, t0, p in c.efeitos + [e for el in c.els for e in el.efeitos if e[0] == "treme_cam"]:
        u = t - t0
        if u < 0:
            continue
        if tipo == "soco" and u < 0.4:
            z *= 1 + p.get("forca", 0.12) * math.exp(-u * 10) * (1 if u > 0.02 else u / 0.02)
        elif tipo in ("treme", "treme_cam") and u < (p.get("dur") or 0.4):
            f = p.get("forca", 18) * (1 - u / (p.get("dur") or 0.4))
            dx += math.sin(u * 83 + 1) * f; dy += math.cos(u * 71) * f
        elif tipo == "flash" and u < (p.get("dur") or 0.15):
            flash = 1 - u / (p.get("dur") or 0.15)
    return z, cx, cy, rot, dx, dy, flash


# ======================= roteiro inteiro =======================
class Filme:
    def __init__(self, work, cfg=None, timing=None):
        """`cfg`/`timing` opcionais: os moldes validam a cena na memória (sem arquivos), ver rosto_coberto()."""
        self.work = work
        self.cfg = cfg if cfg is not None else json.load(open(os.path.join(work, "cenas.json"), encoding="utf-8"))
        # virada para o inglês (07/12): guarda o bruto (para achar as cenas com texto por idioma) e resolve pelo PIPO_LANG
        self.textos = IDI.carregar_textos(work)
        self.cfg_bruto = self.cfg
        self.lang = IDI.lang()
        self.cfg = IDI.resolve_textos(self.cfg, self.lang, self.textos)
        timing = timing if timing is not None else json.load(open(os.path.join(work, "timing.json")))
        self.rel = Relogio(timing)
        # estilo visual (kit2d/estilos): sem "estilo" (ou "pipopop") = comportamento de sempre
        self.estilo = ES.carregar(self.cfg.get("estilo"))
        SFX_ESTILO.clear()
        if self.estilo:
            SFX_ESTILO.update(self.estilo.SFX)
            BASE_SOMBRA.update(getattr(self.estilo, "BASE_SOMBRA", {}))
        total = timing.get("total", self.rel.fim)
        self.N = int(math.ceil((max(total, self.rel.fim) + self.cfg.get("cauda", CAUDA)) * FPS))
        self.cenas = []
        desde = 0.0
        for i, c in enumerate(self.cfg["cenas"]):
            c.setdefault("paleta", self.cfg.get("paleta"))
            cena = Cena(c, self.rel, desde, i)
            if self.cenas and cena.t0 <= self.cenas[-1].t0:
                raise SystemExit(f"cena {i} começa em {cena.t0:.2f}s, antes da cena anterior: ponha as cenas em ordem")
            self.cenas.append(cena); desde = cena.t0
        self.cenas[0].t0 = 0.0
        for i, c in enumerate(self.cenas):   # início/fim de cada cena (Ken Burns do fundo_foto)
            c.d["_t0"] = c.t0; c.d["_t1"] = self.cenas[i + 1].t0 if i + 1 < len(self.cenas) else self.N / FPS
        self.congela = [z for c in self.cenas for z in c.congela]

    # ---------------- ROSTO COBERTO (02/12: uma carteira/cadeira ficou na frente do rosto de uma criança e passou em todas as checagens por caixa)
    def rosto_coberto(self, limite=LIMITE_ROSTO, amostras=3):
        """Checagem por PIXEL: para cada personagem com rosto, desenha SÓ o que vem depois dele na ordem de desenho (elementos de trás, depois o primeiro plano do
        cenário, depois os elementos do topo) numa camada transparente e mede que fração da elipse do rosto fica coberta (alfa >= 50%).
        Amostra `amostras` quadros por cena (início, meio, fim). Exceção declarada: `permite_sobre_rosto: true` no elemento que cobre, no personagem coberto
        ou na cena (true, ou lista de ids de personagens cobertos). Devolve [{"cena", "t", "cobre", "rosto", "frac"}] com frac > limite (o pior de cada par)."""
        achados = {}
        for c in self.cenas:
            t1 = c.d.get("_t1", c.t0 + 1.0); dur = max(0.2, t1 - c.t0)
            tempos = [c.t0 + min(0.7, 0.3 * dur), c.t0 + dur / 2, t1 - min(0.15, 0.1 * dur)][:max(1, amostras)]
            permite = c.d.get("permite_sobre_rosto", False)
            if permite is True:
                continue
            for t in tempos:
                for r in self._rosto_cena(c, t, limite):
                    if isinstance(permite, (list, tuple)) and r["rosto"] in permite:
                        continue
                    k = (r["cena"], r["cobre"], r["rosto"])
                    if k not in achados or r["frac"] > achados[k]["frac"]:
                        achados[k] = r
        return sorted(achados.values(), key=lambda r: (r["cena"], -r["frac"]))

    def _cam_ctx(self, ctx, c, t, ox=0, oy=0):
        z, cx, cy, rot, sdx, sdy, _ = camera(c, t, t)
        ctx.identity_matrix(); ctx.translate(-ox, -oy)
        ctx.translate(TW / 2 + sdx, TH / 2 + sdy); ctx.scale(z * c.base, z * c.base); ctx.rotate(math.radians(rot)); ctx.translate(-cx * c.cw, -cy * c.ch)

    def _rosto_cena(self, c, t, limite):
        E.set_boil(int(t * FPS))
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH); ctx = cairo.Context(surf)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        self._cam_ctx(ctx, c, t)
        self._rea = reacao_ativa(c, t)
        caixas = {}
        for el in c.els:                      # só para obter as caixas na tela (sem o cenário, que é a parte cara)
            self.elemento(ctx, el, t, c, caixas)
        atras = [el for el in c.els if el.d.get("camada", "meio" if el.tipo in ATRAS_DA_FRENTE else "topo") == "meio"]
        ordem = atras + ["__frente__"] + [el for el in c.els if el not in atras]
        boxes = {}
        for (eid, parte, tipo, entrou, pode), b in caixas.items():
            boxes.setdefault(eid, {})[parte] = b
        nome_cen = c.d.get("cenario", "chapado"); seed = c.idx * 13 + 1
        out = []
        for B in c.els:
            if B.tipo not in PERSONAGENS or "/" in B.id:
                continue
            fb = boxes.get(B.id, {}).get("rosto")
            if not fb:
                continue
            x0, y0, x1, y1 = fb[0] * TW, fb[1] * TH, fb[2] * TW, fb[3] * TH
            ix0, iy0, ix1, iy1 = max(0, int(x0)), max(0, int(y0)), min(TW, int(x1) + 1), min(TH, int(y1) + 1)
            if ix1 - ix0 < 4 or iy1 - iy0 < 4:
                continue
            gx, gy = np.meshgrid(np.arange(ix0, ix1) + 0.5, np.arange(iy0, iy1) + 0.5)
            ex, ey, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, max(1.0, (x1 - x0) / 2), max(1.0, (y1 - y0) / 2)
            mask = ((gx - ex) / rx) ** 2 + ((gy - ey) / ry) ** 2 <= 1.0
            area = int(mask.sum())
            if area < 0.3 * math.pi * rx * ry or B.d.get("permite_sobre_rosto"):
                continue                       # rosto quase todo fora do quadro (ou exceção declarada)
            depois = ordem[ordem.index(B) + 1:]
            layer = cairo.ImageSurface(cairo.FORMAT_ARGB32, ix1 - ix0, iy1 - iy0); lc = cairo.Context(layer)
            lc.set_line_cap(cairo.LINE_CAP_ROUND); lc.set_line_join(cairo.LINE_JOIN_ROUND)
            cobertos = []
            for L in depois:
                if L == "__frente__":
                    if c.d.get("fundo_foto") or (self.estilo and c.d.get("fundo_estilo", True) is not False):
                        continue          # com estilo ligado o primeiro plano do cenário não é desenhado (camadas()): não pode cobrir rosto (06/12)
                    nome = f"cenário (primeiro plano de '{nome_cen}')"
                else:
                    nome = L.id
                    if L.d.get("permite_sobre_rosto"):
                        continue
                    bb = boxes.get(L.id)
                    if bb:                     # filtro barato: a caixa do elemento nem encosta no rosto
                        if not any(v and v[0] * TW < x1 and v[2] * TW > x0 and v[1] * TH < y1 and v[3] * TH > y0 for v in bb.values()):
                            continue
                lc.save(); lc.set_operator(cairo.OPERATOR_CLEAR); lc.paint(); lc.restore()
                self._cam_ctx(lc, c, t, ix0, iy0)
                if L == "__frente__":
                    # só os OBJETOS da frente do cenário: cenario_frente() também pinta tinta de luz (MULTIPLY) e halos na tela toda, que não escondem rosto
                    fr = C2.frente_de(nome_cen) if nome_cen in C2.CENARIOS else None
                    if fr and c.d.get("frente", True) is not False:
                        lc.save(); fr(lc, C2.Estado(nome_cen, c.pal, t, c.d, seed)); lc.restore()
                else:
                    self.elemento(lc, L, t, c, {})
                layer.flush()
                al = np.ndarray((iy1 - iy0, ix1 - ix0, 4), np.uint8, layer.get_data())[..., 3] >= 128
                cov = al & mask
                n = int(cov.sum())
                if n:
                    cobertos.append((nome, n / area, cov))
            if not cobertos:
                continue
            uniao = np.zeros_like(mask)
            for _, _, cv in cobertos:
                uniao |= cv
            fu = int(uniao.sum()) / area
            top = max(cobertos, key=lambda x: x[1])
            if top[1] > limite:
                for nome, f, _ in cobertos:
                    if f > limite:
                        out.append(dict(cena=c.idx, t=round(t, 2), cobre=nome, rosto=B.id, frac=round(f, 3)))
            elif fu > limite:
                nome = top[0] + (f" (+{len(cobertos) - 1} elemento(s))" if len(cobertos) > 1 else "")
                out.append(dict(cena=c.idx, t=round(t, 2), cobre=nome, rosto=B.id, frac=round(fu, 3)))
        return out

    def tempo(self, fr):
        t = (fr - 1) / FPS
        for t0, d in self.congela:
            if t0 <= t < t0 + d:
                return t0, True
        return t, False

    def cena_em(self, t):
        c = self.cenas[0]
        for x in self.cenas:
            if x.t0 <= t + 1e-6:
                c = x
        return c

    def pos(self, ref, t, c):
        if isinstance(ref, str):
            el = next((e for e in c.els if e.id == ref), None)
            if el is None:
                raise SystemExit(f"fluxo: elemento '{ref}' não existe nesta cena")
            st = el.estado(t); return st["x"] * c.cw + st["_dx"], st["y"] * c.ch + st["_dy"]
        return ref[0] * c.cw, ref[1] * c.ch

    def quadro(self, fr, ctx, tex):
        t, frozen = self.tempo(fr)
        treal = (fr - 1) / FPS   # tempo real (as reações continuam andando durante o congela)
        c = self.cena_em(t)
        trn = c.d.get("transicao"); u = (t - c.t0) / c.d.get("transicao_dur", F.DUR_TRANSICAO.get(trn, 0.25))
        prev = None
        if trn and c.idx > 0 and 0 <= u < 1:
            if trn not in F.TRANSICOES:
                raise SystemExit(f"cena {c.idx}: transicao '{trn}' não existe. Use: {', '.join(F.TRANSICOES)}")
            prev = self.ultimo_quadro(c.idx - 1, c.t0 - 1 / FPS)
        E.set_boil(int(t * FPS))
        caixas, flash, rea, ru = self.desenha_cena(ctx, c, t, treal)
        ctx.identity_matrix()
        if c.d.get("luz_foco"):   # 11/12: ponto de luz no foco do espectador (docs/sistema/estilos_polimento.md)
            luz_foco(ctx, c.d["luz_foco"])
        if prev is not None:
            F.transicao(ctx, trn, prev, u, c.pal, seed=c.idx * 13 + 1, opts=c.d)
        if rea:
            reacao_tela(ctx, rea, ru, treal)
        if flash > 0:
            ctx.set_source_rgba(1, 1, 1, flash * 0.85); ctx.paint()
        E.aplica_textura(ctx, tex, int(t * FPS))
        return caixas

    def ultimo_quadro(self, idx, t):
        """Último quadro da cena anterior (sem textura), guardado para a transição do corte."""
        if getattr(self, "_prev", (None,))[0] != idx:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH); cp = cairo.Context(surf)
            cp.set_line_cap(cairo.LINE_CAP_ROUND); cp.set_line_join(cairo.LINE_JOIN_ROUND)
            E.set_boil(int(t * FPS))
            self.desenha_cena(cp, self.cenas[idx], t, t); surf.flush()
            self._prev = (idx, surf)
        return self._prev[1]

    def desenha_cena(self, ctx, c, t, treal):
        z, cx, cy, rot, sdx, sdy, flash = camera(c, t, treal)
        rea, ru = reacao_ativa(c, treal)
        ctx.identity_matrix()
        ctx.translate(TW / 2 + sdx, TH / 2 + sdy); ctx.scale(z * c.base, z * c.base); ctx.rotate(math.radians(rot)); ctx.translate(-cx * c.cw, -cy * c.ch)
        caixas = {}
        self._rea = (rea, ru)
        self.camadas(ctx, c, t, caixas)
        return caixas, flash, rea, ru

    def camadas(self, ctx, c, t, caixas):
        """Fundo -> chuva -> meio (personagens) -> frente do cenário -> brilho da cena -> topo (textos, cartões)."""
        nome_cen = c.d.get("cenario", "chapado")
        seed = c.idx * 13 + 1
        est = self.estilo if (self.estilo and not c.d.get("fundo_foto") and c.d.get("fundo_estilo", True) is not False) else None
        if est:     # fundo do estilo, ligado a cena["lugar"]
            est.fundo(ctx, t, c.d); est.pos_camada(ctx, t, "fundo", cena=c.d)
        elif c.d.get("fundo_foto"):     # foto real em tela cheia (Ken Burns, estilo, parallax): kit2d/fundos.py
            F.foto(ctx, c.pal, t, c.d, seed=seed)
        elif E.MISTO and nome_cen in ("chapado", "celular"):   # misto: cor sólida + círculo grande, sem padrão animado
            MC.chapado(ctx, c.pal, t, c.d, seed=seed)
        else:
            B.cenario(ctx, nome_cen, c.pal, t, c.d, seed=seed)
        ch = c.d.get("chuva")
        if ch and (ch == "tela" or nome_cen not in C2.CHUVA_JANELA):   # chuva caindo na tela toda (atrás dos personagens)
            C2.chuva_tela(ctx, t, c.d.get("chuva_forca", 1.0), seed, c.d.get("vida", True) is not False)
        atras = [el for el in c.els if el.d.get("camada", "meio" if el.tipo in ATRAS_DA_FRENTE else "topo") == "meio"]
        for el in atras:
            self.elemento(ctx, el, t, c, caixas)
        if est:
            est.pos_camada(ctx, t, "primeiro_plano", cena=c.d)
        elif not c.d.get("fundo_foto"):
            C2.cenario_frente(ctx, nome_cen, c.pal, t, c.d, seed=seed)
        b = c.cam["brilho"](t)
        if abs(b - 1) > 0.005:
            aplica_brilho(ctx, b)
        for el in c.els:
            if el not in atras:
                self.elemento(ctx, el, t, c, caixas)

    def split(self, ctx, el, st, t, c, caixas):
        """Tela dividida: 2 ou 3 painéis lado a lado (ou empilhados), cada um com a sua mini-cena recortada e escalada."""
        n = len(el.paineis); pilha = st.get("direcao", "lado") == "pilha"
        Wd = st.get("largura", 960); Hd = st.get("altura", 900 if not pilha else 940)
        x0, y0 = -Wd / 2, -Hd / 2
        ctx.rectangle(x0 + 14, y0 + 16, Wd, Hd); ctx.set_source_rgba(*E.INK, 0.3); ctx.fill()   # sombra chapada
        rects = []
        for i, p in enumerate(el.paineis):
            rx, ry, rw, rh = (x0, y0 + i * Hd / n, Wd, Hd / n) if pilha else (x0 + i * Wd / n, y0, Wd / n, Hd)
            rects.append((rx, ry, rw, rh))
            fx, fy = p.d.get("foco", [0.5, 0.42])
            k = max(rw / W, rh / H) * p.d.get("zoom", 1.0 if pilha else 1.35)
            vw, vh = rw / k / W / 2, rh / k / H / 2   # meia janela visível (fração da mini-cena): não mostra fora dela
            fx = clamp(fx, vw, 1 - vw) if vw < 0.5 else 0.5; fy = clamp(fy, vh, 1 - vh) if vh < 0.5 else 0.5
            ctx.save(); ctx.rectangle(rx, ry, rw, rh); ctx.clip()
            ctx.translate(rx + rw / 2, ry + rh / 2); ctx.scale(k, k); ctx.translate(-fx * W, -fy * H)
            sub = {}
            self.camadas(ctx, p, t, sub)
            ctx.restore()
            for kk, v in sub.items():
                caixas[(f"{el.id}/{kk[0]}",) + kk[1:]] = v
        lw = st.get("contorno", 16)
        for rx, ry, rw, rh in rects:   # contorno grosso entre os painéis
            ctx.rectangle(rx, ry, rw, rh)
        ctx.set_source_rgb(*E.INK); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.stroke()
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        txt = []
        for (rx, ry, rw, rh), p in zip(rects, el.paineis):   # rótulos (VOCÊ / VIZINHO)
            rot = p.d.get("rotulo")
            if rot:
                tam = st.get("tam_rotulo", 58)
                tw = min(E.medir(ctx, rot, tam), rw - 90)
                cor = hexc(p.d["cor_rotulo"]) if p.d.get("cor_rotulo") else p.pal[2]
                yy = ry + 30 + tam * 0.7 if p.d.get("rotulo_pos", "cima") == "cima" else ry + rh - 30 - tam * 0.7
                E.forma(ctx, E.pts_ret(rx + rw / 2 - tw / 2 - 30, yy - tam * 0.68, tw + 60, tam * 1.36, tam * 0.45), cor, seed=el.seed + len(txt))
                txt.append(E.texto(ctx, rot, rx + rw / 2, yy, tam, cor=E.BRANCO, max_w=rw - 90))
        if st.get("meio") and n == 2:   # selo no meio da divisão ("VS")
            mx, my = (0, 0)
            E.forma(ctx, E.pts_elipse(mx, my, 78, 78, 22), c.pal[2], seed=el.seed + 9)
            txt.append(E.texto(ctx, st["meio"], mx, my, 64, max_w=120))
        tb = (min(b[0] for b in txt), min(b[1] for b in txt), max(b[2] for b in txt), max(b[3] for b in txt)) if txt else None
        return {"corpo": (x0, y0, x0 + Wd, y0 + Hd), "texto": tb}

    def elemento(self, ctx, el, t, c, caixas):
        if True:
            st = el.estado(t)
            if st.get("_vis", 1) < 0.5 or st.get("alpha", 1) <= 0.01:
                return
            if el.tipo == "fluxo":
                self.fluxo(ctx, el, st, t, c); return
            if el.tipo == "bicho" and "x" in el.tr:   # velocidade (px/s) para o bicho andar sozinho quando se move
                st["_vel"] = (el.tr["x"](t) - el.tr["x"](t - 0.05)) * c.cw / 0.05
            sx, sy, dx, dy, alpha, extra = efeitos_el(el, t)
            st.update(extra)
            rea, ru = getattr(self, "_rea", (None, 0))
            if rea and rea["estilo"] == "grilo" and el.id == rea["el"]:
                st["_pisca"] = 1.0 if (0.3 <= ru / rea["dur"] * 1.2 < 0.42 or 0.72 <= ru / rea["dur"] * 1.2 < 0.84) else 0.0
            a = st.get("alpha", 1) * alpha
            if a <= 0.01:
                return
            self.sombra_contato(ctx, el, st, a, dx, dy)
            ctx.save()
            ctx.translate(st["x"] * c.cw + st["_dx"] + dx, st["y"] * c.ch + st["_dy"] + dy)
            ctx.rotate(math.radians(st.get("rot", 0)))
            s = st.get("escala", 1) * st["_pop"]
            if el.tipo in PERSONAGENS and st.get("respira", True):
                sy *= 1 + 0.014 * math.sin(t * 2.6 + el.seed)
            if el.d.get("espelha"):
                sx = -sx
            ctx.scale(math.copysign(max(1e-3, abs(s * sx)), s * sx), max(1e-3, s * sy) if sy > 0 else 1e-3)   # espelha: sx negativo vale (antes sumia)
            glow = st.get("_brilho", 0)
            if a < 0.99 or glow > 0.01:
                ctx.push_group()
            if el.tipo == "split":
                bx = self.split(ctx, el, st, t, c, caixas)
            elif el.tipo == "pipo":
                bx = B.desenha_pipo(ctx, st, t, el.seed)
                acc = el.d.get("acessorio", self.estilo.ACESSORIO_PIPO if self.estilo else None)
                if acc:   # UM acessorio por cima do mesmo modelo da Pipo (kit2d/estilos/acessorios.py)
                    for _a in str(acc).split("+"):   # 'chapeu_detetive+rolhas_espuma' = chapeu e rolhas juntos (C 22/12)
                        ACC.desenhar(ctx, _a, ACC.ancora_pipo(st, t), 1.0)
            elif el.tipo == "humano":
                bx = B.desenha_humano(ctx, st, t, el.seed)
            elif el.tipo in B.DESENHOS:
                bx = B.DESENHOS[el.tipo](ctx, st, t, c.pal, el.seed)
            else:
                raise SystemExit(f"tipo desconhecido '{el.tipo}'. Tipos: pipo, humano, fluxo, {', '.join(B.DESENHOS)}")
            if glow > 0.01:   # pisca com brilho: halo atrás do elemento e o próprio elemento clareando
                pat = ctx.pop_group()
                halo_elemento(ctx, (bx or {}).get("corpo"), glow * a, st.get("_cor_brilho"), t)
                ctx.set_source(pat); ctx.paint_with_alpha(a)
                ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_rgba(1, 0.95, 0.75, 0.28 * glow * a); ctx.mask(pat); ctx.restore()
            elif a < 0.99:
                ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
            entrou = st["_pop"] > 0.98 and abs(st["_dx"]) < 2 and abs(st["_dy"]) < 2 and a > 0.5
            for k, b in (bx or {}).items():
                if b:
                    caixas[(el.id, k, el.tipo, entrou, bool(el.d.get("pode_sobrepor")))] = dev_box(ctx, b)
            ctx.restore()

    def sombra_contato(self, ctx, el, st, a, dx, dy):
        """Elipse escura suave (alpha ~0,35, borda desfocada) na base de personagem/objeto apoiado. Fica no chão quando ele pula (dy < 0)."""
        if not SOMBRA_CONTATO or self.cfg.get("sombra_contato", True) is False or el.d.get("flutua") or el.d.get("sombra") is False:
            return
        spec = BASE_SOMBRA.get(el.tipo)
        if not spec or (el.tipo == "pernilongo" and not st.get("pousado")):
            return
        by, hw = spec
        if el.tipo == "pipo" and st.get("forma") == "pipoca":   # pipoca: pés em ~+200 e corpo mais largo
            by, hw = 205, 190
        elif el.tipo == "pipo" and st.get("_estouro") is not None and st["_t"] >= st["_estouro"]:   # estourou na cena: desenhada +88 (mesmos pés da espiga), corpo mais largo
            by, hw = 290, 190
        k = 1.0; ang = math.radians(st.get("rot", 0))
        if el.tipo == "humano" and st.get("pose") in ("deitado", "caido"):   # corpo deitado: elipse comprida sob o corpo
            by, hw = 262, 380
            k = 1.0
        s = st.get("escala", 1) * st["_pop"]
        alt = max(0.0, -dy)                       # quanto pulou: a sombra encolhe e clareia
        enc = 1.0 / (1.0 + alt / 160.0)
        ctx.save()
        ctx.translate(st["x"] * el.cena.cw + st["_dx"] + dx, st["y"] * el.cena.ch + st["_dy"])
        ctx.rotate(ang)
        ctx.scale(abs(s), abs(s))
        ctx.translate(hw * 0 + (st.get("_sombra_dx", 0)), by + el.d.get("sombra_dy", 0))
        rx = hw * (el.d.get("sombra_larg", 1.0)) * enc; ry = max(6.0, rx * (0.26 if el.tipo == "humano" else 0.2))
        ctx.scale(rx, ry)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        al = SOMBRA_ALPHA * min(1.0, a) * enc
        g.add_color_stop_rgba(0, 0.03, 0.0, 0.08, al); g.add_color_stop_rgba(0.55, 0.03, 0.0, 0.08, al * 0.75); g.add_color_stop_rgba(1, 0.03, 0.0, 0.08, 0)
        ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill()
        ctx.restore()

    def fluxo(self, ctx, el, st, t, c):
        """Folhinhas/objetos voando de um elemento para outro (o celular comendo o calendário)."""
        x0, y0 = self.pos(st["de"], t, c); x1, y1 = self.pos(st["para"], t, c)
        ritmo = st.get("ritmo", 7.0); vida = st.get("vida", 0.75)
        tin = el.t_entra if not el.tr.get("_vis") else next((tw[0] for tw in el.tr["_vis"].tw if tw[2] == 1), c.t0)
        tin -= st.get("adianta", 0)
        i0 = int((t - vida - tin) * ritmo)
        for i in range(max(0, i0), int((t - tin) * ritmo) + 1):
            nasc = tin + i / ritmo; u = (t - nasc) / vida
            if not 0 <= u <= 1:
                continue
            r = (el.seed + i * 977) % 1000 / 1000
            mx, my = (x0 + x1) / 2 + (r - 0.5) * 500, min(y0, y1) - 180 - r * 120
            e = u * u * (3 - 2 * u)
            px = (1 - e) ** 2 * x0 + 2 * (1 - e) * e * mx + e * e * x1
            py = (1 - e) ** 2 * y0 + 2 * (1 - e) * e * my + e * e * y1
            ctx.save(); ctx.translate(px, py); ctx.rotate(u * 7 * (r - 0.5) * 2 + r)
            s = st.get("escala", 1) * (1 - 0.75 * e ** 2); ctx.scale(s, s)
            B.desenha_folhinha(ctx, int(1 + r * 30), hexc(st.get("cor", "#E8352A")), el.seed + i)
            ctx.restore()


def aplica_brilho(ctx, b):
    """Brilho da cena (0 a 2): abaixo de 1 escurece para a noite (0 = quase breu), acima de 1 clareia (tela/screen)."""
    ctx.save(); ctx.identity_matrix()
    if b < 1:
        ctx.set_source_rgba(0.03, 0.02, 0.09, clamp(1 - b) * 0.9); ctx.paint()
    else:
        ctx.set_operator(cairo.OPERATOR_SCREEN); ctx.set_source_rgba(1, 0.97, 0.88, clamp(b - 1) * 0.6); ctx.paint()
    ctx.restore()


def halo_elemento(ctx, corpo, k, cor, t):
    """Halo pulsando atrás do elemento (pisca com brilho) e 4 estrelinhas girando em volta."""
    if not corpo:
        return
    x0, y0, x1, y1 = corpo
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = max(60, math.hypot(x1 - x0, y1 - y0) * 0.62)
    c = hexc(cor) if cor else (1.0, 0.86, 0.35)
    g = cairo.RadialGradient(cx, cy, r * 0.2, cx, cy, r)
    g.add_color_stop_rgba(0, *c, 0.85 * k); g.add_color_stop_rgba(0.55, *c, 0.4 * k); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.fill()
    for i in range(4):
        a = t * 1.3 + i * math.pi / 2; rr = r * 0.78; px, py = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.8
        s = (16 + 14 * k) * (0.7 + 0.3 * math.sin(t * 6 + i))
        pts = [(px + math.cos(j * math.pi / 4) * (s if j % 2 == 0 else s * 0.3), py + math.sin(j * math.pi / 4) * (s if j % 2 == 0 else s * 0.3)) for j in range(8)]
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.9, k); ctx.fill_preserve(); ctx.set_source_rgba(*E.INK, k); ctx.set_line_width(3); ctx.stroke()


def _vinheta(ctx, a, cor=(0, 0, 0)):
    g = cairo.RadialGradient(TW / 2, TH * 0.45, TH * 0.28, TW / 2, TH * 0.45, TH * 0.78)
    g.add_color_stop_rgba(0, *cor, 0); g.add_color_stop_rgba(1, *cor, a)
    ctx.set_source(g); ctx.paint()


def luz_foco(ctx, lf):
    """Luz no foco (11/12, fila do motor; reel @pedrobarros.ia + plateia do C de 12/12: 'o olho não tem para onde ir').
    lf = {"x": 0-1, "y": 0-1, "raio": fração da altura (padrão 0.22), "forca": 0-1 escurecimento das bordas (padrão 0.28),
          "cor": [r,g,b] da sombra (padrão marrom quente; nunca cinza)}. Clareia levemente o centro e escurece o resto."""
    x, y = float(lf.get("x", 0.5)) * TW, float(lf.get("y", 0.45)) * TH
    r = float(lf.get("raio", 0.22)) * TH; a = clamp(float(lf.get("forca", 0.28)))
    cor = tuple(lf.get("cor", (0.10, 0.05, 0.03)))
    g = cairo.RadialGradient(x, y, r * 0.6, x, y, max(TW, TH) * 0.62)   # it.2: alcance menor (antes a sombra nem chegava aos cantos)
    g.add_color_stop_rgba(0, *cor, 0); g.add_color_stop_rgba(0.4, *cor, a * 0.6); g.add_color_stop_rgba(0.8, *cor, a); g.add_color_stop_rgba(1, *cor, a)
    ctx.set_source(g); ctx.paint()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    h = cairo.RadialGradient(x, y, 0, x, y, r)
    h.add_color_stop_rgba(0, 1, 0.95, 0.85, a * 0.22); h.add_color_stop_rgba(1, 1, 0.95, 0.85, 0)
    ctx.set_source(h); ctx.paint(); ctx.restore()


def _tinge(ctx, op, cor, a):
    ctx.save(); ctx.set_operator(op); ctx.set_source_rgb(*cor); ctx.paint_with_alpha(a); ctx.restore()


def reacao_tela(ctx, r, u, tr):
    """Cor, vinheta, linhas de impacto e texto da reação (em coordenadas de tela, por cima do cenário)."""
    e = r["estilo"]
    if e == "boom":
        k = clamp(u / 0.12)
        _tinge(ctx, cairo.OPERATOR_OVERLAY, (0.95, 0.12, 0.08), 0.45 * k)
        _vinheta(ctx, 0.7 * k)
    elif e == "disco":
        k = clamp(u / 0.08)
        _tinge(ctx, cairo.OPERATOR_HSL_SATURATION, (0.5, 0.5, 0.5), 0.9 * k)
        _vinheta(ctx, 0.35 * k)
        if r["texto"] and u > 0.1:
            p = ease_out_back(clamp((u - 0.1) / 0.18), 2.0)
            ctx.save(); ctx.translate(TW / 2, TH * r["texto_y"]); ctx.rotate(math.radians(-3)); ctx.scale(max(1e-3, p), max(1e-3, p))
            ctx.select_font_face(E.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(88)
            tw = min(ctx.text_extents(r["texto"])[2], TW * 0.78)
            pts = E.pts_ret(-tw / 2 - 44, -78, tw + 88, 156, r=40)   # tarja escura: lê por cima de qualquer coisa
            E.forma(ctx, pts, E.INK, sombra=True, seed=7)
            E.texto(ctx, r["texto"], 0, 0, 88, contorno=None, sombra=False, max_w=TW * 0.78); ctx.restore()
    elif e == "triste":
        k = clamp(u / 0.3)
        _tinge(ctx, cairo.OPERATOR_HSL_SATURATION, (0.5, 0.5, 0.5), 0.8 * k)
        _tinge(ctx, cairo.OPERATOR_MULTIPLY, (0.45, 0.6, 1.0), 0.55 * k)
        _vinheta(ctx, 0.6 * k, (0.02, 0.04, 0.15))
    elif e == "dramatico":
        _tinge(ctx, cairo.OPERATOR_OVERLAY, (0.2, 0.15, 0.3), 0.35)
        _vinheta(ctx, 0.55)
    elif e == "ohh":
        k = clamp(u / 0.06) * clamp((r["dur"] - u) / 0.15)
        _linhas_impacto(ctx, k, int(tr * FPS / 2))
    elif e == "grilo":
        _tinge(ctx, cairo.OPERATOR_HSL_SATURATION, (0.5, 0.5, 0.5), 0.35 * clamp(u / 0.3))
    elif e == "fa":
        _tinge(ctx, cairo.OPERATOR_OVERLAY, (1.0, 0.85, 0.2), 0.35 * max(0.0, 1 - u / 0.6))
        _vinheta(ctx, 0.5)


def _linhas_impacto(ctx, k, semente):
    """Linhas de mangá vindo das bordas para o centro (o miolo fica livre). Trocam a cada 2 quadros."""
    import random
    rnd = random.Random(semente)
    cx, cy = TW / 2, TH * 0.42
    n = 46
    for i in range(n):
        a = 2 * math.pi * (i + rnd.uniform(-0.35, 0.35)) / n
        r0 = TH * rnd.uniform(0.27, 0.36); r1 = TH * 0.9; lg = rnd.uniform(8, 22)
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        ctx.move_to(cx + ux * r0, cy + uy * r0)
        ctx.line_to(cx + ux * r1 + nx * lg, cy + uy * r1 + ny * lg)
        ctx.line_to(cx + ux * r1 - nx * lg, cy + uy * r1 - ny * lg)
        ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.95 * k); ctx.fill_preserve()
    ctx.set_line_width(4); ctx.set_source_rgba(*E.INK, 0.9 * k); ctx.stroke()


def dev_box(ctx, b):
    pts = [ctx.user_to_device(x, y) for x, y in ((b[0], b[1]), (b[2], b[1]), (b[0], b[3]), (b[2], b[3]))]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return [round(min(xs) / TW, 4), round(min(ys) / TH, 4), round(max(xs) / TW, 4), round(max(ys) / TH, 4)]


# ======================= render =======================
_F = {}


def _init(work):
    E.garante_fonte()
    _F["filme"] = Filme(work)
    _F["tex"], _F["tex_buf"] = E.textura()
    _F["surf"] = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH)


def _render(args):
    fr, destino = args
    surf = _F["surf"]; ctx = cairo.Context(surf)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    caixas = _F["filme"].quadro(fr, ctx, _F["tex"])
    surf.flush()
    a = np.ndarray((TH, TW, 4), np.uint8, surf.get_data())
    Image.fromarray(a[..., 2::-1].copy()).save(destino % fr if "%" in destino else destino, compress_level=1)
    return fr, {"|".join(map(str, k[:2])): [v, k[2], k[3], k[4]] for k, v in caixas.items()}


def qa_cena(filme, boxes):
    """Revisão por quadro: texto/rosto na faixa REAL da legenda (a do trecho na decupagem.json, kit/legenda.py; sem ela, o padrão
    "baixo" 0,72-0,80), fora da zona segura, textos sobrepostos. O compose fixa a posição pelo INÍCIO do bloco de palavras, que
    pode ter começado até ~1,2 s antes: protege as faixas de [t - 1,2, t]."""
    issues, out = [], {}
    ZL, ZT = FM.ZONA["legenda"], FM.ZONA["texto"]; avisou = set()
    decup = LEG.carrega(getattr(filme, "work", None))
    janelas = [(r["t0"], r["t0"] + r["dur"]) for c in filme.cenas for r in c.reacoes]
    em_reacao = lambda fr: any(a <= (fr - 1) / FPS < b for a, b in janelas)
    for fr, bx in boxes.items():
        out[fr] = {}
        textos = []
        t = (fr - 1) / FPS
        fx = LEG.faixas_no_intervalo(decup, t - 1.2, t) if FM.FORMATO == "9:16" else [(ZL["y0"], ZL["y1"])]   # 16:9: faixa fixa 0,80 a 0,93
        if FM.FORMATO == "16:9":
            cz = filme.cena_em(t)
            if camera(cz, t, t)[0] < 0.999 and cz.idx not in avisou:
                avisou.add(cz.idx)
                issues.append({"tipo": "camera_fora_do_mundo", "alvo": f"cena{cz.idx}", "frame": fr, "msg": "zoom < 1 no 16:9 mostra fora do mundo (laterais vazias): proibido o plano geral em cenário vertical"})
        for nome, (b, tipo, entrou, pode) in bx.items():
            el, parte = nome.split("|")
            if parte == "rosto":
                fb = [b[0], b[1], b[2], b[1] + (b[3] - b[1]) / 0.55]
                out[fr][("pipo_" if tipo == "pipo" else "rosto_") + el] = fb
                if LEG.na_faixa(b[1], b[3], fx):
                    issues.append({"tipo": "rosto_na_faixa_legenda", "alvo": el, "frame": fr})
            elif parte == "texto" and entrou:
                out[fr]["texto_" + el] = b
                textos.append((el, b, pode))
                vis_y = max([min(b[3], y1) - max(b[1], y0) for y0, y1 in fx] or [0])
                if vis_y > 0.005:
                    issues.append({"tipo": "texto_na_faixa_legenda", "alvo": el, "frame": fr})
                if b[0] < ZT["x0"] or b[2] > ZT["x1"] or b[1] < ZT["y0"] or b[3] > ZT["y1"]:
                    issues.append({"tipo": "fora_zona_segura", "alvo": el, "frame": fr})
            elif parte == "corpo":
                out[fr][el] = b
        for i in range(len(textos)):
            for j in range(i + 1, len(textos)):
                (e1, b1, p1), (e2, b2, p2) = textos[i], textos[j]
                if p1 or p2:
                    continue
                ix = max(0, min(b1[2], b2[2]) - max(b1[0], b2[0])); iy = max(0, min(b1[3], b2[3]) - max(b1[1], b2[1]))
                amin = min((b1[2] - b1[0]) * (b1[3] - b1[1]), (b2[2] - b2[0]) * (b2[3] - b2[1])) or 1
                if ix * iy / amin > 0.08:
                    issues.append({"tipo": "imagens_sobrepostas", "alvo": f"{e1}+{e2}", "frame": fr})
    # numa reação de meme (≤1,2 s) o zoom empurra coisas para a faixa da legenda de propósito: não acusa
    issues = [i for i in issues if not (em_reacao(i["frame"]) and i["tipo"] in ("texto_na_faixa_legenda", "rosto_na_faixa_legenda", "fora_zona_segura"))]
    return {"motor": "kit2d", "issues": issues, "boxes": out}


def eventos(filme):
    shots = [int(round(c.t0 * FPS)) + 1 for c in filme.cenas]
    sfx = [s for c in filme.cenas for s in c.sons] + [s for c in filme.cenas for el in c.els for s in el.sons]
    sfx += [[som(x[0]) if isinstance(x[0], str) else x[0]] + list(x[1:]) for x in filme.cfg.get("sfx", [])]
    mus = filme.cfg.get("musica") or (filme.estilo.TRILHA if filme.estilo else "percussao")   # com estilo: musica ambiente do estilo
    ev = {"N": filme.N, "fps": FPS, "shots": shots, "cortes": shots, "sfx": sorted(sfx, key=lambda s: s[1]),
          "music": som(mus) if isinstance(mus, str) else mus, "pills": [], "motor": "kit2d"}
    if FM.FORMATO != "9:16":     # o compose lê daqui o tamanho da tela e as zonas (9:16 não grava nada: events.json idêntico ao de sempre)
        ev["formato"] = FM.FORMATO; ev["tela"] = [TW, TH]
    if filme.estilo and not filme.cfg.get("musica"):
        ev["music_ambiente"] = True    # ganho ambiente: -28 dB sob a voz, -22 dB sem voz (kit/audio_estilo.py)
    if filme.cfg.get("musica_inicio"):
        ev["music_offset"] = filme.cfg["musica_inicio"]
    w = filme.cfg.get("whoosh_nos_cortes", True)
    ev["shot_whoosh"] = som("whoosh") if w is True else (som(w) if w else None)
    ev["shot_whoosh_gain"] = filme.cfg.get("volume_whoosh", 0.22)
    if filme.cfg.get("silencios"):
        ev["music_gaps"] = filme.cfg["silencios"]
    if filme.cfg.get("musica_ganho"):   # ganho da trilha (1,0 = padrão; ep023 usa 1,6: trilha audível e baixa sob a voz)
        ev["music_gain"] = filme.cfg["musica_ganho"]
    return ev


def folha(paths, out, cols=8):
    fw, fh = (216, 384) if FM.FORMATO == "9:16" else (384, 216)
    ims = [Image.open(p).resize((fw, fh)) for p in paths]
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * fw, rows * fh))
    for i, im in enumerate(ims):
        sh.paste(im, ((i % cols) * fw, (i // cols) * fh))
    sh.save(out, quality=85)


def _arg(nome, padrao=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao


def render_trecho(filme, work, J, t_ini):
    """`render2d.py WORK --de T0 --ate T1 [--refaz]`: renderiza só os quadros do capítulo [T0, T1) (s), com a numeração GLOBAL do filme.
    Pula o PNG que já existe (retomável se a cota de 5 h estourar). Grava o QA do trecho em WORK/qa/parte_A_B.json; `--fecha` junta tudo."""
    de = float(_arg("--de", 0)); ate = float(_arg("--ate", filme.N / FPS))
    a = int(round(de * FPS)) + 1; b = min(filme.N, int(round(ate * FPS)))
    os.makedirs(f"{work}/frames", exist_ok=True); os.makedirs(f"{work}/qa", exist_ok=True)
    todos = list(range(a, b + 1))
    frs = [f for f in todos if "--refaz" in sys.argv or not os.path.exists(f"{work}/frames/f{f:04d}.png")]
    boxes = {}
    with Pool(J, _init, (work,)) as p:
        for fr, bx in p.imap_unordered(_render, [(f, f"{work}/frames/f%04d.png") for f in frs], chunksize=8):
            boxes[fr] = bx
    ja = f"{work}/qa/parte_{a}_{b}.json"
    if boxes or not os.path.exists(ja):      # trecho já renderizado antes: mantém o QA gravado
        qa = qa_cena(filme, dict(sorted(boxes.items())))
        json.dump(qa, open(ja, "w"))
    print(f"OK trecho {de:g}-{ate:g} s: {len(frs)} quadros novos de {len(todos)} (quadros {a}-{b}) em {time.time() - t_ini:.1f} s, {J} processos")


def fecha(filme, work, t_ini):
    """`render2d.py WORK --fecha`: confere que todos os quadros existem, junta os QA dos trechos em qa_scene.json (+ rosto coberto por pixel) e grava o events.json."""
    falta = [f for f in range(1, filme.N + 1) if not os.path.exists(f"{work}/frames/f{f:04d}.png")]
    if falta:
        raise SystemExit(f"faltam {len(falta)} quadros (ex.: {falta[:5]}): rode --de/--ate para os capítulos que faltam")
    qa = {"motor": "kit2d", "issues": [], "boxes": {}}
    for fn in sorted(os.listdir(f"{work}/qa")):
        if fn.startswith("parte_") and fn.endswith(".json"):
            q = json.load(open(f"{work}/qa/{fn}"))
            qa["issues"] += q["issues"]; qa["boxes"].update(q["boxes"])
    json.dump(eventos(filme), open(f"{work}/events.json", "w"), indent=1, ensure_ascii=False)
    try:
        qa["rosto_pixel"] = filme.rosto_coberto()
        for r in qa["rosto_pixel"]:
            qa["issues"].append({"tipo": "rosto_coberto", "alvo": f"{r['cobre']}>{r['rosto']}", "frame": int(round(r["t"] * FPS)) + 1, "frac": round(r["frac"], 3),
                                 "grave": r["frac"] >= LIMITE_ROSTO_ERRO, "msg": f"cena {r['cena']}: '{r['cobre']}' cobre {r['frac']:.0%} do rosto de '{r['rosto']}'"})
    except Exception as e:
        qa["issues"].append({"tipo": "checagem_rosto_falhou", "alvo": f"{type(e).__name__}: {e}"[:120], "frame": 1})
    json.dump(qa, open(f"{work}/qa_scene.json", "w"))
    tipos = {}
    for i in qa["issues"]:
        tipos[(i["tipo"], i["alvo"])] = tipos.get((i["tipo"], i["alvo"]), 0) + 1
    print(f"OK fechado: {filme.N} quadros ({filme.N / FPS:.1f} s), {len(qa.get('rosto_pixel', []))} rosto(s) coberto(s) em {time.time() - t_ini:.1f} s")
    for (tp, al), n in sorted(tipos.items()):
        print(f"  QA: {tp} {al}: {n} quadros")


def main():
    work = os.path.abspath(sys.argv[1])
    J = int(os.environ.get("PIPO_JOBS", os.cpu_count() or 2))
    t_ini = time.time(); c_ini = os.times()
    filme = Filme(work)
    if "--quadros" in sys.argv or "--previa" in sys.argv:
        if "--previa" in sys.argv:
            frs = [int(1 + i * 1.5 * FPS) for i in range(int(filme.N / FPS / 1.5) + 1)]
        else:
            frs = [int(x) for x in sys.argv[sys.argv.index("--quadros") + 1].split(",")]
        os.makedirs(f"{work}/prev", exist_ok=True)
        with Pool(J, _init, (work,)) as p:
            p.map(_render, [(f, f"{work}/prev/p%04d.png") for f in frs])
        paths = [f"{work}/prev/p{f:04d}.png" for f in frs]
        if "--previa" in sys.argv:
            folha(paths, f"{work}/previa.jpg"); print("folha:", f"{work}/previa.jpg")
        else:
            print("\n".join(paths))
        return
    if "--lang" in sys.argv:
        # 2ª passada por idioma: só os quadros das cenas cujo texto muda com o idioma (cenas.json bruto), em frames_<lang>/
        lg = filme.lang
        dest = f"{work}/frames_{lg}"
        os.makedirs(dest, exist_ok=True)
        for f in os.listdir(dest):
            if f.endswith(".png"):
                os.remove(f"{dest}/{f}")
        brutas = filme.cfg_bruto.get("cenas", [])
        frs = set()
        for c, cb in zip(filme.cenas, brutas):
            if IDI.tem_bilingue(cb, filme.textos):
                a = max(1, int(c.d["_t0"] * FPS) + 1 - 3)
                b = min(filme.N, int(math.ceil(c.d["_t1"] * FPS)) + 3)
                frs.update(range(a, b + 1))
        if IDI.tem_bilingue({k: v for k, v in filme.cfg_bruto.items() if k != "cenas"}, filme.textos):
            frs = set(range(1, filme.N + 1))     # texto por idioma fora das cenas (global): refaz tudo
        with Pool(J, _init, (work,)) as p:
            for _ in p.imap_unordered(_render, [(f, f"{dest}/f%04d.png") for f in sorted(frs)], chunksize=8):
                pass
        print(f"OK {len(frs)} de {filme.N} quadros em {lg} ({dest}) em {time.time() - t_ini:.1f} s")
        return
    if "--de" in sys.argv or "--ate" in sys.argv:
        render_trecho(filme, work, J, t_ini)     # longo (09/12): só os quadros de [de, ate) em s, retomável; depois `--fecha`
        return
    if "--fecha" in sys.argv:
        fecha(filme, work, t_ini)
        return
    os.makedirs(f"{work}/frames", exist_ok=True)
    for f in os.listdir(f"{work}/frames"):
        if f.endswith(".png") and int(f[1:5]) > filme.N:
            os.remove(f"{work}/frames/{f}")
    boxes = {}
    with Pool(J, _init, (work,)) as p:
        for fr, bx in p.imap_unordered(_render, [(f, f"{work}/frames/f%04d.png") for f in range(1, filme.N + 1)], chunksize=8):
            boxes[fr] = bx
    json.dump(eventos(filme), open(f"{work}/events.json", "w"), indent=1, ensure_ascii=False)
    qa = qa_cena(filme, dict(sorted(boxes.items())))
    t_r = time.time()
    try:   # rosto coberto por pixel (02/12): o qa_check reprova (kit/qa_check.py)
        qa["rosto_pixel"] = filme.rosto_coberto()
        for r in qa["rosto_pixel"]:
            qa["issues"].append({"tipo": "rosto_coberto", "alvo": f"{r['cobre']}>{r['rosto']}", "frame": int(round(r["t"] * FPS)) + 1, "frac": round(r["frac"], 3),
                                 "grave": r["frac"] >= LIMITE_ROSTO_ERRO, "msg": f"cena {r['cena']}: '{r['cobre']}' cobre {r['frac']:.0%} do rosto de '{r['rosto']}'"})
    except Exception as e:
        qa["issues"].append({"tipo": "checagem_rosto_falhou", "alvo": f"{type(e).__name__}: {e}"[:120], "frame": 1})
    print(f"rosto coberto por pixel: {len(qa.get('rosto_pixel', []))} achado(s) em {time.time() - t_r:.1f} s ({len(filme.cenas)} cenas)")
    json.dump(qa, open(f"{work}/qa_scene.json", "w"))
    c_fim = os.times()
    cpu = (c_fim.children_user + c_fim.children_system + c_fim.user + c_fim.system) - (c_ini.children_user + c_ini.children_system + c_ini.user + c_ini.system)
    tipos = {}
    for i in qa["issues"]:
        tipos[(i["tipo"], i["alvo"])] = tipos.get((i["tipo"], i["alvo"]), 0) + 1
    print(f"OK {filme.N} quadros ({filme.N / FPS:.1f} s) em {time.time() - t_ini:.1f} s de relógio, {cpu:.1f} s de CPU, {J} processos")
    for (tp, al), n in sorted(tipos.items()):
        print(f"  QA: {tp} {al}: {n} quadros")


if __name__ == "__main__":
    main()
