"""Três roteirinhos, seis quadros-chave cada, com o boneco de verdade. Gera storyboard.jpg."""
import cairo, math, sys, os
import numpy as np, cv2
import pipo as P, letras as T
W, H = 600, 338; CR = (.96, .89, .70); OU = (.93, .70, .25); ESC = (.075, .055, .04)
def balao(c, x, y, w, h, tip, cor=CR):
    c.new_path(); c.move_to(x + w * .18, y + h * .3); c.line_to(*tip); c.line_to(x + w * .36, y + h * .2); c.close_path(); c.set_source_rgb(*cor); c.fill(); c.new_path(); P.B._m_rr(c, x - w / 2, y - h / 2, w, h, h * .32); c.fill()
def pal(c, s, x, y, k=34, cor=CR, rot=0): c.save(); c.translate(x, y); c.rotate(rot); T.texto(c, T.LARGA, s, k, 0, 0, (*cor, 1)); c.restore()
def base(c, luz=300, k=1):
    c.set_source_rgb(*ESC); c.paint(); g = cairo.RadialGradient(luz, 150, 10, luz, 150, 380); g.add_color_stop_rgba(0, .75, .5, .15, .55 * k); g.add_color_stop_rgba(1, .1, .06, .02, 0); c.set_source(g); c.paint()
    c.rectangle(0, 285, W, 60); c.set_source_rgb(.045, .033, .025); c.fill()
def somb(c, x, w): c.save(); c.translate(x, 287); c.scale(w, 6); c.new_path(); c.arc(0, 0, 1, 0, 7); c.set_source_rgba(0, 0, 0, .6); c.fill(); c.restore()
def pp(c, x, s=.27, y=287, **p):
    k = {q: p.pop(q) for q in ("sx", "sy", "rot", "incl") if q in p}; somb(c, x, 200 * s); P.desenha(c, x, y, s, p, **k)
def corda(c, x, y1, y0=-5): c.new_path(); c.move_to(x, y0); c.line_to(x, y1); c.set_line_width(3); c.set_source_rgb(.72, .58, .36); c.stroke()
# ---- A: o balão vazio
def a1(c): base(c, 330); pp(c, 360, .34, fx=-.4, olhar=(-.3, .8), mao_l=(-60, 140), grao_mao=True, boca="aperta", sob_l=-.5, sob_r=-.5, rot=.06)
def a2(c): base(c, 200); pp(c, 420, .3, fx=-.7, olhar=(-.8, -.8), mao_l=(-230, -60), buraco=True, sob_r=.6, sob_l=.4); P.coracao(c, 215, 135, 34); [pal(c, ch, 70 + i * 52, 286 - [0, 8, 30, 70, 130][i], 50, OU, [0, .05, -.1, .2, -.3][i]) for i, ch in enumerate("CURTE")]
def a3(c): base(c, 400); pp(c, 500, .3, fx=.9, olhar=(.8, 0), incl=-.12, rot=.09, pes=(24, 0, -14, 16), seda=-60, buraco=True); P.coracao(c, 405, 268, 24, .9, 1.15, .1); [pal(c, ch, 95 + i * 58, 285 - [0, 26, 8, 30, 4][i], 48, OU, [.0, .15, -.1, .12, 0][i]) for i, ch in enumerate("SEGUE")]
def a4(c): base(c, 440); balao(c, 330, 105, 190, 110, (438, 178)); pp(c, 480, .32, fx=-.3, olhar=(0, 0), lid=.35, boca="abre", abre=.5, buraco=True, mao_l=(-225, 80), mao_r=(225, 80), sob_l=.6, sob_r=.6); [pal(c, ch, 40 + i * 50, 286, 44, OU) for i, ch in enumerate("SEGUE")]
def a5(c):
    base(c, 470, 1.8); c.save(); c.translate(470, 170); P.B.particulas_estouro.__globals__["random"]; c.scale(.42, .42); P.B.particulas_estouro(c, .1, 7); c.restore(); balao(c, 215, 120, 300, 175, (400, 190)); pp(c, 470, .33, 262, forma="pipoca", boca="abre", abre=1, lid=0, mao_l=(-240, -150), mao_r=(240, -150), sy=1.15, sx=.92, chiq=(.4, -.4))
