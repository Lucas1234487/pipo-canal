"""Laboratorio da nota de qualidade. No Kuaishou cada video tem ~160 mil views, entao a taxa verdadeira de inscrito por view e conhecida.
Sorteio so as views que um short nosso tem (1.100, com as nossas taxas) e vejo qual conta descobre a verdade. Pesos nos canais das partes 0 a 2, prova na parte 3; a parte 4 continua trancada.
Precisa de seguir_1k/num.npy, forma.npy e esc.npz (pc/seguir_base.py, TAM=1K). Uso: python3 laboratorio_qualidade.py"""
# Laboratorio: no Kuaishou cada video tem ~100 mil views, entao a taxa verdadeira e conhecida. Sorteio so n views de cada um (como os nossos shorts) e vejo qual numero descobre a verdade.
import numpy as np,time; t0=time.time(); g=np.random.default_rng(0); import os; p=os.path.join(os.environ.get('PIPO_ML','/tmp/pm'),'estouro/seguir_1k/')
z=np.load(p+'esc.npz'); w,can,fold=z['w'],z['can'],z['fold']; X=np.asarray(np.load(p+'num.npy',mmap_mode='r')[w],np.float64); F=np.asarray(np.load(p+'forma.npy',mmap_mode='r')[w]); du=F[:,0]; fd=fold[can]
C=dict(dias=0,show=1,play=2,tempo=3,fim=4,valida=5,longa=6,pulo=7,curtida=8,comentario=9,seguir=10,envio=11,baixar=12,salvo=13,menos=14,denuncia=15); N=X[:,2]
ok=(fd<4)&(N>=20000)&(du>=5)&(du<=180)&(X[:,3]>0); idx=np.where(ok)[0]; X,N,du,can,fd=X[idx],N[idx],du[idx],can[idx],fd[idx]; print('videos',len(N),'canais',len(np.unique(can)),'views mediana',np.median(N))
ini=np.r_[0,np.where(np.diff(can))[0]+1,len(can)]; tam=np.diff(ini)
def local(Z,k=6):   # menos a media dos k antes e k depois, no mesmo canal
    Z=Z if Z.ndim==2 else Z[:,None]; cs=np.vstack([np.zeros((1,Z.shape[1])),np.cumsum(Z,0)]); a=np.repeat(ini[:-1],tam); b=np.repeat(ini[1:],tam); i=np.arange(len(Z)); lo,hi=np.maximum(a,i-k),np.minimum(b,i+k+1); n=hi-lo-1; m=(cs[hi]-cs[lo]-Z)/np.maximum(n,1)[:,None]; return Z-m,n
R={k:X[:,C[k]]/N for k in('fim','longa','pulo','curtida','comentario','seguir','envio','baixar','salvo')}; seg=np.clip(X[:,3]/N/1000,.3,None)
# tempo visto, corrigido pelo tamanho do video
ld=np.log(du); bx=np.quantile(ld,np.linspace(0,1,41)); faixa=np.clip(np.searchsorted(bx,ld,'right')-1,0,39)
def tira(y): m=np.array([np.median(y[faixa==j]) for j in range(40)]); ce=np.array([np.median(ld[faixa==j]) for j in range(40)]); return y-np.interp(ld,ce,m)
lo=lambda r,a=1e-6: np.log(np.clip(r,a,None)); logit=lambda r: np.log(np.clip(r,1e-3,1-1e-3)/(1-np.clip(r,1e-3,1-1e-3)))
V,nv=local(lo((X[:,C['seguir']]+.5)/N)); V=V[:,0]; bom=nv>=6; print('com vizinhos',bom.sum())
def medidas(n):
    """o que se veria com n views; n=None usa tudo"""
    r={k:(v if n is None else g.binomial(int(n),np.clip(v,0,1))/n) for k,v in R.items()}; s=seg if n is None else seg*np.exp(g.normal(0,.9/np.sqrt(n),len(seg))); mm={k:np.repeat(np.add.reduceat(v,ini[:-1])/tam,tam) for k,v in r.items()}; k0=0 if n is None else 1.
    K=dict(curtida=250,comentario=700,envio=2500,baixar=4000,salvo=1500,seguir=2500); T={k:lo((r[k]*(n or 1e9)+K[k]*mm[k])/((n or 1e9)+K[k])+1e-6) for k in K}
    T['segura']=tira(lo(s)); T['termina']=tira(logit(r['fim'])); T['pulo']=-tira(logit(r['pulo'])); T['fica']=tira(logit(r['longa'])); T['tamanho']=ld; return {k:local(v)[0][:,0] for k,v in T.items()}
def par(s,y,b,k=1): # de dois videos vizinhos do canal, qual tem mais qualidade de verdade?
    a=np.where(b[:-1]&b[1:]&(can[1:]==can[:-1]))[0]; a=a[::2]; d=(s[a]-s[a+1])*(y[a]-y[a+1]); return 100*(np.mean(d>0)+.5*np.mean(d==0))
