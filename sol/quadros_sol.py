"""As poses e luzes de cada quadro-chave. Sol no centro do mundo; medidas em decímetros."""
import numpy as np
from corpo import V, un, rot
def pega(b, l, Rs, c, dedos, polo, curva, folga=.12, recuo=1.35, **k):
    """mão sobre o Sol no ponto c (direção a partir do centro), palma para ele"""
    c, dedos = un(V(*c)), V(*dedos); f = un(dedos - c * (dedos @ c)); return dict(l=l, alvo=c * (Rs + folga + .25) - f * recuo * .55 + c * .15, polo=V(*polo), dedos=un(f + c * .28), palma=-c + f * .1, curva=curva, **k)
GAR = (.35, .42, .38, .40, .46)   # garra em volta da esfera
ABR = (.05, .10, .06, .10, .16)   # mão aberta que empurra
def rq(x, y, z):
    r = np.radians; return rot((0, 0, 1), r(z)) @ rot((0, 1, 0), r(y)) @ rot((1, 0, 0), r(x))
AZ, OU, BR = (.35, .65, 1.6), (1.6, .75, .22), (1.3, 1.2, 1.3)
def leque(p, l, itens, f=1.):
    """braços de luz em leque: (alvo a partir do ombro, polo, transparência)"""
    S = p.c.ps("upperarm01." + l)
    for a, po, al in itens: d = un(V(*a)); p.braco_luz(l, f, al, alvo=S + V(*a), polo=V(*po), dedos=un(d + V(0, .1, .1)), palma=un(V(-d[0] * .3, .2, 1)), curva=ABR)

# 1. choque das duas sobre o Sol
R1 = 2.05
G1, P1 = [(-.86, .34, .42), (.50, .80, .42)], [(.90, -.36, .30), (-.74, -.62, .32)]
def g1(g):
    c = g.c; c.R0 = rq(24, 22, -10); c.tronco(26, 4, -8); c.poe("spine01", V(-1.75, 4.15, -1.2)); c.cabeca(V(.40, -.46, .85), V(.10, 1, .15)); c.braco(**pega(c, "R", R1, G1[0], (.1, -1, .5), (-1, .25, -.2), GAR)); c.braco(**pega(c, "L", R1, G1[1], (.75, -.5, .7), (.9, .7, -.2), GAR)); g.saia(1., 9., 1.1, V(-3, 0, -3))
def p1(p):
    c = p.c; c.R0 = rq(-8, -20, -10); c.tronco(-6, -4, -4); c.poe("spine01", V(1.25, -6.9, -.7)); c.cabeca(V(-.36, .30, .88), V(.22, 1, -.2)); c.braco(**pega(c, "L", R1, P1[0], (-.1, 1, .3), (1, -.5, -.2), ABR)); c.braco(**pega(c, "R", R1, P1[1], (.15, 1, .5), (-1, -.3, -.1), ABR)); p.corpo_(1.); p.olhos(1.)
    leque(p, "L", [((2.6, 5.2, -1.6), (1, -.3, 0), .85), ((3.6, 2.9, -1.), (.5, -1, 0), .75), ((3.8, .4, -.2), (.2, -1, 0), .55)]); leque(p, "R", [((-3.6, 4.6, -1.8), (-1, -.4, 0), .85), ((-4.6, 2.3, -1.), (-.4, -1, 0), .8), ((-4.4, -.1, -.2), (0, -1, -.2), .6)])
    p.coroa(1.1, 1.05); p.chamas(1., 3000, 2.2, V(.10, .8, -.3))
# 2. a Gravidade fecha as mãos e a malha afunda
R2 = .80
G2 = [(-.93, .10, .30), (.93, .10, .30)]
def g2(g):
    c = g.c; c.R0 = rq(14, 0, 0); c.tronco(12, 4, 3); c.poe("spine01", V(0, 1.55, -2.3)); c.cabeca(V(.10, .02, 1), V(-.10, 1, .1)); c.braco(**pega(c, "R", R2, G2[0], (.0, .75, .65), (-1, -.25, -.2), (.5, .5, .46, .5, .55), .30, 1.2)); c.braco(**pega(c, "L", R2, G2[1], (-.1, .65, .75), (1, -.25, -.2), (.5, .5, .46, .5, .55), .30, 1.2))
