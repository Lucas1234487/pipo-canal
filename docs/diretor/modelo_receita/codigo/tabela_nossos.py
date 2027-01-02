"""Junta o formato de cada video com os numeros dele (1 linha por video x rede).
Uso (na raiz do repo, com o ramo fila buscado): python3 docs/diretor/modelo_receita/codigo/tabela_nossos.py
Entradas: ramo origin/fila (meta.json, agendado.json), dados/metricool_2027-01-01/, dados/yt_*.
Saida: dados/tabela_videos.csv. Campo vazio = numero que nao existe, nunca zero."""
import json, re, subprocess, datetime as dt, unicodedata, glob
import numpy as np, pandas as pd

BR = dt.timedelta(hours=-3)
def git(*a):
    return subprocess.run(('git',) + a, capture_output=True, text=True).stdout
def le(p):
    try: return json.loads(git('show', 'origin/fila:' + p))
    except Exception: return {}
def limpa(s):
    s = unicodedata.normalize('NFKD', str(s or '')).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
def corpo(s):  # tira a linha "Video completo ...", igual em todos os cortes do mesmo longo
    return limpa('\n'.join(l for l in str(s or '').split('\n') if not limpa(l).startswith('video completo')))

def familia(p):
    s = p.split('_', 1)[1]
    if s in ('LD', 'LA', 'LF', 'LH', 'LC', 'L3'): return 'longo'
    if re.fullmatch(r'K\d', s): return 'corte de longo'
    if s in ('RP', 'RQ'): return 'repost'
    if s == 'R': return 'batalha'
    if s in ('SA', 'SB', 'S7', 'SC', 'SD', 'SE', 'SF', 'SG'): return 'situacao'
    return {'C': 'conhecimento', 'H': 'historia', 'M': 'momento', 'A': 'piloto', 'B': 'piloto'}.get(s, s)

V = {}
for p in git('ls-tree', '-d', '--name-only', 'origin/fila').split():
    if not re.match(r'20\d\d-\d\d-\d\d_', p): continue
    m, a = le(p + '/meta.json'), le(p + '/agendado.json')
    legendas = [m.get(k) for k in ('descricao', 'descricao_pt', 'texto_instagram', 'texto_facebook')]
    for r in ('instagram', 'facebook'):
        x = m.get(r)
        if isinstance(x, dict): legendas += [x.get('legenda'), x.get('descricao')]
    yt = (a.get('youtube') or {}) if isinstance(a, dict) else {}
    V[p] = dict(meta=m, ag=a, legendas=[corpo(x) for x in legendas if x], yt_id=yt.get('id'),
                titulos=[limpa(m.get(k)) for k in ('titulo', 'titulo_pt', 'titulo_en') if m.get(k)])

# rotulos ja usados na tabela antiga do kit (ids e medidas de 24h/72h/7d)
MED = [json.loads(l) for l in open('dados/metricas.jsonl')]

