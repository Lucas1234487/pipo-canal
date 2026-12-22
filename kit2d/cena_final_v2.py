#!/usr/bin/env python3
"""CENA FINAL versão 2 (22/12, testes pedidos pelo Lucas depois de ver a versão 1 nos cortes da superlua).

Muda em relação a kit2d/cena_final.py (que continua igual e é o que está nos vídeos agendados):
  1. virada de cabeça mais suave: sem o "passar do ponto" (ease_out_back), inclinação e lente menores, cabeça assenta com uma molinha curta;
  2. no aceno ela ESTOURA e vira pipoca (a figura padrão dela), com antecipação (incha e treme), clarão e grãos, e segue acenando já pipoca;
  3. o texto da tela e a legenda vêm de cada vídeo (roteiro.json cena_final.tela/.fala, ou --tela/--fala);
  4. cartão do produto mais recente do tema (THEIA ou AURA): a estampa entra como uma foto presa no canto, com "na loja · link na bio";
  5. dois jeitos: normal (pisca os dois olhos) e charmosa (piscadinha de um olho, sobrancelha erguida, sorriso de canto, brilho). Desenho, sem nada sensual.

Uso (só gera arquivos de teste; não mexe no upload.mp4):
  python3 kit2d/cena_final_v2.py PASTA --saida DIR [--estilo normal|charmosa] [--produto theia|aura|nenhum] [--tela T] [--fala F] [--nome N]
"""
import argparse, math, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import numpy as np
import cv2
import cairo
import cena_final as CF
import biblioteca as B
from estilo import hexc, forma, pts_ret, texto, ease_in_out, ease_out, ease_out_back, clamp

LW_, LH_, SW, SH, SOX, SOY = CF.LW_, CF.LH_, CF.SW, CF.SH, CF.SOX, CF.SOY
LOJA = "/mnt/project-files/pipopop/loja"
PRODUTOS = {
    "theia": {"mockup": f"{LOJA}/estampas_superlua/mockup_theia.png", "nome": "THEIA", "cor": "#F26A2E"},
    "aura": {"mockup": f"{LOJA}/estampas_aura_v2/mockup_aura.png", "nome": "AURA", "cor": "#E0352B"},
}
DY_PIPOCA = 76          # a pipoca é mais baixa: desce para os pés ficarem no mesmo chão da espiga
T_POP = 2.12            # estouro
ANTEC = 0.24            # incha e treme antes de estourar


# ------------------------------------------------------------------ rosto: piscadinha e brilho
def piscadinha(c, x, y, rx, ry, cor_lid):
    """Olho fechado em '^' (piscadinha feliz), por cima do olho já desenhado."""
    c.new_path(); B._m_ell(c, x, y, rx + 5, ry + 5); c.set_source_rgb(*cor_lid); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.new_path(); c.move_to(x - rx * .85, y + ry * .22); c.curve_to(x - rx * .4, y - ry * .42, x + rx * .4, y - ry * .42, x + rx * .85, y + ry * .22)
    c.set_line_width(7); c.set_source_rgb(*CF.INK); c.stroke()
    for k, dx in ((0, -.95), (1, -1.05)):   # dois cílios no canto de fora
        c.new_path(); c.move_to(x - rx * .8, y + ry * (.1 - .18 * k)); c.line_to(x - rx * (1.05 + .1 * k), y - ry * (.05 + .25 * k))
        c.set_line_width(5); c.stroke()


def cilios_longos(c, x, y, rx, ry, lado):
    """Três cílios longos e curvos no canto de fora do olho aberto (charmosa)."""
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*CF.INK)
    for i, (fy, comp) in enumerate(((-.55, 1.0), (-.2, 1.15), (.15, .9))):
        x0, y0 = x + lado * rx * .92, y + ry * fy
        c.new_path(); c.move_to(x0, y0)
        c.curve_to(x0 + lado * 18 * comp, y0 - 6, x0 + lado * 30 * comp, y0 - 16 * comp, x0 + lado * 34 * comp, y0 - 30 * comp)
        c.set_line_width(6); c.stroke()


