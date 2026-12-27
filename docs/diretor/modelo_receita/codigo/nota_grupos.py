"""O que separa os shorts bons dos ruins pela nota de qualidade, comparando so com os da mesma epoca e lingua. Tambem mede o palpite do Gemini contra a nota.
Uso, na raiz: python3 docs/diretor/modelo_receita/codigo/nota_grupos.py"""
import sys,re,os,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from nota_qualidade import *
R=le(); n,m,L=notas(R); v=np.array([r['v'] for r in R]); g=v>=300; d=np.array([r['d'] for r in R]); en=np.array(['2026-12-07'<=str(r['q'])[:10]<='2026-12-17' for r in R]); ep=np.digitize(np.arange(len(R)),[len(R)//4,len(R)//2,3*len(R)//4]); rng=np.random.default_rng(0); bl=ep*2+en
r=sum(w*L[k] for k,w in PESO.items() if k not in('tamanho','segura'))        # so reacao: tira o tamanho do video de dentro da conta
tem=lambda p: np.array([bool(re.search(p,x['t'])) for x in R])
H=tem(r'virava ouro|Navio fant|radioativo|esquecem o nome|envelheceu 10|dialed|despachar|casa dela foi|pedra|cachorro puxou|11 days|álibis|nervous'); N=tem(r'Amigo sec|pickle|Hot Chr|Secret Santa|petals|cheating|torta|regifts|árvore sai|Papai|elf|Rojão|bola da|replies|GTA'); D=tem(r'dobro|aguenta|13º|print do pre|filha|carrinho n|multiplied|aluguel|caixinha|Ano que vem|feed comeu'); B=tem(r'Asteroide|ossinho|pombo|Dinossauro|olho fosse|vikings|Schr|cat.s tower|Extinto|Reindeer')
def efeito(z,y,cond=None):
    q=g if cond is None else g&cond; b=bl[q]; f0=lambda x: x-np.array([x[b==k].mean() for k in b]); yy=f0(y[q]); zz=z[q].astype(float); f=lambda x:(f0(x)*yy).sum()/max((f0(x)**2).sum(),1e-9); o=f(zz); c=0
    for _ in range(4000):
        p=zz.copy()
        for k in np.unique(b): i=np.where(b==k)[0]; p[i]=zz[rng.permutation(i)]
        c+=abs(f(p))>=abs(o)-1e-12
    return np.exp(o),100*c/4000,int(zz.sum())
print('vezes a nota dos outros da mesma epoca e lingua: nota completa | so reacao')
for nome,z,c in (('mais de 37 s',d>37,None),('29 a 37 s contra ate 28 s',d>=29,d<=37),('historia e lenda',H,None),('historia, so entre os de mais de 37 s',H,d>37),('bicho',B,None),('Natal e familia',N,None),('dinheiro',D,None)): a,b=efeito(z,np.log(n),c),efeito(z,r,c); print(f'  {nome:<38}{a[0]:.2f} (sorte {a[1]:.1f}%) | {b[0]:.2f} (sorte {b[1]:.1f}%) | {a[2]} videos')
def gem(pasta):
    p=f'fila/{pasta}/avaliacao_gemini.md'
    if not pasta or not os.path.exists(p): return np.nan
    s=re.sub(r'\(?\s*(?:de\s*)?0\s*(?:a|-|até)\s*10\s*\)?','',open(p).read().replace('*','').replace(',','.'),flags=re.I); x=[float(q) for q in re.findall(r'\bnota\b[^0-9\n]{0,25}(\d{1,2}(?:\.\d+)?)',s,re.I)][:5]; x=[a for a in x if 0<a<=10]; return np.mean(x) if len(x)>=4 else np.nan
G=np.array([gem(x['pasta']) for x in R]); q=g&np.isfinite(G)
def junto(x,y,b,k=4000):
    a,s=rankdata(x),rankdata(y); f0=lambda x: x-np.array([x[b==j].mean() for j in b]); a,s=f0(a),f0(s); c=(a*s).sum()/np.sqrt((a*a).sum()*(s*s).sum()); w=0
    for _ in range(k):
        z=s.copy()
        for j in np.unique(b): i=np.where(b==j)[0]; z[i]=s[rng.permutation(i)]
        w+=(a*z).sum()>=(a*s).sum()-1e-9
    return c,100*w/k
print('palpite do Gemini contra a nota:',int(q.sum()),'videos: %.2f (sorte %.1f%%); mesma epoca e lingua: %.2f (%.1f%%)'%(*junto(G[q],n[q],bl[q]*0),*junto(G[q],n[q],bl[q])),'| so reacao, mesma epoca e lingua: %.2f (%.1f%%)'%junto(G[q],r[q],bl[q]))
for z,nome in ((d<29,'ate 28 s'),((d>=29)&(d<=37),'29 a 37 s'),(d>37,'mais de 37 s')): print(f"  {nome:<14} nota {np.exp(np.log(n[g&z]).mean()):.0f} | {1000*sum(R[i]['inscrito'] for i in np.where(g&z)[0])/v[g&z].sum():.2f} inscritos e {1000*sum(R[i]['curtida'] for i in np.where(g&z)[0])/v[g&z].sum():.1f} curtidas por mil | views {v[g&z].mean():.0f} | {int((g&z).sum())} videos; ficaram abaixo de 300 views: {int((~g&z).sum())}")
