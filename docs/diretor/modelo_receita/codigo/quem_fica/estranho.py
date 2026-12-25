# ideias que ninguem mede: novidade, combinacao rara, frase que diz o que a imagem ainda nao mostrou, gramatica da frase, palavras
from formula import *; from conceitos import emb; from collections import Counter; from sklearn.cluster import KMeans
v,y,s,c,f,w=carrega(); te=s=='test'; tr=~te; r=np.random.default_rng(4); me=r.random(len(v))<.5; M={'A':tr&me,'B':tr&~me,'prova':te}; e=y!=1
def linha(n,x,h=None):
    h=np.isfinite(x) if h is None else h&np.isfinite(x); u=[AUC(y[k&e&h]==2,x[k&e&h]) if (k&e&h).sum()>30 else np.nan for k in M.values()]; bom=len({np.sign(a-.5) for a in u})==1 and min(abs(a-.5) for a in u[1:])>.035; print(f'  {u[0]:.3f} {u[1]:.3f} {u[2]:.3f}  n {int((h&e).sum()):4d} {n}{"   <<<" if bom else ""}'); return u
print('NOVIDADE (0,5 = nao diz nada; acima segura; metade A | metade B | prova)')
N=lambda x:x/np.linalg.norm(x,axis=1,keepdims=True); c0=N(c[:,0]); cm=N(c.mean(1)); fim=N(c[:,4:].mean(1)); I=np.where(tr)[0]; Q={}
def dens(a,b,k=15):
    S=a@b[I].T; S[I,np.arange(len(I))]=-9; return np.sort(S,1)[:,-k:].mean(1)
Q['parecido com os outros (1o quadro)']=dens(c0,c0); Q['parecido com os outros (video todo)']=dens(cm,cm); Q['fim do trecho e incomum']=-dens(fim,fim); Q['comeco comum e continuacao incomum']=dens(c0,c0)-dens(fim,fim)
km=KMeans(40,n_init=3,random_state=0).fit(cm[I]); d=km.transform(cm); g=d.argmin(1); m=d.min(1); mu=np.array([m[I][g[I]==q].mean() for q in range(40)]); Q['diferente dentro do proprio grupo']=m/mu[g]; d2=np.sort(d,1); Q['mistura de dois mundos']=-(d2[:,1]-d2[:,0])
z=np.load('/tmp/ml/clip/conceitos.npz'); P=c.mean(1)@z['e'].astype(np.float32).T; P=(P-P[I].mean(0))/P[I].std(0); top=P>1.; pa=top[I].mean(0)+.002; co=(top[I].astype(float).T@top[I])/len(I)+.0005; pm=np.log(co/np.outer(pa,pa)); np.fill_diagonal(pm,0); Q['combinacao rara de elementos']=np.array([-pm[np.ix_(k,k)].sum()/max(1,len(k)*(len(k)-1)) if len(k)>1 else np.nan for k in (np.where(t)[0] for t in top)]); Q['quantos elementos fortes']=top.sum(1).astype(float)
for n,x in Q.items(): linha(n,x)
D={}
from texto_vale import feat
for q in(0,1):
    for l in open(f'/tmp/ml/snap/ocr{q}.jsonl'):
        try: a,b=json.loads(l)
        except Exception: continue
        if b: D[a]=feat(b)[1]
T=np.array([D.get(a,'') for a in v],object); h=np.array([len(re.sub(r'\W','',t))>=8 for t in T]); i=np.where(h)[0]; print('\nFRASE x IMAGEM, so quem tem frase:',len(i)); X=np.zeros((len(v),512),np.float32); X[i]=emb([T[j][:200] for j in i]); S=np.einsum('nd,nkd->nk',X,c)
linha('frase combina com o 1o quadro',S[:,0],h); linha('frase combina com o que vem depois',S[:,3:].mean(1),h); linha('imagem vai chegando na frase (depois - comeco)',S[:,3:].mean(1)-S[:,0],h); linha('frase promete o que nao se ve (nunca combina)',-S.max(1),h); 
wd=[re.findall(r"[a-zà-ÿ']+",t.lower()) for t in T]; G={'palavras':np.array([len(q) for q in wd],float),'palavras por linha curta':np.array([np.mean([len(a) for a in q]) if q else np.nan for q in wd]),'MAIUSCULAS':np.array([sum(a.isupper() for a in t)/max(1,sum(a.isalpha() for a in t)) for t in T]),'reticencias':np.array([float('..' in t or '…' in t) for t in T]),'exclamacao':np.array([float('!' in t) for t in T])}
print('\nJEITO DE ESCREVER'); [linha(n,x,h) for n,x in G.items()]
W={'familia e relacao (mae, avo, marido, amigo, chefe, crianca)':r'\b(mom|mum|dad|mother|father|grand\w*|wife|husband|girlfriend|boyfriend|gf|bf|friend\w*|boss|teacher|kid\w*|son|daughter|brother|sister|baby|family|parents?|mae|pai|avo|vovo|marido|esposa|amig\w+|filh\w+|irma\w*|novia|hermana)\b','negacao (nunca, nao, ninguem)':r"\b(never|not|no|nobody|don'?t|can'?t|won'?t|didn'?t|isn'?t|nunca|nao|não|ningu\w+)\b",'tempo (quando, depois, ate)':r'\b(when|after|before|until|then|while|now|quando|depois|antes|agora|cuando)\b','contraste (mas, em vez, vs)':r'\b(but|instead|vs|than|or|mas|ou|pero)\b','superlativo (o mais, o pior)':r'\b(most|best|worst|biggest|\w+est|mais|melhor|pior|mejor)\b','pessoa que fala com voce':r"\b(you|your|u|ur|you're|voce|você|seu|sua|tu)\b",'eu / meu':r"\b(i|i'm|my|me|we|our|eu|meu|minha|mi)\b",'ele / ela':r'\b(he|she|his|her|him|they|ele|ela)\b','dinheiro ou numero':r'(\$|\d)','ordem (espere, olhe, veja)':r'\b(wait|watch|look|see|stop|try|espera|olha|veja|mira)\b'}
print('\nASSUNTO DA FRASE (tem x nao tem)'); 
for n,q in W.items(): k=np.array([bool(re.search(q,t.lower())) for t in T]); print(f'   segura {(y[k&h]==2).mean()*100:3.0f}% solta {(y[k&h]==0).mean()*100:3.0f}% | sem isso {(y[~k&h]==2).mean()*100:3.0f}/{(y[~k&h]==0).mean()*100:3.0f}',end=''); linha(n,k.astype(float),h)
C=Counter(a for j in i for a in set(wd[j])); L=[]
for a,n in C.items():
    if n<22 or len(a)<2: continue
    k=np.array([a in q for q in wd]); o=lambda m:((k&h&m&(y==2)).sum()+1)/((k&h&m&(y==0)).sum()+1); L.append((o(M['A']),o(M['B']|M['prova']),n,a))
print('\nPALAVRAS que se repetem nas duas metades (quantas vezes mais aparece em quem segura)'); L=[q for q in L if (q[0]-1.3)*(q[1]-1.3)>0]; L.sort(key=lambda q:-min(q[0],q[1])); print('  +',', '.join(f'{a} {min(p,q):.1f}x (n{n})' for p,q,n,a in L[:22])); L.sort(key=lambda q:max(q[0],q[1])); print('  -',', '.join(f'{a} {max(p,q):.1f}x (n{n})' for p,q,n,a in L[:12])); print('  media geral com frase:',round(((y==2)&h).sum()/((y==0)&h).sum(),2),'x')