def coracao(c, x, y, r, cor="#FF72A6"):
    c.save(); c.translate(x, y); c.scale(r / 20, r / 20)
    c.new_path(); c.move_to(0, 14); c.curve_to(-26, -4, -14, -26, 0, -12); c.curve_to(14, -26, 26, -4, 0, 14); c.close_path()
    c.set_source_rgb(*hexc(cor)); c.fill_preserve(); c.set_line_width(3); c.set_source_rgb(*CF.INK); c.stroke(); c.restore()


def brilho(c, x, y, r, t):
    k = .75 + .25 * math.sin(t * 18)
    CF.estrela(c, x, y, r * k, "#FFF4C2", giro=t * 2)
    CF.estrela(c, x + r * 1.3, y + r * 1.1, r * .45 * k, "#FFD166", giro=-t * 3)


# ------------------------------------------------------------------ Pipo (espiga -> pipoca)
def sprite_pipo2(tema, p):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(sf)
    c.translate(SOX, SOY)
    ph = p["fase"]
    dl, dr = max(0, math.sin(ph)) * 34 * p["passo"], max(0, -math.sin(ph)) * 34 * p["passo"]
    sw = math.sin(ph) * 16 * p["passo"]
    arts = {"l": (10 + sw * -1.1, 8 + 10 * p["passo"]), "r": (10 + sw * 1.1, 8 + 10 * p["passo"])}
    if p["aceno"] > 0:
        k = ease_out(clamp(p["aceno"]))
        arts["r"] = (10 + 135 * k, 14 - 26 * k + math.sin(p["t"] * 13) * 22 * k)
    charm = p["estilo"] == "charmosa"
    st = {"_t": p["t"], "olhar": "camera", "boca": p["boca"], "sobrancelha": p["sob"], "palpebra": p["palpebra"],
          "_pisca": p["pisca"], "_arts": arts, "_pes": (dl, dr, sw * .8, -sw * .8)}
    d = CF.TEMAS[tema]
    dt = p["t"] - T_POP
    if dt < 0:   # espiga
        if dt > -ANTEC:   # antecipação: incha e treme
            a = (dt + ANTEC) / ANTEC
            c.translate(math.sin(p["t"] * 95) * 8 * a, 0); c.scale(1 + .13 * a, 1 - .07 * a)
        B.desenha_pipo_espiga(c, st, p["t"], 7)
        d["cabeca"](c, p["t"])
        if charm:
            cilios_longos(c, 54, -128, 50, 62, 1)
        if p["wink"] > 0:
            piscadinha(c, -54, -128, 50, 62, B.M_YEL)
        mo = st.get("_maos", {}).get("l")
        if mo:
            d["mao"](c, mo[0], mo[1], mo[2], p["t"])
    else:        # pipoca
        k = ease_out_back(clamp(dt / .34), 2.4)
        c.save(); c.translate(0, -60); B.particulas_estouro(c, dt, 7); c.restore()   # grãos atrás dela, para não cobrir o rosto
        c.save(); c.translate(0, DY_PIPOCA); c.scale(max(.05, k), max(.05, k))
        B._m_pipoca(c, st, p["t"], 7)
        c.save(); c.translate(0, 18); d["cabeca"](c, p["t"]); c.restore()
        if charm:
            cilios_longos(c, 46, -112, 42, 52, 1)
        if p["wink"] > 0:
            piscadinha(c, -46, -112, 42, 52, B.M_PIPOCA)
        if charm and dt > .3:
            brilho(c, -150, -190, 30, p["t"])
        if charm and p["wink"] > 0:   # coraçãozinho sobe do lado da piscadinha
            kh = clamp((p["t"] - 2.42) / .3)
            coracao(c, -150 - 20 * kh, -60 - 90 * kh, 14 + 12 * ease_out_back(kh, 2))
        mo = st.get("_maos", {}).get("l")
        if mo:
            d["mao"](c, mo[0], mo[1], mo[2], p["t"])
        c.restore()
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(SH, sf.get_stride() // 4, 4)[:, :SW].astype(np.float32) / 255.0
    a = buf[..., 3:4]
    rgb = np.where(a > 0, buf[..., 2::-1] / np.maximum(a, 1e-4), 0)
    return np.concatenate([np.clip(rgb, 0, 1), a], axis=2)


def estado2(t, dur, estilo):
    """Chega andando (0-1,4), vira a cabeça para a câmera sem passar do ponto (1,4-2,0), acena (1,8), estoura em pipoca (2,12),
    continua acenando, piscadinha (charmosa) ou piscada (normal) e iris-out no rosto (2,62-dur)."""
    T_WALK = 1.4
    pw = clamp(t / T_WALK)
    e = ease_in_out(pw)
    ph = t * 2 * math.pi / .46
    andando = 1.0 if t < T_WALK else max(0.0, 1 - (t - T_WALK) / .2)
    sq = 1 + (.035 * abs(math.sin(ph)) - .02) * andando
    kt = ease_in_out(clamp((t - T_WALK) / .55))
    mola = math.sin(clamp((t - T_WALK - .55) / .35) * math.pi) * .06 * (1 - clamp((t - T_WALK - .55) / .35))   # assenta de leve
    kt2 = kt + mola
    charm = estilo == "charmosa"
    p = {"t": t, "fase": ph if andando > 0 else 0.0, "passo": andando, "estilo": estilo,
         "aceno": clamp((t - 1.8) / .3) * (1 - clamp((t - 2.85) / .15)), "pisca": 0.0, "wink": 0.0}
    s = .32 + (.78 - .32) * e + .62 * kt2
    fy = LH_ * (.6 + .14 * e + .14 * kt2)
    cx = LW_ * .5 + math.sin(pw * math.pi * 2) * 30 * (1 - pw) - 8 * kt2
    bob = -abs(math.sin(ph)) * 18 * s * andando
    rot = math.sin(ph) * .03 * andando - .03 * kt2
    if charm:   # balancinho do quadril depois do estouro
        rot += math.sin((t - T_POP) * 7) * .055 * clamp((t - T_POP) / .3)
    lean = -36 * kt2 + math.sin(ph) * 7 * andando
    bulge = .1 * kt * (1 - clamp((t - T_POP) / .2))
    if charm:
        p.update({"boca": "sorriso_torto" if t > 1.2 else "reta", "sob": .1 + .9 * kt, "palpebra": .18 + .1 * kt})
        if 2.42 < t < 2.78:
            p["wink"] = 1.0
    else:
        p.update({"boca": "sorriso" if t > 1.0 else "reta", "sob": .05 + .1 * kt, "palpebra": .18})
        if 2.45 < t < 2.58:
            p["pisca"] = 1.0
    return p, s, fy + bob, cx, sq, rot, lean, bulge


# ------------------------------------------------------------------ cartão do produto
def cartao_produto(nome):
    """Foto de loja presa com fita: as costas da camiseta + nome e 'na loja · link na bio'. Devolve RGBA."""
    pr = PRODUTOS[nome]
    im = cv2.imread(pr["mockup"], cv2.IMREAD_COLOR)
    h, w = im.shape[:2]
    costas = im[int(h * .1):int(h * .92), int(w * .03):int(w * .49)]       # metade esquerda = costas
    W_, H_ = 360, 470
    ph_w, ph_h = W_ - 36, 330
    ft = cv2.resize(costas, (ph_w, ph_h), interpolation=cv2.INTER_AREA)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_ + 40, H_ + 60)
    c = cairo.Context(sf)
    c.translate(20, 34)
    forma(c, pts_ret(0, 0, W_, H_, 10), hexc("#F4E6C4"), sombra=True, lw=5, seed=3)
    c.save(); c.translate(18, 18)
    rgb = cv2.cvtColor(ft, cv2.COLOR_BGR2BGRA)
    img = cairo.ImageSurface.create_for_data(bytearray(rgb.tobytes()), cairo.FORMAT_ARGB32, ph_w, ph_h, ph_w * 4)
    c.set_source_surface(img, 0, 0); c.paint(); c.restore()
    c.rectangle(18, 18, ph_w, ph_h); c.set_line_width(3); c.set_source_rgb(*CF.INK); c.stroke()
    texto(c, pr["nome"], W_ / 2, 392, 54, cor=hexc(pr["cor"]), contorno=CF.MARROM, lw=4, sombra=False)
    texto(c, "na loja · link na bio", W_ / 2, 440, 28, cor=CF.MARROM, contorno=None, lw=0, sombra=False)
    c.save(); c.translate(W_ / 2, -6); c.rotate(-.06)   # fita
    c.rectangle(-60, -16, 120, 34); c.set_source_rgba(1, .97, .85, .78); c.fill(); c.restore()
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(sf.get_height(), sf.get_stride() // 4, 4)[:, :sf.get_width()].astype(np.float32) / 255.0
    a = buf[..., 3:4]
    return np.concatenate([np.where(a > 0, buf[..., 2::-1] / np.maximum(a, 1e-4), 0), a], axis=2)


def cola_cartao(fr, card, t):
    """Entra balançando no canto esquerdo (0,5 s) e fica pendurado; some no iris-out."""
    k = ease_out_back(clamp((t - .5) / .45), 1.8)
    if k <= 0:
        return
    ang = -7 + math.sin(t * 3.2) * 2.2 * (1 - .5 * clamp((t - 1) / 1)) + (1 - k) * -25
    h, w = card.shape[:2]
    sc = .78
    M = cv2.getRotationMatrix2D((w / 2, 0), ang, sc)
    M[0, 2] += 70 - w / 2 * (1 - sc) * 0 + (1 - k) * -360
    M[1, 2] += 640
    pm = card.copy(); pm[..., :3] *= pm[..., 3:4]
    wv = cv2.warpAffine(pm, M, (LW_, LH_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = wv[..., 3:4]
    fr[:] = fr * (1 - a) + wv[..., :3]


# ------------------------------------------------------------------ montagem
def grupos_frase(fala, maximo=3):
    """Legenda em até 3 grupos, cortando na pontuação (nunca deixa 'E' sozinho no fim de um grupo)."""
    import re
    partes = [p.split() for p in re.split(r"(?<=[,.!?])\s+", fala.strip()) if p.strip()]
    while len(partes) > maximo:
        i = min(range(len(partes) - 1), key=lambda j: len(partes[j]) + len(partes[j + 1]))
        partes[i:i + 2] = [partes[i] + partes[i + 1]]
    if len(partes) == 1 and len(partes[0]) > 4:
        return CF.legenda_grupos(fala)
    return partes or [fala.split()]



def monta2(cfg, dur=3.0, quadros=None):
    tema, estilo, produto = cfg["tema"], cfg["estilo"], cfg.get("produto")
    tela = cfg.get("tela") or "Siga o PipoPop"
    grupos = grupos_frase(cfg.get("fala") or tela)
    d = CF.TEMAS[tema]
    sfb = cairo.ImageSurface(cairo.FORMAT_ARGB32, LW_, LH_)
    d["fundo"](cairo.Context(sfb), LW_, LH_)
    bg = np.frombuffer(sfb.get_data(), dtype=np.uint8).reshape(LH_, sfb.get_stride() // 4, 4)[:, :LW_, 2::-1].astype(np.float32) / 255.0
    titulo = CF.cartaz(tela, 118, CF.CREME, LW_, 420, 170, extra_linha=True)
    legs = [CF.legenda_sprite(g) for g in grupos]
    card = cartao_produto(produto) if produto in PRODUTOS else None
    n = int(round(dur * CF.FPS))
    rng = np.random.default_rng(22)
    out = []
    for i in range(n):
        if quadros and i not in quadros:
            continue
        t = i / CF.FPS
        p, s, fy, cx, sq, rot, lean, bulge = estado2(t, dur, estilo)
        z = 1.0 + .07 * ease_in_out(clamp(t / 1.4))
        M0 = np.array([[z, 0, LW_ * .5 * (1 - z)], [0, z, LH_ * .62 * (1 - z)]], np.float32)
        fr = cv2.warpAffine(bg, M0, (LW_, LH_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sh = np.zeros((LH_, LW_, 1), np.float32)
        largura = 150 if t < T_POP else 230
        cv2.ellipse(sh, (int(cx), int(fy + 6)), (int(largura * s * 1.05), int(26 * s * 1.05)), 0, 0, 360, 1.0, -1)
        sh = cv2.GaussianBlur(sh, (0, 0), 14)[..., None]
        fr = fr * (1 - .42 * sh)
        if card is not None:
            cola_cartao(fr, card, t)
        spr = sprite_pipo2(tema, p)
        if lean or bulge:
            spr = CF.curva_rosto(spr, lean, bulge)
        M = CF.coloca(fr, spr, cx, fy, s, sq, rot)
        ca = clamp((t - .15) / .4)
        tt = titulo.copy(); tt[..., 3] *= ca
        M1 = np.float32([[1, 0, 0], [0, 1, (1 - ease_out_back(ca, 1.6)) * -60]])
        tt = cv2.warpAffine(tt, M1, (LW_, LH_), flags=cv2.INTER_LINEAR)
        CF.sobre(fr, tt)
        gi = min(len(legs) - 1, int(t / dur * len(legs)))
        ls = np.zeros((LH_, LW_, 4), np.float32); ls[380:600] = legs[gi]
        CF.sobre(fr, ls)
        fr = CF.pelicula(fr, i, d["luz"], rng)
        ti = (t - 2.62) / (dur - 2.62 + 1e-6)
        if ti > 0:
            rosto_y = SOY - 110 if t < T_POP else SOY - 112 + DY_PIPOCA
            fxy = M @ np.array([SOX, rosto_y, 1.0], np.float32)
            r0 = math.hypot(LW_, LH_)
            r = r0 * (1 - ease_in_out(clamp(ti))) ** 1.6 if ti < 1 else 0
            if i == n - 1:
                r = 0
            mk = np.zeros((LH_, LW_), np.float32)
            cv2.circle(mk, (int(fxy[0]), int(fxy[1])), max(0, int(r)), 1.0, -1, cv2.LINE_AA)
            mk = cv2.GaussianBlur(mk, (0, 0), 1.6)[..., None]
            fr = fr * mk + np.array([.02, .014, .012], np.float32) * (1 - mk)
        out.append((np.clip(cv2.resize(fr, (CF.OW, CF.OH), interpolation=cv2.INTER_AREA), 0, 1) * 255).astype(np.uint8))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--estilo", default="normal", choices=["normal", "charmosa"])
    ap.add_argument("--produto", default="nenhum", choices=["theia", "aura", "nenhum"])
    ap.add_argument("--tela"); ap.add_argument("--fala"); ap.add_argument("--tema")
    ap.add_argument("--nome", default="cena_final_v2")
    ap.add_argument("--dur", type=float, default=3.0)
    ap.add_argument("--troca", action="store_true", help="grava cena_final.mp4 na PASTA e troca os últimos 3 s do upload.mp4")
    a = ap.parse_args()
    cfg = CF.config_da_pasta(a.pasta, a.tema)
    cfg.update({"estilo": a.estilo, "produto": a.produto})
    if a.tela: cfg["tela"] = a.tela
    if a.fala: cfg["fala"] = a.fala
    os.makedirs(a.saida, exist_ok=True)
    fr = monta2(cfg, a.dur)
    mp4 = os.path.join(a.saida, a.nome + ".mp4")
    CF.grava(fr, mp4)
    CF.folha(fr, os.path.join(a.saida, a.nome + "_prev.jpg"), idx=[0, 30, 50, 62, 66, 70, 76, 84], cols=4)
    print(mp4)
    if a.troca:
        alvo = os.path.join(a.pasta, "cena_final.mp4")
        if os.path.abspath(alvo) != os.path.abspath(mp4):
            import shutil; shutil.copy(mp4, alvo)
        print("upload.mp4:", CF.troca_no_upload(a.pasta, alvo, a.dur), "bytes")


if __name__ == "__main__":
    main()
