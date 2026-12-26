"""O tom da frase (parece fato surpreendente? dica pratica? pegadinha?) contra tres respostas no Kuaishou: views, inscrito por view e inscritos no total.
Sempre contra o proprio canal, descontando a duracao. Partes 0 a 2 acham, parte 3 confere (a 4 segue trancada). Uso: python tons.py saida.json [--canais 3000] [--so nicho|geral]"""
import os,sys,json,argparse,time
os.environ.setdefault('ALVO','seguir')
import numpy as np, pickle
diz=lambda *x:print(time.strftime('%H:%M:%S'),*x,flush=True)
def mede(k,v,c,nc,base,z):   # quantas vezes o costume do canal, com base = o esperado de cada video (duracao ja descontada)
    q=z; k,v,c,b=k[q].astype(float),v[q],c[q],base[q]; V=np.bincount(c,v,minlength=nc); t=0.
    for _ in range(25):
        f=b*np.exp(t*k); w=V[c]*f/np.maximum(np.bincount(c,f,minlength=nc),1e-12)[c]; P=np.bincount(c,k*w,minlength=nc); U=k@(v-w); H=P.sum()-(P*P/np.maximum(V,1e-9)).sum()+1e-6; d=np.clip(U/H,-1,1); t+=d
        if abs(d)<1e-6: break
    J=np.bincount(c,k*(v-w),minlength=nc); er=np.sqrt((J*J).sum())/H; return float(np.exp(t)),float(np.exp(t)*er),float(t/max(er,1e-9))
def peso_dur(v,c,nc,ld):   # desconta a duracao com 12 faixas
    F=np.digitize(ld,np.quantile(ld,np.linspace(0,1,13)[1:-1])); b=np.zeros(12); V=np.bincount(c,v,minlength=nc)
    for _ in range(40):
        f=np.exp(b[F]); w=V[c]*f/np.maximum(np.bincount(c,f,minlength=nc),1e-12)[c]; o=np.bincount(F,v,minlength=12); e=np.bincount(F,w,minlength=12); b+=np.log((o+5)/(e+5)); b-=b.mean()
    return np.exp(b[F])
def principal():
    import seguir_base as SB; from estouro_base import tom
    A=argparse.ArgumentParser(); A.add_argument('saida'); A.add_argument('--canais',type=int,default=3000); A.add_argument('--teto',type=int,default=30); A.add_argument('--processos',type=int,default=1); A.add_argument('--so',default=''); a=A.parse_args()
    CON=SB.CONCK+['a life hack that makes your day easier','how to do something step by step','a curiosity about the human body or brain','a mystery of history','advice for life','someone talking about themselves','a story with a cliffhanger','an invitation to follow the page']
    B=SB.Kuai(); fd=B.fold[B.can]; K=np.load(SB.k('cat.npz'))['K']; nm=json.load(open(SB.k('cat_nomes.json'),encoding='utf-8')); vz=np.load(SB.k('vazio.npy')); TT=pickle.load(open(SB.k('txt.pkl'),'rb'))
    NIC=['动画','科学','历史','异事','异象','小众新奇文化','心理猎奇','前沿科技']; CON1=['动画']; cod=lambda L:[int(q[2:]) for q,v in nm.items() if q.startswith('1_') and v in L]
    fr=lambda L:np.bincount(B.can,np.isin(K[:,1],cod(L)),minlength=B.nc)/np.maximum(np.bincount(B.can,minlength=B.nc),1)
    nic=fr(NIC)>=.4; r=np.random.default_rng(0); tm=np.bincount(B.can[~vz],minlength=B.nc); ok=(B.fold<4)&(tm>=6); g=np.where(ok&~nic)[0]; esc={'nicho':np.where(ok&nic)[0],'geral':r.choice(g,min(a.canais,len(g)),replace=False)}
    if a.so: esc={a.so:esc[a.so]}
    x_,_,r_=B.taxa(SB.ALVOS['seguir']); mu=B.pl*r_; dur=B.F[:,0]; R={}
    for n,ca in esc.items():
        m=np.isin(B.can,ca)&~vz&(mu>=3); i=np.where(m)[0]; o=np.lexsort((r.random(len(i)),B.can[i])); i=i[o]; p=np.r_[0,np.cumsum(np.bincount(B.can[i],minlength=B.nc))][B.can[i]]; i=i[(np.arange(len(i))-p)<a.teto]
        uq,iv=np.unique(np.array([TT[v][:160] for v in i],dtype=object).astype(str),return_inverse=True); diz(n,len(ca),'canais',len(i),'videos',len(uq),'textos'); X=tom(list(uq)+CON,a.processos); c_=X[-len(CON):]; q=(X[:-len(CON)]@c_.T); q-=q.mean(1,keepdims=True); q=q[iv]
        u,c=np.unique(B.can[i],return_inverse=True); nc=len(u); N=np.bincount(c); q=q-np.stack([np.bincount(c,q[:,j])/N for j in range(q.shape[1])],1)[c]; s=q.std(0); md=np.array([np.median(B.pl[B.ini[x]:B.ini[x+1]]) for x in u])[c]; f3=B.fold[u][c]
        Y={'views (5x ou mais, 2 pontos se 10x)':None}; z=B.pl[i]/np.maximum(md,1); vi=np.minimum(z,20.); por=np.minimum(x_[i]/np.maximum(mu[i],1e-9),8.); fo=x_[i].astype(float); mf=(np.bincount(c,fo)/N)[c]; tot=np.minimum(fo/np.maximum(mf,1e-9),20.); Y={'views':vi,'inscrito por view':por,'inscritos no total':tot}; ld=np.log(np.clip(dur[i],1,900)); D={y:peso_dur(v,c,nc,ld) for y,v in Y.items()}; R[n]={}
        for j,t in enumerate(CON):
            k=q[:,j]>1.0*s[j]; R[n][t]={y:[*mede(k,v,c,nc,D[y],f3<3),*mede(k,v,c,nc,D[y],f3==3)] for y,v in Y.items()}; R[n][t]['videos']=int(k.sum())
        L=sorted(CON,key=lambda t:-R[n][t]['inscritos no total'][2]); print(f'\n== {n}: tom bem forte (1 desvio acima do costume do canal). vezes (z) | confere')
        for t in L: d=R[n][t]; print(f"{t[:44]:44s}",' | '.join(f"{y} {d[y][0]:.2f} ({d[y][2]:.1f}) {d[y][3]:.2f}" for y in Y),d['videos'])
        json.dump(R,open(a.saida,'w'),ensure_ascii=False,indent=1)
if __name__=='__main__': principal()
