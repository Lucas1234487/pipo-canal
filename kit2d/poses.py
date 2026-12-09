"""Teste de POSES dos bichos: desenha todas as poses numa folha PNG (grade) e confere, sem LLM, se cada bicho é UMA peça só.
Nasceu do H de 02/12 (cachorro com pata solta do corpo, ninguém viu antes de ir ao ar). Regra: bicho/personagem usado no vídeo precisa passar aqui.

Como confere: cada pose é desenhada num quadro transparente; os pixels opacos (alfa >= 0,8: a sombra chapada de 30% e o pó translúcido não contam)
viram uma máscara; a máscara é engrossada em `--folga` px (fecha só a falha de traço, nunca um vão de verdade) e contada em componentes conexos.
Um bicho inteiro = 1 componente. Qualquer outro componente maior que `--min-area` (px do quadro cheio) é MEMBRO SOLTO: pata, perna, braço, rabo ou cabeça sem encostar no corpo.
Pontinhos menores que isso (pó, brilho, lágrima) são ignorados. Peça solta DE PROPÓSITO (ex.: samambaia no chão do bicodepato) entra em `_soltos` da pose.

Uso:
    python3 kit2d/poses.py kit2d/cachorro.py --saida /tmp/claude-0/heavy/poses_cachorro.png
    python3 kit2d/poses.py kit2d/bicho.py --saida /tmp/claude-0/heavy/poses_bicho.png [--especie gato]
Saída do processo: 0 = todas as poses conectadas; 1 = lista as poses com membro solto (e a folha marca a peça solta com uma caixa vermelha);
2 = o módulo não tem catálogo de poses (defina POSES = [(rótulo, {estado do bicho}), ...] no módulo, ou use cachorro.py / bicho.py).
Catálogo próprio: um módulo novo de bicho expõe POSES (lista de (rótulo, st)); `st` é o mesmo dict da cena (especie, vista, pose, expressao, anda...); `t` opcional em `st["_t"]`.
Sem dependência nova: cairo, numpy e Pillow, os mesmos do render2d."""
import argparse, importlib, importlib.util, os, sys, math
from collections import deque

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

CW, CH = 900, 700            # célula da folha (px), origem do bicho no centro
OX, OY = 450, 380
ALFA_MIN = 0.8
FASES = (0.0, 0.17, 0.33, 0.5, 0.67, 0.83, 1.0, 1.17)   # fases do ciclo de andar (t em s; passo = t * 6)


def _cairo():
    import cairo
    return cairo


