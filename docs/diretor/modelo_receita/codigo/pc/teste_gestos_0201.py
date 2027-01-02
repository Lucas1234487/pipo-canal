# -*- coding: utf-8 -*-
"""Testes do gestos_0201.py com base INVENTADA. Não precisa rodar no PC do Lucas.
  python teste_gestos_0201.py --textos               frases que são pedido e frases que não são
  python teste_gestos_0201.py [--sementes 3]         base com efeito plantado e base sem efeito, com as mesmas armadilhas
Plantado (só na base COM): pausa 1,40x views; print 1,50x comentário por mil. "Toca na tela" e "liga o som" não fazem nada em nenhuma das duas.
Armadilhas (nas DUAS): canal maior pede mais; canal cresce e pede mais no fim; texto comprido rende 1,45x e vem junto com o pedido de pausa;
vídeo curto rende mais e vem junto com o print. Quem compara torto acha efeito onde não há."""
import os, sys, argparse, subprocess, time, shutil, pickle
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
REPO = os.environ.get('PC_REPO', '/home/user/lab/pc/docs/diretor/modelo_receita/codigo/pc')
SIM = {'pausa': ['Pause the video and find the cat', 'wait.. pause to read', 'Pausa o vídeo e conta', 'dá um pause aí', 'pausa el video y dime', 'Can you pause at the right time?', 'i love this\nPAUSE TO READ', 'hit pause', 'Try to pause\nthe video'],
       'print': ['Screenshot this for later', 'take a screenshot now', 'tira print pra não esquecer', 'printa aí', 'toma captura de pantalla', 'tira um print'],
       'toca na tela': ['tap the screen', 'Toca na tela', 'put your finger here', 'coloca o dedo aqui', 'pon tu dedo aquí', 'toca la pantalla'],
       'segura': ['press and hold', 'hold down the screen', 'aperta e segura', 'mantén presionado', 'segura a tela'],
       'inclina ou vira o celular': ['tilt your phone', 'Turn your phone upside down', 'inclina o celular', 'vira o celular de cabeça pra baixo', 'voltea tu celular'],
       'tampa um olho': ['cover one eye', 'close your left eye', 'tampa um olho', 'cierra un ojo', 'squint your eyes'],
       'encara o ponto': ['stare at the red dot', 'olha fixo no ponto', 'mira el punto'],
       'volta o vídeo': ['watch it again', 'go back and look', 'volta o vídeo', 'assiste de novo', 'vuelve a verlo', 'rewatch this'],
       'aproxima ou dá zoom': ['zoom in', 'dá zoom', 'aproxima o celular', 'hold your phone close', 'haz zoom'],
       'mexe no brilho': ['turn up your brightness', 'aumenta o brilho', 'sube el brillo'],
       'fecha os olhos': ['close your eyes', 'feche os olhos', 'cierra los ojos'], 'liga o som': ['SOUND ON', 'turn your volume up', 'liga o som', 'coloca o fone', 'sube el volumen', 'con audio: escúchalo con audífonos'],
       'toque duplo (curtida)': ['double tap if you agree', 'toque duplo', 'doble tap']}
NAO = ['i had to pause the video', 'my life is on pause', "don't pause this", 'a screenshot of my chat', 'o print vazou', 'she took a screenshot', 'pausa para o café', 'hold my beer', 'tap dance class', 'tap in', 'new sound on spotify', 'turn your phone off', 'não pausa o vídeo', 'blusa de print animal', 'see you again', 'vuelve a ver a su hijo', 'segura essa', 'press conference', 'when you pause the movie', 'let me zoom in', 'zoom call', 'hold me close', 'eu tirei print', 'i always screenshot this', 'put your phone away', 'ela toca na tela', 'tap the screen im on live', 'menopause this year', 'olha o ponto de ônibus']


def textos():
    import gestos_0201 as G
    ruim = 0
    for g, L in SIM.items():
        for x in L:
            R = {G.NOMES[k] for k in G.pedidos(G.limpa(x))}
            if g not in R: ruim += 1; print('  NÃO ACHOU', g, '|', x, '|', R)
            elif R - {g}: print('  achou a mais', R - {g}, '|', x)
    for x in NAO:
        R = {G.NOMES[k] for k in G.pedidos(G.limpa(x))}
        if R: ruim += 1; print('  ACHOU À TOA', R, '|', x)
    print(f'textos: {sum(map(len, SIM.values()))} pedidos e {len(NAO)} que não são; errados: {ruim}'); return ruim


