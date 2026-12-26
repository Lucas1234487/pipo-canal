"""Embalo: depois de um video que bombou, os proximos tem mais chance? E se forem parecidos com ele? Compara com o embaralhado dentro do proprio canal (mesmos resultados em outra ordem).
Uso: ALVO=estouro python embalo.py"""
import os; os.environ['ALVO']='estouro'
from estouro_dados import *
from numba import njit
@njit(cache=True)
def atras(ini,h,dia,J,D):
    """para cada video: quantos videos atras (ate J) e quantos dias atras foi o ultimo acerto; -1 se nao houve"""
    n=len(h); k=np.full(n,-1); t=np.full(n,-1)
    for c in range(len(ini)-1):
        u=-1
        for i in range(ini[c],ini[c+1]):
            if u>=0 and i-u<=J: k[i]=i-u
            if u>=0 and dia[i]-dia[u]<=D: t[i]=dia[i]-dia[u]
            if h[i]: u=i
    return k,t
def conta(q,y,c,nc):
    s=np.bincount(c[q],y[q],minlength=nc); n=np.bincount(c[q],minlength=nc); return s,n
if __name__=='__main__':
    A=np.load(cam('alvo.npz')); B=Base(); PT=[int(x) for x in os.environ.get('PARTES','0,1,2,3').split(',')]; dev=A['sel']&np.isin(A['fold'],PT); i=np.where(dev)[0]; r=A['fin'][i]/np.maximum(A['b'][i],1); y3,y10=(r>=3),(A['y'][i]); _,c=np.unique(B.can[i],return_inverse=True); ini=np.r_[0,np.where(np.diff(c))[0]+1,len(c)]; nc=len(ini)-1; dia=B.dia[i].astype(np.int64); rg=np.random.default_rng(0); m3=(np.bincount(c,y3)/np.bincount(c))[c]; m10=(np.bincount(c,y10)/np.bincount(c))[c]; W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); E=np.load(cam('E96.npy'),mmap_mode='r')
    def mede(y,m,fl): 
        o=[]
        for q in fl: s,n=conta(q,y,c,nc); e=np.bincount(c[q],m[q],minlength=nc); z=s.sum()/max(e.sum(),1e-9); o.append((z,np.sqrt(((s-z*e)**2).sum())/max(e.sum(),1e-9),int(q.sum())))
        return o
    def flags(h): k,t=atras(ini,h,dia,30,60); return [(k>=a)&(k<=b) for a,b in((1,1),(2,3),(4,6),(7,12),(13,30))]+[k==-1]+[(t>=a)&(t<=b) for a,b in((0,1),(2,3),(4,7),(8,14),(15,30))]
    no=['1 video depois','2 a 3 depois','4 a 6 depois','7 a 12 depois','13 a 30 depois','sem acerto nos 30 anteriores','0 a 1 dia depois','2 a 3 dias','4 a 7 dias','8 a 14 dias','15 a 30 dias']; R={}
    for quem,h in(('depois de um 3x',y3),('depois de um 10x',y10)):
        v=mede(y3,m3,flags(h)); v10=mede(y10,m10,flags(h)); nu=[]
        for p in range(12):
            o=np.lexsort((rg.random(len(c)),c)); y3p,y10p,hp=y3[o],y10[o],h[o]; nu.append([x[0] for x in mede(y3p,m3,flags(hp))]+[x[0] for x in mede(y10p,m10,flags(hp))])
        nu=np.mean(nu,0); print('\n'+quem)
        for j,n in enumerate(no): print(f'  {n:32s} chance de 3x: {v[j][0]/nu[j]:.2f}+-{v[j][1]/nu[j]:.2f} | de 10x: {v10[j][0]/nu[j+len(no)]:.2f}+-{v10[j][1]/nu[j+len(no)]:.2f} ({v[j][2]} videos)'); R[f'{quem}: {n}']=[v[j][0]/nu[j],v[j][1]/nu[j],v10[j][0]/nu[j+len(no)],v10[j][1]/nu[j+len(no)],v[j][2]]
    # parecido ou nao com o que bombou
    for quem,h in(('3x',y3),('10x',y10)):
        k,t=atras(ini,h,dia,12,60); q=np.where(k>0)[0]; u=q-k[q]; e1=np.asarray(E[inv[pw[i[q]]]],np.float32); e2=np.asarray(E[inv[pw[i[u]]]],np.float32); s=(e1*e2).sum(1); ok=(np.abs(e1).sum(1)>0)&(np.abs(e2).sum(1)>0); print('\nate 12 videos depois de um',quem,'conforme a semelhanca do texto')
        for a,b,n in((-1,.1,'assunto diferente'),(.1,.3,'pouco parecido'),(.3,.5,'mais ou menos'),(.5,.7,'parecido'),(.7,.9,'bem parecido'),(.9,1.01,'quase igual')):
            f=np.zeros(len(c),bool); f[q[ok&(s>=a)&(s<b)]]=True; x,x10=mede(y3,m3,[f])[0],mede(y10,m10,[f])[0]; print(f'  {n:20s} 3x: {x[0]:.2f}+-{x[1]:.2f} | 10x: {x10[0]:.2f}+-{x10[1]:.2f} ({x[2]})'); R[f'depois de um {quem}, {n}']=[*x[:2],*x10[:2],x[2]]
    import estouro_busca as EB; EB.grava('embalo'+('' if len(PT)==4 else '_p'+''.join(map(str,PT))),R)