# 4. a Pressão explode para fora
R4 = 3.0
def p4(p):
    c = p.c; c.R0 = rq(6, 10, 4); c.tronco(-14, 4, 2); c.poe("spine01", V(.4, -5.9, 3.0)); c.cabeca(V(-.14, .20, 1), V(.08, 1, -.1)); S = [c.ps("upperarm01." + l) for l in "LR"]; c.braco("L", S[0] + V(4.4, 2.3, 1.4), V(.3, -1, -.2), un(V(.75, .7, .1)), un(V(-.1, .25, 1)), ABR); c.braco("R", S[1] + V(-4.4, 2.0, 1.6), V(-.3, -1, -.2), un(V(-.75, .7, .1)), un(V(.1, .25, 1)), ABR); p.corpo_(1.); p.olhos(1.)
    leque(p, "L", [((1.5, 5.6, -1.2), (1, -.3, 0), .9), ((3.3, 4.6, -.8), (1, -.6, 0), .9), ((5.3, .6, .3), (.2, -1, 0), .9), ((4.6, -1.6, .8), (.1, -1, 0), .75)]); leque(p, "R", [((-1.5, 5.6, -1.2), (-1, -.3, 0), .9), ((-3.3, 4.6, -.8), (-1, -.6, 0), .9), ((-5.3, .5, .3), (-.2, -1, 0), .9), ((-4.6, -1.7, .8), (-.1, -1, 0), .75)])
    p.coroa(1.6, 1.25); p.chamas(1., 2600, 2.6, V(0, .75, -.1), foge=V(.5, -6, 1))
def g4(g):
    c = g.c; c.R0 = rq(-12, 16, 14); c.tronco(6, 4, 8); c.poe("spine01", V(-1.0, 5.3, -3.2)); c.cabeca(V(.26, -.42, .88), V(-.32, 1, .1)); S = [c.ps("upperarm01." + l) for l in "LR"]; c.braco("L", S[0] + V(3.6, .2, 3.4), V(.6, .6, -.5), un(V(.35, .75, .5)), un(V(.1, -.55, .85)), (.15, .15, .2, .25, .35)); c.braco("R", S[1] + V(-3.6, -1.2, 3.2), V(-1, .4, -.4), un(V(-.65, .45, .5)), un(V(.1, -.65, .8)), (.15, .12, .2, .28, .4)); g.saia(1., 6., .8, V(0, 2, -7), .8)
# 7. empate: todas as mãos no Sol
R7 = 1.8
G7, P7 = [(-.80, -.42, .42), (-.52, .72, .46)], [(.80, -.42, .42), (.52, .72, .46)]
def g7(g):
    c = g.c; c.R0 = rq(22, 58, 0); c.tronco(20, 6, 0); c.poe("spine01", V(-4.1, 1.95, -.8)); c.cabeca(V(.80, -.22, .56), V(.15, 1, .05)); c.braco(**pega(c, "R", R7, G7[0], (.5, -.6, .6), (-.5, -1, .3), GAR)); c.braco(**pega(c, "L", R7, G7[1], (.9, .1, .5), (-.1, .7, -.8), GAR)); g.saia(1., 9., 1.2, V(-3, 0, -2), .6)
def p7(p):
    c = p.c; c.R0 = rq(20, -58, 0); c.tronco(16, -6, 0); c.poe("spine01", V(4.1, 1.6, -.8)); c.cabeca(V(-.74, -.08, .66), V(-.1, 1, -.05)); c.braco(**pega(c, "L", R7, P7[0], (-.5, -.6, .6), (.5, -1, .3), ABR)); c.braco(**pega(c, "R", R7, P7[1], (-.6, .5, .5), (.1, .7, -.8), ABR)); p.corpo_(1.); p.olhos(1.)
    for l, k in (("L", (.35, -.88, .36)), ("L", (.98, .12, .20)), ("R", (.12, .97, .22))): p.braco_luz(f=1., al=.9, **pega(c, l, R7, k, (-.3, .5, .8), (.6, -1, .2), ABR))
    leque(p, "L", [((3.2, 4.4, -1.), (1, -.4, 0), .8), ((1.2, 5.4, -2.), (1, -.2, 0), .7), ((4.4, 1.6, -.6), (.3, -1, 0), .6)]); p.coroa(1.1, 1.1); p.chamas(1., 1800, 2.2, V(.5, .7, -.4))
