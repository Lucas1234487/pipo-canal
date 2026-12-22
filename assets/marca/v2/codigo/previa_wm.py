"""Prévia das marcas d'água sobre quadros reais de vídeo, no tamanho em que aparecem."""
import os
from base import *
from marca_dagua import OPCOES, SAIDA

PP = os.path.join(MARCA, "..")
fontes = [os.path.join(PP, "loja/estampas_superlua/cena_theia_1920x1080.png"),
          os.path.join(PP, "loja/estampas_aura_v2/cena_halo_1920x1080.png")]
quadros = [Image.open(f).convert("RGBA").resize((1280, 720)) for f in fontes]
W, H = 1280 * 2 + 30, 720 * 3 + 30 * 3 + 60
c = Image.new("RGB", (W, H), (24, 24, 26))
d = ImageDraw.Draw(c)
y = 60
d.text((20, 14), "Marca d'agua no player 1280x720: canto inferior direito, ~70 px; no detalhe, ampliada",
       font=fonte(MONO_B, 26), fill=BRANCO)
for nome in OPCOES:
    wm = Image.open(os.path.join(SAIDA, f"marca_dagua_{nome}_600.png")).resize((70, 70), Image.LANCZOS)
    for i, q in enumerate(quadros):
        qq = q.copy()
        qq.alpha_composite(wm, (1280 - 70 - 28, 720 - 70 - 28))
        z = wm.resize((260, 260), Image.LANCZOS)
        caixa = Image.new("RGBA", (280, 280), (0, 0, 0, 150))
        qq.alpha_composite(caixa, (20, 20))
        qq.alpha_composite(z, (30, 30))
        c.paste(qq.convert("RGB"), (i * (1280 + 30), y))
    d.text((40, y + 310), nome.replace("_", " ").upper(), font=fonte(GROT, 40), fill=BRANCO)
    y += 720 + 30
c.save(os.path.join(MARCA, "previa_marca_dagua_no_video.jpg"), quality=88)
