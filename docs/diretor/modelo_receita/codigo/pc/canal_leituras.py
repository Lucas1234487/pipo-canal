# -*- coding: utf-8 -*-
"""Laboratório 02/01: lê no YouTube Analytics 4 coisas que nunca puxamos. SÓ LEITURA: não publica, não troca, não apaga.
  python canal_leituras.py            usa o token que já existe em ~/.pipo (nunca imprime o token)
  python canal_leituras.py --teste    confere as contas com números inventados, sem internet
1. PAÍS: que parte das views de cada short veio do Brasil, antes, durante e depois da fase em inglês (08 a 19/12).
   Regra escrita antes: se a mediana de Brasil dos shorts desde 20/12 estiver 10 pontos ou mais abaixo da de antes de 08/12, a suspeita "o inglês estragou o
   público de teste" fica de pé. Diferença menor que 5 pontos: ela perde a perna principal.
2. ENVIO: por onde mandaram cada vídeo (WhatsApp, link copiado...).
3. BUSCA: que palavras trouxeram gente, no canal e no vídeo da uva-passa.
4. PRAÇA: quantas views vieram da página do canal para cada mil do feed de Shorts.
Saída: resumo na tela e ~/pipo_ml/canal_leituras.json."""
import json, os, sys, glob, datetime as dt, statistics as st, urllib.request as U, urllib.parse as P, urllib.error
from concurrent.futures import ThreadPoolExecutor
try: sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception: pass
HOJE = dt.date.today().isoformat(); INICIO = '2026-11-21'; URL = 'https://youtubeanalytics.googleapis.com/v2/reports?'

def fase(d): return '1 antes do inglês (até 07/12)' if d < '2026-12-08' else '2 em inglês (08 a 19/12)' if d < '2026-12-20' else '3 desde 20/12'

def http(u, d=None, h={}):
    return json.load(U.urlopen(U.Request(u, data=P.urlencode(d).encode() if d else None, headers=h), timeout=40))

def entra():
    """procura em ~/.pipo um token do YouTube que aceite ler o Analytics"""
    for p in sorted(glob.glob(os.path.join(os.path.expanduser('~'), '.pipo', '*.json'))):
        try:
            t = json.load(open(p, encoding='utf-8'))
            if not isinstance(t, dict) or not t.get('refresh_token'): continue
            c = t
            if not t.get('client_id'):
                c = json.load(open(os.path.join(os.path.dirname(p), 'yt_oauth.json'), encoding='utf-8')); c = c.get('installed', c)
            a = http('https://oauth2.googleapis.com/token', dict(client_id=c['client_id'], client_secret=c['client_secret'], refresh_token=t['refresh_token'], grant_type='refresh_token'))['access_token']
            H = {'Authorization': 'Bearer ' + a}
            http(URL + P.urlencode(dict(ids='channel==MINE', startDate=INICIO, endDate=HOJE, metrics='views')), h=H)
            return H
        except Exception as e:
            print('  não serve:', os.path.basename(p), type(e).__name__, getattr(e, 'code', ''))
    return None

def leitor(H):
    def rel(**k):
        q = dict(ids='channel==MINE', startDate=INICIO, endDate=HOJE); q.update(k)
        try: return http(URL + P.urlencode(q), h=H).get('rows') or []
        except urllib.error.HTTPError as e: return {'erro': e.code}
        except Exception as e: return {'erro': type(e).__name__}
    return rel

def titulos(H, ids):
    R = {}
    for i in range(0, len(ids), 50):
        try:
            for x in http('https://www.googleapis.com/youtube/v3/videos?' + P.urlencode(dict(part='snippet', id=','.join(ids[i:i+50]))), h=H)['items']:
                d = dt.datetime.fromisoformat(x['snippet']['publishedAt'].replace('Z', '+00:00')) - dt.timedelta(hours=3)
                R[x['id']] = (d.date().isoformat(), x['snippet']['title'])
        except Exception as e: print('  títulos:', type(e).__name__, getattr(e, 'code', ''))
    return R

def puxa(rel, H=None, nomes=None):
    V = rel(dimensions='video', metrics='views,shares', sort='-views', maxResults=200)
    if isinstance(V, dict): print('O Analytics recusou a lista de vídeos:', V); return None
    ids = [v[0] for v in V]; nomes = nomes or titulos(H, ids); D = {v[0]: dict(views=v[1], envios=v[2], data=nomes.get(v[0], ('?', '?'))[0], titulo=nomes.get(v[0], ('?', '?'))[1]) for v in V}
    def um(i):
        D[i]['pais'] = rel(dimensions='country', metrics='views', filters='video==' + i, sort='-views', maxResults=25)
        D[i]['origem'] = rel(dimensions='insightTrafficSourceType', metrics='views', filters='video==' + i)
        if D[i]['envios']: D[i]['servico'] = rel(dimensions='sharingService', metrics='shares', filters='video==' + i, sort='-shares', maxResults=25)
    with ThreadPoolExecutor(5) as ex: list(ex.map(um, ids))
    busca = dict(filters='insightTrafficSourceType==YT_SEARCH', dimensions='insightTrafficSourceDetail', metrics='views', sort='-views', maxResults=25)
    uva = next((i for i in ids if 'uva-passa' in D[i]['titulo'].lower()), None)
    return dict(videos=D, busca=rel(**busca), busca_uva=rel(**{**busca, 'filters': f'insightTrafficSourceType==YT_SEARCH;video=={uva}'}) if uva else [], origem=rel(dimensions='insightTrafficSourceType', metrics='views'))

