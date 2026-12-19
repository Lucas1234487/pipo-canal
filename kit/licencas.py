"""Registro de licenças da mídia pronta por vídeo (longos). Formato: nucleo_longo.md LM2.

Arquivo: <pasta do vídeo>/licencas.json, lista de itens:
  {id, arquivo, fonte_url, autor, licenca, licenca_url, onde_usa, credito}
  licenca: PD | CC0 | CC-BY-x.x   (CC-BY-SA, NC, ND e "royalty free" sem licença clara são recusados)
           | BANCO (19/12, Lucas: "Tudo liberado os bancos de imagem"): Pexels, Pixabay, Unsplash, Coverr, Mixkit, com licença própria
             que permite uso comercial. Exige guardar: banco (nome), data (AAAA-MM-DD em que o item foi baixado), fonte_url na
             página do item no próprio banco e licenca_url ou licenca_texto (a licença do banco naquele dia).
  credito: obrigatório em CC-BY (vai para a descrição); opcional em PD/CC0/BANCO.
Continua proibido (qualquer licença): Giphy, Tenor, imagem do Google sem licença na página de origem e ESA (CC BY-SA 3.0 IGO).

Uso:
  python kit/licencas.py validar <pasta>     (sai 1 se houver erro)
  python kit/licencas.py creditos <pasta>    (imprime o bloco para a descrição; valida antes)
  python kit/licencas.py adicionar <pasta> --id X --arquivo F --url U --autor A --licenca CC0 [--licenca-url U] [--onde-usa T] [--credito C]
      banco: --licenca Pexels --banco pexels --data 2026-12-19 --licenca-url https://www.pexels.com/license/
Regras e fontes: docs/sistema/longos/licencas.md
"""
import argparse, json, os, re, sys

ARQ = "licencas.json"
CAMPOS = ("id", "arquivo", "fonte_url", "autor", "licenca", "licenca_url", "onde_usa", "credito")
_CCBY = re.compile(r"^CC[- ]BY[- ](\d\.\d)$", re.I)
_PROIBIDO = re.compile(r"(^|[-_ ])(NC|SA|ND)([-_ ]|$)", re.I)
ROTULO = {"PD": "domínio público", "CC0": "CC0", "BANCO": "licença do banco"}
# bancos grátis liberados em 19/12 e o domínio de cada um (a fonte_url tem de ser do próprio banco)
BANCOS = {"pexels": "pexels.com", "pixabay": "pixabay.com", "unsplash": "unsplash.com", "coverr": "coverr.co", "mixkit": "mixkit.co"}
_BANCO = re.compile(r"^(" + "|".join(BANCOS) + r")(?:[- ](?:license|licen[cç]a|content license))?$", re.I)
# origens que nunca valem, com qualquer licença declarada
ORIGEM_PROIBIDA = re.compile(r"^https?://(?:[\w-]+\.)*(?:giphy\.com|tenor\.com|esa\.int|gstatic\.com)(?:[/:?#]|$)"
                             r"|^https?://(?:images\.google\.[\w.]+|(?:www\.)?google\.[\w.]+/(?:imgres|search\?[^#]*tbm=isch))", re.I)


def normaliza(lic):
    """'cc by 4.0' -> 'CC-BY-4.0'; 'pd'/'public domain' -> 'PD'; devolve None se não for permitida."""
    s = (lic or "").strip()
    if re.fullmatch(r"(pd|public domain|dom[ií]nio p[uú]blico)", s, re.I):
        return "PD"
    if s.upper() == "CC0" or re.fullmatch(r"cc0[- ]?1\.0", s, re.I):
        return "CC0"
    if _BANCO.match(s) or s.upper() == "BANCO":
        return "BANCO"
    if _PROIBIDO.search(s):
        return None
    m = _CCBY.match(s)
    return "CC-BY-" + m.group(1) if m else None


def carrega(pasta):
    caminho = os.path.join(pasta, ARQ)
    if not os.path.isfile(caminho):
        raise FileNotFoundError(caminho)
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    if not isinstance(dados, list):
        raise ValueError(ARQ + " deve ser uma lista de itens")
    return dados