tr,te=bom&(fd<3),bom&(fd==3); SEM=('curtida','comentario','envio','salvo','baixar','segura','termina','pulo','fica','tamanho'); YT=('curtida','comentario','envio','segura','tamanho'); IG=('curtida','comentario','envio','salvo','segura','pulo','tamanho')
def ajusta(M,no,q): A=np.column_stack([M[k][q] for k in no]); s=A.std(0); return np.linalg.solve((A/s).T@(A/s)+50*np.eye(len(no)),(A/s).T@V[q])/s
if True:
    print('\nacerto: de dois videos seguidos do canal, aponta o que rende mais inscrito por view de verdade (sorte 50%)'); print(f"{'views medidas':<14}"+''.join(f'{k:>11}' for k in ('seguir','curtida','comentario','envio','salvo','segura','termina','pulo','tamanho'))+f"{'NOTA YT':>10}{'NOTA IG':>9}{'tudo':>7}{'+seguir':>9}{'R2 tudo':>9}")
    for n in (300,1000,3000,10000,30000,None):
        M=medidas(n); l=f"{n or 'todas':<14}"+''.join(f'{par(M[k],V,te):11.1f}' for k in ('seguir','curtida','comentario','envio','salvo','segura','termina','pulo','tamanho'))
        for no in (YT,IG,SEM,SEM+('seguir',)): b=ajusta(M,no,tr); s=sum(b[j]*M[k] for j,k in enumerate(no)); l+=f'{par(s,V,te):9.1f}'
        l+=f'{1-((V[te]-s[te])**2).sum()/(V[te]**2).sum():9.2f}'; print(l,flush=True)
        if n in(1000,None): 
            for nome,no in (('YouTube',YT),('Instagram',IG),('tudo',SEM)): b=ajusta(M,no,tr); print('     pesos',nome,{k:round(float(x),2) for k,x in zip(no,b)},'| por 1 desvio',{k:round(float(x*M[k][tr].std()),3) for k,x in zip(no,b)})
    print(round(time.time()-t0),'s')
import json
P={k:float((R[k]*N).sum()/N.sum()) for k in R}; NOS=dict(curtida=.01343,comentario=.00092,envio=.00012,seguir=.00106); print('\ntaxas la, por mil',{k:round(1000*v,2) for k,v in P.items()})
# variancia verdadeira (log) contra os vizinhos, tirando o ruido que sobra com ~160 mil views
S2={}
for k in('curtida','comentario','envio','salvo','baixar','seguir'):
    x=R[k]*N; y,_=local(lo((x+.5)/N)); q=bom&(x>=30); S2[k]=float(max(np.var(y[q])/(1+1/12)-np.mean(1/x[q]),.01))
print('quanto a qualidade varia de verdade dentro do canal (desvio, em %)',{k:round(100*v**.5) for k,v in S2.items()})
p_us={**NOS,'salvo':P['salvo']*NOS['curtida']/P['curtida'],'baixar':P['baixar']*NOS['curtida']/P['curtida']}; K={k:1/(p_us[k]*S2[k]) for k in S2}; print('views ate metade do numero ser sinal, com as nossas taxas',{k:int(round(v,-1)) for k,v in K.items()}); print('com 1.100 views, parte que e sinal',{k:f'{100*1100/(1100+v):.0f}%' for k,v in K.items()})
def nossa(nv):   # mesmas contagens que teriamos: cada sinal sorteado com views que dao o nosso numero de eventos
    T={}
    for k in S2: m=max(int(nv*p_us[k]/P[k]),1); r=g.binomial(m,np.clip(R[k],0,1)); mm=np.repeat(np.add.reduceat(R[k],ini[:-1])/tam,tam); Kk=1/(P[k]*S2[k]); T[k]=lo((r+Kk*mm)/(m+Kk)+1e-7)
    T['segura']=tira(lo(seg*np.exp(g.normal(0,.9/np.sqrt(nv),len(seg))))); T['tamanho']=ld; return {k:local(v)[0][:,0] for k,v in T.items()}
M=nossa(1100); print('\nlaboratorio com 1.100 views e as nossas taxas; acerto entre dois videos vizinhos'); print({k:round(par(M[k],V,te),1) for k in('seguir','curtida','comentario','envio','salvo','segura','tamanho')})
A5=('curtida','comentario','envio','segura','tamanho'); B={}
for nome,no in (('sem inscrito',A5),('com inscrito',A5+('seguir',)),('so curtida',('curtida',))): b=ajusta(M,no,tr); s=sum(b[j]*M[k] for j,k in enumerate(no)); B[nome]=dict(zip(no,map(float,b))); print(f'{nome:<14} acerto {par(s,V,te):.1f}%  explica {100*(1-((V[te]-s[te])**2).sum()/(V[te]**2).sum()):.0f}% | pesos',{k:round(x,2) for k,x in B[nome].items()})
for nv in(2000,3000,5000,8000): m=nossa(nv); print('   so contando inscrito, com',nv,'views:',round(par(m['seguir'],V,te),1),'%')
# calibracao: quando a nota diz 80, 100, 120, 150, o que acontece de verdade?
b=B['com inscrito']; s=sum(b[k]*M[k] for k in b); no=100*np.exp(s)
for a,c in((0,60),(60,80),(80,95),(95,105),(105,125),(125,160),(160,999)): q=te&(no>=a)&(no<c); print(f'   nota {a:>3} a {c:<3} {100*q.sum()/te.sum():4.0f}% dos videos | rendeu {100*np.exp(V[q].mean()):.0f}')
# tamanho sozinho: efeito total por 1,4x (25 para 35 s)
L=M['tamanho']; q=tr&(du<=60); e=(L[q]*V[q]).sum()/(L[q]**2).sum(); U,_=local(lo((X[:,C['seguir']]+.5))); e2=(L[q]*U[:,0][q]).sum()/(L[q]**2).sum(); print('25 para 35 s: inscrito por view x%.2f | inscritos no total x%.2f'%(1.4**e,1.4**e2),'(videos de ate 60 s)')
json.dump(dict(K=K,B=B,p=NOS,S2=S2),open(os.path.join(os.environ.get('PIPO_ML','/tmp/pm'),'pesos_qualidade.json'),'w'),indent=1)
