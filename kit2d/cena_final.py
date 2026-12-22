#!/usr/bin/env python3
"""CENA FINAL da Pipo (22/12, pedido do Lucas): 3 s de fim de desenho animado, bonito e nostálgico, sem ser infantil.

A Pipo (a mesma do motor 2D, kit2d/biblioteca.py) ANDA até a câmera com braços e pés articulados, se inclina com o corpo/rosto curvado (curva de
inclinação + leve lente de aumento no rosto), olha para a lente, acena e a cena fecha em IRIS-OUT sobre o rosto, como nos desenhos clássicos.
Fundo e acessórios são MÓDULOS que combinam com o tema do vídeo (TEMAS abaixo): fundo pintado + objeto de cabeça + objeto de mão.
Acabamento de película: matiz quente, preto levantado, vinheta, grão, brilho (bloom), tremida de luz e riscos de projetor.
A Pipo não fala e não tem bordão (R06, R81): a chamada é do narrador e do texto na tela (UMA só, contrato_roteiro.cena_final).

Uso:
  python3 kit2d/cena_final.py PASTA_DO_CORTE [--tema ceu|historia|natureza|ciencia|natal|generico] [--dur 3.0]
      lê roteiro.json (cena_final.tela e .fala) e meta.json (tema da cena em meta["cena_final"]["tema"], ou adivinha pelo título),
      escreve PASTA/cena_final.mp4 (720x1280, 30 fps, sem áudio) e PASTA/cena_final_prev.jpg (folha de 6 quadros).
  python3 kit2d/cena_final.py PASTA --troca     refaz o upload.mp4 trocando os últimos 3 s pelo cena_final.mp4 (áudio intacto, mesmo tamanho de arquivo)
  python3 kit2d/cena_final.py --folha-temas     folha com todos os temas (revisão)
Para criar um tema novo: acrescente uma entrada em TEMAS (fundo(ctx, W, H), cabeca(ctx, t), mao(ctx, t), cores) e use --tema.
"""
import argparse, json, math, os, random, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

import numpy as np
import cv2
import cairo
import estilo
estilo.garante_fonte()
import biblioteca as B
from estilo import hexc, forma, traco, pts_elipse, pts_ret, texto, ease_in_out, ease_out, ease_out_back, clamp, INK

LW_, LH_ = 1080, 1920          # mundo lógico; a saída é 720x1280
OW, OH = 720, 1280
FPS = 30
SW, SH, SOX, SOY = 1000, 1100, 500, 760   # superfície da Pipo e a origem local (0,0) dentro dela
PE_Y = 262                                 # y local dos pés
CREME = hexc("#F4E6C4")
OURO = hexc("#FFD166")
MARROM = hexc("#2B1A14")