def resumo(R):
    D = R['videos']; G = {}; ruim = 0
    for v in D.values():
        p, o = v.get('pais'), v.get('origem')
        if not isinstance(p, list) or not isinstance(o, list): ruim += 1; continue
        o = dict(o); tot = sum(x[1] for x in p)
        if v['views'] >= 300 and o.get('SHORTS', 0) >= .5 * v['views'] and tot: G.setdefault(fase(v['data']), []).append(100 * dict(p).get('BR', 0) / tot)
    print(f"\n== 1. PAÍS: % de views do Brasil por short (com 300 views ou mais){f'; {ruim} vídeos sem resposta' if ruim else ''}")
    for k in sorted(G): print(f'  {k}: mediana {st.median(G[k]):.0f}% em {len(G[k])} shorts (de {min(G[k]):.0f} a {max(G[k]):.0f})')
    a, c = G.get(fase('2026-12-01')), G.get(fase('2026-12-25')); veredito = 'faltam shorts para decidir'
    if a and c and min(len(a), len(c)) >= 8:
        q = st.median(a) - st.median(c); veredito = 'fica de pé' if q >= 10 else 'perde a perna principal' if q < 5 else 'não dá para dizer'
        print(f'  Queda de {q:.0f} pontos. A suspeita do inglês: {veredito}.')
    else: print('  ', veredito)
    print('\n== 2. ENVIO: por onde mandaram')
    S = {}
    for v in sorted(D.values(), key=lambda v: -v['envios']):
        if isinstance(v.get('servico'), list) and v['servico']:
            for s, n in v['servico']: S[s] = S.get(s, 0) + n
            print(f"  {v['envios']} x {v['titulo'][:60]} ({v['data']}):", ', '.join(f'{s} {n}' for s, n in v['servico'][:4]))
    print('  Total:', S or 'nenhum')
    for nome, k in (('canal', 'busca'), ('vídeo da uva-passa', 'busca_uva')):
        print(f'\n== 3. BUSCA, {nome}:', ', '.join(f'"{t}" {n}' for t, n in R[k][:20]) if isinstance(R[k], list) and R[k] else 'nada (ou pouca gente para o YouTube mostrar)')
    o = dict(R['origem']) if isinstance(R['origem'], list) else {}
    print(f"\n== 4. PRAÇA: {1000 * o.get('YT_CHANNEL', 0) / max(o.get('SHORTS', 0), 1):.1f} views da página do canal a cada mil do feed. Origens:", o)
    return veredito

def teste():
    N = {f'v{i}': (f'2026-12-{1 + i % 7:02d}' if i < 20 else f'2026-12-{20 + i % 9:02d}', 'Uva-passa' if i == 0 else f'vídeo {i}') for i in range(40)}
    for cai, quer in ((15, 'fica de pé'), (0, 'perde a perna principal')):
        def rel(**k):
            f, d = k.get('filters', ''), k.get('dimensions')
            if d == 'video': return [[v, 1000 - int(v[1:]), 1 if v in ('v0', 'v3') else 0] for v in N]
            if d == 'country': b = 90 - (cai if int(f.split('==')[1][1:]) >= 20 else 0); return [['BR', b], ['US', 100 - b]]
            if d == 'sharingService': return [['WHATS_APP', 1]]
            if d == 'insightTrafficSourceDetail': return [['uva passa no arroz', 5]]
            return [['SHORTS', 950], ['YT_CHANNEL', 5]]
        v = resumo(puxa(rel, nomes=N)); assert v == quer, v
    print('\nCONTAS CONFERIDAS')

if __name__ == '__main__':
    if '--teste' in sys.argv: teste(); sys.exit()
    H = entra()
    if not H: print('Este PC não tem token do YouTube com leitura do Analytics em ~/.pipo: pulei as leituras do canal.'); sys.exit()
    R = puxa(leitor(H), H)
    if R:
        resumo(R); c = os.path.join(os.path.expanduser('~'), 'pipo_ml'); os.makedirs(c, exist_ok=True)
        json.dump(R, open(os.path.join(c, 'canal_leituras.json'), 'w', encoding='utf-8'), ensure_ascii=False); print('\nGravado em', os.path.join(c, 'canal_leituras.json'))