def desenha_pose(st, t=0.5, seed=7):
    """Desenha UMA pose num quadro CW x CH transparente e devolve a imagem RGBA (numpy)."""
    import numpy as np
    cairo = _cairo()
    import bicho
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH)
    ctx = cairo.Context(sf)
    ctx.translate(OX, OY)
    bicho.desenha_bicho(ctx, dict(st), t, {}, seed)
    buf = np.frombuffer(sf.get_data(), dtype=np.uint8).reshape(CH, sf.get_stride() // 4, 4)[:, :CW].copy()
    # cairo guarda BGRA pré-multiplicado: volta para RGBA reto
    a = buf[..., 3:4].astype(float)
    rgb = np.where(a > 0, buf[..., 2::-1].astype(float) * 255.0 / np.maximum(a, 1), 0)
    return np.concatenate([np.clip(rgb, 0, 255), a], axis=2).astype(np.uint8)


def componentes(img, folga=2, min_area=500):
    """Componentes conexos da máscara opaca (engrossada em `folga` px). Devolve lista de (area, (x0, y0, x1, y1)) do maior para o menor; área em px da máscara ORIGINAL."""
    import numpy as np
    mask = img[..., 3] >= int(255 * ALFA_MIN)
    h, w = mask.shape
    grosso = mask.copy()
    for dy in range(-folga, folga + 1):
        for dx in range(-folga, folga + 1):
            if dx * dx + dy * dy <= folga * folga + 1 and (dx or dy):
                sh = np.zeros_like(mask)
                ys, yd = (slice(dy, h), slice(0, h - dy)) if dy >= 0 else (slice(0, h + dy), slice(-dy, h))
                xs, xd = (slice(dx, w), slice(0, w - dx)) if dx >= 0 else (slice(0, w + dx), slice(-dx, w))
                sh[ys, xs] = mask[yd, xd]
                grosso |= sh
    visto = np.zeros_like(grosso)
    comps = []
    ys_, xs_ = np.nonzero(grosso)
    for y0, x0 in zip(ys_.tolist(), xs_.tolist()):
        if visto[y0, x0]:
            continue
        fila = deque([(y0, x0)]); visto[y0, x0] = True
        pts = []
        while fila:
            y, x = fila.popleft(); pts.append((y, x))
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < h and 0 <= nx < w and grosso[ny, nx] and not visto[ny, nx]:
                    visto[ny, nx] = True; fila.append((ny, nx))
        py = np.array([p[0] for p in pts]); px = np.array([p[1] for p in pts])
        area = int(mask[py, px].sum())
        if area >= min_area:
            comps.append((area, (int(px.min()), int(py.min()), int(px.max()), int(py.max()))))
    comps.sort(key=lambda c: -c[0])
    return comps


# ---------------------------------------------------------------- catálogos
def catalogo_cachorro():
    out = []
    for pose in ("parado", "sentado"):
        for alta in (0.0, 1.0):
            for late in (False, True):
                out.append((f"perfil {pose} alta{alta:g}{' late' if late else ''}", dict(especie="cachorro", vista="perfil", pose=pose, alta=alta, late=late)))
    for i, t in enumerate(FASES):
        out.append((f"perfil andando fase{i}", dict(especie="cachorro", vista="perfil", pose="parado", anda=True, _t=t)))
        out.append((f"perfil puxa fase{i}", dict(especie="cachorro", vista="perfil", pose="parado", puxa=True, anda=True, _t=t)))
    out.append(("perfil sentado alta1 alca", dict(especie="cachorro", vista="perfil", pose="sentado", alta=1.0, alca=120)))
    out.append(("perfil parado po", dict(especie="cachorro", vista="perfil", pose="parado", po=1.0)))
    out.append(("perfil parado inclina", dict(especie="cachorro", vista="perfil", pose="parado", inclina=-0.3)))
    for ex in ("neutro", "assustado", "feliz", "desconfiado"):
        out.append((f"perfil parado {ex}", dict(especie="cachorro", vista="perfil", pose="parado", expressao=ex)))
        out.append((f"frente {ex}", dict(especie="cachorro", vista="frente", expressao=ex)))
    out.append(("frente late", dict(especie="cachorro", vista="frente", late=True)))
    out.append(("frente po", dict(especie="cachorro", vista="frente", po=1.0)))
    return out


def catalogo_bicho(so_especie=None):
    import bicho
    out = []
    for esp in bicho.ESPECIES:
        if so_especie and esp != so_especie:
            continue
        if esp == "cachorro":
            if not so_especie:
                continue                                  # o cachorro tem catálogo próprio (cachorro.py)
            out += catalogo_cachorro(); continue
        if esp == "raptor_peru":
            if not so_especie:
                continue                                  # catálogo próprio (raptor_peru.py)
            import raptor_peru
            out += list(raptor_peru.POSES); continue
        if esp == "emu":
            if not so_especie:
                continue                                  # catálogo próprio (emu.py)
            import emu
            out += list(emu.POSES); continue
        if esp == "rena":
            if not so_especie:
                continue                                  # catálogo próprio (rena.py)
            import rena
            out += list(rena.POSES); continue
        if esp == "macaco":
            for k, ex in (("bracos0", dict(bracos=0.0)), ("bracos1", dict(bracos=1.0)), ("braco_dir1", dict(braco_dir=1.0)), ("mira", dict(mira=[300, -100]))):
                out.append((f"{esp} frente {k}", dict(especie=esp, vista="frente", **ex)))
            continue
        dino = esp in bicho.DINOS
        vistas = ("frente", "perfil")          # "cima" é diagrama de campo de visão (cones), não pose de bicho
        poses = ["parado", "andando", "agachado"]
        if esp in bicho.AVES:
            poses += ["bicando", "voando"]
        elif not dino:
            poses += ["bicando"]
        if dino:
            poses = ["parado", "andando"] + (["rugindo", "ombros"] if esp == "tiranossauro" else ["bicando"])
        for v in vistas:
            for p in poses:
                st = dict(especie=esp, vista=v, pose=("parado" if p == "andando" else p))
                if p == "andando":
                    st["anda"] = True
                for i, t in enumerate(FASES if p == "andando" else (0.5, 1.4)):
                    s2 = dict(st, _t=t)
                    soltos = 1 if (esp == "bicodepato" and p == "bicando") else 0   # a samambaia no chão é peça própria
                    if soltos:
                        s2["_soltos"] = soltos
                    out.append((f"{esp} {v} {p}" + (f" f{i}" if p == "andando" else ""), s2))
    return out


def carrega_catalogo(caminho, especie=None):
    nome = os.path.splitext(os.path.basename(caminho))[0]
    if nome == "cachorro":
        return catalogo_cachorro()
    if nome == "bicho":
        return catalogo_bicho(especie)
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    if hasattr(mod, "POSES"):
        return list(mod.POSES)
    return None


# ---------------------------------------------------------------- conferência
def confere(catalogo, folga=2, min_area=500):
    """Roda o catálogo. Devolve (resultados, imagens): resultados = lista de dict(rotulo, ok, soltos=[(area, caixa)], erro)."""
    res, imgs = [], []
    for rotulo, st in catalogo:
        st = dict(st); t = st.pop("_t", 0.5); tol = st.pop("_soltos", 0)
        try:
            img = desenha_pose(st, t=t)
        except SystemExit as e:                           # combinação que o bicho não oferece (ex.: vista inexistente): não é membro solto
            res.append(dict(rotulo=rotulo, ok=True, soltos=[], erro=f"não aplicável: {e}")); imgs.append(None); continue
        comps = componentes(img, folga=folga, min_area=min_area)
        soltos = comps[1:]
        if tol:
            soltos = soltos[tol:]
        res.append(dict(rotulo=rotulo, ok=not soltos and len(comps) > 0, soltos=soltos, erro="" if comps else "pose vazia", corpo=comps[0] if comps else None))
        imgs.append(img)
    return res, imgs


def folha(res, imgs, saida, cols=6, escala=0.4):
    from PIL import Image, ImageDraw
    cw, ch = int(CW * escala), int(CH * escala)
    n = len(res); lin = math.ceil(n / cols)
    sheet = Image.new("RGB", (cols * cw, lin * (ch + 16)), (236, 236, 228))
    d = ImageDraw.Draw(sheet)
    for i, (r, img) in enumerate(zip(res, imgs)):
        x, y = (i % cols) * cw, (i // cols) * (ch + 16)
        if img is not None:
            cel = Image.fromarray(img, "RGBA").resize((cw, ch), Image.LANCZOS)
            sheet.paste(cel, (x, y + 16), cel)
            for _, (x0, y0, x1, y1) in r["soltos"]:
                d.rectangle([x + x0 * escala, y + 16 + y0 * escala, x + x1 * escala, y + 16 + y1 * escala], outline=(220, 0, 0), width=3)
        d.text((x + 3, y + 2), ("OK " if r["ok"] else "SOLTO ") + r["rotulo"][:46], fill=(0, 0, 0) if r["ok"] else (200, 0, 0))
        d.rectangle([x, y, x + cw - 1, y + ch + 15], outline=(190, 190, 180))
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    sheet.save(saida)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("modulo", help="kit2d/cachorro.py, kit2d/bicho.py ou módulo com POSES")
    ap.add_argument("--saida", default="/tmp/claude-0/heavy/poses.png")
    ap.add_argument("--especie", help="só esta espécie (módulo bicho.py)")
    ap.add_argument("--folga", type=int, default=2, help="px que a máscara engrossa antes de contar componentes (fecha falha de traço; vão maior é membro solto)")
    ap.add_argument("--min-area", type=int, default=500, help="peça menor que isso (px opacos) é pontinho (pó, brilho) e não conta")
    a = ap.parse_args(argv)
    cat = carrega_catalogo(a.modulo, a.especie)
    if not cat:
        print(f"{a.modulo}: sem catálogo de poses (defina POSES = [(rótulo, st), ...] no módulo)"); return 2
    res, imgs = confere(cat, a.folga, a.min_area)
    folha(res, imgs, a.saida)
    ruins = [r for r in res if not r["ok"]]
    nome = os.path.basename(a.modulo)
    print(f"{nome}: {len(res)} poses, {len(res) - len(ruins)} conectadas, {len(ruins)} com membro solto. Folha: {a.saida}")
    for r in ruins:
        pecas = ", ".join(f"peça de {ar} px em {cx}" for ar, cx in r["soltos"]) or r["erro"]
        print(f"  SOLTO: {r['rotulo']}: {pecas}")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
