"""Adereços do C 2026-12-21 (Mito ou verdade? ep. 1, o verão e a distância do Sol), todos pequenos, na praia do misto_cen:
`sol_perto` (sol enorme com halo e raios; `u` 0..1 incha/brilha; centro), `globo_neve` (globo de neve com prédios e neve dentro; `u` 0..1 racha; base em y 0),
`isopor` (caixa de isopor com tampa azul; `globo` 1 põe o globo de neve pequeno em cima; base em y 0), `neve_cai` (flocos caindo na tela toda; `u` 0..1 abre/fecha; centro),
`orbita_areia` (órbita riscada na areia; `ov` 1 = oval, 0 = quase círculo; `u` 0..1 o traço aparece; solzinho no foco; centro),
`bola_terra` (bola de praia azul/verde; `palito` px de palito espetado, `incl` graus de inclinação do palito, `luz` 0/1 raios de sol de lado; base em y 0), `fumaca_areia` (fumacinha subindo; base em y 0).
atalho: desenhos de 1 forma + 2 tons, sem animação interna além de neve/fumaça por tempo. Quando melhorar: graveto que risca a órbita na mão do tio.
Teste: kit2d/testes/verao_c/teste_verao_c.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, pts_elipse, pts_ret, clamp

SOL, SOL_E, SOL_C = hexc("#FFC21A"), hexc("#F28C28"), hexc("#FFE680")
AZ, AZ_E, VERDE = hexc("#2A7DE1"), hexc("#1B4F9C"), hexc("#3E8E55")
NEVE = hexc("#F4F8FF")


def _glow(ctx, r, cor, a):
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*cor, a); ctx.fill()


def desenha_sol_perto(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0)); r = 190 + 40 * u
    for k, a in enumerate((0.10, 0.14, 0.2)):
        _glow(ctx, r * (1.9 - 0.3 * k) + 6 * math.sin(t * 3), SOL_C, a + 0.1 * u)
    for k in range(14):
        ang = 2 * math.pi * k / 14 + t * 0.35
        l0, l1 = r * 1.08, r * (1.3 + 0.1 * math.sin(t * 4 + k) + 0.15 * u)
        traco(ctx, [(math.cos(ang) * l0, math.sin(ang) * l0), (math.cos(ang) * l1, math.sin(ang) * l1)], lw=14, cor=SOL_E, seed=seed + k, amp=0.3)
    forma(ctx, pts_elipse(0, 0, r, r, 36), SOL, sombra=False, lw=7, seed=seed, sombreado=0.1, amp=0.4)
    forma(ctx, pts_elipse(-r * 0.3, -r * 0.3, r * 0.4, r * 0.3, 16), SOL_C, sombra=False, lw=0, contorno=None, seed=seed + 40)
    return {"corpo": (-r * 1.3, -r * 1.3, r * 1.3, r * 1.3)}


def _globo(ctx, t, seed, rach=0.0, neve=True):
    """globo de neve centrado em x 0, base em y 0 (altura ~ 300)."""
    forma(ctx, pts_ret(-96, -52, 192, 52, 12), hexc("#8A5A34"), sombra=False, lw=5, seed=seed, sombreado=0.12)
    forma(ctx, pts_elipse(0, -170, 120, 120, 30), hexc("#CFE9FF"), sombra=False, lw=6, seed=seed + 1, amp=0.3)
    ctx.save(); ctx.new_path(); ctx.arc(0, -170, 114, 0, 2 * math.pi); ctx.clip()
    for k, (x, w, h, c) in enumerate(((-72, 44, 90, "#C8322E"), (-26, 40, 130, "#2B3A67"), (22, 46, 100, "#F28C28"), (66, 36, 76, "#3E8E55"))):
        forma(ctx, pts_ret(x - w / 2, -54 - h, w, h + 8, 2, 2), hexc(c), sombra=False, lw=3, seed=seed + 5 + k, amp=0.2)
        for j in range(3):
            ctx.rectangle(x - 7, -54 - h + 14 + j * 26, 14, 12); ctx.set_source_rgb(*hexc("#FFE680")); ctx.fill()
        ctx.rectangle(x - w / 2, -58 - h, w, 9); ctx.set_source_rgb(*NEVE); ctx.fill()
    if neve:
        for k in range(26):
            f = (t * (0.22 + 0.1 * (k % 4) / 4) + (k * 0.618) % 1.0) % 1.0
            ctx.arc(-100 + ((k * 83) % 200) + 6 * math.sin(t * 3 + k), -285 + f * 230, 4.5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.restore()
    forma(ctx, pts_elipse(-40, -232, 30, 14, 12), BRANCO, sombra=False, lw=0, contorno=None, seed=seed + 20)   # brilho do vidro
    if rach > 0:
        n = int(1 + 5 * rach)
        for k in range(n):
            a = -math.pi / 2 + (k - n / 2) * 0.5
            traco(ctx, [(0, -170), (math.cos(a) * 60 + 8 * k, -170 + math.sin(a) * 60), (math.cos(a) * 118, -170 + math.sin(a) * 118)], lw=4, seed=seed + 30 + k, amp=0.8)


def desenha_globo_neve(ctx, st, t, pal, seed):
    _globo(ctx, t, seed, clamp(st.get("u", 0.0)))
    return {"corpo": (-120, -292, 120, 4)}


def desenha_isopor(ctx, st, t, pal, seed):
    forma(ctx, pts_ret(-104, -104, 208, 104, 8), hexc("#F4F8FF"), sombra=False, lw=5, seed=seed, sombreado=0.1)
    forma(ctx, pts_ret(-112, -128, 224, 30, 8), AZ, sombra=False, lw=5, seed=seed + 1)
    for k in range(3):
        traco(ctx, [(-70 + k * 70, -90), (-70 + k * 70, -20)], lw=3, cor=hexc("#C9D6E8"), seed=seed + 2 + k, amp=0.2)
    if st.get("globo"):
        ctx.save(); ctx.translate(0, -128); ctx.scale(0.38, 0.38); _globo(ctx, t, seed + 50); ctx.restore()
        return {"corpo": (-112, -250, 112, 4)}
    return {"corpo": (-112, -128, 112, 4)}


def desenha_neve_cai(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 1.0)); w, h = 1080, 1900
    for k in range(int(70 * u)):
        f = (t * (0.16 + 0.12 * (k % 5) / 5) + (k * 0.618034) % 1.0) % 1.0
        x = -w / 2 + ((k * 137) % 1000) / 1000.0 * w + 26 * math.sin(t * 2 + k)
        r = 5 + (k % 4) * 2
        ctx.arc(x, -h / 2 + f * h, r * 1.9, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
        ctx.arc(x, -h / 2 + f * h, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


def desenha_orbita_areia(ctx, st, t, pal, seed):
    ov = clamp(st.get("ov", 1.0)); u = clamp(st.get("u", 1.0))
    rx = 300; ry = 62 + (1 - ov) * 180; off = 150 * ov + 4          # foco fora do centro quando oval
    n = max(2, int(48 * u)); cor = hexc("#B98A45")
    pts = [(math.cos(2 * math.pi * i / 48 + 2.6) * rx, math.sin(2 * math.pi * i / 48 + 2.6) * ry) for i in range(n + 1)]
    traco(ctx, pts, lw=14, cor=cor, seed=seed, amp=1.5)
    if u > 0.9:
        forma(ctx, pts_elipse(off, 0, 26, 26, 14), SOL, sombra=False, lw=4, seed=seed + 1, amp=0.2)
    return {"corpo": (-rx - 10, -ry - 10, rx + 10, ry + 10)}


def desenha_bola_terra(ctx, st, t, pal, seed):
    r = 46; p = st.get("palito", 0.0); inc = math.radians(st.get("incl", 0.0))
    ox, oy = math.sin(inc) * p, -math.cos(inc) * p
    if p > 0:
        traco(ctx, [(0, 0), (ox, oy)], lw=7, cor=hexc("#8A5A34"), seed=seed, amp=0.3)
    cy = oy - r + (0 if p > 0 else 0)
    ctx.save(); ctx.translate(ox, oy - r)
    forma(ctx, pts_elipse(0, 0, r, r, 24), AZ, sombra=False, lw=5, seed=seed + 1, sombreado=0.14)
    for k, (x, y, w, h) in enumerate(((-16, -14, 20, 14), (14, 6, 17, 20), (-8, 22, 14, 8))):
        forma(ctx, pts_elipse(x, y, w, h, 10), VERDE, sombra=False, lw=3, seed=seed + 2 + k, amp=0.2)
    if st.get("luz"):
        ctx.save(); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.clip()
        ctx.rectangle(-r, -r, r * 1.1, r * 2); ctx.set_source_rgba(1, 0.92, 0.5, 0.45); ctx.fill(); ctx.restore()
        for j in range(3):
            traco(ctx, [(-r * 2.6, -r * 1.9 + j * 36), (-r * 1.3, -r * 1.0 + j * 34)], lw=7, cor=SOL, seed=seed + 9 + j, amp=0.3)
    ctx.restore()
    return {"corpo": (-r - 4, min(oy - 2 * r, -2 * r) - 4, r + 4, 4)}


def desenha_fumaca_areia(ctx, st, t, pal, seed):
    for k in range(5):
        f = (t * 0.7 + k * 0.2) % 1.0
        x = (k - 2) * 26 + 10 * math.sin(t * 3 + k); y = -f * 110
        ctx.arc(x, y, 10 + 14 * f, 0, 2 * math.pi); ctx.set_source_rgba(0.98, 0.95, 0.9, 0.8 * (1 - f)); ctx.fill()
    return {"corpo": (-70, -130, 70, 4)}


DESENHOS_VERAO_C = {"sol_perto": desenha_sol_perto, "globo_neve": desenha_globo_neve, "isopor": desenha_isopor, "neve_cai": desenha_neve_cai,
                    "orbita_areia": desenha_orbita_areia, "bola_terra": desenha_bola_terra, "fumaca_areia": desenha_fumaca_areia}
BASE_SOMBRA = {"globo_neve": (0, 110), "isopor": (0, 112), "bola_terra": (0, 40), "fumaca_areia": (0, 50)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_VERAO_C)
    BASE.update(BASE_SOMBRA)
