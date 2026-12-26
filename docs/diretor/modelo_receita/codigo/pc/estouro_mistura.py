"""Junta as notas de todas as contas (as medidas fora do treino) e procura a melhor mistura. A escolha e feita em 3 partes e provada na 4a. Uso: python estouro_mistura.py"""
import estouro_busca as EB
from estouro_dados import *
def notas(d):
    N,Z=[],[]
    base=EB.OOF[:-len(os.environ.get('RODADA',''))] if os.environ.get('RODADA') else EB.OOF; pas=[(EB.OOF,'')]+([(base,'r1 ')] if base!=EB.OOF and os.path.isdir(base) else [])
    for pasta,f,ant in [(q,x,a) for q,a in pas for x in sorted(os.listdir(q))]:
        if not f.endswith('.npy') or f.startswith('mistura'): continue
        o=np.load(os.path.join(pasta,f)).astype(np.float64)
        if o.shape!=(len(d.y),) or not np.isfinite(o).all(): continue
        m=o.reshape(-1,Q); m=m-m.mean(1,keepdims=True); s=m.std()
        if s<1e-9: continue
        r=np.argsort(np.argsort(m,1),1)-2.5; v=par(m); sg=1. if v>=.5 else -1.; Z+=[sg*m/s]; N+=[ant+f[:-4]]      # nota normalizada
    return N,np.array(Z)
def ganha(S): return ((S[...,:1]>S[...,1:])+.5*(S[...,:1]==S[...,1:])).mean(-1)
def escolhe(Z,q,passos=30,ini=5):
    z=Z[:,q]; A=ganha(z).mean(1); esc=list(np.argsort(-A)[:ini]); S=z[esc].sum(0); hist=[]
    for _ in range(passos):
        v=np.array([ganha(S+z[j]).mean() for j in range(len(z))]); j=int(v.argmax()); a=ganha(S).mean()
        if v[j]<=a+1e-5: break
        esc.append(j); S=S+z[j]; hist.append(v[j])
    return esc
def mede(o,d): S=o.reshape(-1,Q); t=np.sort(S,1); f=(t[:,-1]-t[:,-2]); c=f>np.quantile(f,.75); g=S.argmax(1)==0; return dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),topo_com_certeza=float(g[c].mean()),erro=erro(o,d.canal),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)])
if __name__=='__main__':
    d=EB.dados(); N,Z=notas(d); diz(len(N),'contas para misturar'); sz=sorted([(round(float(ganha(z).mean()),4),n) for n,z in zip(N,Z)],reverse=True); o=np.zeros((d.ng,Q)); por=[]
    for k in range(4): e=escolhe(Z,d.fd!=k); o[d.fd==k]=Z[e][:,d.fd==k].mean(0); por.append([N[j] for j in e]); diz('parte',k,'escolheu',len(e))
    np.save(os.path.join(EB.OOF,'mistura.npy'),o.ravel()); e=escolhe(Z,np.ones(d.ng,bool)); pe=collections.Counter(N[j] for j in e); m1=mede(o.ravel(),d); m2=mede(Z.mean(0).ravel(),d); m3=mede(Z[np.argsort([-ganha(z).mean() for z in Z])[:10]].mean(0).ravel(),d); EB.grava('mistura',dict(contas=len(N),sozinhas=sz[:60],mistura_escolhida=m1,media_de_todas=m2,media_das_10=m3,final=pe.most_common(),por_parte=por)); diz('melhor sozinha',sz[0],'| mistura',m1,'| todas',m2['acerto'],'| 10 melhores',m3['acerto'])
