"""O que anda junto com alcance nos nossos reels do Instagram. Entrada: resposta do Metricool (campos IGRE).
Uso: python3 docs/diretor/modelo_receita/codigo/nosso_instagram_sinais.py arquivo.json"""
import json,sys,datetime as dt,numpy as np
from scipy.stats import rankdata
d=json.load(open(sys.argv[1])); C=d['headers'][0]['columns']; n=lambda x: float(x) if x not in(None,'','null') else np.nan
R=[dict(zip(C,r)) for r in d['rows']]; q=[dt.datetime.strptime(r['IGRE02'][:14],'%Y%m%d%H%M%S')-dt.timedelta(hours=3) for r in R]
G={k:np.array([n(r[c]) for r in R]) for k,c in dict(curt='IGRE10',com='IGRE07',salv='IGRE12',envio='IGRE21',repost='IGRE29',views='IGRE23',alc='IGRE11',seg='IGRE24',ret='IGRE27',pulo='IGRE30').items()}
o=np.argsort(q); q=[q[i] for i in o]; G={k:v[o] for k,v in G.items()}; ok=(G['alc']>=50)&(np.array([x.date() for x in q])<=dt.date(2026,12,24)); m=int(ok.sum()); a=G['alc'][ok]
print(len(R),'reels;',m,'usados;',{k:int(np.nansum(G[k][ok])) for k in('curt','com','salv','envio','repost','views','alc')}); print('alcance ate 300:',int((a<300).sum()),'| 300 a 800:',int(((a>=300)&(a<800)).sum()),'| 800 ou mais:',int((a>=800).sum()))
b=np.digitize(np.arange(m),[m//4,m//2,3*m//4]); g=np.random.default_rng(0)
def junto(x,y,b,k=4000):
    u,s=rankdata(x),rankdata(y)
    for v in np.unique(b): i=b==v; u[i]-=u[i].mean(); s[i]-=s[i].mean()
    e=np.sqrt((u*u).sum()*(s*s).sum()); c=(u*s).sum()/e if e>0 else 0.; w=0
    for _ in range(k):
        z=s.copy()
        for v in np.unique(b): i=np.where(b==v)[0]; z[i]=s[g.permutation(i)]
        w+=abs((u*z).sum())>=abs((u*s).sum())-1e-9
    return c,100*w/k
for nm,x in (('pulo nos 3 s',G['pulo']),('retencao',G['ret']),('segundos vistos',G['seg']),('curtidas por alcance',G['curt']/np.maximum(G['alc'],1)),('envios por alcance',G['envio']/np.maximum(G['alc'],1)),('salvos por alcance',G['salv']/np.maximum(G['alc'],1)),('envios',G['envio']),('salvos',G['salv'])):
    x=x[ok]; f=np.isfinite(x); s=junto(x[f],a[f],b[f]*0,10); e=junto(x[f],a[f],b[f]); print(f'  {nm:<24}{s[0]:6.2f} | com epoca {e[0]:5.2f} (sorte {e[1]:.0f}%) | {int(f.sum())} reels')
p=G['pulo'][ok]; f=np.isfinite(p)
for c0,c1 in((0,28),(28,34),(34,45),(45,100)):
    z=f&(p>=c0)&(p<c1)
    if z.any(): print(f'  pulo de {c0} a {c1}%: {int(z.sum())} reels, alcance mediano {np.median(a[z]):.0f}, chegaram a 800: {100*(a[z]>=800).mean():.0f}%')
for c in(28,30,34,38):
    h=f&(p<c); l=f&(p>=c); u=(a>=800).astype(float); o=u[h].mean()-u[l].mean(); k=0
    for _ in range(4000):
        z=np.arange(m)
        for q in range(4): i=np.where(b==q)[0]; z[i]=g.permutation(i)
        k+=u[z][h].mean()-u[z][l].mean()>=o-1e-9
    print(f'  pulo abaixo de {c}%: {100*u[h].mean():.0f}% chegaram a 800 ({int(h.sum())} reels); acima: {100*u[l].mean():.0f}% ({int(l.sum())}); sorte daria em {100*k/4000:.1f}%')