def valida(itens):
    """Lista de erros (strings); vazia = tudo certo."""
    erros, vistos = [], set()
    for n, it in enumerate(itens, 1):
        ident = str(it.get("id") or "").strip()
        rot = ident or "item #%d" % n
        if not ident:
            erros.append("%s: falta id" % rot)
        elif ident in vistos:
            erros.append("%s: id repetido" % rot)
        vistos.add(ident)
        if not str(it.get("arquivo") or "").strip():
            erros.append("%s: falta arquivo" % rot)
        url = str(it.get("fonte_url") or "")
        if not re.match(r"^https?://", url):
            erros.append("%s: fonte_url precisa ser a página do ITEM (http/https)" % rot)
        elif ORIGEM_PROIBIDA.search(url):
            erros.append("%s: origem proibida (%s): Giphy, Tenor, busca do Google e ESA (CC BY-SA) não valem" % (rot, url[:60]))
        lic = normaliza(it.get("licenca"))
        if lic is None:
            erros.append("%s: licença '%s' não permitida (só PD, CC0, CC-BY-x.x ou banco grátis; nada de SA, NC, ND)" % (rot, it.get("licenca")))
            continue
        if lic == "BANCO":
            erros += valida_banco(it, rot)
        if lic.startswith("CC-BY"):
            if not str(it.get("autor") or "").strip():
                erros.append("%s: CC BY exige autor" % rot)
            if not str(it.get("credito") or "").strip():
                erros.append("%s: CC BY exige crédito para a descrição" % rot)
            if not re.match(r"^https?://", str(it.get("licenca_url") or "")):
                erros.append("%s: CC BY exige licenca_url" % rot)
    return erros


def valida_banco(it, rot):
    """Erros de um item de banco grátis (19/12): nome do banco, data, página de origem no banco e a licença guardada."""
    erros = []
    banco = str(it.get("banco") or "").strip().lower()
    if banco not in BANCOS:
        erros.append("%s: falta o banco (%s)" % (rot, ", ".join(BANCOS)))
    else:
        host = re.sub(r"^https?://", "", str(it.get("fonte_url") or "")).split("/")[0].lower()
        if not (host == BANCOS[banco] or host.endswith("." + BANCOS[banco])):
            erros.append("%s: fonte_url não é a página do item no banco %s" % (rot, banco))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(it.get("data") or "")):
        erros.append("%s: falta a data em que o item foi baixado (AAAA-MM-DD)" % rot)
    if not re.match(r"^https?://", str(it.get("licenca_url") or "")) and not str(it.get("licenca_texto") or "").strip():
        erros.append("%s: guarde a licença do banco (licenca_url ou licenca_texto)" % rot)
    return erros


def bloco_creditos(itens):
    """Texto para a descrição: créditos CC BY (obrigatórios) e, se houver crédito, PD/CC0 (opcional)."""
    obrig, opc = [], []
    for it in itens:
        lic = normaliza(it.get("licenca"))
        c = str(it.get("credito") or "").strip()
        if not c:
            continue
        (obrig if lic and lic.startswith("CC-BY") else opc).append(c)
    linhas = []
    if obrig or opc:
        linhas.append("Credits:")
        linhas += ["- " + c for c in dict.fromkeys(obrig + opc)]
    return "\n".join(linhas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nome in ("validar", "creditos"):
        sub.add_parser(nome).add_argument("pasta")
    a = sub.add_parser("adicionar")
    a.add_argument("pasta")
    for c in ("id", "arquivo", "url", "autor", "licenca"):
        a.add_argument("--" + c, required=True)
    for c in ("licenca-url", "onde-usa", "credito", "banco", "data", "licenca-texto"):
        a.add_argument("--" + c, default="")
    args = ap.parse_args(argv)
    if args.cmd == "adicionar":
        try:
            itens = carrega(args.pasta)
        except FileNotFoundError:
            itens = []
        itens.append({"id": args.id, "arquivo": args.arquivo, "fonte_url": args.url, "autor": args.autor,
                      "licenca": args.licenca if normaliza(args.licenca) == "BANCO" else (normaliza(args.licenca) or args.licenca),
                      "licenca_url": args.licenca_url,
                      "onde_usa": args.onde_usa, "credito": args.credito,
                      **({"banco": args.banco, "data": args.data, "licenca_texto": args.licenca_texto} if args.banco else {})})
        erros = valida(itens)
        if not erros:  # item recusado não entra no registro
            os.makedirs(args.pasta, exist_ok=True)
            with open(os.path.join(args.pasta, ARQ), "w", encoding="utf-8") as f:
                json.dump(itens, f, ensure_ascii=False, indent=2)
    else:
        try:
            itens = carrega(args.pasta)
        except (FileNotFoundError, ValueError) as e:
            print("ERRO: %s" % e)
            return 1
        erros = valida(itens)
    if erros:
        print("\n".join("ERRO: " + e for e in erros))
        return 1
    if args.cmd == "creditos":
        print(bloco_creditos(itens))
    else:
        print("OK: %d item(ns) com licença permitida e crédito presente." % len(itens))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
