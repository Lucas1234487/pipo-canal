# quanto rende, na pratica, repetir o melhor recente: chance de 5x e 10x por faixa, sempre comparando com o proprio canal
exec(open('/tmp/estouro/yt.py').read().split("X=d[FE]")[0].replace('print(','(lambda *a,**k:None)('))
Z=np.array([volta(i) for i in range(N)]); ex=Z[:,0]; ok=np.isfinite(ex)&np.isfinite(r)
def tab(y,q,nm):
    cc=can[q]; e=ex[q]; yy=y[q].astype(float); tx=np.bincount(cc,yy,minlength=can.max()+1)/np.maximum(np.bincount(cc,minlength=can.max()+1),1); esp=tx[cc]    # chance media do proprio canal
    cut=np.quantile(e,[0,.25,.5,.75,.9,.97,1]); print(nm,'n',q.sum(),'| chance contra a media do proprio canal, do menos ao mais parecido com os 3 melhores:',' '.join(f'{yy[(e>=a)&(e<=b_)].sum()/max(1e-9,esp[(e>=a)&(e<=b_)].sum()):.2f}x' for a,b_ in zip(cut[:-1],cut[1:])))
for nm,q in (('todos',ok),('canal ate 20 mil',ok&(b<=20000)),('canal ate 5 mil',ok&(b<=5000))): tab(r>=5,q,nm+' 5x'); tab((r>=10),q,nm+' 10x')
# depois de um video 3x+, repetir o assunto (parecido>=0,2 com ele) ou mudar, nos 5 seguintes
S=[[],[]]; hit=np.where((r>=3)&(b<=100000))[0]
for i in hit:
    j=np.arange(i+1,min(ini[can[i]+1],i+6)); 
    if len(j)<3: continue
    s=np.asarray((H[j]@H[i].T).todense()).ravel()
    for k,x in zip(j,s): S[int(x>=.2)].append((r[k],can[i]))
for nm,q in (('mudou de assunto',S[0]),('repetiu o assunto',S[1])): a=np.array([x[0] for x in q]); print(f'depois de um 3x+ ({nm}): n {len(a)} canais {len({x[1] for x in q})} | mediana {np.nanmedian(a):.2f}x do canal, passou de 3x em {100*np.mean(a>=3):.0f}%, de 10x em {100*np.mean(a>=10):.0f}%')
# dentro do mesmo estouro: repetiu menos mudou, media por canal
