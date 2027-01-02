# -*- coding: utf-8 -*-
"""Fabrica uma base INVENTADA no formato da TikTok 1M (3 parquets com as mesmas colunas) e passa pelos passos de verdade do estouro_base.py,
para testar o laboratorio_0201.py sem a base real. Não precisa rodar no PC do Lucas.
  python laboratorio_0201_base_falsa.py --casa /tmp/falsa --efeito            base com os 3 efeitos plantados
  python laboratorio_0201_base_falsa.py --casa /tmp/falsa                     base sem efeito, mas com as armadilhas da vida real (pedido seco que funciona,
                                                             seção que nasce de um sucesso e morre quando vai mal, canal com nível próprio)
  python laboratorio_0201_base_falsa.py --testa [--sementes 3]                fabrica, roda o laboratório e confere as respostas
Plantado: tarefa de dois = 1,6x envio; lotes em 230 e 1.150 até 5 mil seguidores; envio do 1º dia ajuda a subir; seção +7% por edição até a 12ª."""
import os, sys, json, argparse, subprocess, time, shutil
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('PC_REPO', '/home/user/lab/pc/docs/diretor/modelo_receita/codigo/pc')
DIAS = [0, 1, 2, 3, 5, 7, 10, 12, 14, 20, 30]
DOIS = ['pergunta pra sua mãe qual era o nome dela', 'faz isso com quem está do seu lado', 'mostra pra ele sem avisar e filma', 'tenta com um amigo', 'combine uma palavra secreta com a sua família', 'quem rir primeiro perde', 'ask your mom what she wanted to be', 'try this with your bestie', 'show this to your dad without telling him why', 'pregúntale a tu mamá cómo se llamaba', 'hazlo con tu mejor amiga', 'el que pierda paga la cena']
SECO = ['manda pra aquele amigo', 'marca quem precisa ver', 'tag someone who does this', 'send this to your bestie', 'mándale esto a tu hermana', 'etiqueta a tu amiga']
SOZ = ['testa aí em casa', 'try this at home', 'can you spot the cat', 'fecha os olhos e escuta', 'inténtalo en casa', 'pause the video and count']
CITA = ['minha mãe chegou cedo hoje', 'when my best friend calls', 'mi abuela y su jardín', 'my husband made dinner', 'meu pai no churrasco', 'quando eu pergunto pra minha mãe', 'things to do with your bestie']
PAL = 'casa mar luz vento fogo pedra rio noite sol lua gato trem chuva flor mesa rua livro copo porta verde azul sal mel pao arte jogo'.split()
SEC = ['Deu no jornal', 'Coisa de vizinho', 'Mapa torto', 'Gaveta do avô', 'Hora do espanto', 'Kitchen secrets', 'Tiny history', 'Palavra viva', 'Objeto perdido', 'Rodapé']