def dia(p): return dt.date.fromisoformat(p[:10])
def prefixo(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n
def acha_legenda(texto, quando):
    t = corpo(texto); cand = []
    for p, v in V.items():
        dist = abs((dia(p) - quando.date()).days)
        n = max([prefixo(l, t) for l in v['legendas']] or [0])
        n = n if n >= 25 else 0
        tit = max([len(x) for x in v['titulos'] if len(x) >= 15 and t.startswith(x)] or [0])
        if max(n, tit): cand.append((-max(n, tit), dist, p))
    return min(cand)[2] if cand else None

def quando_utc(s): return dt.datetime.strptime(s[:14], '%Y%m%d%H%M%S') + BR
def num(x):
    try: return float(x)
    except Exception: return np.nan

linhas, sem_par = [], {'instagram': 0, 'facebook': 0, 'youtube': 0}
def carrega(arq):
    j = json.load(open('dados/metricool_2027-01-01/' + arq)); c = j['headers'][0]['columns']
    return [dict(zip(c, r)) for r in j['rows']]

for x in carrega('ig_reels.json'):
    q = quando_utc(x['IGRE02']); p = acha_legenda(x['IGRE03'], q)
    if not p: sem_par['instagram'] += 1
    linhas.append(dict(video=p, rede='instagram', publicado=q, legenda=x['IGRE03'].split('\n')[0][:80], link=x['IGRE06'],
        views=num(x['IGRE23']), alcance=num(x['IGRE11']), pulo_3s_pct=num(x['IGRE30']), tempo_medio_s=num(x['IGRE24']),
        pct_assistido=num(x['IGRE27']), envios=num(x['IGRE21']), salvos=num(x['IGRE12']), curtidas=num(x['IGRE10']),
        comentarios=num(x['IGRE07']), reposts=num(x['IGRE29'])))
for x in carrega('fb_reels.json'):
    q = quando_utc(x['FBRE02']); p = acha_legenda(x['FBRE05'], q)
    if not p: sem_par['facebook'] += 1
    linhas.append(dict(video=p, rede='facebook', publicado=q, legenda=x['FBRE05'].split('\n')[0][:80], link=x['FBRE06'],
        views=num(x['FBRE10']), alcance=num(x['FBRE11']) or np.nan, tempo_medio_s=num(x['FBRE13']), curtidas=num(x['FBRE08'])))

D = json.load(open('dados/yt_dias_2026-12-28.json'))
CU = json.load(open('dados/yt_curvas_2026-12-28.json'))
FICA = {}
for f in sorted(glob.glob('dados/yt_retencao_*.csv')):
    for r in pd.read_csv(f).itertuples(): FICA[r.video_id] = r.stayed_pct
porid = {v['yt_id']: p for p, v in V.items() if v['yt_id']}
for k, v in D.items():
    q = dt.datetime.fromisoformat(v['publicado'].replace('Z', '+00:00')).replace(tzinfo=None) + BR
    if q < dt.datetime(2026, 11, 20): continue  # videos antigos do canal pessoal
    p = porid.get(k)
    if not p:
        t = limpa(v['titulo']); c = [(abs((dia(p_) - q.date()).days), p_) for p_, w in V.items() if t in w['titulos']]
        p = min(c)[1] if c else None
    if not p: sem_par['youtube'] += 1
    dias = [r for r in v['dias'] if r[1]]  # colunas: data, views, curtidas, envios, comentarios, inscritos
    s = np.array([[float(x or 0) for x in r[1:6]] for r in v['dias']]).sum(0) if dias else [np.nan] * 5
    tot = (CU.get(k) or {}).get('total') or {}
    linhas.append(dict(video=p, rede='youtube', publicado=q, legenda=v['titulo'], link='https://youtu.be/' + k,
        views=s[0], curtidas=s[1], envios=s[2], comentarios=s[3], inscritos=s[4],
        views_dia_da_postagem=float(dias[0][1]) if dias else np.nan,
        pct_assistido=tot.get('averageViewPercentage', np.nan), tempo_medio_s=tot.get('averageViewDuration', np.nan),
        ficou_no_shorts_pct=FICA.get(k, np.nan)))

# 24h / 72h / 7d: so existe o que foi coletado na epoca (kit/dados.py)
jan = {}
for m in MED:
    w = m['janela']
    if w in ('24h', '72h', '7d'): jan[(m['video'], m['rede'], w)] = m['metricas'].get('views')

for l in linhas:
    p = l['video']
    for w in ('24h', '72h', '7d'): l['views_' + w] = jan.get((p, l['rede'], w))
    if not p: continue
    m = V[p]['meta']; t = str(m.get('titulo_pt') or m.get('titulo') or '')
    l.update(familia=familia(p), pilar=m.get('pilar'), tipo=m.get('tipo'), estilo=m.get('estilo') or m.get('estilo_animacao'),
        duracao_s=num(m.get('duracao_s')), voz=m.get('voz_pt') or m.get('voz'), lingua=m.get('lang_audio'),
        titulo=t, titulo_pergunta=int('?' in t), titulo_numero=int(bool(re.search(r'\d', t))),
        frase_de_situacao=int(bool(m.get('padrao'))), serie=m.get('serie'), hora=l['publicado'].hour)

T = pd.DataFrame(linhas)
# rotulos feitos a mao na pesquisa de 01/01 (subjetivos), por id do YouTube; valem para o mesmo video nas outras redes
import ast
fonte = git('show', 'origin/claude/project-thread-1syhwi:docs/diretor/modelo_receita/pesquisa_2027-01-01/nossos/rotulos.py')
ROT = {}
for n in ast.parse(fonte).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'R':
        for k, (serie, gente, emo, tit, tipo) in ast.literal_eval(n.value).items():
            p = porid.get(k)
            if not p and k in D:
                t = limpa(D[k]['titulo']); c = [p_ for p_, w in V.items() if t in w['titulos']]; p = c[0] if c else None
            if p: ROT[p] = dict(serie_rotulo=serie or None, assunto=gente, emocao=emo, titulo_tipo=tit)
for c in ('serie_rotulo', 'assunto', 'emocao', 'titulo_tipo'):
    T[c] = T.video.map(lambda v: ROT.get(v, {}).get(c) if isinstance(v, str) else None)
T['serie'] = T['serie'].fillna(T.serie_rotulo) if 'serie' in T else T.serie_rotulo
T = T.sort_values('publicado')
T['publicacao_n'] = T.groupby(['video', 'rede']).cumcount() + 1   # 2 ou mais = republicacao na mesma rede
T['data'] = T.publicado.dt.strftime('%Y-%m-%d %H:%M')
ordem = ['video', 'rede', 'data', 'publicacao_n', 'familia', 'pilar', 'tipo', 'estilo', 'lingua', 'voz', 'duracao_s', 'hora', 'titulo',
         'titulo_pergunta', 'titulo_numero', 'frase_de_situacao', 'serie', 'assunto', 'emocao', 'titulo_tipo', 'pulo_3s_pct', 'ficou_no_shorts_pct', 'pct_assistido',
         'tempo_medio_s', 'envios', 'salvos', 'curtidas', 'comentarios', 'reposts', 'inscritos', 'alcance', 'views',
         'views_dia_da_postagem', 'views_24h', 'views_72h', 'views_7d', 'legenda', 'link']
T = T.reindex(columns=ordem).sort_values(['data', 'rede'])
T.to_csv('dados/tabela_videos.csv', index=False)
print('linhas', len(T), '| sem par com a pasta:', sem_par)
print(T.groupby('rede')[['video', 'pulo_3s_pct', 'ficou_no_shorts_pct', 'pct_assistido', 'envios', 'views', 'views_dia_da_postagem', 'views_24h', 'views_7d']].count().T)
print('videos distintos', T.video.nunique())
