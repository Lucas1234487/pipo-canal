import sys; sys.path.insert(0,'/tmp/ml/run'); from olho import *; import pandas as pd,os,glob
F='/home/claude/pipo-canal/fila/'; C={};O={};W={}
for p in sorted(glob.glob(F+'2026-1*/')):
    n=os.path.basename(p[:-1])
    for rede,vs in(('yt',('upload.mp4',)),('ig',('upload_pt.mp4','upload_ig.mp4','upload.mp4'))):
        for v in vs:
            if os.path.exists(p+v):
                r=tudo(p+v)
                if r: C[(n,rede)],O[(n,rede)],W[(n,rede)]=r
                break
k=list(C); np.savez('/tmp/ml/nossos_olho.npz',k=np.array(k),c=np.stack([C[i] for i in k]),f=np.stack([O[i] for i in k]),w=np.stack([W[i] for i in k])); print(len(k))