PED = {'pausa': ['pause the video and look', 'pausa o vídeo e conta', 'pausa el video y dime'], 'print': ['screenshot this', 'tira print', 'toma captura de pantalla'], 'toca': ['tap the screen', 'toca na tela', 'toca la pantalla'], 'som': ['sound on', 'liga o som', 'sube el volumen']}


def planta(casa, efeito, semente):
    """põe os pedidos, as armadilhas e (se for o caso) o efeito na base da base_falsa.py, antes de montar as tabelas"""
    import pyarrow as pa, pyarrow.parquet as pq
    g = np.random.default_rng(1000 + semente); est = os.path.join(casa, 'estouro'); v = pq.read_table(os.path.join(est, 'videos.parquet')); e = pq.read_table(os.path.join(est, 'engagement_daily.parquet')); n = v.num_rows; D = len(e) // n
    au = np.array(v['author_id'].to_pylist()); t = np.array([np.datetime64(x.replace(' ', 'T')) for x in v['create_time'].to_pylist()]); t = (t - t.min()) / np.timedelta64(275, 'D'); _, c = np.unique(au, return_inverse=True); nc = c.max() + 1
    nivel = g.normal(0, .8, nc); cresce = g.exponential(1., nc); mania = np.exp(.9 * nivel + g.normal(0, .6, nc)); base = np.minimum(.012 * mania[c] * np.exp(1.2 * t * cresce[c]), .3)
    desc = list(v['desc'].to_pylist()); du = np.array(v['duration'].to_pylist()); longo = g.random(n) < .2; f = np.exp(nivel[c] + t * cresce[c]); com = np.ones(n); cont = dict.fromkeys(PED, 0)
    for nome in PED:
        q = g.random(n) < base * {'som': 1.5}.get(nome, 1)
        for k in np.where(q)[0]:
            desc[k] = str(g.choice(PED[nome])) + '. ' + desc[k]; cont[nome] += 1
            if nome == 'pausa' and g.random() < .6: longo[k] = True
            if nome == 'print' and g.random() < .5: du[k] = g.uniform(5, 9)
            if efeito and nome == 'pausa': f[k] *= 1.4
            if efeito and nome == 'print': com[k] = 1.5
    for k in np.where(longo)[0]: desc[k] += ' ' + ' '.join(g.choice(['casa', 'mar', 'vento', 'pedra', 'livro', 'porta'], 18))
    f = f * np.where(longo, 1.45, 1) * np.where(du < 10, 1.35, 1); v = v.set_column(v.schema.get_field_index('desc'), 'desc', pa.array(desc)).set_column(v.schema.get_field_index('duration'), 'duration', pa.array(du.tolist()))
    vid = {x: k for k, x in enumerate(v['video_id'].to_pylist())}; r = np.array([vid[x] for x in e['video_id'].to_pylist()]); p0 = np.maximum(e['play_count'].to_numpy(), 0); P = np.round(p0 * f[r]).astype(np.int64)
    for m in ('like_count', 'comment_count', 'share_count', 'collect_count'):
        x = e[m].to_numpy() * f[r] * (com[r] if m == 'comment_count' else 1); e = e.set_column(e.schema.get_field_index(m), m, pa.array(np.minimum(np.round(x).astype(np.int64), P)))
    e = e.set_column(e.schema.get_field_index('play_count'), 'play_count', pa.array(P)); pq.write_table(v, os.path.join(est, 'videos.parquet')); pq.write_table(e, os.path.join(est, 'engagement_daily.parquet')); return cont


def monta(casa, efeito, semente, canais):
    import base_falsa as F
    F.fabrica(casa, False, semente, canais); planta(casa, efeito, semente)
    subprocess.run([sys.executable, '-c', 'import sys;sys.path.insert(0,sys.argv[1]);import estouro_base as E;E.passo_tabelas();E.passo_alvo();E.passo_textos()', REPO], env={**os.environ, 'PIPO_ML': casa}, check=True, stdout=subprocess.DEVNULL)