LUZ_G = [((-9, 9, -9), (-1.5, 4, 0), 3200, (.22, .48, 1.), 4), ((-3, 9, 14), (-1.3, 5.6, 0), 2600, (.62, .76, 1.), 4)]
LUZ_P = [((9, -12, 8), (1.7, -5, 0), 700, (1., .50, .18), 5), ((-4, -3, 14), (1.2, -5, 0), 700, (1., .66, .36), 4)]
con = lambda R, G, P, e=1.: [(V(*c) * R, AZ, e) for c in G] + [(V(*c) * R, OU, e) for c in P]
CENAS = {
 "1": dict(Rs=R1, luz_sol=13., cam=dict(pos=V(0, -1.2, 36), alvo=V(0, .1, 0), larg=9.8), g=g1, p=p1, monta_g=dict(f=1.), luzes=LUZ_G + LUZ_P,
    manto=dict(f=.8, pontas=[(-6, -7, -5), (-9, 0, -5), (-8, 8, -7), (0, 11.5, -9), (8, 10, -8), (10, 3, -7), (8.5, -3, -6)], onda=1., Rs=R1),
    comp=dict(txt="O Sol está sendo esmagado\nagora mesmo.", eixo=(.42, .90), br=1.05, qu=.15, lentes=[((-1.3, 6.2, -1), 2.6)], ondas=(26, 170, 620, .2), pipo=(945, 560, .28), contato=con(R1, G1, P1),
        placa=(1.13, 0, .55, 620))),
 "2": dict(Rs=R2, luz_sol=60., cor_sol=(1., .82, .58), cam=dict(pos=V(0, 11, 23), alvo=V(0, .85, 0), larg=6.5), g=g2, monta_g=dict(f=1.3), luzes=[((-7, 6, -7), (0, 3, -2), 2600, (.22, .48, 1.), 3), ((7, 7, -6), (0, 3, -2), 1600, (.30, .50, 1.), 3), ((-4, 9, 11), (0, 3.6, -1), 1300, (.62, .76, 1.), 3)],
    manto=dict(f=1., pontas=[(-6, -3, -4), (-7, 2, -5), (-6, 7, -7), (0, 9.5, -8), (6, 7, -7), (7, 2, -5), (6, -3, -4)], onda=.7, Rs=R2, afunda=.2), poco=dict(f=1.1, y0=-.45, prof=2.3, Rs=1.05, onda=1.),
    comp=dict(txt="Só não desaba porque algo\nempurra de volta.", eixo=(0, 1.), br=1.15, qu=.95, poeira=.7, lentes=[((0, 3.4, -2), 2.2)], ondas=(16, 150, 500, .1), crista=.35, pipo=(150, 1290, .27), contato=con(R2, G2, [], .9), part=260, fg=.9, fp=.2, aura=dict(g=.5))),
 "4": dict(Rs=R4, luz_sol=11., cam=dict(pos=V(0, -3.5, 34), alvo=V(0, .1, 0), larg=12.), g=g4, p=p4, monta_g=dict(f=1.), luzes=[((-9, 14, -8), (-1.6, 7, -3), 4200, (.22, .48, 1.), 4), ((-2, 11, 12), (-1.6, 7, -3), 2600, (.62, .76, 1.), 4), ((-5, -4, 16), (0, -4, 3), 900, (1., .66, .36), 4)],
    manto=dict(f=1.5, pontas=[(-9, 1, -5), (-9, 6, -6), (-6, 10, -8), (0, 11.5, -9), (6, 10.5, -8), (9, 6, -6), (9, 1, -5)], onda=1.6, Rs=R4, rasgo=.62, amp=1.4, afunda=.0),
    comp=dict(txt="Ela empurra de volta,\ncom tudo.", eixo=(.1, 1.), br=1.1, qu=.0, lentes=[((-1.0, 8.4, -3), 2.)], ondas=(44, 210, 900, .0), crista=1.5, pipo=(945, 330, .27), part=900, risco=2.6, fg=.3, fp=1., aura=dict(p=.7, g=.5),
        placa=(-1.5, 1.42, 1., 620))),
 "7": dict(Rs=R7, luz_sol=18., cam=dict(pos=V(0, -1., 34), alvo=V(0, .5, 0), larg=10.), g=g7, p=p7, monta_g=dict(f=1.1), luzes=[((-9, 6, -7), (-3, 3, -1), 3200, (.22, .48, 1.), 4), ((-1, 7, 13), (-2.6, 3.6, 0), 2200, (.62, .76, 1.), 4), ((9, 4, -7), (3, 2, -1), 1200, (1., .5, .18), 4), ((2, 5, 13), (2.6, 3., 0), 700, (1., .66, .36), 4)],
    manto=dict(f=1.6, pontas=[(-4, -9, -4), (-8, -5, -4), (-9, 2, -5), (-8, 9, -7), (-2, 11, -9), (5, 11, -10), (9, 7, -10)], onda=1.4, Rs=R7, afunda=.8),
    comp=dict(txt="Por enquanto, empate.", eixo=(1., .1), br=1.2, qu=.35, lentes=[((-2.5, 3.6, -1), 2.2)], ondas=(62, 200, 1100, .15), crista=1.5, pipo=(140, 1440, .27), contato=con(R7, G7, P7, .8), part=900, risco=1.8, fg=1., fp=1.,
        placa=(.06, 0, 1.15, 760))),
}
