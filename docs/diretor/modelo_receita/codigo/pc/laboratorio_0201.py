# -*- coding: utf-8 -*-
"""Laboratório de 02/01: 3 perguntas novas nas bases públicas que já estão no PC. Só estudo (TikTok 1M é CC BY-NC 4.0).

USO (uma vez):   python laboratorio_0201.py            roda as 3 perguntas, uma de cada vez, e escreve o resumo
                 python laboratorio_0201.py --so 2     refaz só a pergunta 2 e remonta o resumo
SAÍDA: $HOME/pipo_ml/laboratorio_0201.md (resumo), laboratorio_0201_exemplos.md (15 textos por grupo) e
       laboratorio_0201_histograma.md (histograma fino). Não baixa, não instala e não apaga nada.

================ REGRAS, ESCRITAS ANTES DE RODAR NA BASE REAL (02/01/2027) ================
Gerais
 G1. Canais divididos como sempre: md5(id do autor) % 5. Partes 0 e 1 ACHAM, 2 e 3 CONFEREM. A parte 4 é trancada: nenhuma conta a usa.
 G2. "Achou" = passa em Benjamini-Hochberg a 5% entre os testes principais da própria pergunta E tem o tamanho mínimo.
     "Conferiu" = mesmo sentido nas partes 2 e 3, com p < 0,05 dividido pelo número de achados, e tamanho de 1,05x ou mais.
     Só vale o que achou E conferiu. Erro sempre por canal (vídeos do mesmo canal não contam como provas separadas).
 G3. Placebos passam pela mesma conta. Placebo com p < 0,003 em qualquer metade = régua suspeita, e o resumo avisa
     (são uns 14 placebos-metade no total: por acaso puro, uma rodada em cada 25 avisa à toa).
 G4. Gente de menos = "não dá para responder", que é diferente de "não funciona".

1. TAREFA DE DOIS (envio por view)
 - Vídeos com 1.000 views ou mais em 30 dias, de canais com 10 ou mais desses. Medida: log do envio por view, puxado para o costume do
   canal quando há pouca view (2.000 views de peso), contra os outros vídeos do MESMO canal, descontando duração, tamanho do texto, texto na tela e época.
 - Grupos sem sobreposição: TAREFA DE DOIS; PEDIDO SECO (manda pra, marca); TAREFA SOZINHO (testa aí); SÓ CITA gente (parente, amigo, par).
   Quem tem tarefa de dois E pedido seco fica num grupo à parte, fora dos testes.
 - Testes principais (4): tarefa de dois contra o costume, contra só cita, contra pedido seco, contra sozinho. Tamanho mínimo: 1,10x.
 - VALE se "contra o costume", "contra só cita" e "contra sozinho" passarem para cima. Mínimo: 60 vídeos em 30 canais em cada metade.
 - Placebos: o rótulo no vídeo ANTERIOR do canal; texto que cita dia da semana; e 200 sorteios de rótulo para aferir a margem de erro.

2. LOTES (degraus nas views finais, 14 dias)
 - Faixas: até 1.000 seguidores e de 1.000 a 5.000 no dia do post (5.000 a 20.000 só para comparar). Até 200 vídeos por canal. De 30 a 20.000 views.
 - Histograma de 0,05 em 0,05 do log10. Curva lisa = spline cúbica com nós a cada 0,6 (larga demais para copiar um degrau). Degrau = janela de
   0,15 com 15% ou mais de vídeos além da curva, BH entre todas as janelas das 2 faixas; confere na MESMA janela (10% ou mais).
   A janela também precisa ter 10% a mais que a média dos dois lados (0,15 para cá e para lá): sem isso é só a curva mal encaixada.
 - Cada canal com seu degrau: blocos de 50 vídeos seguidos, teste de duas corcovas (tipo "dip"), contra 5% que dariam por acaso.
   VALE se as duas metades passarem de 10% dos blocos com o limite de baixo acima de 5%.
 - Quem sobe: vídeos do mesmo canal com as views do fim do 1º dia no mesmo degrau. Degraus achados acima; se nenhum, os nossos (135, 230, 500, 1.150).
   Subiu = 14 dias depois tem 2,5x o centro do degrau. Testes principais (4): envio, salvo, comentário e curtida por view no 1º dia, todos juntos na
   conta, com views e ritmo do 1º dia descontados. Tamanho mínimo: 1,10x por desvio-padrão.
 - Placebos: views borradas (some o degrau, fica a curva); cada canal empurrado por um tanto sorteado; número sorteado; segundo par do horário.

3. SEÇÃO FIXA (a 10ª edição rende mais que a 1ª?)
 - Rubrica = nome fixo antes ou depois de um separador ("Deu no jornal: ..."), 3 edições ou mais, até 60% dos vídeos do canal, com o RESTO do texto
   mudando, usada por no máximo 5 canais ("pov", "storytime" são formato de todos, não rubrica). "Parte 2", "ep. 3" e "dia 12" ficam fora.
 - A 1ª edição precisa vir depois de 10 vídeos e 21 dias de base, senão não sabemos se é a 1ª.
 - Medida: log das views contra a mediana dos 20 vídeos avulsos vizinhos do mesmo canal (o que o canal fazia no mesmo período fora da rubrica).
 - Desistência: seção que vai mal para. Cada edição recebe peso 1 / chance de ter chegado ali dado o que já tinha rendido. Canal com várias rubricas divide o voto.
 - Testes principais (3): edições 8 a 12 contra 3 a 5 com esse peso (o que DECIDE); mesma rubrica, 8 a 12 contra 1 a 3, sem peso; rubrica (3ª a
   12ª, com peso) contra avulso. Só o primeiro decide: a conta crua cai sozinha, porque rubrica costuma nascer de um
   sucesso, e a comparação com avulso sobe sozinha, porque rubrica ruim morre antes da 3ª. Tamanho mínimo: 1,10x. Mínimo: 50 canais com 8 edições ou mais em cada metade.
 - Placebos: seção de mentira (o avulso seguinte a cada edição); ordem das edições embaralhada.
 - YTShorts-92K, se estiver no PC: mesma conta, só para comparar; não muda o veredito.
==========================================================================================="""
import os, sys, re, json, math, time, glob, pickle, argparse, hashlib, subprocess, traceback, unicodedata, collections, warnings
import numpy as np

warnings.filterwarnings('ignore')
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception: pass

RAIZ = os.environ.get('PIPO_ML') or os.path.join(os.path.expanduser('~'), 'pipo_ml')   # igual aos outros programas
CASA = os.path.join(RAIZ, 'estouro')
NOME = 'laboratorio_0201'
TMP = os.path.join(RAIZ, NOME + '_partes')
cam = lambda *p: os.path.join(CASA, *p)
D0 = np.datetime64('2024-06-01')
MED = ('play_count', 'like_count', 'comment_count', 'share_count', 'collect_count')
ACHA, CONF = (0, 1), (2, 3)
LIMITE_MIN = {1: 8, 2: 5, 3: 5}      # minutos por pergunta: 18 no pior caso
T0 = time.time()


def diz(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
def num(x, d=2): return f'{x:.{d}f}'.replace('.', ',')
def passou(j):
    if not j or not j['conferiu']: return 'não passou'
    return 'PASSOU (para mais)' if j['sentido'] > 0 else 'PASSOU (para menos)'
def lista(x): return ', '.join(x[:-1]) + (' e ' if len(x) > 1 else '') + x[-1]
def mil(n): return f'{int(n):,}'.replace(',', '.')


def grava_txt(p, t):
    with open(p + '.t', 'w', encoding='utf-8', newline='\n') as f: f.write(t)
    os.replace(p + '.t', p)


class Parte:
    """resultado de uma pergunta; grava a cada linha nova para nada se perder se quebrar no meio"""
    def __init__(s, n, titulo):
        s.p = os.path.join(TMP, f'parte{n}.json'); s.d = dict(titulo=titulo, linhas=[], placebos=[], numeros={}, pronta=False)
        s.salva()
    def salva(s): grava_txt(s.p, json.dumps(s.d, ensure_ascii=False, indent=1, default=float))
    def linha(s, t): print('   ' + t, flush=True); s.d['linhas'].append(t); s.salva()
    def placebo(s, nome, *rs):
        ruim = any(r and r['p'] < .003 for r in rs)
        s.d['placebos'].append(dict(nome=nome, ruim=ruim, r=[r and dict(vezes=r['vezes'], p=r['p']) for r in rs])); s.salva(); return ruim
    def fim(s): s.d['pronta'] = True; s.salva()


# ------------------------------------------------------------------ contas comuns
def p_z(z): return math.erfc(abs(z) / math.sqrt(2))


def bh(ps):
    ps = np.asarray(ps, float); o = np.argsort(ps); q = ps[o] * len(ps) / np.arange(1, len(ps) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]; r = np.empty_like(q); r[o] = np.minimum(q, 1); return r


def res(b, ep, **k):
    """b em log; ep = margem por canal"""
    if not (np.isfinite(b) and np.isfinite(ep) and ep > 0): return None
    return dict(b=float(b), ep=float(ep), vezes=math.exp(b), baixo=math.exp(b - 1.96 * ep), alto=math.exp(b + 1.96 * ep), p=p_z(b / ep), **k)


def fmt(r): return 'sem conta' if not r else f"{num(r['vezes'])}x ({num(r['baixo'])} a {num(r['alto'])})"


def julga(achou, conferiu, minimo=1.10):
    """achou, conferiu: dicionários nome -> resultado. Devolve o que passou pelas regras G2"""
    nomes = [k for k, r in achou.items() if r]
    if not nomes: return {}
    q = dict(zip(nomes, bh([achou[k]['p'] for k in nomes])))
    ok = [k for k in nomes if q[k] < .05 and abs(achou[k]['b']) >= math.log(minimo)]
    v = {}
    for k in nomes:
        c = conferiu.get(k); passou = k in ok
        cf = bool(passou and c and c['b'] * achou[k]['b'] > 0 and c['p'] < .05 / len(ok) and abs(c['b']) >= math.log(1.05))
        v[k] = dict(q=float(q[k]), achou=passou, conferiu=cf, sentido=1 if achou[k]['b'] > 0 else -1)
    return v


def dentro(M, c):
    """tira a média do canal de cada coluna"""
    M = np.asarray(M, np.float64); n = np.bincount(c)
    if M.ndim == 1: return M - (np.bincount(c, M) / np.maximum(n, 1))[c]
    return np.column_stack([dentro(M[:, j], c) for j in range(M.shape[1])])


def regride(y, X, c):
    """mínimos quadrados dentro do canal, erro por canal"""
    _, c = np.unique(c, return_inverse=True); X = dentro(X, c); y = dentro(y, c); H = X.T @ X
    Hi = np.linalg.pinv(H); b = Hi @ (X.T @ y); e = y - X @ b; G = c.max() + 1
    J = np.column_stack([np.bincount(c, X[:, j] * e, minlength=G) for j in range(X.shape[1])])
    return b, Hi @ (J.T @ J) @ Hi * G / max(G - 1, 1)


def logistica(X, y, w=None, l2=1.):
    X = np.column_stack([np.ones(len(X)), X]); b = np.zeros(X.shape[1]); w = np.ones(len(y)) if w is None else w
    R = l2 * np.eye(len(b)); R[0, 0] = 0
    for _ in range(40):
        p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30))); d = np.linalg.solve((X * (w * p * (1 - p))[:, None]).T @ X + R + 1e-9 * np.eye(len(b)), X.T @ (w * (y - p)) - R @ b)
        b += np.clip(d, -2, 2)
        if np.abs(d).max() < 1e-6: break
    return b


