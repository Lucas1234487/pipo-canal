"""E-FUNIL (11/12, decisão do Lucas): 3 braços no Instagram, em rodízio por reel.

meta.json "funil":
  {"tipo": "nenhum"}                                            controle
  {"tipo": "participacao", "pergunta_pt": "Comenta o que a Pipo deveria fazer agora 👇"}
        sem mimo: pede um palpite (o que a Pipo / o personagem deveria fazer, o que você acha que é). Nada vai por direct.
  {"tipo": "mimo", "palavra": "PISTA", "mimo": "resposta"|"fato_bonus"|"wallpaper",
   "chamada_pt": "Comenta PISTA que eu te mando a resposta no direct 🌽", "texto_dm_pt": "<o que a Pipo manda>"}
        preferência do Lucas: 1) resposta/explicação extra do próprio vídeo, 2) fato bônus (com fonte), 3) wallpaper.
O pedido fica SÓ na legenda do IG/FB e no comentário fixado, nunca dentro do vídeo (núcleo F4 continua).
Rodízio: braço = ["nenhum", "participacao", "mimo"][dia_do_ano % 3] do dia de publicação, o mesmo nos 3 pilares do dia
(o G6 compara por dia). Uso: python3 kit/funil.py WORK  (0 = ok)
"""
import json, os, re, sys
from datetime import date

BRACOS = ("nenhum", "participacao", "mimo")
MIMOS = ("resposta", "fato_bonus", "wallpaper")


# 12/12 (Lucas: "só 2 experimentos por vez"): E-FUNIL PAUSADO a partir de 13/12; volta na fila depois do E-IDIOMA.
PAUSADO_DESDE = date(2026, 12, 13)


def braco_do_dia(d):
    if PAUSADO_DESDE and d >= PAUSADO_DESDE:
        return "nenhum"
    return BRACOS[d.timetuple().tm_yday % 3]


def checa(meta):
    f = []
    fn = meta.get("funil")
    if not fn:
        return ["meta.json sem \"funil\" (E-FUNIL): use o braço do dia, kit/funil.py braco_do_dia"]
    t = fn.get("tipo")
    if t not in BRACOS:
        return [f"funil.tipo '{t}' fora de {BRACOS}"]
    if t == "participacao" and not str(fn.get("pergunta_pt", "")).strip():
        f.append("funil participacao sem pergunta_pt")
    if t == "mimo":
        p = str(fn.get("palavra", ""))
        if not re.fullmatch(r"[A-ZÁÉÍÓÚÃÕÇ]{3,10}", p):
            f.append("funil.palavra: 1 palavra curta em MAIÚSCULAS (3 a 10 letras)")
        if fn.get("mimo") not in MIMOS:
            f.append(f"funil.mimo fora de {MIMOS}")
        if p and p not in str(fn.get("chamada_pt", "")):
            f.append("funil.chamada_pt precisa ter a palavra")
        if fn.get("mimo") != "wallpaper" and len(str(fn.get("texto_dm_pt", "")).strip()) < 20:
            f.append("funil.texto_dm_pt vazio: escreva já a mensagem que a Pipo manda")
    return f


def main(a):
    if not a:
        print(__doc__); return 2
    meta = json.load(open(os.path.join(a[0], "meta.json"), encoding="utf-8"))
    f = checa(meta)
    for x in f:
        print("FALHA ", x)
    print("braço de hoje:", braco_do_dia(date.today()))
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
