# caracteristicas fora do comum tiradas dos 5 primeiros segundos: geometria do "caminho" da imagem, ritmo, sincronia, caos, tangente, primos
import sys,json,re,os,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from conta import *
PR=[p for p in range(2,2000) if all(p%q for q in range(2,int(p**.5)+1))]; SP=set(PR); PA=np.array(PR); CH=['luz','contraste','cor','detalhe','mov','vol','voz','brilho_som','ataque']; T=np.arange(40)/8.; TF=np.array([0,.5,1,2,3,4.5])
def ent_perm(x,m=4):
    from math import factorial; k=np.argsort(np.lib.stride_tricks.sliding_window_view(x,m,axis=1),2); c=(k*(m**np.arange(m))).sum(2); return np.array([(lambda p:-(p*np.log(p)).sum()/np.log(factorial(m)))(np.unique(r,return_counts=True)[1]/len(r)) for r in c])
def higuchi(x,K=6):
    n=x.shape[1]; L=[]
    for k in range(1,K+1): L.append(np.mean([np.abs(np.diff(x[:,m::k],axis=1)).sum(1)*(n-1)/(((n-m-1)//k)*k)/k for m in range(k)],0)+1e-9)
    L=np.log(np.stack(L,1)); a=np.log(1/np.arange(1,K+1)); a=a-a.mean(); return (L*a).sum(1)/(a**2).sum()
def lz(b):
    s=''.join('1' if q else '0' for q in b); i=0;c=0;n=len(s)
    while i<n:
        l=1
        while i+l<=n and s[i:i+l] in s[:i+l-1]: l+=1
        c+=1; i+=l
    return c*np.log2(n)/n
def exotico(c,f,w,ocr=None):
    N={}; W=np.where(np.isfinite(w),w,np.nan); W=np.where(np.isnan(W),np.nanmedian(W.reshape(-1,9),0),W).astype(np.float64)
    # 1. caminho da imagem no espaco de significado
    d=1-(c[:,1:]*c[:,:-1]).sum(2); dt=np.diff(TF); v=d/dt; N['caminho: total']=d.sum(1); N['caminho: ida (0 a 4,5 s)']=1-(c[:,0]*c[:,5]).sum(1); N['caminho: tortuosidade']=d.sum(1)/(N['caminho: ida (0 a 4,5 s)']+.02)
    for k,t in enumerate(('0-0,5','0,5-1','1-2','2-3','3-4,5')): N['salto da imagem '+t]=d[:,k]
    N['aceleracao da imagem']=v[:,-1]-v[:,0]; N['quando a imagem mais muda']=TF[1:][d.argmax(1)]; D=np.diff(c,axis=1); D/=np.linalg.norm(D,axis=2,keepdims=True)+1e-6; co=np.clip((D[:,1:]*D[:,:-1]).sum(2),-.999,.999); N['angulo de virada medio']=np.arccos(co).mean(1); N['tangente da virada']=np.tan(np.clip(np.arccos(co).mean(1)/2,0,1.5)); N['volta ao comeco']=(c[:,0]*c[:,5]).sum(1)-(c[:,0]*c[:,3]).sum(1); N['maior salto / media']=d.max(1)/(d.mean(1)+.005)
    # 2. forma das curvas
    for j,n in enumerate(CH):
        x=W[:,:,j]; m=x.mean(1,keepdims=True); s=x.std(1,keepdims=True)+1e-6; z=(x-m)/s; t=(T-T.mean())/T.std(); a=(z*t).mean(1); q=t**2-1; N[f'{n}: angulo da subida (arctan)']=np.arctan(a*3); N[f'{n}: curvatura']=(z*q).mean(1); N[f'{n}: quando chega no pico']=T[x.argmax(1)]; N[f'{n}: 1o segundo / resto']=x[:,:8].mean(1)-x[:,8:].mean(1); N[f'{n}: assimetria']=(z**3).mean(1); N[f'{n}: rajada']=(s[:,0]-np.abs(m[:,0]))/(s[:,0]+np.abs(m[:,0])+1e-6); N[f'{n}: autocorrelacao']=(z[:,1:]*z[:,:-1]).mean(1)
        if n in('mov','vol','luz','ataque','detalhe'):
            P=np.abs(np.fft.rfft(z,axis=1))[:,1:]**2; fr=np.fft.rfftfreq(40,1/8)[1:]; p=P/P.sum(1,keepdims=True); N[f'{n}: batida dominante (Hz)']=fr[P.argmax(1)]; N[f'{n}: forca da batida']=p.max(1); N[f'{n}: entropia do ritmo']=-(p*np.log(p+1e-9)).sum(1); N[f'{n}: desordem (entropia de permutacao)']=ent_perm(x+1e-9*np.arange(40)); N[f'{n}: dimensao fractal']=higuchi(x); N[f'{n}: complexidade LZ']=np.array([lz(r>np.median(r)) for r in x]); r=x-m; cs=np.cumsum(r,1); N[f'{n}: Hurst (memoria)']=np.log((cs.max(1)-cs.min(1)+1e-6)/s[:,0])/np.log(20); g=np.sort(x-x.min(1,keepdims=True),1); N[f'{n}: Gini (concentrado?)']=((2*np.arange(1,41)-41)*g).sum(1)/(40*g.sum(1)+1e-6)
    z=lambda x:(x-x.mean(1,keepdims=True))/(x.std(1,keepdims=True)+1e-6)
    for a,b in(('mov','vol'),('mov','ataque'),('luz','vol'),('detalhe','voz')): A,B=z(W[:,:,CH.index(a)]),z(W[:,:,CH.index(b)]); cc=np.stack([(A[:,max(0,k):40+min(0,k)]*B[:,max(0,-k):40-max(0,k)]).mean(1) for k in range(-6,7)],1); N[f'sincronia {a}x{b}']=cc[:,6]; N[f'sincronia {a}x{b}: melhor']=cc.max(1); N[f'atraso {a}x{b} (s)']=(cc.argmax(1)-6)/8.; N[f'picos {a}/{b} na razao aurea']=np.abs((T[W[:,:,CH.index(a)].argmax(1)]+.1)/(T[W[:,:,CH.index(b)].argmax(1)]+.1)-1.618)
    # 3. contas com numeros inteiros
    du=np.round(np.nan_to_num(f[:,NOMES.index('duracao')])).astype(int).clip(2,1999); cu=np.nan_to_num(f[:,NOMES.index('cortes')]).astype(int); N['duracao e prima']=np.array([float(a in SP) for a in du]); N['distancia ao primo mais perto']=np.array([np.abs(PA-a).min() for a in du],float); N['cortes e primo']=np.array([float(a in SP) for a in cu])
    for p in(3,5,7,11,13): N[f'duracao mod {p}']=(du%p).astype(float)
    N['duracao x aurea (parte quebrada)']=(du*1.6180339887)%1; N['seno da duracao']=np.sin(2*np.pi*f[:,NOMES.index('duracao')]/7); 
    if ocr is not None:
        L=ocr[:,1]; N['letras e primo']=np.array([float(int(a) in SP) if a==a else np.nan for a in L]); N['letras: da para ler em 2 s?']=np.where(L==L,np.exp(-((L-30)/18.)**2),np.nan); N['letras mod 7']=np.where(L==L,L%7,np.nan)
    n=list(N); return np.nan_to_num(np.stack([np.asarray(N[k],float) for k in n],1),nan=0.,posinf=0.,neginf=0.),n
def le_ocr(v):
    from texto_vale import feat; D={}
    for q in(0,1):
        p=f'/tmp/ml/snap/ocr{q}.jsonl'
        if os.path.exists(p):
            for l in open(p):
                try: a,b=json.loads(l)
                except Exception: continue
                if b: D[a]=feat(b)[0]
    return np.array([D.get(a,[np.nan]*14) for a in v],float)
if __name__=='__main__':
    from sklearn.linear_model import Ridge; import lightgbm as lgb; from sklearn.model_selection import KFold
    v,y,s,c,f,w=carrega(); te=s=='test'; tr=np.where(~te)[0]; ts=np.where(te)[0]; O=le_ocr(v); E_,ne=exotico(c,f,w,O); A,na=nomeadas(c,f,w); print(len(v),'videos',E_.shape[1],'caracteristicas exoticas | com texto lido',int(np.isfinite(O[:,0]).sum()))
    lo,hi=np.percentile(E_[tr],[1,99],0); E_=np.clip(E_,lo,hi); ex=y!=1; a,b=tr[ex[tr]],ts[ex[ts]]; r=np.random.default_rng(0); r.shuffle(a); a1,a2=a[:len(a)//2],a[len(a)//2:]
    R=[(AUC(y[a1]==2,E_[a1,j]),AUC(y[a2]==2,E_[a2,j]),AUC(y[b]==2,E_[b,j]),n) for j,n in enumerate(ne)]; R=[q for q in R if q[0]==q[0]]; R.sort(key=lambda q:-abs(q[0]-.5)); print('sozinhas: metade A | metade B | teste'); [print(f'  {p:.3f} {q:.3f} {t:.3f} {n}{"  <<<" if (p-.5)*(q-.5)>0 and (p-.5)*(t-.5)>0 and min(abs(q-.5),abs(t-.5))>.04 else ""}') for p,q,t,n in R[:34]]; print(' primos e inteiros:'); [print(f'  {p:.3f} {q:.3f} {t:.3f} {n}') for p,q,t,n in R if any(k in n for k in('prim','mod','aurea','seno da'))]
    # acrescentam ao modelo?
    full=np.concatenate([c.mean(1),c[:,0],c[:,2:].mean(1)-c[:,0]],1); PL=dict(objective='huber',learning_rate=.03,num_leaves=15,min_data_in_leaf=40,feature_fraction=.35,bagging_fraction=.7,bagging_freq=1,lambda_l2=5,verbose=-1,num_threads=2); yf=y.astype(float)
    def ajusta(X,i,k,n=350): return np.mean([lgb.train(dict(PL,seed=q),lgb.Dataset(X[i],yf[i]),n).predict(X[k]) for q in range(3)],0)
    S={'base (imagem+som+nomes)':A,'+ exoticas':np.hstack([A,E_]),'+ texto':np.hstack([A,O]),'+ texto + exoticas':np.hstack([A,O,E_]),'so exoticas':E_}; rg=Ridge(60).fit(full[tr],yf[tr]).predict(full[ts]); z=lambda p:(p-p.mean())/p.std()
    for n,X in S.items():
        oo=np.zeros(len(tr))
        for i,k in KFold(4,shuffle=True,random_state=0).split(tr): oo[k]=ajusta(X,tr[i],tr[k])
        p=ajusta(X,tr,ts); e=y[ts]!=1; q=z(p)+z(rg); print(f'{n:28s} validacao {spearmanr(oo,y[tr])[0]:.3f} | TESTE {spearmanr(p,y[ts])[0]:.3f} acerta {AUC(y[ts][e]==2,p[e]):.3f} | com a imagem completa {spearmanr(q,y[ts])[0]:.3f} acerta {AUC(y[ts][e]==2,q[e]):.3f}',flush=True)
