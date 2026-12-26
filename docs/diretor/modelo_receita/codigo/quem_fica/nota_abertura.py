"""Nota da abertura (modelo 1, fechado em 26/12/2026): olha a imagem e o som dos 5 primeiros segundos e diz em que lugar o video ficaria entre 33 mil.
Uso: python nota_abertura.py video.mp4 [outro.mp4 ...] [--pesos quem_fica_v2.npz]
Serve so para comparar versoes de abertura. Nao diz se o video vai estourar (isso e outro modelo)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pc'))
import numpy as np
CASA=os.environ.setdefault('PIPO_ML',os.path.join(os.path.expanduser('~'),'pipo_ml')); os.makedirs(CASA,exist_ok=True); OLHO=os.path.join(CASA,'vision_model_quantized.onnx')
def olho_pronto():
    if not os.path.exists(OLHO):
        import urllib.request; print('baixando o olho (uma vez so)'); urllib.request.urlretrieve('https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model_quantized.onnx',OLHO+'.t'); os.replace(OLHO+'.t',OLHO)
def carrega(p): Z=np.load(p); return {k:(Z[k].astype(np.float32) if Z[k].dtype.kind=='f' else Z[k]) for k in Z.files}
def nota(M,c,w):
    CH=[str(x) for x in M['canais']]; c=c.astype(np.float32); c/=np.linalg.norm(c,axis=1,keepdims=True); w=w.astype(np.float32); w=np.where(np.isfinite(w),w,M['mediana_som']); C=np.r_[c.mean(0),c[0],c[2:].mean(0)-c[0]]; S=np.concatenate([[w[i*4:i*4+4,CH.index(n)].mean() for i in range(10)] for n in('vol','mov','ataque','voz')]).astype(np.float32); x=np.r_[(C-M['mc'])@M['v']/M['s1'],(S-M['ms'])/M['ds']*.2]; D=len(M['b']); v=float(np.cos(x@M['W']+M['b'])*np.sqrt(2/D)@M['w'][:-1]+M['w'][-1]); lugar=int(np.searchsorted(M['regua'],v)); return min(lugar,100)
if __name__=='__main__':
    olho_pronto(); import olho; olho.texto=lambda im:[]; tudo=olho.tudo
    a=sys.argv[1:]; pesos=os.environ.get('QUEM_FICA') or 'quem_fica_v2.npz'
    if '--pesos' in a: i=a.index('--pesos'); pesos=a[i+1]; a=a[:i]+a[i+2:]
    M=carrega(pesos)
    for p in a:
        r=tudo(p)
        if r is None: print(os.path.basename(p),'nao deu para ler 5 segundos'); continue
        l=nota(M,r[0],r[2]); f=min(l//20,4); print(f"{os.path.basename(os.path.dirname(os.path.abspath(p)))}/{os.path.basename(p)}: lugar {l} de 100 (nessa faixa, {100*M['seguram'][f]:.0f}% seguram e {100*M['soltam'][f]:.0f}% soltam)")