def a6(c):
    base(c, 500); c.new_path(); c.arc(505, 78, 52, 0, 7); c.set_line_width(5); c.set_source_rgb(*OU); c.stroke(); balao(c, 215, 118, 330, 186, (415, 215)); [P.grao_milho(c, 175 + i * 40, 112 - (8 if i == 1 else 0), 13, 0) for i in range(3)]
    [pal(c, ch, 62 + i * 49, 286, 40, OU) for i, ch in enumerate("COMENTA")]; pp(c, 500, .25, forma="pipoca", fx=-.5, olhar=(-.8, -.4), boca="torta", sob_r=.8, mao_l=(-200, 110), mao_r=(200, 110)); P.coracao(c, 415, 287, 20)
# ---- B: a contrarregra
def b1(c): base(c); corda(c, 380, 190); pp(c, 330, .32, fx=.6, olhar=(.5, -.9), mao_r=(150, -70))
def b2(c): base(c, 210); corda(c, 380, 230); P.coracao(c, 190, 288, 110, 1.1, .9); pal(c, "CURTE", 190, 235, 34); pp(c, 400, .3, fx=-.6, olhar=(-.9, 0), sob_r=.8, mao_r=(110, 150))
def b3(c): base(c, 420); corda(c, 200, 60); corda(c, 520, 60); c.rectangle(170, 60, 380, 80); c.set_source_rgb(*OU); c.fill(); pal(c, "SEGUE", 360, 118, 58, ESC, .03); pp(c, 120, .3, fx=.8, olhar=(.9, -.7), mao_r=(180, 20))
def b4(c): base(c); corda(c, 330, 150); pp(c, 330, .3, 262, olhar=(0, -.9), mao_r=(60, -150), mao_l=(-40, -150), boca="aperta", sob_l=-.6, sob_r=-.6, pes=(10, 0, -8, 8)); pal(c, "COMENTA?", 470, 70, 24)
def b5(c): base(c, 300, 1.8); c.save(); c.translate(300, 170); c.scale(.42, .42); P.B.particulas_estouro(c, .1, 7); c.restore(); pp(c, 300, .33, 250, forma="pipoca", boca="abre", abre=1, mao_l=(-240, -150), mao_r=(240, -150))
def b6(c): base(c); c.rectangle(60, 40, 320, 180); c.set_source_rgb(*CR); c.fill(); corda(c, 90, 40); corda(c, 350, 40); pp(c, 480, .26, forma="pipoca", boca="torta", mao_l=(-200, 110), mao_r=(200, 110))
# ---- C: a panela
def pan(c, q=0):
    c.new_path(); P.B._m_rr(c, 170, 200, 260, 86, 20); c.set_source_rgb(.2, .19, .2); c.fill(); c.rectangle(425, 212, 130, 16); c.fill()
    for i in range(9): c.new_path(); h = 12 + 16 * q * (1 + math.sin(i * 2)); c.move_to(190 + i * 25, 318); c.line_to(200 + i * 25, 318 - h); c.line_to(210 + i * 25, 318); c.set_source_rgb(.95, .5 - .2 * q, .1); c.fill()