def roda(casa):
    t = time.time(); r = subprocess.run([sys.executable, os.path.join(AQUI, 'gestos_0201.py')], env={**os.environ, 'PIPO_ML': casa, 'HOME': casa}, capture_output=True, text=True, encoding='utf-8')
    if r.returncode: print(r.stdout[-1500:], r.stderr[-3000:]); raise SystemExit('o programa quebrou')
    L = open(os.path.join(casa, 'gestos_0201.md'), encoding='utf-8').read(); T = {}
    for x in L.split('## Tabela inteira')[1].split('\n'):
        c = [y.strip() for y in x.strip('|').split('|')]
        if len(c) == 9 and c[8] in ('SIM', 'não'): T[c[0], c[1]] = (c[4], c[8] == 'SIM')
    return r.stdout.split('===== COPIE DAQUI =====')[1].split('=====')[0].strip(), T, time.time() - t


def cru(casa):
    """o jeito torto: média das views de quem pede pausa contra todo mundo, sem olhar canal"""
    import gestos_0201 as G
    est = os.path.join(casa, 'estouro'); A = np.load(os.path.join(est, 'alvo.npz')); D, _, _ = pickle.load(open(os.path.join(est, 'txt.pkl'), 'rb')); k = np.isfinite(A['fin']) & (A['fold'] < 4); m = np.array([0 in G.pedidos(G.limpa(x)) for x in D]); y = np.log(A['fin'] + 10); return float(np.exp(y[k & m].mean() - y[k & ~m].mean()))


def estraga_parte4(casa):
    """troca tudo da parte 4 por lixo: se o programa olhar para ela, a resposta muda"""
    est = os.path.join(casa, 'estouro'); A = dict(np.load(os.path.join(est, 'alvo.npz'))); q = A['fold'] == 4; A['fin'][q] = 7.; A['b'][q] = 1.; np.savez(os.path.join(est, 'alvo.npz'), **A)
    for m in ('play_count', 'like_count', 'comment_count', 'share_count', 'collect_count'): x = np.load(os.path.join(est, m + '.npy')); x[q] = 999; np.save(os.path.join(est, m + '.npy'), x)
    D, ST, HT = pickle.load(open(os.path.join(est, 'txt.pkl'), 'rb')); D[q] = 'pause the video'; ST[q] = 'tap the screen'; pickle.dump((D, ST, HT), open(os.path.join(est, 'txt.pkl'), 'wb'), 4)


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--casa', default='/tmp/gestos'); a.add_argument('--textos', action='store_true'); a.add_argument('--sementes', type=int, default=3); a.add_argument('--semente', type=int, default=0); a.add_argument('--canais', type=int, default=900); a.add_argument('--mostra', action='store_true'); g = a.parse_args()
    ruim = textos()
    if g.textos: sys.exit(ruim > 0)
    PL = {('pausa', 'views'), ('print', 'comentário')}; Q = 'qualquer gesto (os 10 primeiros)'; VEM = {('pausa', 'estouro'), (Q, 'views'), (Q, 'estouro'), (Q, 'comentário')}      # consequência do que foi plantado
    viu = {True: [], False: []}
    for ef in (True, False):
        achou = falso = testes = 0
        for s in range(g.semente, g.semente + g.sementes):
            casa = f'{g.casa}_{int(ef)}_{s}'; monta(casa, ef, s, g.canais); S, T, t = roda(casa); p = {k for k, (_, x) in T.items() if x}; achou += len(p & PL); viz = p - PL - VEM; viu[ef].append(float(T['pausa', 'views'][0].split('x')[0].replace(',', '.')))
            print('COM EFEITO' if ef else 'SEM EFEITO', 'semente', s, f'{t:.0f} s | pausa/views {T["pausa", "views"][0]} (conta torta daria {cru(casa):.2f}x) | print/comentário {T["print", "comentário"][0]} | passaram:', sorted('/'.join(x) for x in p) or 'nada', '|', S.split('Placebos: ')[1].split('\n')[0], flush=True); testes += len(T); falso += len(p) if not ef else len(viz)
            if s == g.semente:
                if g.mostra: print(S)
                estraga_parte4(casa); S2, T2, _ = roda(casa); print('   parte 4 trocada por lixo, resposta igual:', T == T2, flush=True)
            shutil.rmtree(casa, ignore_errors=True)
        print(('COM' if ef else 'SEM') + f': plantados que passaram: {achou} de {2 * g.sementes}; à toa: {falso} de {testes} testes; pausa/views em média {np.mean(viu[ef]):.2f}x', flush=True)