# ------------------------------------------------------------------ leitura da base (mesmos arquivos do estouro_base.py)
PRECISA = ['chave.npz', 'seg_dia.npz', 'alvo.npz', *[m + '.npy' for m in MED]]


def confere_base():
    """True se dá para rodar. Se faltar tabela pronta mas houver a base baixada, refaz com o estouro_base.py do repositório, sem baixar nada"""
    if not os.path.isdir(CASA): raise SystemExit(f'Não achei a pasta da base: {CASA}\nSe ela fica em outro lugar, defina PIPO_ML antes de rodar.')
    falta = [f for f in PRECISA + ['txt.pkl'] if not os.path.exists(cam(f))]
    if not falta: return
    diz('faltam tabelas prontas:', ', '.join(falta)); par = [cam(f + '.parquet') for f in ('videos', 'engagement_daily', 'creator_daily')]
    if not all(os.path.exists(p) and os.path.getsize(p) > 1000 for p in par): raise SystemExit('E a base baixada (parquet) também não está completa. Rode antes a tarefa f01_base da fila.')
    aqui = os.path.dirname(os.path.abspath(__file__))
    cand = [aqui, os.path.join(RAIZ, 'repo', 'docs', 'diretor', 'modelo_receita', 'codigo', 'pc')] + [os.path.dirname(p) for p in glob.glob(os.path.join(RAIZ, '*', 'docs', 'diretor', 'modelo_receita', 'codigo', 'pc', 'estouro_base.py'))]
    for d in cand:
        if os.path.exists(os.path.join(d, 'estouro_base.py')):
            diz('refazendo com', os.path.join(d, 'estouro_base.py'), '(uns minutos, só desta vez)'); sys.path.insert(0, d); import estouro_base as E
            E.passo_tabelas(); E.passo_alvo(); E.passo_textos(); return
    raise SystemExit('E não achei o estouro_base.py para refazer. Copie este programa para a pasta codigo/pc do repositório e rode de lá.')


