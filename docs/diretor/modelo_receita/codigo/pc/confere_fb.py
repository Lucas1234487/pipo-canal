"""So leitura. Lista os reels da Pagina e acusa os que nao foram entregues (perdidos por defeito).
Uso no PC, dentro do pipo-canal:  python confere_fb.py            (usa o token de ~/.pipo/meta_token, nunca imprime)
Nao publica, nao apaga, nao comenta. So faz GET."""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
G = "https://graph.facebook.com/v21.0"
ALVOS = ["1179680018284369", "1207172201998244", "3209139172614110",            # perdidos depois do conserto
         "1521299693268979", "1207396948392696", "1544444720861682", "1888075349053790",  # perdidos antes
         "1228620073060798", "1930249685005545", "1656995259059991"]              # controles que andaram
CAMPOS = ["published", "privacy", "status", "copyright_check_information", "content_category", "length", "created_time", "permalink_url"]

def tok():
    p = os.path.expanduser("~/.pipo/meta_token")
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else os.environ["META_TOKEN"]

def get(caminho, **d):
    d["access_token"] = tok()
    try:
        with urllib.request.urlopen(G + caminho + "?" + urllib.parse.urlencode(d), timeout=30) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            m = json.loads(e.read()).get("error", {})
        except Exception:
            m = {}
        return {"erro": f"{m.get('code', e.code)}: {str(m.get('message', ''))[:120]}"}

def main(ids):
    if not (os.path.exists(os.path.expanduser("~/.pipo/meta_token")) or os.environ.get("META_TOKEN")):
        print("Este PC nao tem ~/.pipo/meta_token: pulei a conferencia do Facebook."); return
    for i in ids:
        linha = {"id": i}
        for c in CAMPOS:                      # um campo por vez: se a Meta recusar um, os outros ainda vem
            r = get("/" + i, fields=c)
            linha[c] = r.get(c, r.get("erro", "sem valor"))
            time.sleep(0.2)
        print(json.dumps(linha, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1:] or ALVOS)
