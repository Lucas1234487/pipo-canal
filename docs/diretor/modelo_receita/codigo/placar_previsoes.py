"""Placar de previsoes (livro Superforecasting, de Tetlock e Gardner): cada um diz a CHANCE antes, e a nota de Brier diz quem acerta.
Brier = media de (chance dita - o que aconteceu)^2, com 1 para aconteceu e 0 para nao. Chutar 50% em tudo da 0,25; quanto menor, melhor.
Uso, na raiz do repositorio:  python3 docs/diretor/modelo_receita/codigo/placar_previsoes.py passado   (o Gemini nos videos que ja sairam)
                              python3 docs/diretor/modelo_receita/codigo/placar_previsoes.py          (confere docs/diretor/testes/previsoes_2027-01.json quando houver resultado)"""
import sys,os,json,re,glob,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nota_qualidade import le,notas
def brier(p,y): return float(np.mean((np.asarray(p)-np.asarray(y))**2))
def gemini(pasta):
    f=f'fila/{pasta}/avaliacao_gemini.md'
    if not os.path.exists(f): return None
    s=open(f).read().replace('*','').replace(',','.'); s=re.sub(r'\(?\s*(?:de\s*)?0\s*(?:a|-|até)\s*10\s*\)?','',s,flags=re.I); n=[float(m) for m in re.findall(r'\bnota\b[^0-9\n]{0,25}(\d{1,2}(?:\.\d+)?)',s,re.I) if 0<float(m)<=10][:5]; return float(np.mean(n)) if len(n)>=3 else None
def curva(x,y,x0,l=1.):   # logistica com freio
    m,s=x.mean(),x.std()+1e-9; z=(x-m)/s; a=b=0.
    for _ in range(60):
        p=1/(1+np.exp(-(a+b*z))); g=np.array([(y-p).sum(),((y-p)*z).sum()-l*b]); w=p*(1-p); H=np.array([[w.sum()+1e-6,(w*z).sum()],[(w*z).sum(),(w*z*z).sum()+l]]); d=np.linalg.solve(H,g); a+=d[0]; b+=d[1]
    return 1/(1+np.exp(-(a+b*(x0-m)/s)))
if __name__=='__main__':
    R=le(); n,m,_=notas(R); v=np.array([r['v'] for r in R])
    if sys.argv[1:]==['passado']:
        G=[(gemini(r['pasta']),n[i],r) for i,r in enumerate(R) if r['pasta'] and v[i]>=300]; G=[g for g in G if g[0]]; x=np.array([g[0] for g in G]); q=np.array([g[1] for g in G]); y=(q>=np.median(q)).astype(float); N=len(y); k=np.arange(N); p=np.array([curva(x[k!=i],y[k!=i],x[i]) for i in k]); cru=x/10
        print(N,'shorts com nota do Gemini antes de sair. Evento: ficar na metade de cima da nota de qualidade'); print(f'chutar 50%: 0,250 | nota do Gemini lida como chance (8,5 = 85%): {brier(cru,y):.3f} | nota do Gemini calibrada: {brier(p,y):.3f}'); g=np.random.default_rng(0); print('chance de a calibrada ser melhor que 0,250 so por sorte:',round(100*np.mean([brier(np.array([curva(x[k!=i],z[k!=i],x[i]) for i in k]),z)<=brier(p,y) for z in (g.permutation(y) for _ in range(200))])),'%'); c=np.corrcoef(np.argsort(np.argsort(x)),np.argsort(np.argsort(q)))[0,1]; print('ordem: correlacao',round(c,2),'| nota media do Gemini',x.mean().round(2),'| quantos ele deu 8 ou mais:',int((x>=8).sum()))
    else:
        P=json.load(open('docs/diretor/testes/previsoes_2027-01.json')); T={r['pasta']:n[i] for i,r in enumerate(R) if v[i]>=300}; L={}
        for a in P['videos']:
            s=next((T[f] for f in a['pastas'] if f in T),None)
            if s is None: continue
            y=float(s>=100); [L.setdefault(q,[]).append((c,y)) for q,c in a['chance'].items() if c is not None]; print(a['pastas'][0],'nota',round(s),'| disseram',a['chance'])
        print('ainda sem resultado' if not L else '\n'.join(f'{q:<10} Brier {brier(*zip(*z)):.3f} em {len(z)} videos (50% em tudo = 0,250)' for q,z in sorted(L.items(),key=lambda t:brier(*zip(*t[1])))))