class Dados:
    """Só as linhas das partes 0 a 3. 'i' é a linha na base; o resto já vem cortado. Ordenado por canal e data."""
    def __init__(s, textos=False):
        A = np.load(cam('alvo.npz')); fold = A['fold']; s.i = np.where((fold >= 0) & (fold < 4))[0]; i = s.i
        s.fold = fold[i].astype(np.int8); s.fin = A['fin'][i].astype(np.float64); s.f0 = A['f0'][i].astype(np.float64)
        Z = np.load(cam('chave.npz')); au = Z['au'][i]; ct = Z['ct'][i]; s.du = np.nan_to_num(Z['du'][i].astype(np.float64)); N = len(Z['au'])
        if len(fold) != N: raise SystemExit('alvo.npz e chave.npz têm tamanhos diferentes: a base foi refeita pela metade.')
        u, s.can = np.unique(au, return_inverse=True); s.nc = len(u); s.seg = ct.astype('datetime64[s]').astype(np.int64)
        s.dia = ((ct - D0) / np.timedelta64(1, 'D')).astype(np.int32); s.ini = np.r_[0, np.where(np.diff(s.can))[0] + 1, len(i)]
        prim = s.ini[:-1]
        for k in range(0, s.nc, max(1, s.nc // 50)):   # a divisão gravada é mesmo a de sempre?
            if int(hashlib.md5(str(int(u[k])).encode()).hexdigest(), 16) % 5 != s.fold[prim[k]]: raise SystemExit('A divisão de canais gravada não é a de sempre. Paro por segurança.')
        if (np.diff(s.can) < 0).any(): raise SystemExit('A base não está em ordem de canal.')
        diz(f'base: {mil(len(i))} vídeos de {mil(s.nc)} canais (partes 0 a 3)')
        if textos:
            D, ST, _ = pickle.load(open(cam('txt.pkl'), 'rb'))
            if len(D) != N: raise SystemExit('txt.pkl é de outra base.')
            s.D = [x if isinstance(x, str) else '' for x in D[i]]; s.ST = [x if isinstance(x, str) else '' for x in ST[i]]; del D, ST, _
            diz('textos lidos')
    def med(s, nome, dia):
        """contador acumulado até o dia (0 = dia do post); nunca negativo"""
        x = np.load(cam(nome + '.npy'), mmap_mode='r'); return np.maximum(np.asarray(x[:, dia])[s.i], 0).astype(np.float64)
    def metade(s, q): return np.isin(s.fold, ACHA if q == 0 else CONF)


LIMPA = re.compile(r'https?://\S+')
def limpa(t):
    """minúsculas, sem acento, sem link, sem hashtag, @fulano vira @"""
    if not t: return ''
    t = LIMPA.sub(' ', t)
    if not t.isascii(): t = ''.join(x for x in unicodedata.normalize('NFKD', t.replace('’', "'").replace('‘', "'")) if not unicodedata.combining(x))
    t = re.sub(r'@[\w.]+', '@', re.sub(r'#\S+', ' ', t)); return re.sub(r'[ \t\r\f\v]+', ' ', t.lower()).strip()


# ================================================================== PERGUNTA 1
GE = r"(?:mom|mommy|mum|mummy|mama|mother|dad|daddy|father|parents?|sister|brother|sibling|siblings|grandma|grandpa|grandmother|grandfather|nana|family|husband|wife|hubby|wifey|boyfriend|girlfriend|bf|gf|partner|spouse|crush|friends?|bestie|besties|bff|roommate|cousin|aunt|uncle|son|daughter|kids?|child|children|coworkers?|teammate|boss|man|girl|teacher)"
GP = r"(?:mae|pai|pais|irma|irmao|irmaos|avo|vo|vovo|familia|marido|esposa|mulher|namorad[oa]|ficante|amig[oa]s?|prim[oa]|tio|tia|filh[oa]s?|colegas?|parceir[oa]|chefe|professora?|crush|sogra|cunhad[oa]|galera|turma|casal)"
GS = r"(?:mama|papa|madre|padre|padres|herman[oa]s?|abuel[oa]s?|familia|espos[oa]|marido|novi[oa]|amig[oa]s?|prim[oa]s?|ti[oa]|hij[oa]s?|pareja|companer[oa]s?|jefe|suegra|crush|mejor amig[oa])"
SE = r"(?:your|ur|a|an|some|another|the)(?: \w+){0,2}"                  # your / your best / a close
SP = r"(?:(?:o|a|os|as) )?(?:seus?|suas?|teus?|tuas?|um|uma)(?: melhor(?:es)?| propri[oa])?"
SS = r"(?:tus?|un|una|sus?)(?: mejor(?:es)?)?"
LE = r"(?:the person|someone|somebody|whoever|the one|a person)(?:'s| is| who is| that is)?(?: sitting| standing)? ?(?:right )?(?:next to|beside|near|closest to) (?:you|u)"
LP = r"(?:quem|(?:a )?pessoa|alguem)(?: que)?(?: esta| ta| estiver| tiver)?(?: sentad[oa]| ai)? (?:do|ao|no) (?:seu |teu )?lado"
LS = r"(?:quien|la persona|alguien)(?: que)?(?: esta| este| tienes| tengas)?(?: sentad[oa])? (?:a tu lado|al lado)"
DOIS = [
    # inglês
    rf"ask (?:{SE} {GE}|{LE}|(?:him|her|them) (?:to|if|what|which|who|why|how|where|when))\b",
    rf"(?:try|do|play|test|use)(?: this| it| that| these)?(?: \w+){{0,3}} (?:with|on) (?:{SE} {GE}|{LE}|someone|somebody|whoever)\b",
    rf"show (?:(?:this|it|that)(?: \w+)? to )?(?:{SE} {GE}|him|her|them|someone|{LE})(?: this| it)?[^.!?\n]{{0,15}}(?:without (?:telling|saying|context|explaining)|and (?:see|watch|ask|film|record|don'?t|wait|tell)|(?:see|watch) (?:what|if|how|their|his|her))",
    rf"(?:look at|turn to|tap|poke|hug|high five|point (?:to|at)|tell|text|call|challenge|tickle|slap|kiss) {LE}",
    rf"(?:challenge|text|call|tell|hug|surprise|race|quiz|prank|invite|dare) (?:{SE} {GE})\b(?! about)",
    rf"(?:grab|find|get|pick) (?:{SE} {GE}|someone) (?:and|to|for)\b",
    rf"(?:have|make|let) (?:your|ur|a) (?:\w+ )?{GE} (?:close|guess|pick|hold|say|read|choose|do|try|answer|draw|count|touch|stand|sit|name)\b",
    rf"(?:pick|choose|agree on|create|set|have) (?:a |an )?(?:\w+ )?(?:safe ?word|code ?word|password|secret word)[^.!?\n]{{0,15}} with (?:{SE} )?{GE}",
    r"(?:first|last) (?:one|person|to)(?: \w+){1,6} (?:wins|loses|pays|buys|has to|gets to|does)\b",
    r"whoever (?:\w+ ){1,5}(?:first|last|loses|wins|laughs|pays|buys)\b", r"loser (?:has to|buys|pays|does|gets)\b",
    # português
    rf"pergunt(?:a|e|em)(?: isso| esse| essa)? (?:pra|pro|para|a|ao)(?: {SP})? (?:{GP}|{LP}|alguem|el[ea])\b",
    rf"(?:faz|faca|facam|tenta|tente|tentem|testa|teste|testem|brinca|brinque|joga|jogue|joguem|experimenta|experimente|usa|use)(?: \w+){{0,4}} com (?:{SP} {GP}|(?:a |o |os |as )?{GP}|{LP}|alguem|el[ea])\b",
    rf"mostr(?:a|e|em)(?: \w+){{0,3}} (?:pra|pro|para)(?: {SP})? ?(?:{GP}|{LP}|alguem|el[ea])\b[^.!?\n]{{0,15}}(?:sem (?:avisar|falar|contar|dizer|explicar)|e (?:ve|veja|olha|espera|pergunta|filma|grava|nao)|reacao)",
    rf"(?:olha|olhe|pergunta|pergunte|cutuca|cutuque|abraca|abrace|aponta|aponte|vira|vire|fala|fale|chama|chame|desafia|desafie|beija|belisca)(?: \w+){{0,2}} (?:pra |pro |para |com |a |o )?{LP}",
    rf"(?:desafia|desafie|liga|ligue|convida|convide|chama|chame|abraca|abrace|surpreenda|reune|reuna)(?: agora| hoje)? (?:(?:pra|pro|para|com) )?(?:{SP} {GP}|os {GP}|a {GP})\b",
    rf"(?:fala|fale|diz|diga|conta|conte) (?:isso )?(?:pra|pro|para) {SP} {GP} (?:que|nao|sem|e)\b",
    rf"(?:combina|combine|combinem|escolhe|escolha|escolham|crie|cria|criem)(?: \w+){{0,6}} (?:com|em) (?:{SP} |a |os )?{GP}\b",
    r"quem (?:chegar|terminar|achar|acertar|rir|errar|perder|piscar|acabar|conseguir|encontrar|descobrir)(?: \w+){0,3} (?:primeiro|por ultimo|paga|perde|ganha|compra|lava)\b",
    # espanhol
    rf"pregunt(?:a|ale|ales|en|enle|enles)(?: esto| eso)? a (?:{SS} {GS}|{LS}|alguien|el|ella)\b",
    rf"(?:haz|hazlo|hagan|haganlo|intenta|intentalo|intenten|prueba|pruebalo|prueben|juega|juegalo|jueguen)(?: \w+){{0,4}} con (?:{SS} {GS}|{LS}|alguien)\b",
    rf"(?:ensena|ensenale|muestra|muestrale|muestraselo|ensenaselo)(?: \w+){{0,3}} a (?:{SS} {GS}|{LS}|alguien)\b[^.!?\n]{{0,15}}(?:sin (?:decir|avisar|explicar)|y (?:mira|ve|pregunta|graba|dile|espera|no)|reaccion)",
    rf"(?:reta|llama|abraza|invita|desafia|sorprende|dile|mira|etiqueta y reta) a (?:{SS} {GS}|{LS})\b",
    rf"(?:elige|elijan|acuerda|acuerden|crea|creen)(?: \w+){{0,5}} con (?:{SS} )?{GS}\b",
    r"(?:quien|el que) (?:llegue|termine|pierda|encuentre|se ria|parpadee|gane|acabe)(?: \w+){0,2} (?:primero|ultimo|paga|pierde|compra|gana)\b",
]
SECO = [
    r"tag (?:a|an|your|ur|someone|somebody|the|that|us|them|him|her|1|2|3|two|three)\b(?! team| line)",
    r"(?:send|forward) (?:this|it|that)(?: \w+){0,2} to\b", r"(?:send|forward) (?:this|it) (?:video )?(?:to|if|2)\b", r"share (?:this|it)(?: \w+)?(?: with| to)\b", rf"show (?:this|it)(?: \w+)? to (?:{SE} {GE}|someone)",
    r"(?:manda|mande|mandem|envia|envie|encaminha|encaminhe|compartilha|compartilhe)(?: \w+){0,3} (?:pra|pro|para|com)\b", r"(?:marca|marque|marquem)(?: aqui| ai)? (?:o|a|os|um|uma|aquel[ea]|quem|seu|sua|alguem|ess[ea]|el[ea]|teu|tua)\b", rf"mostr(?:a|e) (?:isso|esse video|este video) (?:pra|pro|para)\b",
    r"(?:manda|mandale|mandaselo|mandalo|envia|enviale|enviaselo|envialo|comparte|compartelo)(?: esto| este| el)?(?: video)? (?:a|con)\b", r"(?:etiqueta|arroba|menciona|taguea|etiqueten)(?: aqui)? a\b",
]
SOZINHO = [
    r"try (?:this|it|that)(?: one| trick| test| game| challenge| hack)?(?: at home| out| now| today| yourself|[.!?\n]|$)", r"(?:pause|stop) (?:the|this) video", r"pause (?:now|it|here)\b", r"count (?:the|how many)\b", r"can (?:you|u) (?:find|spot|solve|guess|see|read|count)\b", r"close your eyes\b", r"hold your breath\b", r"test yourself\b",
    r"(?:testa|teste|tenta|tente|experimenta|experimente|faz|faca)(?: isso)? (?:ai|agora|em casa|voce mesm[oa]|hoje|esse teste|este teste)\b", r"(?:pausa|pause|pare|para) o video\b", r"cont[ae] quant[oa]s\b", r"(?:voce |vc )?consegue (?:achar|encontrar|adivinhar|resolver|ver|ler|contar|descobrir)\b", r"fech[ae] os olhos\b", r"prend[ae] a respiracao\b",
    r"(?:intentalo|pruebalo|hazlo)(?: \w+){0,2}(?: en casa| ahora| hoy| tu mism[oa]|[.!?\n]|$)", r"(?:intenta|prueba|haz) esto (?:en casa|ahora|hoy|tu mism[oa])\b", r"(?:pausa|para|deten) el video\b", r"cuenta cuant[oa]s\b", r"puedes (?:encontrar|adivinar|resolver|ver|leer|contar)\b", r"cierra los ojos\b",
]
CITA = [rf"(?:my|your|ur|his|her|our|their|the|a|best|with|and) (?:\w+ )?{GE}\b(?<!the man)(?<!a man)(?<!the girl)(?<!a girl)", r"\b(?:mom|mum|mommy|dad|daddy|grandma|grandpa|bestie|besties|bff|boyfriend|girlfriend|husband|wife|siblings?|friends)\b",
        rf"\b(?:minhas?|meus?|suas?|seus?|nossas?|nossos?|com a|com o|uma?) {GP}\b", r"\b(?:mamae|papai|melhor(?:es)? amig[oa]s?|amigas|amigos|namorad[oa]|marido|esposa|familia|sogra)\b",
        rf"\b(?:mis?|tus?|sus?|nuestr[oa]s?|un|una|con la|con el) {GS}\b", r"\b(?:abuel[oa]|herman[oa]s?|novi[oa]|mejor(?:es)? amig[oa]s?|espos[oa])\b"]
SEMANA = r"\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|segunda(?:-feira)|terca(?:-feira)|quarta(?:-feira)|quinta(?:-feira)|sexta(?:-feira)|sabado|domingo|lunes|martes|miercoles|jueves|viernes)\b"
junta = lambda L: re.compile(r"\b(?:" + '|'.join(f'(?:{x})' for x in L) + ')')
R_DOIS, R_SECO, R_SOZ, R_CITA, R_SEMANA = junta(DOIS), junta(SECO), junta(SOZINHO), re.compile('|'.join(f'(?:{x})' for x in CITA)), re.compile(SEMANA)
# antes do verbo, no mesmo pedaço de frase: conta história, nega ou fala de outra pessoa = não é ordem para quem vê
HIST = re.compile(r"\b(?:when|whenever|pov|me|i|i'm|im|i've|i'll|we|he|she|they|my|our|if|never|don'?t|didn'?t|not|no|how|why|who|that|things|ways|questions|would|used|quando|qnd|eu|nos|ele|ela|nao|nunca|se|minha|meu|como|porque|cuando|yo|si|mi|ella|nunca|porque|coisas|cosas)\b")
COLADO = re.compile(r"(?:\b(?:to|of|for|a|an|the|de|do|da|al|el|la|o|que|para|pra|by|will|can'?t|did|does|was|is|and i|una?|uma?|mais|my|his|her|just)) $")


def ordem(rx, t, menos=None):
    """procura a ordem e recusa narrativa ('quando eu pergunto pra minha mãe', 'things to do with your bestie')"""
    for m in rx.finditer(t):
        if menos and m.start() < menos.end() and menos.start() < m.end(): continue      # 'mostra isso pra ela sem avisar' não é também pedido seco
        a = m.start(); ini = max(t.rfind(x, 0, a) for x in ('.', '!', '?', '\n', ',', ':', '|', ';')) + 1; antes = t[max(ini, a - 45):a]
        if HIST.search(antes) or 'pov' in t[t.rfind('\n', 0, a) + 1:a]: continue
        if COLADO.search(antes) and not antes.rstrip().endswith('just'): continue
        return m
    return None


GRUPOS = ['tarefa de dois', 'só cita gente', 'pedido seco', 'tarefa sozinho']      # códigos 1 a 4; 5 = dois + seco


def classifica(tela, leg):
    t = (limpa(tela) + ' \n ' + limpa(leg)).strip()
    if len(t) < 6: return 0, '', False, 0
    d = ordem(R_DOIS, t); s = ordem(R_SECO, t, d); sem = R_SEMANA.search(t) is not None
    if d: return (5 if s else 1), trecho(t, d), sem, len(t)
    if s: return 3, trecho(t, s), sem, len(t)
    z = ordem(R_SOZ, t)
    if z: return 4, trecho(t, z), sem, len(t)
    m = R_CITA.search(t)
    return (2, trecho(t, m), sem, len(t)) if m else (0, '', sem, len(t))


def trecho(t, m):
    a, z = max(0, m.start() - 35), min(len(t), m.end() + 45); x = re.sub(r'\s+', ' ', t[a:z]); x = re.sub(r'\d{5,}', '#', x)
    return ('…' if a else '') + x.strip()[:130] + ('…' if z < len(t) else '')


def pergunta1():
    P = Parte(1, '1. Tarefa de dois: o texto que precisa de outra pessoa é mais mandado?'); d = Dados(textos=True); n = len(d.i)
    V = d.med('play_count', 30); S = d.med('share_count', 30)
    g = np.zeros(n, np.int8); tr = [''] * n; sem = np.zeros(n, bool); tam = np.zeros(n); t = time.time()
    for k in range(n):
        g[k], tr[k], sem[k], tam[k] = classifica(d.ST[k], d.D[k])
        if k and k % 200000 == 0: diz('textos lidos', mil(k), 'de', mil(n), f'em {time.time() - t:.0f} s')
    tela = np.array([bool(x) for x in d.ST]); del d.D, d.ST
    diz('grupos:', ', '.join(f'{x} {mil((g == j + 1).sum())}' for j, x in enumerate(GRUPOS)), '| dois + seco', mil((g == 5).sum()))
    # exemplos para conferir no olho
    rng = np.random.default_rng(201); L = ['# Exemplos sorteados (pergunta 1)', '', 'Trechos curtos em minúsculas e sem acento, como o programa lê. Serve só para conferir se cada grupo é mesmo o que diz ser. Não publicar.', '']
    amostra = {}
    for j, nome in enumerate(GRUPOS):
        ix = np.where(g == j + 1)[0]; ix = ix[rng.permutation(len(ix))]; vis = set(); usa = []
        for k in ix:      # um por canal
            if d.can[k] in vis: continue
            vis.add(d.can[k]); usa.append(k)
            if len(usa) == 15: break
        amostra[nome] = [tr[k] for k in usa]; L += [f'## {nome} ({mil(len(ix))} vídeos)', ''] + [f'{q}. {tr[k]}' for q, k in enumerate(usa, 1)] + ['']
    grava_txt(os.path.join(RAIZ, NOME + '_exemplos.md'), '\n'.join(L)); print('\n'.join(L), flush=True)
    # medida
    ok = V >= 1000; nn = np.bincount(d.can[ok], minlength=d.nc); ok &= nn[d.can] >= 10; q = np.where(ok)[0]
    if len(q) < 1000: P.linha('Não dá para responder: quase nenhum vídeo com 1.000 views ou mais.'); P.fim(); return
    c, v, sh = d.can[q], V[q], np.minimum(S[q], V[q]); rate = sh / v; glob_ = np.average(rate); nc = np.bincount(c, minlength=d.nc)
    cm = (np.bincount(c, rate, minlength=d.nc) + 5 * glob_) / (nc + 5); y = np.log((sh + 2000 * cm[c]) / (v + 2000)); G = g[q]; du = d.du[q]
    cols = [(du > a) & (du <= b) for a, b in ((7, 15), (15, 30), (30, 60), (60, 1e9))] + [np.log(tam[q] + 10), tela[q]]
    ep = np.clip((d.dia[q] // 90), 0, 3); cols += [ep == k for k in (1, 2, 3)]; ctrl = np.column_stack(cols).astype(float)
    ant = np.zeros(n, bool); w = np.where(g == 1)[0]; w = w[w > d.ini[d.can[w]]]; ant[w - 1] = True; ant &= g == 0      # placebo: o vídeo anterior
    def conta(m, extra=None, yy=None):
        D_ = np.column_stack([G[m] == k for k in (1, 2, 3, 4, 5)] + [ant[q][m], sem[q][m]]).astype(float); X = np.column_stack([D_, ctrl[m]] + ([extra[m]] if extra is not None else []))
        b, C = regride((y if yy is None else yy)[m], X, c[m]); cm_ = c[m]; Gm = G[m]
        def f(w_, **k): w_ = np.r_[w_, np.zeros(len(b) - len(w_))]; return res(float(w_ @ b), math.sqrt(max(float(w_ @ C @ w_), 0)), **k)
        n_ = [int((Gm == k).sum()) for k in range(6)]; k_ = [len(np.unique(cm_[Gm == k])) for k in range(6)]; R = {}
        R['costume'] = f([1, 0, 0, 0, 0, 0, 0], n=n_[1], canais=k_[1]); gente = n_[1] >= 60 and k_[1] >= 30
        for nome, j in (('só cita', 1), ('pedido seco', 2), ('sozinho', 3)):
            w_ = [1, 0, 0, 0, 0, 0, 0]; w_[j] = -1; R[nome] = f(w_) if gente and n_[j + 1] >= 30 else None
        if not gente: R['costume'] = None
        cada = {nm: f([0] * j + [1] + [0] * (6 - j), n=n_[j + 1], canais=k_[j + 1]) if n_[j + 1] >= 30 else None for j, nm in enumerate(GRUPOS)}; tem_ = D_.sum(0)
        return R, cada, f([0, 0, 0, 0, 0, 1, 0]) if tem_[5] >= 30 else None, f([0, 0, 0, 0, 0, 0, 1]) if tem_[6] >= 30 else None
    fd = d.fold[q]; ma, mc = np.isin(fd, ACHA), np.isin(fd, CONF)
    Ra, ca, pa1, pa2 = conta(ma); Rc, cc, pc1, pc2 = conta(mc); Rt, ct, _, _ = conta(ma | mc); J = julga(Ra, Rc)
    lv = np.log(v); Rv, cv, _, _ = conta(ma | mc, extra=np.column_stack([lv, lv ** 2]))
    P.d['numeros'] = dict(achou=Ra, conferiu=Rc, junto=Rt, com_views=Rv, julgamento=J, cada=ct)
    def somado(k):      # envios somados / o que o canal teria dado nos vídeos sem grupo; vídeo gigante conta no máximo como 20 mil views
        w = np.minimum(1, 20000 / v); z = G == 0; B = lambda x, m: np.bincount(c[m], (w * x)[m], minlength=d.nc); tx = (B(sh, z) + 2000 * glob_) / (B(v, z) + 2000); m = G == k
        if m.sum() < 60: return None
        O, E = B(sh, m), B(v, m) * tx; r = O.sum() / E.sum(); return res(math.log(max(r, 1e-9)), math.sqrt(((O - r * E) ** 2).sum()) / max(O.sum(), 1e-9))
    P.linha(f'Base: {mil(len(q))} vídeos com 1.000 views ou mais, {mil(len(np.unique(c)))} canais. Envio por view contra o costume do próprio canal:')
    for nm in GRUPOS: P.linha(f'- {nm}: {fmt(ct[nm])}, {mil(ct[nm]["n"]) if ct[nm] else 0} vídeos em {ct[nm]["canais"] if ct[nm] else 0} canais')
    na, nc_ = int(((G == 1) & ma).sum()), int(((G == 1) & mc).sum())
    if not Ra['costume'] or not Rc['costume']:
        P.linha(f'VEREDITO: não dá para responder. Só {na} vídeos com tarefa de dois numa metade e {nc_} na outra (precisa de 60 em 30 canais).')
    else:
        for nm in ('costume', 'só cita', 'pedido seco', 'sozinho'):
            j = J.get(nm); P.linha(f'- tarefa de dois contra {nm}: achou {fmt(Ra[nm])}, conferiu {fmt(Rc[nm])}' + (f' → {passou(j)}' if j else ' → sem conta'))
        up = lambda nm: nm in J and J[nm]['conferiu'] and J[nm]['sentido'] > 0
        if up('costume') and up('só cita') and up('sozinho'): vd = 'VALE. Tarefa que precisa de outra pessoa é mais mandada que citar gente e que tarefa sozinha' + ('; ganha até do pedido seco.' if up('pedido seco') else '; do pedido seco não dá para separar.')
        elif up('costume'): vd = 'MEIO CAMINHO. É mais mandada que o costume, mas não ficou provado que a causa é a tarefa, e não só citar gente ou dar tarefa.'
        elif 'costume' in J and J['costume']['conferiu']: vd = 'ATRAPALHA. É menos mandada que o costume do canal.'
        else: vd = f'NÃO PASSOU. Com esta quantidade de vídeos só se enxergaria um efeito de {num(math.exp(2.8 * Ra["costume"]["ep"]))}x para cima.'
        P.linha('VEREDITO: ' + vd); P.linha(f'Somando envios sem puxar para o costume (tamanho real do efeito, menos firme): tarefa de dois {fmt(somado(1))}, só cita {fmt(somado(2))}, pedido seco {fmt(somado(3))}, sozinho {fmt(somado(4))}')
        P.linha(f'Descontando também o tamanho do vídeo em views: {fmt(Rv["costume"])} contra o costume.')
    # views, só para não trocar envio por alcance
    k = np.where(np.isfinite(d.fin) & (d.fin >= 20))[0]; D_ = np.column_stack([g[k] == j for j in (1, 2, 3, 4, 5)] + [np.log(tam[k] + 10), tela[k]] + [(d.du[k] > a) & (d.du[k] <= b) for a, b in ((7, 15), (15, 30), (30, 60), (60, 1e9))]).astype(float)
    b, C = regride(np.log(d.fin[k]), D_, d.can[k]); P.linha(f'Views da tarefa de dois contra o costume (só para olhar): {fmt(res(b[0], math.sqrt(C[0, 0])))}')
    # placebos
    P.placebo('rótulo no vídeo anterior', pa1, pc1); P.placebo('cita dia da semana', pa2, pc2)
    _, cc_ = np.unique(c, return_inverse=True); yd = dentro(y, cc_); na_c = np.bincount(cc_[G == 1], minlength=cc_.max() + 1); usa = np.where(na_c[cc_] > 0)[0]; zs = []
    if len(usa) > 50:
        cu, yu = cc_[usa], yd[usa]; N_ = np.bincount(cu, minlength=len(na_c)); ordn = np.argsort(cu, kind='stable'); pos = np.empty(len(usa), int); ini = np.r_[0, np.cumsum(N_)[:-1]]
        for _ in range(200):
            o = np.lexsort((rng.random(len(cu)), cu)); pos[o] = np.arange(len(cu)) - ini[cu[o]]; f = (pos < na_c[cu]).astype(float); w = f - (na_c / np.maximum(N_, 1))[cu]; s2 = (w * w).sum(); b = (w * yu).sum() / s2
            e = np.bincount(cu, w * (yu - b * w)); zs.append(b / (math.sqrt((e * e).sum()) / s2))
        zs = np.array(zs); f = float((np.abs(zs) > 1.96).mean()); P.d['numeros']['sorteios'] = dict(desvio=float(zs.std()), fora=f)
        P.d['placebos'].append(dict(nome=f'200 sorteios de rótulo: {num(100 * f, 0)}% fora da margem (o certo é perto de 5%)', ruim=f > .12, r=[])); P.salva()
    P.d['amostra'] = {k_: v_[:2] for k_, v_ in amostra.items()}; P.fim()


# ================================================================== PERGUNTA 2
PASSO, LO, HI = .05, math.log10(30), math.log10(20000)
BORDAS = np.arange(LO, HI + 1e-9, PASSO); CENTRO = (BORDAS[1:] + BORDAS[:-1]) / 2; NB = len(CENTRO)
INTEIROS = np.array([max(math.ceil(10 ** b - 1e-9) - math.ceil(10 ** a - 1e-9), 0) for a, b in zip(BORDAS[:-1], BORDAS[1:])], float)      # quantos números inteiros cabem em cada barra
_nos = np.arange(LO + .45, HI - .3, .6); _x = (CENTRO - CENTRO.mean())
BASE_S = np.linalg.qr(np.column_stack([np.ones(NB), _x, _x ** 2, _x ** 3] + [np.clip(CENTRO - k, 0, None) ** 3 for k in _nos]))[0] * math.sqrt(NB)
LARG = 1      # janela = 3 barras


def lisa(h, fora=None):
    """curva lisa de Poisson sobre o histograma h (contagens por barra), com a correção dos números inteiros. fora = barras que não entram no ajuste"""
    off = np.log(np.maximum(INTEIROS, .5) / (10 ** BORDAS[1:] - 10 ** BORDAS[:-1])); u = np.ones(NB) if fora is None else (~fora).astype(float); R = 1e-3 * np.eye(BASE_S.shape[1]); R[0, 0] = 0
    w = (h + .5) * u; b = np.linalg.solve((BASE_S * w[:, None]).T @ BASE_S + R, BASE_S.T @ (w * (np.log(h + .5) - off)))
    eta = lambda b: np.clip(BASE_S @ b + off, -20, 20); custo = lambda b: float((u * (h * eta(b) - np.exp(eta(b)))).sum() - .5 * b @ R @ b); at = custo(b)
    for _ in range(80):
        mu = np.exp(eta(b)); d = np.linalg.solve((BASE_S * (u * mu)[:, None]).T @ BASE_S + R + 1e-9 * np.eye(len(b)), BASE_S.T @ (u * (h - mu)) - R @ b); f = 1.
        while f > 1e-4 and custo(b + f * d) < at - 1e-9: f /= 2      # nunca anda para pior
        b = b + f * d; novo = custo(b)
        if abs(novo - at) < 1e-8 * (1 + abs(at)): break
        at = novo
    return np.exp(eta(b))


def degraus(v, c):
    """para cada janela: quanto passa da curva lisa, com erro por canal"""
    lg = np.log10(np.maximum(v, 1)); k = (lg >= LO) & (lg < BORDAS[-1]); lg, c = lg[k], c[k]; u, c = np.unique(c, return_inverse=True); nc = len(u)
    if nc < 30 or len(lg) < 2000: return None
    j = np.clip(((lg - LO) / PASSO + 1e-9).astype(int), 0, NB - 1); H = np.zeros((nc, NB)); np.add.at(H, (c, j), 1); h = H.sum(0); n = H.sum(1)
    K = lambda M: sum(np.roll(M, s, axis=-1) for s in range(-LARG, LARG + 1)); Ow = K(H); fora = np.zeros(NB, bool)
    for volta in range(7):      # um degrau forte puxa a curva e cria vales e degraus falsos ao lado: ele sai do ajuste e a curva é refeita
        mu = lisa(h, fora); p = mu / h.sum(); pw = K(p); z = np.zeros(NB); ex = np.zeros(NB); ep = np.ones(NB)
        for b in range(LARG, NB - LARG):
            r = Ow[:, b] - n * pw[b]; E = h.sum() * pw[b]; O = Ow[:, b].sum(); s = math.sqrt((r * r).sum()); ex[b] = O / max(E, 1e-9) - 1; ep[b] = s / max(E, 1e-9); z[b] = (O - E) / max(s, 1e-9) if O >= 30 else 0.
        E = h.sum() * pw; forca = np.where((z > 4) & (ex > .3) & ~fora, (Ow.sum(0) - E) / np.sqrt(np.maximum(E, 1)), 0)
        if volta == 6 or forca.max() < 5: break
        b = int(forca.argmax()); fora[max(b - LARG, 0):b + LARG + 1] = True      # um por vez, do maior para o menor
    dens = np.log((Ow.sum(0) + 1) / np.maximum(K(INTEIROS), 1) * 10 ** CENTRO); local = np.zeros(NB); local[3:-3] = dens[3:-3] - (dens[:-6] + dens[6:]) / 2      # sobe contra os dois lados?
    return dict(h=h, mu=mu, ex=ex, ep=ep, z=z, nc=nc, n=len(lg), local=local)


def teto_canal(ix, can, n, rng):
    """no máximo n vídeos por canal, sorteados"""
    o = ix[np.lexsort((rng.random(len(ix)), can[ix]))]; c = can[o]; ini = np.r_[0, np.where(np.diff(c))[0] + 1]; pos = np.arange(len(o)) - np.repeat(ini, np.diff(np.r_[ini, len(o)])); return np.sort(o[pos < n])


def _casca(x, y):
    """linha convexa por baixo dos pontos (x crescente), avaliada em x"""
    q = []
    for k in range(len(x)):
        while len(q) > 1 and (y[q[-1]] - y[q[-2]]) * (x[k] - x[q[-1]]) >= (y[k] - y[q[-1]]) * (x[q[-1]] - x[q[-2]]): q.pop()
        q.append(k)
    return np.interp(x, [x[a] for a in q], [y[a] for a in q])


def corcovas(x):
    """tamanho do vale entre duas corcovas (parente do dip de Hartigan): 0 = uma corcova só. Aferido por sorteio, não por tabela"""
    x = np.sort(x); n = len(x); F = np.arange(1, n + 1) / n; f = F - 1 / n; xl = x.tolist()
    def esq(m):
        if m < 2: return 0.
        return float((F[:m] - _casca(xl[:m], f[:m].tolist())).max()) / 2
    def dir_(m):      # de m até o fim, côncava por cima
        if n - m < 2: return 0.
        return float((_casca(xl[m:], (-F[m:]).tolist()) * -1 - f[m:]).max()) / 2
    a, z = 0, n
    while z - a > 1:
        m = (a + z) // 2
        if esq(m) < dir_(m): a = m
        else: z = m
    return min(max(esq(a), dir_(a)), max(esq(z), dir_(z)))


NULO = {}
def p_corcovas(x, rng, B=50):
    if B not in NULO: r = np.random.default_rng(5); NULO[B] = np.sort([corcovas(r.random(B)) for _ in range(1500)])
    return 1 - np.searchsorted(NULO[B], corcovas(x + rng.uniform(-1, 1, len(x)) * 1e-4)) / len(NULO[B])


def blocos(v, c, rng, maxi=1500):
    """fatia dos blocos de 50 vídeos seguidos com duas corcovas (p < 0,05), média por canal"""
    k = np.where(v >= 10)[0]; c_, L = c[k], np.log10(v[k] + rng.uniform(-.5, .5, len(k))); ini = np.r_[0, np.where(np.diff(c_))[0] + 1, len(k)]; B = [(c_[a], a + 50 * j) for a, z in zip(ini[:-1], ini[1:]) for j in range(min((z - a) // 50, 4))]
    if len(B) > maxi: B = [B[j] for j in np.sort(rng.choice(len(B), maxi, replace=False))]
    if len(B) < 40: return None
    f = collections.defaultdict(list)
    for cc, a in B: f[cc].append(p_corcovas(L[a:a + 50], rng) < .05)
    m = np.array([np.mean(x) for x in f.values()]); return dict(fatia=float(m.mean()), ep=float(m.std(ddof=1) / math.sqrt(len(m))) + 1e-9, canais=len(m), blocos=len(B))


def separa(xs):
    """junta degraus que são o mesmo visto em duas faixas (menos de 0,22 em log10)"""
    o = []
    for x in sorted(xs):
        if not o or x > o[-1] + .22: o.append(x)
    return o


def faisca(h): s = ' ▁▂▃▄▅▆▇█'; m = h.max() or 1; return ''.join(s[int(round(8 * x / m))] for x in h)


def sobe(d, centros, metade, V0, V1, sin, rng):
    """entre vídeos do mesmo canal no mesmo degrau no fim do 1º dia, o que separa quem subiu. Regressão condicional por (canal, degrau)"""
    M = d.metade(metade); ix, gr, su = [], [], []
    for k, cen in enumerate(centros):
        a, z = cen * 10 ** -.11, cen * 10 ** .11; q = np.where(M & np.isfinite(d.fin) & (d.f0 <= 5000) & (V1 >= a) & (V1 < z))[0]; ix.append(q); gr.append(d.can[q] * 10 + k); su.append(d.fin[q] >= 2.5 * cen)
    ix, gr, su = map(np.concatenate, (ix, gr, su)); o = teto_canal(np.arange(len(ix)), gr, 200, rng); ix, gr, su = ix[o], gr[o], su[o].astype(float); total, subiu = len(ix), int(su.sum())
    if total < 500: return None, total, subiu
    u, e = np.unique(gr, return_inverse=True); n, s = np.bincount(e), np.bincount(e, su); k = (s[e] > 0) & (s[e] < n[e]); ix, su = ix[k], su[k]; _, e = np.unique(e[k], return_inverse=True)
    if su.sum() < 100: return None, total, subiu
    v1, X = V1[ix], []
    for x in sin:
        r = x.sum() / max(V1.sum(), 1); X.append(np.log((np.minimum(x[ix], v1) + 150 * r) / (v1 + 150)))
    X += [np.log(v1), np.log((v1 - V0[ix] + 10) / (v1 + 20)), rng.normal(size=len(ix)), (d.seg[ix] % 2).astype(float)]; X = np.column_stack(X); X = (X - X.mean(0)) / np.maximum(X.std(0), 1e-9)
    ne = e.max() + 1; T = np.bincount(e, su, minlength=ne); b = np.zeros(X.shape[1])
    for _ in range(40):
        f = np.exp(np.clip(X @ b, -20, 20)); w = T[e] * f / np.bincount(e, f, minlength=ne)[e]; m = np.column_stack([np.bincount(e, X[:, j] * w, minlength=ne) for j in range(len(b))]) / T[:, None]; Z = X - m[e]; H = (Z * w[:, None]).T @ Z + 1e-6 * np.eye(len(b)); dlt = np.linalg.solve(H, Z.T @ (su - w)); b += np.clip(dlt, -1, 1)
        if np.abs(dlt).max() < 1e-7: break
    _, cc = np.unique(d.can[ix], return_inverse=True); J = np.column_stack([np.bincount(cc, Z[:, j] * (su - w)) for j in range(len(b))]); Hi = np.linalg.inv(H); ep = np.sqrt(np.diag(Hi @ (J.T @ J) @ Hi)); nomes = ['envio', 'salvo', 'comentário', 'curtida', 'views', 'ritmo', 'número sorteado', 'segundo par']
    return {nm: res(b[j], ep[j], n=len(ix), canais=int(cc.max() + 1)) for j, nm in enumerate(nomes)}, total, subiu


def pergunta2():
    P = Parte(2, '2. Lotes: as views param em degraus?'); d = Dados(); rng = np.random.default_rng(202); fin = d.fin; base = np.isfinite(fin) & (fin >= 1)
    FX = [('até 1.000 seguidores', 0, 1000), ('1.000 a 5.000', 1000, 5000), ('5.000 a 20.000 (comparação)', 5000, 20000)]; H = ['# Histograma fino das views finais (14 dias), partes 0 a 3', '', 'Barra de 0,05 em log10. "além" = vídeos a mais (+) ou a menos (-) que a curva lisa.', '']; R = {}
    arred = fin[base & (fin >= 1e4)]; f100 = float((arred % 100 == 0).mean()) if len(arred) else 0.
    if f100 > .3: P.linha(f'Aviso: {num(100 * f100, 0)}% das views acima de 10 mil vêm arredondadas na base; degrau acima de 10 mil não conta.')
    ix = [np.where(base & (d.f0 >= a) & (d.f0 < b))[0] for _, a, b in FX]; ix = [teto_canal(k, d.can, 200, rng) for k in ix]; M = [d.metade(0), d.metade(1)]
    for f, (nome, a, b) in enumerate(FX):
        for m in (0, 1): k = ix[f][M[m][ix[f]]]; R[f, m] = degraus(fin[k], d.can[k])
        T = degraus(fin[ix[f]], d.can[ix[f]]); R[f, 't'] = T
        if not T: H += [f'## {nome}: gente de menos', '']; continue
        mil_ = lambda x: f'{10 ** x:7.0f}'; H += [f'## {nome}: {mil(T["n"])} vídeos, {T["nc"]} canais', '', '```'] + [f'{mil_(BORDAS[j])} a {mil_(BORDAS[j + 1])} {int(T["h"][j]):6d} {"█" * int(round(50 * T["h"][j] / T["h"].max())):50s} além {100 * (T["h"][j] / max(T["mu"][j], 1e-9) - 1):+5.0f}%' for j in range(NB)] + ['```', '']
    grava_txt(os.path.join(RAIZ, NOME + '_histograma.md'), '\n'.join(H)); diz('histogramas prontos')
    def acha(R):
        C = [(f, j) for f in (0, 1) if R.get((f, 0)) for j in range(LARG, NB - LARG)]
        if not C: return [], 0
        q = bh([p_z(R[f, 0]['z'][j]) / 2 if R[f, 0]['z'][j] > 0 else 1. for f, j in C]); bons = [(f, j) for (f, j), x in zip(C, q) if x < .05 and R[f, 0]['ex'][j] >= .15 and R[f, 0]['local'][j] >= math.log(1.10) and not (f100 > .3 and CENTRO[j] >= 4)]; picos = []
        for f, j in sorted(bons, key=lambda t: -R[t[0], 0]['z'][t[1]]):
            if all(f != a or abs(j - b) > 3 for a, b in picos): picos.append((f, j))
        conf = [(f, j) for f, j in picos if R.get((f, 1)) and R[f, 1]['z'][j] > 0 and p_z(R[f, 1]['z'][j]) / 2 < .05 / len(picos) and R[f, 1]['ex'][j] >= .10 and R[f, 1]['local'][j] > 0]; return conf, len(picos)
    conf, na = acha(R); P.d['numeros'].update(achados=na, confirmados=[[FX[f][0], 10 ** float(CENTRO[j])] for f, j in conf])
    epoca = d.dia < (np.datetime64('2024-11-01') - D0).astype(int)
    for f in (0, 1):
        T = R[f, 't']
        if not T: P.linha(f'- {FX[f][0]}: gente de menos ({len(np.unique(d.can[ix[f]]))} canais, {mil(len(ix[f]))} vídeos).'); continue
        P.linha(f'- {FX[f][0]}: {mil(T["n"])} vídeos, {T["nc"]} canais. De 30 a 20 mil views: {faisca(T["h"])}'); E = [degraus(fin[k], d.can[k]) for k in (ix[f][epoca[ix[f]]], ix[f][~epoca[ix[f]]])]
        if not (R[f, 0] and R[f, 1]): P.linha('  Uma das metades tem gente de menos: aqui só dá para olhar, não para provar.')
        for g, j in conf:
            if g != f: continue
            nep = ['sem gente' if not x else format(100 * x['ex'][j], '+.0f') + '%' for x in E]; quantos = sum(a == f for a, _ in conf[:conf.index((g, j))])
            if quantos < 3: P.linha(f'  DEGRAU em ~{mil(10 ** CENTRO[j])} views: {100 * R[f, 0]["ex"][j]:+.0f}% além da curva, conferido {100 * R[f, 1]["ex"][j]:+.0f}%. Até out/24 {nep[0]}, depois {nep[1]}')
    podia = any(R.get((f, 0)) and R.get((f, 1)) for f in (0, 1))
    # cada canal com o seu
    bl = {}
    k2 = np.where(base & (d.f0 < 5000))[0]
    for m in (0, 1): k = k2[M[m][k2]]; bl[m] = blocos(fin[k], d.can[k], rng); diz('blocos da metade', m + 1, bl[m])
    k = k2; bor = blocos(np.maximum(fin[k] * 10 ** rng.normal(0, .25, len(k)), 1), d.can[k], rng); P.d['numeros']['blocos'] = [bl[0], bl[1], bor]
    dois = all(bl[m] and bl[m]['fatia'] > .10 and bl[m]['fatia'] - 1.96 * bl[m]['ep'] > .05 for m in (0, 1))
    if bl[0] and bl[1]: P.linha(f'Dentro de um canal (até 5 mil seguidores): {num(100 * bl[0]["fatia"], 1)}% e {num(100 * bl[1]["fatia"], 1)}% dos blocos de 50 vídeos têm duas corcovas (acaso: 5% no máximo). Com as views borradas: {num(100 * bor["fatia"], 1) if bor else "?"}%.')
    if conf: vd = f'HÁ degrau comum a muitos canais ({", ".join("~" + mil(10 ** x) for x in separa(float(CENTRO[j]) for _, j in conf))} views).'
    elif dois: vd = 'NÃO há degrau comum a todos, mas muitos canais têm o seu: dois patamares dentro do mesmo canal.'
    elif podia: vd = f'NÃO PASSOU. As views dos canais pequenos seguem curva lisa; nada acima de 15% se repetiu nas duas metades ({na} candidato(s) caíram na conferência).'
    else: vd = 'não dá para responder: canal pequeno de menos na base.'
    P.linha('VEREDITO (degraus): ' + vd)
    # placebos dos degraus
    for nome, mexe in (('views borradas', lambda: 10 ** rng.normal(0, .35, len(fin))), ('canal empurrado por sorteio', lambda: 10 ** rng.normal(0, .35, d.nc)[d.can])):
        v = np.round(np.nan_to_num(fin) * mexe()); Rp = {}
        for f in (0, 1):
            for m in (0, 1): k = ix[f][M[m][ix[f]]]; Rp[f, m] = degraus(v[k], d.can[k])
        cp, _ = acha(Rp); P.d['placebos'].append(dict(nome=f'{nome}: {len(cp)} degrau(s) conferido(s)', ruim=len(cp) > 0, r=[])); P.salva()
    # quem sobe
    diz('quem sobe de degrau'); usa = [round(10 ** x) for x in separa(float(CENTRO[j]) for _, j in conf)]
    meus = not usa; usa = usa or [135, 230, 500, 1150]; V0, V1 = d.med('play_count', 0), d.med('play_count', 1); sin = [d.med(m, 1) for m in ('share_count', 'collect_count', 'comment_count', 'like_count')]
    Sa, ta, sa = sobe(d, usa, 0, V0, V1, sin, rng); Sc, tc, sc = sobe(d, usa, 1, V0, V1, sin, rng); P.d['numeros'].update(sobe_achou=Sa, sobe_conferiu=Sc)
    P.linha(f'Quem sobe: presos em {", ".join(mil(x) for x in usa)} views no fim do 1º dia ({"os nossos patamares" if meus else "os degraus achados"}): {mil(ta + tc)} vídeos, {num(100 * (sa + sc) / max(ta + tc, 1), 1)}% subiram 2,5x até o dia 14.')
    if not Sa or not Sc: P.linha('VEREDITO (quem sobe): não dá para responder, subiram poucos.'); P.fim(); return
    SI = ('envio', 'salvo', 'comentário', 'curtida'); J = julga({k: Sa[k] for k in SI}, {k: Sc[k] for k in SI}); P.d['numeros']['sobe_julgamento'] = J
    for k in SI: P.linha(f'- {k} por view (cada desvio a mais): achou {fmt(Sa[k])}, conferiu {fmt(Sc[k])} → {passou(J.get(k))}')
    bons = sorted((k for k in SI if J.get(k, {}).get('conferiu') and J[k]['sentido'] > 0), key=lambda k: -Sc[k]['b']); ruins = [k for k in SI if J.get(k, {}).get('conferiu') and J[k]['sentido'] < 0]
    P.linha('VEREDITO (quem sobe): ' + (f'{lista(bons)} por view no 1º dia separa{"m" if len(bons) > 1 else ""} quem sobe.' if bons else 'nenhum sinal do 1º dia passou.') + (f' Mais {lista(ruins)} aponta para ficar preso.' if ruins else ''))
    for k in ('número sorteado', 'segundo par'): P.placebo(k, Sa[k], Sc[k])
    P.fim()


# ================================================================== PERGUNTA 3
SEP = re.compile(r'\s*[|:\-–—•]\s+|\s+[|–—•]\s*|\s*\n\s*')      # do 12_secoes.py, mais a quebra de linha
CONT = re.compile(r'\b(?:parte?|part|pt\.?|ep\.?|eps\.?|epis[oó]dio|episode|cap[ií]tulo|chapter|vol\.?|temporada|season)\s*\.?\s*#?\s*\d+', re.I)
DIAS = re.compile(r'^\W*(?:day|dia|d[ií]a|week|semana|month|m[eê]s)\s*#?\s*\d+|\b(?:day|dia)\s*\d+\s*(?:of|de|/)', re.I)
CHAMA = re.compile(r'\b(?:follow|link|bio|sub|subscribe|like|comment|share|segue|siga|sigue|sigueme|inscreva|comenta|curta|reply|replying|respondendo|respondiendo|credit|credits|cr|ib|dc|repost|code|cupom|discount|shop|http|www)\b')
norma = lambda s: re.sub(r'[\d#\W_]+', ' ', s.lower()).strip()


def nomes_fixos(t):
    """(nome da rubrica, resto do texto) possíveis neste texto"""
    p = [norma(x) for x in SEP.split(t)]; p = [x for x in p if x]
    if len(p) < 2: return []
    return [(('ini', p[0]), ' '.join(p[1:])), (('fim', p[-1]), ' '.join(p[:-1]))]


def acha_secoes(T, ini, tempo, rng):
    """T: por vídeo, lista de textos (tela, legenda). Devolve, por canal, as rubricas e quem é avulso"""
    n = len(T); R = [None] * n; cont = np.zeros(n, bool); por = collections.defaultdict(set); can = np.repeat(np.arange(len(ini) - 1), np.diff(ini))
    for k, ts in enumerate(T):
        q = {}
        for t in ts:
            if not t: continue
            t = re.sub(r'#\D\S*|https?://\S+|@[\w.]+', ' ', t)
            if CONT.search(t) or DIAS.search(t): cont[k] = True; continue
            for nm, resto in nomes_fixos(t):
                if 4 <= len(nm[1]) <= 60 and len(nm[1].split()) <= 8 and not CHAMA.search(nm[1]): q[nm] = resto
        R[k] = q
        for nm in q: por[nm].add(can[k])
    S, sec = [], np.zeros(n, bool)
    for c in range(len(ini) - 1):
        a, z = ini[c], ini[c + 1]
        if z - a < 25: continue
        D = collections.defaultdict(list)
        for k in range(a, z):
            if not cont[k]:
                for nm in R[k]: D[nm].append(k)
        cand = []
        for nm, L in D.items():
            if 3 <= len(L) and len(por[nm]) <= 5:
                rest = [R[k][nm] for k in L]
                if len(set(rest)) >= .6 * len(L): cand.append((len(L), nm, L))
        cand.sort(key=lambda t: (-t[0], t[1])); usados = set()
        for m, nm, L in cand:
            L = [k for k in L if k not in usados]      # cada vídeo numa rubrica só
            if len(L) < 3: continue
            usados.update(L); sec[L] = True
            if len(L) > .6 * (z - a): continue      # rubrica que é o canal inteiro não tem com o que comparar
            if L[0] - a < 10 or tempo[L[0]] - tempo[a] < 21: continue      # pode não ser a 1ª
            S.append((c, nm[1], L))
    return S, ~cont & ~sec, int(cont.sum())


def edicoes(S, avul, ini, lv, tempo, rng):
    """tabela: canal, rubrica, edição, dv (log das views contra os avulsos vizinhos), nível dos avulsos, desistiu ou seguiu; e a seção de mentira"""
    L, M = [], []; av = {}
    for r, (c, _, E) in enumerate(S):
        if c not in av: av[c] = ini[c] + np.where(avul[ini[c]:ini[c + 1]] & np.isfinite(lv[ini[c]:ini[c + 1]]))[0]
        A = av[c]
        if len(A) < 10: continue
        def viz(k): p = np.searchsorted(A, k); B = A[max(0, p - 11):p + 11]; B = B[B != k]; B = B[np.argsort(np.abs(B - k), kind='stable')][:20]; return float(np.median(lv[B])) if len(B) >= 8 else np.nan
        usados = set()
        for e, k in enumerate(E, 1):
            seg = 1 if e < len(E) else (0 if (ini[c + 1] - 1 - k) >= 10 else -1)      # 1 seguiu, 0 desistiu (o canal postou 10 ou mais depois), -1 a base acabou
            base = viz(k); L.append((c, r, e, lv[k] - base, base, seg))
            p = np.searchsorted(A, k); f = next((x for x in A[p:p + 40] if x not in usados), None)      # o avulso SEGUINTE: o anterior pode ser o sucesso que fez nascer a rubrica
            if f is not None: usados.add(f); M.append((c, r, e, lv[f] - viz(f), 0., seg))
    col = lambda Q: {nm: np.array([q[j] for q in Q], float) for j, nm in enumerate(('can', 'rub', 'ed', 'dv', 'base', 'seg'))}
    return (col(L), col(M)) if L else (None, None)


def pesos(t):
    """peso = 1 / chance de a rubrica ter chegado a esta edição, dado o que já tinha rendido (estabilizado pela chance média da edição)"""
    n = len(t['ed']); dv = np.nan_to_num(np.clip(t['dv'], -4, 4)); ed = t['ed'].astype(int); ac = np.zeros(n)
    for k in range(n): ac[k] = dv[k] if ed[k] == 1 else ac[k - 1] + dv[k]
    X = np.column_stack([dv, ac / ed, np.log(ed)]); q = np.where((ed >= 3) & (t['seg'] >= 0))[0]; w = np.ones(n)
    if len(q) < 50 or t['seg'][q].min() == t['seg'][q].max(): return w
    f = lambda b, Z: 1 / (1 + np.exp(-np.clip(np.column_stack([np.ones(len(Z)), Z]) @ b, -30, 30)))
    p = np.clip(f(logistica(X[q], t['seg'][q]), X), .05, 1); p0 = np.clip(f(logistica(X[q][:, 2:], t['seg'][q]), X[:, 2:]), .05, 1)
    for k in range(1, n):
        if ed[k] > 3: w[k] = w[k - 1] * p0[k - 1] / p[k - 1]
    return np.clip(w, .1, 10)


def media_c(x, w, can, rub):
    """média em que canal com várias rubricas divide o voto entre elas; devolve a média e a influência de cada canal"""
    u, c = np.unique(can, return_inverse=True); sr = collections.defaultdict(set)
    for a, b in zip(c, rub): sr[a].add(b)
    nr = np.array([len(sr[a]) for a in range(len(u))])
    w = w / nr[c];      # não divide pelo número de edições: rubrica curta acaba num vídeo ruim e pesaria demais
    m = (w * x).sum() / w.sum(); return m, dict(zip(u, np.bincount(c, w * (x - m)) / w.sum()))


def compara(t, w, tarde, cedo, so_quem=0):
    """edições 'tarde' menos 'cedo'. so_quem: usa só rubricas que chegaram a esse número"""
    ok = np.isfinite(t['dv'])
    if so_quem:
        mx = collections.defaultdict(float)
        for r, e in zip(t['rub'], t['ed']): mx[r] = max(mx[r], e)
        ok &= np.array([mx[r] >= so_quem for r in t['rub']])
    a = ok & (t['ed'] >= tarde[0]) & (t['ed'] <= tarde[1]); b = ok & (t['ed'] >= cedo[0]) & (t['ed'] <= cedo[1]); na = len(np.unique(t['can'][a]))
    if na < 20 or b.sum() < 20: return None
    ma, ia = media_c(t['dv'][a], w[a], t['can'][a], t['rub'][a]); mb, ib = media_c(t['dv'][b], w[b], t['can'][b], t['rub'][b]); s = sum((ia.get(k, 0) - ib.get(k, 0)) ** 2 for k in set(ia) | set(ib)); return res(ma - mb, math.sqrt(s), canais=na, rubricas=len(np.unique(t['rub'][a])))


def contra_avulso(t):
    k = np.isfinite(t['dv']) & (t['ed'] >= 3) & (t['ed'] <= 12); w = pesos(t)
    if k.sum() < 50: return None
    m, i = media_c(t['dv'][k], w[k], t['can'][k], t['rub'][k]); return res(m, math.sqrt(sum(x * x for x in i.values())), canais=len(i))


TESTES3 = ('8 a 12 contra 3 a 5, com peso de desistência', 'mesma rubrica, 8 a 12 contra 1 a 3, conta crua (não decide: a 1ª nasce de um sucesso)', 'rubrica (3ª a 12ª, com peso) contra avulso (não decide: rubrica ruim morre antes da 3ª)')
def mede3(t, m, rng):
    """tudo para um conjunto de canais"""
    f = lambda Q: {k: v for k, v in zip(TESTES3, (compara(Q, pesos(Q), (8, 12), (3, 5)), compara(Q, np.ones(len(Q['ed'])), (8, 12), (1, 3), 8), contra_avulso(Q)))}
    A = f(t); F = f(m); e = {k: v.copy() for k, v in t.items()}; _, r = np.unique(t['rub'], return_inverse=True)
    o = np.lexsort((rng.random(len(r)), r)); o2 = np.lexsort((t['ed'], r)); e['dv'][o2] = t['dv'][o]
    return A, F, compara(e, np.ones(len(r)), (8, 12), (1, 3), 8)


def so(t, k): return {a: b[k] for a, b in t.items()}


def pergunta3():
    P = Parte(3, '3. Seção fixa: a 10ª edição rende mais que a 1ª?'); d = Dados(textos=True); rng = np.random.default_rng(203)
    T = list(zip(d.ST, d.D)); del d.D, d.ST; lv = np.where(np.isfinite(d.fin), np.log(np.maximum(np.nan_to_num(d.fin), 0) + 10), np.nan); S, avul, nco = acha_secoes(T, d.ini, d.seg / 86400., rng); del T; diz(f'{len(S)} rubricas,', mil(nco), 'vídeos de "parte N", "dia N"')
    t, m = edicoes(S, avul, d.ini, lv, d.dia, rng)
    if t is None: P.linha('VEREDITO: não dá para responder, nenhuma rubrica achada.'); P.fim(); return
    fc = d.fold[d.ini[:-1]]; ft, fm = fc[t['can'].astype(int)], fc[m['can'].astype(int)]
    A, Fa, oa = mede3(so(t, np.isin(ft, ACHA)), so(m, np.isin(fm, ACHA)), rng); C, Fc, oc = mede3(so(t, np.isin(ft, CONF)), so(m, np.isin(fm, CONF)), rng); J = julga(A, C); Tt, _, _ = mede3(t, m, rng); P.d['numeros'] = dict(achou=A, conferiu=C, junto=Tt, julgamento=J, rubricas=len(S))
    mx = np.array([len(x[2]) for x in S]); w = pesos(t); P.linha(f'{mil(len(S))} rubricas em {mil(len(np.unique(t["can"])))} canais; {int((mx >= 10).sum())} chegaram à 10ª edição.')
    linha = []
    for a, b, nm in ((1, 1, '1ª'), (2, 2, '2ª'), (3, 5, '3ª-5ª'), (6, 7, '6ª-7ª'), (8, 12, '8ª-12ª'), (13, 20, '13ª-20ª')):
        k = np.isfinite(t['dv']) & (t['ed'] >= a) & (t['ed'] <= b)
        if k.sum() >= 30: cru = media_c(t['dv'][k], np.ones(k.sum()), t['can'][k], t['rub'][k])[0]; cor = media_c(t['dv'][k], w[k], t['can'][k], t['rub'][k])[0]; linha.append(f'{nm} {num(math.exp(cru))}x' + (f' (corrigida {num(math.exp(cor))}x)' if a >= 6 else ''))
    P.linha('Views contra os avulsos vizinhos: ' + '; '.join(linha))
    k8 = np.isfinite(t['base']) & (t['ed'] >= 8) & (t['ed'] <= 12); k1 = np.isfinite(t['base']) & (t['ed'] <= 3)
    if k8.sum() > 30:
        r8 = set(t['rub'][k8]); k1 &= np.array([r in r8 for r in t['rub']]); a8 = media_c(t['base'][k8], np.ones(k8.sum()), t['can'][k8], t['rub'][k8])[0]; a1 = media_c(t['base'][k1], np.ones(k1.sum()), t['can'][k1], t['rub'][k1])[0]; P.linha(f'No mesmo tempo, os vídeos do canal FORA da rubrica foram a {num(math.exp(a8 - a1))}x do que eram (já descontado acima).')
    for nm in TESTES3: P.linha(f'- {nm}: achou {fmt(A[nm])}, conferiu {fmt(C[nm])} → {passou(J.get(nm))}')
    a, c = A[TESTES3[0]], C[TESTES3[0]]; j = J.get(TESTES3[0]); tt = Tt[TESTES3[0]]
    if not a or not c or a['canais'] < 50 or c['canais'] < 50: vd = f'não dá para responder. Canais com 8 edições ou mais: {a["canais"] if a else "menos de 20"} e {c["canais"] if c else "menos de 20"} (precisa de 50 em cada metade).' + (f' Juntando tudo: {fmt(tt)}.' if tt else '')
    elif j['conferiu']: vd = 'CRIA HÁBITO: a rubrica rende mais com o tempo, mesmo contando quem desistiu.' if j['sentido'] > 0 else 'CANSA: a rubrica rende menos com o tempo, mesmo contando quem desistiu.'
    else: vd = f'NÃO PASSOU. Nem hábito nem cansaço provado: juntando tudo, {fmt(tt)}.'
    P.linha('VEREDITO: ' + vd)
    P.placebo('seção de mentira', Fa[TESTES3[0]], Fc[TESTES3[0]], Fa[TESTES3[1]], Fc[TESTES3[1]]); P.placebo('ordem embaralhada', oa, oc)
    try: youtube3(P, rng)
    except Exception as e: diz('YouTube:', repr(e)); P.linha(f'YTShorts-92K: não deu para usar ({type(e).__name__}).')
    P.fim()


def acha_youtube():
    c = [os.environ.get('YT', '')] + [os.path.join(RAIZ, *x) for x in (('base.pkl',), ('yt', 'base.pkl'), ('ml', 'base.pkl'), ('ytshorts', 'base.pkl'), ('estouro', 'base.pkl'))] + ['/tmp/ml/base.pkl']
    for p in c:
        if p and os.path.exists(p): return p
    for raiz in (RAIZ, os.path.join(os.path.expanduser('~'), 'Downloads')):
        for padrao in ('YTShorts*raw_data.json', '*/YTShorts*raw_data.json', '*/*/YTShorts*raw_data.json'):
            g = glob.glob(os.path.join(raiz, padrao))
            if g: return g[0]
    return None


def youtube3(P, rng):
    p = acha_youtube()
    if not p: P.linha('YTShorts-92K não está no PC (procurei base.pkl e YTShorts*raw_data.json): ficou só o TikTok.'); return
    import pandas as pd; diz('YouTube:', p); d = pd.read_json(p) if p.endswith('.json') else pd.read_pickle(p)
    if 'video_id' in d: d = d.drop_duplicates('video_id')
    d = d[['channel_id', 'publishedAt', 'title', 'views']].copy(); d['t'] = pd.to_datetime(d.publishedAt, utc=True, errors='coerce'); d = d[d.t.notna()]; d = d[d.t < d.t.max() - pd.Timedelta(days=14)]
    u = d.channel_id.astype(str); dobra = {x: int(hashlib.md5(x.encode()).hexdigest(), 16) % 5 for x in u.unique()}; d = d[u.map(dobra).values < 4].sort_values(['channel_id', 't'], kind='stable')      # mesma divisão por md5, sem a parte 4
    can = pd.factorize(d.channel_id)[0]; ini = np.r_[0, np.where(np.diff(can))[0] + 1, len(d)]; lv = np.log(d.views.astype(float).fillna(0).values + 10); dias = ((d.t - pd.Timestamp('2020-01-01', tz='UTC')) / pd.Timedelta(days=1)).values
    S, av, _ = acha_secoes([(x,) for x in d.title.fillna('').astype(str)], ini, dias, rng); t, m = edicoes(S, av, ini, lv, dias, rng)
    if t is None: P.linha('YTShorts-92K: nenhuma rubrica achada.'); return
    A, _, _ = mede3(t, m, rng); P.d['numeros']['youtube'] = A; P.linha(f'YTShorts-92K (só comparação): {len(S)} rubricas; 8 a 12 contra 3 a 5 {fmt(A[TESTES3[0]])}; contra avulso {fmt(A[TESTES3[2]])}')


# ================================================================== resumo e comando
def resumo():
    L = ['# Laboratório de 02/01: resultado', '', f'Rodado em {time.strftime("%d/%m/%Y %H:%M")}. Partes 0 e 1 acham, 2 e 3 conferem, parte 4 não lida. "1,20x (1,05 a 1,38)" = 20% a mais, com margem de 95%.', '']
    for n in (1, 2, 3):
        try: d = json.load(open(os.path.join(TMP, f'parte{n}.json'), encoding='utf-8'))
        except Exception: L += [f'## Pergunta {n}', 'Não rodou.', '']; continue
        L += ['## ' + d['titulo']]
        if d.get('erro'): L.append(f'QUEBROU NO MEIO ({d["erro"][:160]}). O que saiu até ali:')
        elif not d['pronta']: L.append('PAROU NO MEIO (tempo ou interrupção). O que saiu até ali:')
        X = d['linhas']; sobra = len(X) - 15
        if sobra > 0: menores = [k for k, x in enumerate(X) if not x.startswith('VEREDITO')][-sobra:]; X = [x for k, x in enumerate(X) if k not in menores]
        L += X
        if d['placebos']:
            ruim = [p['nome'] for p in d['placebos'] if p['ruim']]; L.append(('ATENÇÃO, placebo mexeu: ' + '; '.join(ruim) + '. Desconfiar do resultado.') if ruim else f'Placebos quietos ({len(d["placebos"])} de {len(d["placebos"])}).')
        L.append('')
    L += ['## Como ler', 'É comparação dentro do canal, não experimento: mostra o que anda junto, não prova causa. TikTok de 2024 e 2025, com pouco vídeo em português.', f'Antes de acreditar na pergunta 1, leia os 15 textos de cada grupo em {NOME}_exemplos.md. Histograma em {NOME}_histograma.md.']
    L = L[:60]; t = '\n'.join(L) + '\n'; p = os.path.join(RAIZ, NOME + '.md'); grava_txt(p, t); return t, p


def roda_uma(n):
    os.makedirs(TMP, exist_ok=True)
    try: {1: pergunta1, 2: pergunta2, 3: pergunta3}[n](); return 0
    except (Exception, SystemExit) as e:
        traceback.print_exc(); p = os.path.join(TMP, f'parte{n}.json')
        try: d = json.load(open(p, encoding='utf-8'))
        except Exception: d = dict(titulo=f'Pergunta {n}', linhas=[], placebos=[], numeros={}, pronta=False)
        d['erro'] = f'{type(e).__name__}: {e}'.replace(os.path.expanduser('~'), '~').replace('\n', ' '); grava_txt(p, json.dumps(d, ensure_ascii=False, indent=1, default=float)); return 1


def main():
    a = argparse.ArgumentParser(description='Laboratório de 02/01 (3 perguntas)'); a.add_argument('--so', type=int, choices=(1, 2, 3)); a.add_argument('--parte', type=int, help=argparse.SUPPRESS); g = a.parse_args()
    if g.parte: sys.exit(roda_uma(g.parte))
    confere_base(); os.makedirs(TMP, exist_ok=True); WIN = os.name == 'nt'
    if WIN:
        try: import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)      # não dormir enquanto roda
        except Exception: pass
    fila = [g.so] if g.so else [1, 2, 3]; amb = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONIOENCODING': 'utf-8', 'PIPO_ML': RAIZ}
    for n in fila:
        p = os.path.join(TMP, f'parte{n}.json')
        if os.path.exists(p): os.remove(p)
    for n in fila:
        diz(f'===== pergunta {n} de 3 (até {LIMITE_MIN[n]} min) ====='); t = time.time()
        try: r = subprocess.run([sys.executable, os.path.abspath(__file__), '--parte', str(n)], env=amb, timeout=LIMITE_MIN[n] * 60, **(dict(creationflags=0x4000) if WIN else {})).returncode
        except subprocess.TimeoutExpired: r = 'tempo esgotado'
        except KeyboardInterrupt: diz('interrompido; fecho com o que já saiu'); resumo(); return
        diz(f'pergunta {n}:', 'pronta' if r == 0 else f'com problema ({r}), sigo para a próxima', f'em {(time.time() - t) / 60:.1f} min'); resumo()
    t, p = resumo(); print('\n' + '=' * 70 + '\n' + t + '=' * 70, flush=True); diz('resumo gravado em', p, f'| total {(time.time() - T0) / 60:.1f} min')


if __name__ == '__main__': main()