def c1(c): base(c); P.desenha(c, 300, 275, .28, dict(olhar=(0, .7))); pan(c)
def c2(c): base(c); pal(c, "CURTE", 300, 70, 46); P.desenha(c, 300, 270, .29, dict(rubor=.3, sob_r=.6, incha=.05)); pan(c, .4); P.coracao(c, 470, 180, 26)
def c3(c): base(c); pal(c, "SEGUE", 300, 70, 46); P.desenha(c, 300, 265, .3, dict(rubor=.6, incha=.12, lid=.4)); pan(c, .8)
def c4(c): base(c, 300, 1.4); pal(c, "COMENTA", 300, 70, 46); P.desenha(c, 303, 262, .31, dict(rubor=1, incha=.25, boca="aperta", sob_l=-1, sob_r=-1, lid=.4)); pan(c, 1.4)
def c5(c): base(c, 300, 1.8); pan(c, 1.4); c.save(); c.translate(300, 140); c.scale(.4, .4); P.B.particulas_estouro(c, .1, 7); c.restore(); P.desenha(c, 300, 215, .33, dict(forma="pipoca", boca="abre", abre=1, mao_l=(-240, -150), mao_r=(240, -150)))
def c6(c): base(c); [P.flocos(c, 30 + (i * 53) % 580, 285 - (i * 7) % 22, 15, i, i) for i in range(34)]; pp(c, 480, .26, forma="pipoca", boca="torta", mao_l=(-200, 110), mao_r=(200, 110))
R = [("A  O BALÃO VAZIO  ·  escolhido", "Ela é muda: abre a boca para falar e o balão sai vazio. Quem preenche é você.", [(a1, "Arranca um grão da própria barriga. Ele resiste."), (a2, "\"Curte\": o grão estoura no ar e vira coração. As letras caem com peso."), (a3, "\"Segue\": ao pé da letra. O coração e as letras vão atrás dela."), (a4, "\"E comenta:\" abre a boca e o balão sai vazio. Dá de ombros."), (a5, "Insiste, incha, ESTOURA. O estouro abre o balão."), (a6, "O balão vazio é o lugar do próximo vídeo; o disco, o da inscrição.")]),
     ("B  A CONTRARREGRA", "Ela puxa cordas e o cenário despenca. Bom de peso, mas são três placas: volta a ser lista, e o estouro não tem causa.", [(b1, "Acha uma corda."), (b2, "O coração cai ao lado dela, de raspão."), (b3, "A placa desce torta."), (b4, "Pendurada: a terceira corda não cede."), (b5, "Estoura de esforço."), (b6, "O telão desce em branco.")]),
     ("C  A PANELA", "Cada pedido aumenta o fogo. Tensão clara, mas ela só espera: os pedidos são letreiro, não ação, e a panela briga com os três temas.", [(c1, "Na panela, sem pressa."), (c2, "\"Curte\": fogo um."), (c3, "\"Segue\": fogo dois."), (c4, "\"Comenta\": fogo três."), (c5, "Estoura e salta fora."), (c6, "Chão coberto de pipoca.")])]
def main():
    m = 36; AW = 3 * W + 4 * m; bl = 120 + 2 * (H + 62) + 20; AH = 120 + 3 * bl
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, AW, AH); c = cairo.Context(s); c.set_source_rgb(.955, .94, .90); c.paint(); ink = (.12, .1, .09, 1)
    T.texto(c, T.LARGA, "CENA FINAL DO LONGO  ·  3 ROTEIROS", 40, m, 74, ink, "l")
    for r, (t, d, q) in enumerate(R):
        y = 120 + r * bl; T.texto(c, T.LARGA, t, 28, m, y + 40, (.75, .3, .05, 1) if r == 0 else ink, "l"); T.texto(c, T.SEMI, d, 23, m, y + 76, ink, "l")
        for i, (f, leg) in enumerate(q):
            x, yy = m + (i % 3) * (W + m), y + 98 + (i // 3) * (H + 62)
            c.save(); c.translate(x, yy); c.rectangle(0, 0, W, H); c.clip(); f(c); c.restore(); T.texto(c, T.SEMI, f"{i + 1}. {leg}", 17.5, x, yy + H + 26, ink, "l")
    a = np.frombuffer(s.get_data(), np.uint8).reshape(AH, s.get_stride() // 4, 4)[:, :AW, :3]
    cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), "storyboard.jpg"), a, [1, 90])
if __name__ == "__main__": main()