def fabrica(casa, efeito, semente=0, canais=900):
    import pyarrow as pa, pyarrow.parquet as pq
    g = np.random.default_rng(semente); est = os.path.join(casa, 'estouro'); shutil.rmtree(casa, ignore_errors=True); os.makedirs(est)
    vid, aut, ct, du, desc, tela, pv, sh, sv, cm, lk, seg, sega, segd = ([] for _ in range(14)); dia0 = np.datetime64('2024-06-09T00:00:00')
    for c in range(canais):
        a = 6_800_000_000_000_000_000 + int(g.integers(1e15)); f = float(np.exp(g.normal(np.log(3000), 1.2))); n = int(g.integers(80, 150)); t = np.sort(g.uniform(0, 275, n)); nivel = np.exp(g.normal(np.log(700), .7)); rc = .004 * np.exp(g.normal(0, .6)); pequeno = f < 5000
        nome = None; e = 0; q = 0.; lim = g.integers(11, 25) if g.random() < .75 else 10 ** 6; dv_ant = 0.; morta = False
        for i in range(n):
            u = g.random(); grupo = 1 if u < .012 else 3 if u < .03 else 4 if u < .05 else 2 if u < .15 else 0; z = g.normal(0, .8) + (g.random() < .02) * g.uniform(1.5, 3)
            txt = ' '.join(g.choice(PAL, int(g.integers(3, 9)))); st = ''; secao = False
            if grupo: txt += '. ' + str(g.choice({1: DOIS, 2: CITA, 3: SECO, 4: SOZ}[grupo]))
            elif g.random() < .05: txt = 'POV: ' + txt
            elif g.random() < .03: txt = f'{txt} parte {int(g.integers(1, 6))}'
            elif not morta and i >= lim and (nome is not None or dv_ant > .5) and g.random() < .4:      # a seção nasce depois de um sucesso
                if nome is None: nome = str(g.choice(SEC)) + ' ' + PAL[int(g.integers(len(PAL)))] + PAL[int(g.integers(len(PAL)))]; q = g.normal(0, .3)
                e += 1; secao = True; z += q + (.07 * min(e, 12) if efeito else 0); txt = f'{nome}: {txt}'
                if g.random() < .03 + .22 * (z < -.3): morta = True      # e morre quando vai mal
            dv_ant = z
            if g.random() < .5: st = ' '.join(g.choice(PAL, 4))
            v1 = nivel * np.exp(z)
            if pequeno and efeito and not secao and g.random() < .35: v1 = (230 if g.random() < .6 else 1150) * np.exp(g.normal(0, .07))
            zs = g.normal(); r = rc * np.exp(.6 * zs) * {1: 1.6 if efeito else 1., 3: 1.26}.get(grupo, 1.); pj = .05 * np.exp(.5 * zs if efeito else 0)
            fim = v1 * (g.uniform(3, 9) if g.random() < pj else 1 + g.exponential(.06)); frac = np.array([.55 * np.exp(g.normal(0, .2)) * v1, v1] + [v1 + (fim - v1) * k for k in (.3, .5, .7, .85, .92, .97, 1., 1.02, 1.05)]); P = np.maximum.accumulate(np.round(frac)).astype(np.int64)
            tot = lambda x: np.minimum(np.cumsum(g.poisson(np.diff(P, prepend=0) * x)), P)
            vid.append(7_300_000_000_000_000_000 + len(vid) * 1000 + int(g.integers(1000))); aut.append(a); ct.append(dia0 + np.timedelta64(int(t[i] * 86400), 's')); du.append(float(np.exp(g.normal(2.9, .8)))); desc.append(txt + ' #fyp #' + PAL[int(g.integers(len(PAL)))] if g.random() < .9 else txt); tela.append(st); pv.append(P); sh.append(tot(r)); sv.append(tot(.005 * np.exp(g.normal(0, .6)))); cm.append(tot(.004 * np.exp(g.normal(0, .6)))); lk.append(tot(.07 * np.exp(g.normal(0, .5))))
        k = np.arange(0, 290, 3); sega += [a] * len(k); segd += [str((dia0 + np.timedelta64(int(x), 'D')).astype('datetime64[D]')) for x in k]; seg += np.round(f * (1 + .0005 * k)).tolist()
    N = len(vid); o = g.permutation(N); S = lambda L: [L[i] for i in o]; vid, aut, ct, du, desc, tela = map(S, (vid, aut, ct, du, desc, tela)); pv, sh, sv, cm, lk = (np.array(S(x)) for x in (pv, sh, sv, cm, lk))
    nulo = lambda L: [x if x else None for x in L]
    pq.write_table(pa.table(dict(video_id=[str(x) for x in vid], author_id=[str(x) for x in aut], create_time=[str(x).replace('T', ' ') for x in ct], duration=du, desc=desc, sticker_text=nulo(tela), hashtags=[[dict(hashtag_id='1', hashtag_name=w[1:]) for w in x.split() if w[0] == '#'] for x in desc], music_id=[str(x) for x in g.integers(1, 10 ** 9, N)], music_owner_id=[str(x) for x in aut], created_by_ai=np.zeros(N, int), is_english=np.ones(N, int))), os.path.join(est, 'videos.parquet'))
    D = len(DIAS); pq.write_table(pa.table(dict(video_id=np.repeat([str(x) for x in vid], D), days_since_post=np.tile(DIAS, N), play_count=pv.ravel(), like_count=lk.ravel(), comment_count=cm.ravel(), share_count=sh.ravel(), collect_count=sv.ravel())), os.path.join(est, 'engagement_daily.parquet'))
    pq.write_table(pa.table(dict(author_id=[str(x) for x in sega], date=segd, follower_count=seg)), os.path.join(est, 'creator_daily.parquet'))
    return N


