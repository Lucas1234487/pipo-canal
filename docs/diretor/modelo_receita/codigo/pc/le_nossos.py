"""Le a imagem e o som dos 5 primeiros segundos dos NOSSOS reels, para a nota grande ser conferida na nuvem.
Roda no PC (la o modelo de imagem ja existe ou baixa sozinho). Nao treina nada e nao publica nada.
Uso, na raiz do repo: python docs/diretor/modelo_receita/codigo/pc/le_nossos.py
Saida: ~/pipo_ml/nossos_feat.zip (menos de 2 MB), para anexar no chat."""
import json, os, subprocess, sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
CASA = os.environ.setdefault('PIPO_ML', os.path.join(os.path.expanduser('~'), 'pipo_ml')); os.makedirs(CASA, exist_ok=True)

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

def main():
    m = os.path.join(CASA, 'vision_model_quantized.onnx')
    if not os.path.exists(m):
        import urllib.request; print('baixando o modelo de imagem (uma vez so)')
        urllib.request.urlretrieve('https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model_quantized.onnx', m + '.t'); os.replace(m + '.t', m)
    import olho; olho.texto = lambda im: []   # a nota nao usa o texto da tela
    subprocess.run(['git', 'fetch', '--filter=blob:none', '--depth=1', 'origin', '+fila:refs/remotes/origin/fila'], check=True)
    videos = open(os.path.join(AQUI, 'nossos_videos.txt'), encoding='utf-8').read().split()
    nomes, C, W = [], [], []
    for i, v in enumerate(videos, 1):
        b = arquivo_do_instagram(v)
        r = olho.tudo(b) if b else None
        print(f'{i}/{len(videos)} {v}' + ('' if r else ' NAO LEU'), flush=True)
        if r is None: continue
        nomes.append(v); C.append(r[0]); W.append(r[2])
    saida = os.path.join(CASA, 'nossos_feat.zip')
    with open(saida, 'wb') as f: np.savez_compressed(f, video=np.array(nomes), c=np.stack(C), w=np.stack(W))
    print(f'pronto: {len(nomes)} videos em {saida}')

if __name__ == '__main__':
    main()
