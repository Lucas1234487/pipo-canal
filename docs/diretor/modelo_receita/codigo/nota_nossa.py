"""Nota de abertura treinada SO nos nossos reels: preve o pulo em 3 s no Instagram antes de publicar.
Nao e a nota grande (quem_fica_v2): aquela precisa do modelo de imagem CLIP, que nao baixa na nuvem.
Regras fixadas antes de rodar (01/01/2027), para nao escolher olhando o resultado:
- dados: reels do Instagram com alcance >= 100, 1a publicacao de cada video, com o arquivo no ramo fila
- treino: publicados antes de 20/12/2026; teste: de 20/12 em diante, nunca usado para ajustar
- alvo: pulo do reel menos a mediana do pulo dos 14 reels anteriores (o que se sabia no dia)
- 11 itens fixos (ITENS); ridge com o peso do freio escolhido so no treino (deixa um de fora)
- comparacao: chutar sempre a mediana anterior
Uso, na raiz do repo: python3 docs/diretor/modelo_receita/codigo/nota_nossa.py"""
import json, os, subprocess, tempfile
import numpy as np, pandas as pd

ITENS = ['som_forte_no_inicio', 'som_volume_1s', 'som_comeca_forte_e_baixa', 'movimento_1s', 'corte_ate_1_5s',
         'luz_1o_quadro', 'cor_1o_quadro', 'detalhe_1o_quadro', 'duracao_log', 'corte_de_longo', 'titulo_pergunta']
CORTE_TESTE = '2026-12-20'

def git_bytes(ref):
    r = subprocess.run(['git', 'show', ref], capture_output=True)
    return r.stdout if r.returncode == 0 else None

def arquivo_do_instagram(p):
    a = json.loads(git_bytes(f'origin/fila:{p}/agendado.json') or b'{}')
    nomes = [(a.get(k) or {}).get('video') for k in ('instagram', 'ig_fb', 'meta_ig_fb')] + ['upload_pt.mp4', 'upload.mp4']
    for n in nomes:
        if n:
            b = git_bytes(f'origin/fila:{p}/{os.path.basename(n)}')
            if b: return b

def itens_do_video(b):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 'v.mp4'); open(f, 'wb').write(b)
        v = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-t', '3', '-vf', 'fps=8,scale=90:160', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        s = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-t', '5', '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    A = np.frombuffer(v, np.uint8).reshape(-1, 160, 90, 3).astype(np.float32)
    Y = A @ np.array([.299, .587, .114], np.float32)
    D = np.abs(np.diff(Y, axis=0)).mean((1, 2))
    x = np.frombuffer(s, np.float32)
    if len(x) < 16000 * 5: x = np.pad(x, (0, 16000 * 5 - len(x)))
    db = lambda a, b_: 20 * np.log10(np.sqrt(np.mean(x[int(a * 16000):int(b_ * 16000)] ** 2)) + 1e-5)
    mx, mn = A[0].max(2), A[0].min(2)
    return dict(som_forte_no_inicio=db(0, .5) - db(0, 5), som_volume_1s=db(0, 1), som_comeca_forte_e_baixa=db(0, 1) - db(2, 5),
                movimento_1s=D[:8].mean(), corte_ate_1_5s=float((D[:12] > 28).any()), luz_1o_quadro=Y[0].mean(),
                cor_1o_quadro=((mx - mn) / (mx + 1)).mean(), duracao_log=np.log(dur),
                detalhe_1o_quadro=np.abs(np.diff(Y[0], axis=1)).mean() + np.abs(np.diff(Y[0], axis=0)).mean())

def ridge(X, y, lam):
    m, s = X.mean(0), X.std(0) + 1e-9; Z = (X - m) / s; b = y.mean()
    w = np.linalg.solve(Z.T @ Z + lam * np.eye(Z.shape[1]), Z.T @ (y - b))
    return (lambda N: ((N - m) / s) @ w + b), w

def spearman(a, b):
    return float(np.corrcoef(pd.Series(a).rank(), pd.Series(b).rank())[0, 1])

def main():
    T = pd.read_csv('dados/tabela_videos.csv')
    T = T[(T.rede == 'instagram') & (T.alcance >= 100) & T.pulo_3s_pct.notna()].sort_values('data').reset_index(drop=True)
    T['base'] = T.pulo_3s_pct.shift(1).rolling(14, min_periods=5).median()
    T = T[T.video.notna() & (T.publicacao_n == 1) & T.base.notna()]
    linhas = []
    for r in T.itertuples():
        b = arquivo_do_instagram(r.video)
        if not b: continue
        linhas.append(dict(video=r.video, data=r.data, pulo=r.pulo_3s_pct, base=r.base, views=r.views, **itens_do_video(b),
                           corte_de_longo=float(r.familia == 'corte de longo'), titulo_pergunta=float(r.titulo_pergunta == 1)))
    D = pd.DataFrame(linhas)
    tr, te = D[D.data < CORTE_TESTE], D[D.data >= CORTE_TESTE]
    X, y = tr[ITENS].values.astype(float), (tr.pulo - tr.base).values
    def erro_loo(lam):
        return np.mean([abs(ridge(np.delete(X, i, 0), np.delete(y, i), lam)[0](X[i:i + 1])[0] - y[i]) for i in range(len(y))])
    lam = min((1, 3, 10, 30, 100, 300), key=erro_loo)
    f, w = ridge(X, y, lam)
    prev = f(te[ITENS].values.astype(float)); real = (te.pulo - te.base).values
    rng = np.random.default_rng(0); r = spearman(prev, real)
    p = np.mean([spearman(prev, rng.permutation(real)) >= r for _ in range(10000)])
    print(f'treino {len(tr)} | teste {len(te)} | freio {lam} | erro no treino (deixa um de fora) {erro_loo(lam):.2f} x so mediana {np.mean(abs(y)):.2f}')
    print(f'TESTE: correlacao de ordem {r:+.2f} (acaso de dar isso ou mais: {p:.2f})')
    print(f'TESTE: erro medio {np.mean(abs(prev - real)):.2f} pontos x {np.mean(abs(real)):.2f} chutando a mediana anterior')
    o = np.argsort(prev); k = len(o) // 2
    print(f'TESTE: pulo real mediano na metade de nota boa {np.median(te.pulo.values[o[:k]]):.1f}% x metade de nota ruim {np.median(te.pulo.values[o[k:]]):.1f}%')
    print('pesos (negativo = menos pulo):', {n: round(float(v), 2) for n, v in sorted(zip(ITENS, w), key=lambda t: -abs(t[1]))})
    print('no treino, correlacao de cada item com o pulo relativo:', {n: round(spearman(tr[n], y), 2) for n in ITENS})
    D.assign(previsto=np.where(D.data >= CORTE_TESTE, f(D[ITENS].values.astype(float)) + D.base, np.nan)).round(3).to_csv('dados/nota_nossa_itens.csv', index=False)

if __name__ == '__main__':
    main()