def roda(casa, *a):
    t = time.time(); r = subprocess.run([sys.executable, os.path.join(AQUI, 'laboratorio_0201.py'), *a], env={**os.environ, 'PIPO_ML': casa, 'PYTHONPATH': REPO, 'HOME': casa}, capture_output=True, text=True, encoding='utf-8')
    R = [json.load(open(os.path.join(casa, 'laboratorio_0201_partes', f'parte{n}.json'), encoding='utf-8')) for n in (1, 2, 3)]; return r, R, time.time() - t


def prepara(casa, *a, **k):
    fabrica(casa, *a, **k); os.environ['PIPO_ML'] = casa
    subprocess.run([sys.executable, '-c', 'import sys;sys.path.insert(0,sys.argv[1]);import estouro_base as E;E.passo_tabelas();E.passo_alvo();E.passo_textos()', REPO], env={**os.environ, 'PIPO_ML': casa}, check=True, stdout=subprocess.DEVNULL)


def le(R):
    """o que o programa concluiu, em sim ou não"""
    a, b, c = (x['numeros'] for x in R); j = a.get('julgamento', {}); up = lambda J, k: bool(J.get(k, {}).get('conferiu') and J[k]['sentido'] > 0)
    return {'1 tarefa de dois': all(up(j, k) for k in ('costume', 'só cita', 'sozinho')), '1 qualquer achado': any(x['conferiu'] for x in j.values()), '2 degraus': sorted({round(x[1]) for x in b.get('confirmados', [])}), '2 envio faz subir': up(b.get('sobe_julgamento', {}), 'envio'), '2 outro sinal': [k for k, v in b.get('sobe_julgamento', {}).items() if v['conferiu'] and k != 'envio'],
            '3 hábito': {k: (v['conferiu'] and v['sentido']) for k, v in c.get('julgamento', {}).items()}, 'placebo ruim': [p['nome'] for x in R for p in x['placebos'] if p['ruim']], 'quebrou': [x.get('erro') for x in R if x.get('erro') or not x['pronta']]}


def estraga_parte4(casa):
    """troca tudo da parte 4 por lixo: se o programa olhar para ela, a resposta muda"""
    est = os.path.join(casa, 'estouro'); A = dict(np.load(os.path.join(est, 'alvo.npz'))); q = A['fold'] == 4; A['fin'][q] = 7.; A['f0'][q] = 1.; np.savez(os.path.join(est, 'alvo.npz'), **A)
    for m in ('play_count', 'like_count', 'comment_count', 'share_count', 'collect_count'): x = np.load(os.path.join(est, m + '.npy')); x[q] = 999; np.save(os.path.join(est, m + '.npy'), x)
    import pickle; D, ST, HT = pickle.load(open(os.path.join(est, 'txt.pkl'), 'rb')); D[q] = 'tenta com um amigo'; ST[q] = 'Deu no jornal: x'; pickle.dump((D, ST, HT), open(os.path.join(est, 'txt.pkl'), 'wb'), 4)


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--casa', default='/tmp/falsa'); a.add_argument('--efeito', action='store_true'); a.add_argument('--semente', type=int, default=0); a.add_argument('--canais', type=int, default=900); a.add_argument('--testa', action='store_true'); a.add_argument('--sementes', type=int, default=3); g = a.parse_args()
    if not g.testa: prepara(g.casa, g.efeito, g.semente, g.canais); print('pronta em', g.casa); sys.exit()
    for ef in (True, False):
        for s in range(g.semente, g.semente + g.sementes):
            casa = f'{g.casa}_{int(ef)}_{s}'; prepara(casa, ef, s, g.canais); r, R, t = roda(casa); print('COM EFEITO' if ef else 'VAZIO     ', 'semente', s, f'{t:.0f} s', json.dumps(le(R), ensure_ascii=False), flush=True)
            if s == g.semente:
                estraga_parte4(casa); _, R2, _ = roda(casa); print('   parte 4 trocada por lixo, resposta igual:', json.dumps([x['numeros'] for x in R], sort_keys=True) == json.dumps([x['numeros'] for x in R2], sort_keys=True), flush=True)
            shutil.rmtree(casa, ignore_errors=True)
