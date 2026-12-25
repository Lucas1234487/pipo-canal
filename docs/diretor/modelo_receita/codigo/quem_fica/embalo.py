# O embalo e real ou e so "canal instavel"? Compara com o que cada canal ja faria sem embalo. Depois separa embalo de assunto.
import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
d=pd.read_pickle('/tmp/ml/pronto.pkl').sort_values(['channel_id','t']).reset_index(drop=True); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
c=d.channel_id.astype('category').cat.codes.values; nc=c.max()+1; y=d.y.values; t=d.t.values.astype('datetime64[s]').astype(float)/86400
rng=np.random.default_rng(0)
def boot(v,w,g,n=600):   # razao soma(v)/soma(w) com reamostragem de canais
    a=np.bincount(g,v,nc); b=np.bincount(g,w,nc); r=a.sum()/b.sum(); R=[(lambda k:a[k].sum()/max(b[k].sum(),1e-9))(rng.integers(0,nc,nc)) for _ in range(n)]; return r,*np.percentile(R,[2.5,97.5])
print('### 1. chance de estouro depois de um estouro, contra a taxa do PROPRIO canal (y = contra a mediana dos vizinhos)')
for nome,lim in(('3x',np.log10(3)),('10x',1.)):
    h=(y>=lim).astype(float); p=np.bincount(c,h,nc)/np.bincount(c)
    n_=np.bincount(c); pj=(np.bincount(c,h,nc)[c]-h)/(n_[c]-1)   # taxa do canal sem o proprio video
    for k in(1,2,3,5,8,12,20,40):
        a=np.arange(k,len(y)); m=(c[a]==c[a-k])&(h[a-k]>0); j=a[m]; o=boot(h[j],pj[j],c[j]); print(f'  {nome} atraso {k:2d}: n {len(j):5d} chance {h[j].mean()*100:5.1f}% esperado {pj[j].mean()*100:5.1f}% -> {o[0]:.2f}x [{o[1]:.2f} a {o[2]:.2f}]')
print('\n### 2. depois de um estouro (3x+), o parecido rende mais? e ANTES dele? e depois de video normal?')
# para cada video-ancora, olha os 10 seguintes e os 10 anteriores; semelhanca em posto dentro da janela
def janela(anc,lado,K=10):
    I=[];J=[]
    for k in range(1,K+1):
        a=anc+lado*k; ok=(a>=0)&(a<len(y)); a2=np.where(ok,a,0); ok&=c[a2]==c[anc]; I.append(np.where(ok,a2,-1))
    I=np.stack(I,1); s=np.einsum('ijk,ik->ij',E[np.maximum(I,0)],E[anc]); s[I<0]=np.nan; return I,s
for nome,cond in(('ancora estourou 3x+',y>=np.log10(3)),('ancora estourou 10x+',y>=1),('ancora normal (0,7 a 1,4x)',np.abs(y)<.15),('ancora flopou (<0,33x)',y<-np.log10(3))):
    anc=np.where(cond)[0]
    if len(anc)>15000: anc=rng.choice(anc,15000,replace=False)
    for lado,rot in((1,'DEPOIS'),(-1,'ANTES ')):
        I,s=janela(anc,lado); cheio=(I>=0).all(1); I,s,a=I[cheio],s[cheio],anc[cheio]; o=np.argsort(np.argsort(s,1),1); Y=y[I]; m=Y.mean(1)
        r=[]
        for q,(lo,hi) in {'parecidos (3 de 10)':(7,10),'diferentes (3 de 10)':(0,3)}.items():
            k=(o>=lo)&(o<hi); v=np.where(k,Y,0).sum(1)/3; b=boot(v,np.ones(len(a)),c[a]); e=boot((k&(Y>=np.log10(3))).sum(1)/3.,np.ones(len(a)),c[a]); r.append((b,e))
        dif=boot(np.where(o>=7,Y,0).sum(1)/3-np.where(o<3,Y,0).sum(1)/3,np.ones(len(a)),c[a])
        print(f'  {nome:27s}{rot} n {len(a):5d} | parecidos {10**r[0][0][0]:.2f}x, 3x+ em {r[0][1][0]*100:.1f}% | diferentes {10**r[1][0][0]:.2f}x, 3x+ em {r[1][1][0]*100:.1f}% | diferenca {100*(10**dif[0]-1):+.1f}% [{100*(10**dif[1]-1):+.1f} a {100*(10**dif[2]-1):+.1f}]')
print('\n### 3. quanto dura e quao parecido precisa ser (ancora 3x+, semelhanca absoluta do titulo)')
anc=np.where(y>=np.log10(3))[0]
for a_,b_ in((1,1),(2,3),(4,6),(7,10),(11,20),(21,40),(41,80)):
    L=[]
    for lo,hi in((-1,.2),(.2,.4),(.4,.6),(.6,.8),(.8,1.01)):
        V=[];C=[]
        for k in range(a_,b_+1):
            j=anc+k; ok=j<len(y); j=j[ok]; q=anc[ok]; ok=c[j]==c[q]; j,q=j[ok],q[ok]; s=(E[j]*E[q]).sum(1); m=(s>=lo)&(s<hi); V.append(y[j[m]]);C.append(c[j[m]])
        V=np.concatenate(V);C=np.concatenate(C); L.append(f'{10**boot(V,np.ones(len(V)),C,1)[0]:.2f}x/{(V>=.477).mean()*100:.0f}% (n{len(V)})' if len(V)>150 else '-')
    print(f'  {a_}-{b_} videos depois | sem.<0,2: {L[0]} | 0,2-0,4: {L[1]} | 0,4-0,6: {L[2]} | 0,6-0,8: {L[3]} | >0,8: {L[4]}')