# ------------------------------------------------------------------ utilidades de desenho
def grad(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, c in stops:
        g.add_color_stop_rgb(p, *hexc(c))
    ctx.set_source(g)


def rad(ctx, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for p, c in stops:
        if len(c) == 2:
            g.add_color_stop_rgba(p, *hexc(c[0]), c[1])
        else:
            g.add_color_stop_rgb(p, *hexc(c))
    ctx.set_source(g)


def colinas(ctx, W, H, y0, amp, cor, seed, passo=140):
    r = random.Random(seed)
    ctx.move_to(0, H)
    ctx.line_to(0, y0)
    x = 0
    while x <= W + passo:
        ctx.curve_to(x + passo * .3, y0 - amp * r.uniform(.3, 1), x + passo * .7, y0 - amp * r.uniform(.1, .8), x + passo, y0 - amp * r.uniform(-.2, .4))
        x += passo
    ctx.line_to(W, H); ctx.close_path()
    ctx.set_source_rgb(*hexc(cor)); ctx.fill()


def estrela(ctx, x, y, r, cor, giro=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(giro)
    for i in range(10):
        rr = r if i % 2 == 0 else r * .45
        a = math.pi * i / 5 - math.pi / 2
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path(); ctx.set_source_rgb(*hexc(cor)); ctx.fill(); ctx.restore()


# ------------------------------------------------------------------ FUNDOS (pintados uma vez, 1080x1920; o horizonte fica em ~y 1250)
def fundo_ceu(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#141B38"), (.45, "#2C2F5C"), (.72, "#7A5470"), (.86, "#D69A6A"), (1, "#E8B37A")])
    ctx.paint()
    r = random.Random(4)
    for _ in range(150):   # estrelas
        x, y = r.uniform(0, W), r.uniform(0, H * .72)
        ctx.arc(x, y, r.choice((1.2, 1.6, 2.2, 3)), 0, 2 * math.pi)
        ctx.set_source_rgba(1, .96, .82, r.uniform(.35, .95)); ctx.fill()
    for _ in range(7):
        estrela(ctx, r.uniform(60, W - 60), r.uniform(80, H * .5), r.uniform(10, 18), "#FFF1C9")
    rad(ctx, 760, 520, 120, 520, [(0, ("#FFF1C9", .55)), (.4, ("#E9C58C", .22)), (1, ("#E9C58C", 0))])   # halo da Lua
    ctx.paint()
    ctx.arc(760, 520, 190, 0, 2 * math.pi)       # Lua
    rad(ctx, 720, 470, 20, 200, [(0, "#FFF8E1"), (1, "#E8D3A2")]); ctx.fill()
    for (x, y, rr) in ((700, 560, 34), (800, 470, 24), (740, 440, 16), (820, 580, 20), (690, 480, 12)):   # crateras
        ctx.arc(x, y, rr, 0, 2 * math.pi); ctx.set_source_rgba(.62, .5, .38, .35); ctx.fill()
    colinas(ctx, W, H, 1180, 90, "#3A3158", 2)
    colinas(ctx, W, H, 1300, 70, "#2A2445", 5)
    colinas(ctx, W, H, 1420, 50, "#1D1936", 9)


def fundo_historia(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#4A3A2C"), (.55, "#8C6F4E"), (1, "#5B4430")]); ctx.paint()
    for i in range(7):   # papel de parede listrado
        ctx.rectangle(i * 160 - 20, 0, 80, 1250); ctx.set_source_rgba(1, .9, .7, .05); ctx.fill()
    # estante com livros
    ctx.rectangle(60, 220, 330, 780); ctx.set_source_rgb(*hexc("#3A2A1E")); ctx.fill()
    r = random.Random(3)
    for lv in range(4):
        x = 80
        while x < 370:
            w = r.uniform(22, 40); h = r.uniform(120, 175)
            ctx.rectangle(x, 220 + 195 * lv + 195 - 14 - h, w, h)
            ctx.set_source_rgb(*hexc(r.choice(("#7A2E3B", "#2F4A5E", "#6B7A3A", "#B58A3C", "#5A3A66")))); ctx.fill(); x += w + 3
        ctx.rectangle(70, 220 + 195 * lv + 181, 310, 14); ctx.set_source_rgb(*hexc("#5B3E28")); ctx.fill()
    # relógio redondo
    ctx.arc(800, 420, 140, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E9D7A8")); ctx.fill_preserve()
    ctx.set_line_width(14); ctx.set_source_rgb(*hexc("#4B3220")); ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(800 + 108 * math.sin(a), 420 - 108 * math.cos(a)); ctx.line_to(800 + 126 * math.sin(a), 420 - 126 * math.cos(a))
    ctx.set_line_width(6); ctx.set_source_rgb(*hexc("#4B3220")); ctx.stroke()
    ctx.move_to(800, 420); ctx.line_to(800 + 70 * math.sin(2.2), 420 - 70 * math.cos(2.2)); ctx.move_to(800, 420); ctx.line_to(800 + 100 * math.sin(.4), 420 - 100 * math.cos(.4))
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    rad(ctx, 540, 300, 80, 900, [(0, ("#FFE2A8", .35)), (1, ("#FFE2A8", 0))]); ctx.paint()
    ctx.rectangle(0, 1250, W, H - 1250)   # piso de tábuas
    grad(ctx, 0, 1250, 0, H, [(0, "#6B4B30"), (1, "#3B281A")]); ctx.fill()
    for i in range(1, 9):
        ctx.move_to(0, 1250 + i * 85); ctx.line_to(W, 1250 + i * 85)
    ctx.set_source_rgba(0, 0, 0, .25); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 1236, W, 18); ctx.set_source_rgb(*hexc("#3A2A1E")); ctx.fill()


def fundo_natureza(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#F3D9A4"), (.5, "#F0B67A"), (.7, "#D98A5B"), (1, "#7C5A3A")]); ctx.paint()
    rad(ctx, 300, 560, 40, 420, [(0, ("#FFF3C9", 1)), (.25, ("#FFE29A", .6)), (1, ("#FFD08A", 0))]); ctx.paint()
    ctx.arc(300, 560, 110, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFF0C0")); ctx.fill()
    colinas(ctx, W, H, 1000, 160, "#C77E5A", 3, 220)
    colinas(ctx, W, H, 1130, 120, "#8E7A4E", 6, 180)
    colinas(ctx, W, H, 1260, 80, "#5E7A44", 8, 150)
    ctx.rectangle(0, 1300, W, H - 1300); grad(ctx, 0, 1300, 0, H, [(0, "#4C6B38"), (1, "#2C4326")]); ctx.fill()
    r = random.Random(11)
    for _ in range(45):   # capim
        x, y = r.uniform(0, W), r.uniform(1320, H)
        ctx.move_to(x, y); ctx.curve_to(x - 6, y - 40, x + 6, y - 60, x + r.uniform(-14, 14), y - r.uniform(50, 90))
        ctx.set_source_rgba(.78, .86, .5, .55); ctx.set_line_width(5); ctx.stroke()
    for (x, y, s) in ((900, 1180, 1.0), (150, 1210, .8), (980, 1290, .7)):   # árvores em silhueta
        ctx.rectangle(x - 8 * s, y, 16 * s, 110 * s); ctx.set_source_rgb(*hexc("#3A2A1E")); ctx.fill()
        ctx.arc(x, y - 10 * s, 70 * s, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#3F5A33")); ctx.fill()


def fundo_ciencia(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#1B3433"), (.6, "#25473F"), (1, "#162624")]); ctx.paint()
    ctx.rectangle(50, 150, W - 100, 1020); ctx.set_source_rgb(*hexc("#20403A")); ctx.fill_preserve()
    ctx.set_line_width(26); ctx.set_source_rgb(*hexc("#6B4B30")); ctx.stroke()
    ctx.set_source_rgba(.93, .93, .85, .55); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(300, 760, 110, 0, 2 * math.pi); ctx.stroke()    # átomo
    ctx.save(); ctx.translate(300, 760)
    for g in (0, 1.05, 2.1):
        ctx.save(); ctx.rotate(g); ctx.scale(1, .36); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    ctx.restore()
    ctx.arc(300, 760, 16, 0, 2 * math.pi); ctx.fill()
    for i, ln in enumerate(("E = m.c.c", "F = m . a", "v = d / t", "H2O")):
        ctx.select_font_face("Fredoka Light", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(72)
        ctx.move_to(540, 800 + i * 110); ctx.show_text(ln)
    ctx.move_to(120, 1060); ctx.curve_to(300, 1000, 460, 1120, 620, 1040); ctx.curve_to(760, 1000, 880, 1080, 960, 1030); ctx.stroke()
    rad(ctx, 540, 400, 60, 900, [(0, ("#BFFFE0", .18)), (1, ("#BFFFE0", 0))]); ctx.paint()
    ctx.rectangle(0, 1250, W, H - 1250); grad(ctx, 0, 1250, 0, H, [(0, "#7A6A50"), (1, "#3E3526")]); ctx.fill()
    ctx.rectangle(0, 1236, W, 20); ctx.set_source_rgb(*hexc("#4B3A28")); ctx.fill()


def fundo_natal(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#16213F"), (.55, "#2D3A66"), (.78, "#6A5A78"), (1, "#C9A58A")]); ctx.paint()
    r = random.Random(8)
    for _ in range(90):
        ctx.arc(r.uniform(0, W), r.uniform(0, H * .65), r.choice((1.4, 2, 2.8)), 0, 2 * math.pi); ctx.set_source_rgba(1, .97, .85, r.uniform(.4, .95)); ctx.fill()
    estrela(ctx, 540, 250, 52, "#FFE29A")
    rad(ctx, 540, 250, 20, 260, [(0, ("#FFE29A", .5)), (1, ("#FFE29A", 0))]); ctx.paint()
    colinas(ctx, W, H, 1220, 70, "#DCE3F0", 3, 200)
    for (x, y, s) in ((150, 1230, 1.3), (900, 1200, 1.6), (380, 1250, .8), (740, 1260, .9)):   # pinheiros
        for k in range(3):
            ctx.move_to(x, y - 150 * s - k * 70 * s); ctx.line_to(x - (60 + k * 30) * s, y - k * 70 * s); ctx.line_to(x + (60 + k * 30) * s, y - k * 70 * s); ctx.close_path()
            ctx.set_source_rgb(*hexc("#254A3C")); ctx.fill()
        ctx.rectangle(x - 10 * s, y, 20 * s, 40 * s); ctx.set_source_rgb(*hexc("#3A2A1E")); ctx.fill()
        for (dx, dy, c) in ((-30, -60, "#E8C65A"), (24, -110, "#E0626A"), (-10, -150, "#E8C65A")):
            ctx.arc(x + dx * s, y + dy * s, 7 * s, 0, 2 * math.pi); ctx.set_source_rgb(*hexc(c)); ctx.fill()
    ctx.rectangle(0, 1290, W, H - 1290); grad(ctx, 0, 1290, 0, H, [(0, "#E9EEF7"), (1, "#B4BED2")]); ctx.fill()


def fundo_generico(ctx, W, H):
    grad(ctx, 0, 0, 0, H, [(0, "#3A1620"), (.6, "#5E2230"), (1, "#2B0F17")]); ctx.paint()
    for i in range(9):   # dobras da cortina
        ctx.rectangle(i * 130 - 30, 0, 64, 1280); ctx.set_source_rgba(0, 0, 0, .18); ctx.fill()
        ctx.rectangle(i * 130 + 34, 0, 34, 1280); ctx.set_source_rgba(1, .7, .6, .06); ctx.fill()
    ctx.move_to(540 - 70, 0); ctx.line_to(540 + 70, 0); ctx.line_to(540 + 520, 1290); ctx.line_to(540 - 520, 1290); ctx.close_path()   # cone de luz
    rad(ctx, 540, 400, 20, 1200, [(0, ("#FFE9B8", .38)), (1, ("#FFE9B8", .02))]); ctx.fill()
    ctx.rectangle(0, 1270, W, H - 1270); grad(ctx, 0, 1270, 0, H, [(0, "#8A5A34"), (1, "#3E2616")]); ctx.fill()
    ctx.rectangle(0, 1262, W, 16); ctx.set_source_rgb(*hexc("#C79A5A")); ctx.fill()
    for i in range(1, 7):
        ctx.move_to(0, 1270 + i * 100); ctx.line_to(W, 1270 + i * 100)
    ctx.set_source_rgba(0, 0, 0, .25); ctx.set_line_width(4); ctx.stroke()


# ------------------------------------------------------------------ ACESSÓRIOS (coordenadas locais da Pipo; topo da cabeça em y ~ -280, olhos em y -128)
def cab_ceu(c, t):   # boina vinho com estrela dourada
    c.save(); c.translate(14, -282); c.rotate(-.12)
    forma(c, pts_elipse(0, 0, 118, 44, 24), hexc("#7A2E3B"), sombra=False, lw=5, seed=71)
    forma(c, pts_elipse(0, -10, 96, 30, 22), hexc("#8E3A49"), sombra=False, lw=0.1, seed=72, contorno=None)
    forma(c, pts_elipse(2, -42, 12, 10, 10), hexc("#5E2230"), sombra=False, lw=4, seed=73)
    estrela(c, 66, 4, 20, "#FFD166")
    c.restore()


def mao_ceu(c, x, y, a, t):   # luneta de latão apontada para cima e para fora
    c.save(); c.translate(x, y); c.rotate(-1.05 + math.sin(t * 2) * .03)
    for (x0, w, h, cor) in ((-8, 70, 26, "#B8873C"), (62, 70, 34, "#C99A4C"), (132, 62, 44, "#B8873C")):
        forma(c, pts_ret(x0, -h / 2, w, h, 6), hexc(cor), sombra=False, lw=4, seed=int(x0) + 90)
    forma(c, pts_elipse(196, 0, 8, 25, 12), hexc("#8CC8E0"), sombra=False, lw=4, seed=95)
    c.restore()


def cab_historia(c, t):   # óculos redondos de latão
    for sx in (-1, 1):
        c.arc(sx * 54, -128, 66, 0, 2 * math.pi); c.set_source_rgb(*hexc("#B8873C")); c.set_line_width(8); c.stroke()
        c.arc(sx * 54 - 18, -150, 14, 3.4, 4.5); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.stroke()
    c.move_to(-12, -134); c.curve_to(-4, -146, 4, -146, 12, -134); c.set_line_width(8); c.set_source_rgb(*hexc("#B8873C")); c.stroke()


def mao_historia(c, x, y, a, t):   # pergaminho enrolado com fita
    c.save(); c.translate(x, y); c.rotate(-.5)
    forma(c, pts_ret(-14, -78, 28, 156, 10), hexc("#E9D7A8"), sombra=False, lw=4, seed=61)
    for yy in (-74, 74):
        forma(c, pts_elipse(0, yy, 18, 8, 10), hexc("#C9B27C"), sombra=False, lw=4, seed=62 + yy)
    forma(c, pts_ret(-17, -10, 34, 20, 4), hexc("#A8323E"), sombra=False, lw=4, seed=63)
    c.restore()


def cab_natureza(c, t):   # chapéu de palha com fita
    c.save(); c.translate(6, -272); c.rotate(.06)
    forma(c, pts_elipse(0, 8, 190, 34, 26), hexc("#E4C27A"), sombra=False, lw=5, seed=51)
    forma(c, pts_elipse(0, -22, 98, 58, 22), hexc("#EBCB86"), sombra=False, lw=5, seed=52)
    forma(c, pts_ret(-98, -12, 196, 24, 8), hexc("#B5452F"), sombra=False, lw=4, seed=53)
    c.restore()


def mao_natureza(c, x, y, a, t):   # folha grande
    c.save(); c.translate(x, y); c.rotate(-.7 + math.sin(t * 2.4) * .05)
    forma(c, [(0, 20), (40, -40), (30, -120), (0, -170), (-30, -120), (-40, -40)], hexc("#5FA04A"), sombra=False, lw=4, seed=41)
    traco(c, [(0, 20), (0, -140)], lw=4, alpha=.5, seed=42)
    c.restore()


def cab_ciencia(c, t):   # óculos de proteção na testa
    c.save(); c.translate(0, -250)
    forma(c, pts_ret(-135, -12, 270, 22, 8), hexc("#2B2B33"), sombra=False, lw=4, seed=31)
    for sx in (-1, 1):
        forma(c, pts_elipse(sx * 50, 0, 46, 34, 18), hexc("#9FD6E0"), sombra=False, lw=5, seed=32 + sx)
        c.arc(sx * 50 - 14, -10, 10, 3.4, 4.6); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(5); c.stroke()
    c.restore()


def mao_ciencia(c, x, y, a, t):   # frasco com líquido e bolhas
    c.save(); c.translate(x, y); c.rotate(-.35)
    forma(c, [(-14, -90), (14, -90), (16, -40), (58, 40), (50, 62), (-50, 62), (-58, 40), (-16, -40)], hexc("#CFE8EE"), sombra=False, lw=4, seed=21)
    forma(c, [(-48, 18), (48, 18), (58, 40), (50, 62), (-50, 62), (-58, 40)], hexc("#6FCB7A"), sombra=False, lw=3, seed=22)
    for i in range(3):
        c.arc(math.sin(t * 3 + i * 2) * 12, -30 - ((t * 60 + i * 40) % 90) * .6, 6 - i, 0, 2 * math.pi); c.set_source_rgba(.8, 1, .85, .8); c.fill()
    c.restore()


def cab_natal(c, t):   # gorro vermelho com pompom
    c.save(); c.translate(0, -268); c.rotate(.08)
    forma(c, [(-104, 10), (-70, -86), (10, -150), (74, -92), (112, 10)], hexc("#B5262E"), sombra=False, lw=5, seed=81)
    forma(c, pts_elipse(0, 10, 124, 26, 20), hexc("#F4EFE4"), sombra=False, lw=5, seed=82)
    forma(c, pts_elipse(20, -150 + math.sin(t * 4) * 4, 24, 24, 12), hexc("#F4EFE4"), sombra=False, lw=5, seed=83)
    c.restore()


def mao_natal(c, x, y, a, t):   # bengala doce
    c.save(); c.translate(x, y); c.rotate(-.3)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 70); c.line_to(0, -60); c.curve_to(0, -120, 70, -120, 70, -60)
    c.set_line_width(30); c.set_source_rgb(*INK); c.stroke_preserve()
    c.set_line_width(20); c.set_source_rgb(*hexc("#F4EFE4")); c.stroke()
    c.restore()


def cab_generico(c, t):   # nada além do laço da Pipo
    pass


def mao_generico(c, x, y, a, t):
    pass


TEMAS = {
    "ceu":       {"fundo": fundo_ceu, "cabeca": cab_ceu, "mao": mao_ceu, "luz": (1.0, 0.98, 0.96), "chaves": ("lua", "céu", "astronom", "espaço", "estrela", "planeta", "eclipse", "sol ", "cosmo")},
    "historia":  {"fundo": fundo_historia, "cabeca": cab_historia, "mao": mao_historia, "luz": (1.05, .99, .9), "chaves": ("história", "histor", "guerra", "antigo", "império", "século", "roma", "egito", "grécia", "mito")},
    "natureza":  {"fundo": fundo_natureza, "cabeca": cab_natureza, "mao": mao_natureza, "luz": (1.05, 1.0, .92), "chaves": ("animal", "planta", "floresta", "oceano", "mar ", "clima", "bicho", "natureza", "terra", "dinossauro")},
    "ciencia":   {"fundo": fundo_ciencia, "cabeca": cab_ciencia, "mao": mao_ciencia, "luz": (.96, 1.0, .98), "chaves": ("ciência", "física", "química", "corpo", "cérebro", "átomo", "energia", "matemática", "tecnologia")},
    "natal":     {"fundo": fundo_natal, "cabeca": cab_natal, "mao": mao_natal, "luz": (1.02, .98, .96), "chaves": ("natal", "papai noel", "ano novo", "réveillon", "ceia")},
    "generico":  {"fundo": fundo_generico, "cabeca": cab_generico, "mao": mao_generico, "luz": (1.04, .98, .92), "chaves": ()},
}


def adivinha_tema(texto_):
    t = (texto_ or "").lower() + " "
    for nome, d in TEMAS.items():
        if any(k in t for k in d["chaves"]):
            return nome
    return "generico"


# ------------------------------------------------------------------ Pipo articulada
def sprite_pipo(tema, p):
    """Desenha a Pipo (superfície SWxSH, RGBA float 0..1) no estado p: {t, fase, passo, aceno, pisca, boca, olhar, sob}."""
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(sf)
    c.translate(SOX, SOY)
    ph = p["fase"]
    dl, dr = max(0, math.sin(ph)) * 34 * p["passo"], max(0, -math.sin(ph)) * 34 * p["passo"]
    sw = math.sin(ph) * 16 * p["passo"]
    arts = {"l": (10 + sw * -1.1 + p.get("braco_l", 0), 8 + 10 * p["passo"]), "r": (10 + sw * 1.1, 8 + 10 * p["passo"])}
    if p["aceno"] > 0:
        k = ease_out(clamp(p["aceno"]))
        arts["r"] = (10 + 135 * k, 14 - 26 * k + math.sin(p["t"] * 13) * 22 * k)   # braço erguido, antebraço balança
    st = {"_t": p["t"], "olhar": p.get("olhar", "camera"), "boca": p.get("boca", "sorriso"), "sobrancelha": p.get("sob", .3), "palpebra": p.get("palpebra", .18),
          "_pisca": p["pisca"], "_arts": arts, "_pes": (dl, dr, sw * .8, -sw * .8)}
    B.desenha_pipo_espiga(c, st, p["t"], 7)
    d = TEMAS[tema]
    d["cabeca"](c, p["t"])
    mo = st.get("_maos", {}).get("l")
    if mo:
        d["mao"](c, mo[0], mo[1], mo[2], p["t"])
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(SH, sf.get_stride() // 4, 4)[:, :SW].astype(np.float32) / 255.0
    a = buf[..., 3:4]
    rgb = np.where(a > 0, buf[..., 2::-1] / np.maximum(a, 1e-4), 0)      # BGRA pré-multiplicado -> RGB reto
    return np.concatenate([np.clip(rgb, 0, 1), a], axis=2)


_gx, _gy = np.meshgrid(np.arange(SW, dtype=np.float32), np.arange(SH, dtype=np.float32))


def curva_rosto(spr, lean, bulge):
    """Corpo curvado: o alto do sprite se inclina em curva (u²) para o lado `lean` (px) e o rosto ganha lente de aumento `bulge` (0..0.3)."""
    u = np.clip((SOY + PE_Y - _gy) / 700.0, 0, 1.4)
    mx = _gx - lean * u ** 2 * 1.0
    my = _gy.copy()
    if bulge > 0:
        fx, fy, R = SOX + lean * .35, SOY - 120, 230.0
        dx, dy = mx - fx, my - fy
        r = np.sqrt(dx * dx + dy * dy) / R
        k = np.where(r < 1, 1 - bulge * np.clip(1 - r * r, 0, 1) ** 1.5, 1.0)   # amostra mais perto do centro = aumenta
        mx, my = fx + dx * k, fy + dy * k
    return cv2.remap(spr, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def coloca(frame, spr, cx, fy, s, sq, rot):
    """Cola o sprite no quadro: pés em (cx, fy), escala s, esticar/achatar sq (1 = nada), giro rot (rad) em torno dos pés."""
    cs, sn = math.cos(rot), math.sin(rot)
    sx, sy = s / sq, s * sq
    M = np.array([[sx * cs, -sy * sn, 0], [sx * sn, sy * cs, 0]], np.float32)
    px, py = SOX, SOY + PE_Y
    M[0, 2] = cx - (M[0, 0] * px + M[0, 1] * py)
    M[1, 2] = fy - (M[1, 0] * px + M[1, 1] * py)
    pm = spr.copy(); pm[..., :3] *= pm[..., 3:4]
    w = cv2.warpAffine(pm, M, (LW_, LH_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = w[..., 3:4]
    frame[:] = frame * (1 - a) + w[..., :3]
    return M


# ------------------------------------------------------------------ acabamento de película
_yy, _xx = np.mgrid[0:LH_, 0:LW_].astype(np.float32)
_vig = 1 - .42 * np.clip(np.sqrt(((_xx - LW_ / 2) / (LW_ * .62)) ** 2 + ((_yy - LH_ / 2) / (LH_ * .62)) ** 2), 0, 1.4) ** 2.2


def pelicula(img, i, luz, rng):
    g = img.mean(axis=2, keepdims=True)
    img = g + (img - g) * .9                       # dessatura um pouco
    img = img * np.array(luz, np.float32)           # matiz quente do tema
    hi = cv2.GaussianBlur(np.clip(img - .72, 0, 1), (0, 0), 22)
    img = img + hi * .55                            # bloom
    img = .045 + img * .955                         # pretos levantados (fosco)
    img = img * _vig[..., None] * (1 + rng.uniform(-.014, .014))
    gr = rng.normal(0, .026, (LH_ // 2, LW_ // 2, 1)).astype(np.float32)
    img = img + cv2.resize(gr[..., 0], (LW_, LH_))[..., None]
    if rng.random() < .22:                          # risco de projetor
        x = int(rng.uniform(40, LW_ - 40)); img[:, x:x + 2] += .10
    for _ in range(int(rng.uniform(0, 4))):         # poeirinha
        cv2.circle(img, (int(rng.uniform(0, LW_)), int(rng.uniform(0, LH_))), int(rng.uniform(1, 3)), (.5, .5, .45), -1)
    return np.clip(img, 0, 1)


# ------------------------------------------------------------------ texto
def cartaz(texto_, tam, cor, w, h, y, extra_linha=False):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    texto(c, texto_, w / 2, y, tam, cor=cor, contorno=MARROM, lw=tam * .09, sombra=True, max_w=w - 120)
    if extra_linha:
        c.set_source_rgba(*cor, .9); c.set_line_width(5)
        c.move_to(w / 2 - 230, y + tam * .78); c.line_to(w / 2 + 230, y + tam * .78); c.stroke()
        c.arc(w / 2, y + tam * .78, 9, 0, 2 * math.pi); c.fill()
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(h, sf.get_stride() // 4, 4)[:, :w].astype(np.float32) / 255.0
    a = buf[..., 3:4]
    return np.concatenate([np.where(a > 0, buf[..., 2::-1] / np.maximum(a, 1e-4), 0), a], axis=2)


def legenda_grupos(fala):
    pal = fala.split()
    n = min(3, max(1, len(pal)))
    gs, k = [], 0
    for i in range(n):
        m = round(len(pal) * (i + 1) / n)
        gs.append(pal[k:m]); k = m
    return gs


def sobre(frame, spr, k=1.0):
    a = spr[..., 3:4] * k
    frame[:] = frame * (1 - a) + spr[..., :3] * a


def legenda_sprite(grupo):
    """Uma linha de legenda no padrão do canal (Fredoka, palavra mais longa em ouro) como RGBA."""
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, LW_, 220)
    c = cairo.Context(sf)
    longa = max(range(len(grupo)), key=lambda i: len(re.sub(r"\W", "", grupo[i])))
    tam = 100
    c.select_font_face(estilo.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(tam)
    tot = sum(c.text_extents(p + " ")[4] for p in grupo)
    esc = min(1.0, (LW_ - 120) / tot)
    tam *= esc; c.set_font_size(tam)
    x = (LW_ - sum(c.text_extents(p + " ")[4] for p in grupo)) / 2
    for i, p in enumerate(grupo):
        w = c.text_extents(p + " ")[4]
        texto(c, p, x, 110, tam, cor=OURO if i == longa else CREME, contorno=MARROM, lw=tam * .1, ancora="l", sombra=True)
        x += w
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(220, sf.get_stride() // 4, 4)[:, :LW_].astype(np.float32) / 255.0
    a = buf[..., 3:4]
    return np.concatenate([np.where(a > 0, buf[..., 2::-1] / np.maximum(a, 1e-4), 0), a], axis=2)


# ------------------------------------------------------------------ linha do tempo
def estado(t, dur):
    """Roteiro de movimento (t em s, dur = 3): chega andando (0-1,6), para e se inclina (1,6-2,6), acena (1,9-2,8), iris-out (2,6-dur)."""
    T_WALK, T_TILT = 1.6, 2.6
    pw = clamp(t / T_WALK)
    e = ease_in_out(pw)
    ph = t * 2 * math.pi / .46
    andando = 1.0 if t < T_WALK else max(0.0, 1 - (t - T_WALK) / .22)
    sq = 1 + (.035 * abs(math.sin(ph)) - .02) * andando
    p = {"t": t, "fase": ph if andando > 0 else 0.0, "passo": andando,
         "aceno": clamp((t - 1.9) / .35) * (1 - clamp((t - 2.75) / .2)), "pisca": 0.0}
    # queda para a frente: a Pipo se aproxima, escala 0.30 -> 0.98; depois inclina e chega perto (1,12)
    k_tilt = ease_out_back(clamp((t - T_WALK) / .55), 1.4)
    s = .30 + (.80 - .30) * e + (.80 * k_tilt if t >= T_WALK else 0)
    fy = LH_ * (.585 + .155 * e + (.17 * k_tilt if t >= T_WALK else 0))
    cx = LW_ * .5 + math.sin(pw * math.pi * 2) * 34 * (1 - pw) + (-10 * k_tilt)
    bob = -abs(math.sin(ph)) * 18 * s * andando
    rot = math.sin(ph) * .03 * andando + (-.035 * k_tilt)
    lean = -62 * k_tilt + (math.sin(ph) * 8 * andando)
    bulge = .24 * k_tilt * (1 - clamp((t - 2.6) / .4) * .4)
    p.update({"olhar": "camera", "boca": "sorriso" if t > 1.0 else "reta", "sob": .05 + .12 * k_tilt, "palpebra": .2 + .06 * k_tilt})
    if 2.35 < t < 2.5:
        p["pisca"] = 1.0
    return p, s, fy + bob, cx, sq, rot, lean, bulge


def monta(pasta_cfg, dur=3.0, saida_dir=None, quadros=None):
    tema = pasta_cfg["tema"]
    tela = pasta_cfg.get("tela") or "Siga o PipoPop"
    grupos = legenda_grupos(pasta_cfg.get("fala") or tela)
    d = TEMAS[tema]
    sfb = cairo.ImageSurface(cairo.FORMAT_ARGB32, LW_, LH_)
    d["fundo"](cairo.Context(sfb), LW_, LH_)
    bg = np.frombuffer(sfb.get_data(), dtype=np.uint8).reshape(LH_, sfb.get_stride() // 4, 4)[:, :LW_, 2::-1].astype(np.float32) / 255.0
    titulo = cartaz(tela, 132, CREME, LW_, 420, 170, extra_linha=True)
    legs = [legenda_sprite(g) for g in grupos]
    n = int(round(dur * FPS))
    rng = np.random.default_rng(22)
    out = []
    for i in range(n):
        if quadros and i not in quadros:
            continue
        t = i / FPS
        p, s, fy, cx, sq, rot, lean, bulge = estado(t, dur)
        pw = clamp(t / 1.6)
        z = 1.0 + .07 * ease_in_out(pw)                      # câmera avança com ela
        M0 = np.array([[z, 0, LW_ * .5 * (1 - z)], [0, z, LH_ * .62 * (1 - z)]], np.float32)
        fr = cv2.warpAffine(bg, M0, (LW_, LH_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sh = np.zeros((LH_, LW_, 1), np.float32)             # sombra no chão
        cv2.ellipse(sh, (int(cx), int(fy + 6)), (int(150 * s * 1.05), int(26 * s * 1.05)), 0, 0, 360, 1.0, -1)
        sh = cv2.GaussianBlur(sh, (0, 0), 14)[..., None]
        fr = fr * (1 - .42 * sh)
        spr = sprite_pipo(tema, p)
        if lean or bulge:
            spr = curva_rosto(spr, lean, bulge)
        M = coloca(fr, spr, cx, fy, s, sq, rot)
        ca = clamp((t - .15) / .4)                           # título entra
        tt = titulo.copy(); tt[..., 3] *= ca
        M1 = np.float32([[1, 0, 0], [0, 1, (1 - ease_out_back(ca, 1.6)) * -60]])
        tt = cv2.warpAffine(tt, M1, (LW_, LH_), flags=cv2.INTER_LINEAR)
        sobre(fr, tt)
        gi = min(len(legs) - 1, int(t / dur * len(legs)))
        ls = np.zeros((LH_, LW_, 4), np.float32); ls[380:600] = legs[gi]
        sobre(fr, ls)
        fr = pelicula(fr, i, d["luz"], rng)
        # iris-out sobre o rosto
        ti = (t - 2.55) / (dur - 2.55 + 1e-6)
        if ti > 0:
            fxy = M @ np.array([SOX, SOY - 110, 1.0], np.float32)
            r0 = math.hypot(LW_, LH_)
            r = r0 * (1 - ease_in_out(clamp(ti))) ** 1.6 if ti < 1 else 0
            if i == n - 1:
                r = 0
            mk = np.zeros((LH_, LW_), np.float32)
            cv2.circle(mk, (int(fxy[0]), int(fxy[1])), max(0, int(r)), 1.0, -1, cv2.LINE_AA)
            mk = cv2.GaussianBlur(mk, (0, 0), 1.6)[..., None]
            fr = fr * mk + np.array([.02, .014, .012], np.float32) * (1 - mk)
        out.append((np.clip(cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_AREA), 0, 1) * 255).astype(np.uint8))
    return out


def grava(frames, caminho):
    h, w = frames[0].shape[:2]
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", caminho], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()


def folha(frames, caminho, idx=None, cols=6):
    idx = idx or [0, 12, 30, 48, 66, 78, 84, 89]
    idx = [min(i, len(frames) - 1) for i in idx]
    tl = [cv2.resize(frames[i], (216, 384), interpolation=cv2.INTER_AREA) for i in idx]
    lin = [np.hstack(tl[k:k + cols]) for k in range(0, len(tl), cols)]
    lin = [np.hstack([l, np.zeros((384, 216 * cols - l.shape[1], 3), np.uint8)]) if l.shape[1] < 216 * cols else l for l in lin]
    cv2.imwrite(caminho, cv2.cvtColor(np.vstack(lin), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])


def troca_no_upload(pasta, final_mp4, dur=3.0):
    """Troca os últimos `dur` s do upload.mp4 pelo cena_final.mp4. Áudio intacto; vídeo recodificado dentro do teto de 3,8 MB (guardrails)."""
    up = os.path.join(pasta, "upload.mp4")
    ori = os.path.join(pasta, "upload_antes_cena_final.mp4")
    if not os.path.exists(ori):
        os.replace(up, ori)
    tot = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ori]).decode().strip())
    corte = tot - dur
    vb = int((3.55e6 * 8 / tot) - 100e3)
    tmp = os.path.join(pasta, "_t.mp4")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", ori, "-i", final_mp4,
           "-filter_complex", f"[0:v]trim=0:{corte:.3f},setpts=PTS-STARTPTS,fps=30[a];[1:v]setpts=PTS-STARTPTS,fps=30[b];[a][b]concat=n=2:v=1:a=0[v]",
           "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "slow", "-b:v", str(vb), "-maxrate", str(int(vb * 1.35)), "-bufsize", str(int(vb * 2.4)),
           "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", f"{tot:.3f}", "-movflags", "+faststart", tmp]
    subprocess.check_call(cmd)
    os.replace(tmp, up)
    return os.path.getsize(up)


def config_da_pasta(pasta, tema=None):
    r = json.load(open(os.path.join(pasta, "roteiro.json"), encoding="utf-8"))
    m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8")) if os.path.exists(os.path.join(pasta, "meta.json")) else {}
    cf = r.get("cena_final") or {}
    t = tema or (m.get("cena_final") or {}).get("tema") if isinstance(m.get("cena_final"), dict) else tema
    t = t or adivinha_tema(" ".join([r.get("titulo", ""), r.get("tema", ""), " ".join(m.get("hashtags", []))]))
    if t not in TEMAS:
        t = "generico"
    return {"tema": t, "tela": cf.get("tela"), "fala": cf.get("fala")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", nargs="?")
    ap.add_argument("--tema")
    ap.add_argument("--dur", type=float, default=3.0)
    ap.add_argument("--troca", action="store_true")
    ap.add_argument("--folha-temas", action="store_true")
    a = ap.parse_args()
    if a.folha_temas:
        quad = []
        for nome in TEMAS:
            fr = monta({"tema": nome, "tela": "Siga o PipoPop", "fala": "Siga o PipoPop pra ver mais."}, a.dur, quadros={40, 78})
            quad += fr
        folha(quad, "/tmp/cf/temas.jpg", idx=list(range(len(quad))), cols=6)
        print("/tmp/cf/temas.jpg"); return
    if not a.pasta:
        ap.error("informe a PASTA")
    cfg = config_da_pasta(a.pasta, a.tema)
    fr = monta(cfg, a.dur)
    mp4 = os.path.join(a.pasta, "cena_final.mp4")
    grava(fr, mp4)
    folha(fr, os.path.join(a.pasta, "cena_final_prev.jpg"))
    print("tema:", cfg["tema"], "->", mp4)
    if a.troca:
        print("upload.mp4:", troca_no_upload(a.pasta, mp4, a.dur), "bytes")


if __name__ == "__main__":
    main()
