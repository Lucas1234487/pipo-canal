import io,contextlib,re,json,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/ml/run/curva2.py').read())
from scipy.stats import spearmanr,mannwhitneyu
ok5=(sec>=5)&(pos<.93); O=[]; r=np.random.default_rng(0)
for j,n in enumerate(nm):
    v=(lag(j,0)+lag(j,1))[:,None]/2; bb,ss=ajusta(v,ok5); q=[ajusta(v,ok5&(np.random.default_rng(s).random(len(S))<.5)[vid])[0][0] for s in range(12)]; O.append((bb[0]/ss[0],n,bb[0],ss[0],np.mean(np.sign(q)==np.sign(bb[0]))))
O.sort(); print('(1) so do 5o segundo em diante. perda media %.1f%%/s'%np.average(np.clip(Y,-15,40)[ok5],weights=W_[ok5])); [print(f'  {n:36s} {b:+.2f} (erro {s:.2f}, z {z:+.1f}) mesma direcao em {q*100:.0f}% das metades') for z,n,b,s,q in O if abs(z)>1.2]
# permutacao: embaralha a coluna dentro de cada video (deslocamento circular) para saber quantos |z| acima de 2 sairiam por acaso
cnt=[]
for t in range(12):
    X0=X.copy()
    for i in range(len(S)): m=np.where(vid==i)[0]; X[m]=np.roll(X0[m],r.integers(3,max(4,len(m)-3)),axis=0)
    zs=[]
    for j in range(len(nm)): b,s_=ajusta((lag(j,0)+lag(j,1))[:,None]/2,ok5); zs.append(b[0]/s_[0])
    cnt.append((np.sum(np.abs(zs)>2),np.max(np.abs(zs)))); X[:]=X0
print('  embaralhando: |z|>2 em media',np.mean([c[0] for c in cnt]).round(1),'de',len(nm),'; maior |z| tipico',np.median([c[1] for c in cnt]).round(1))
# 2 pergunta aberta x afirmacao que ja entrega
def cur(i,a,b): k=S[i][0]; d=S[i][3]; c=np.array([p[1] for p in J[k]['curva']]); x=np.arange(1,101)/100*d; return np.interp(b,x,c)/np.interp(a,x,c)
R510=np.array([cur(i,5,10) for i in range(len(S))]); R510d=R510; ttl=[re.sub(r'[^\w\s?!.,:\'"-]','',s[4]['titulo']).strip() for s in S]; tx=[[w for w in json.loads(str(np.load(f'/tmp/ml/seg/{s[0]}.npz')['w']))] for s in S]
ab=np.array([bool(re.search(r"\?\s*(parte \d|part \d)?\s*$",t.lower()) or re.search(r"\be se\b|there's a catch|quase\b",t.lower())) for t in ttl]); a4=[' '.join(w[0] for w in q if w[1]<5) for q in tx]; f5=np.array(['?' in a for a in a4]); f5fim=np.array([a.strip().endswith('?') for a in a4])
def cmp(n,m): 
    if m.sum()<5: print(f'  {n}: poucos ({m.sum()})'); return
    p=mannwhitneyu(R510[m],R510[~m]).pvalue; pv=np.array([s[4]['total']['averageViewPercentage'] for s in S]); print(f'  {n:58s} sim {np.median(R510[m])*100:.0f}% (n {m.sum()}) x nao {np.median(R510[~m])*100:.0f}%  p {p:.3f}')
print('(2) quem fica do 5o ao 10o segundo'); cmp('titulo deixa a pergunta aberta',ab); cmp('faz pergunta falada antes de 5 s',f5); lng=np.array([s[3] for s in S]); cmp('video de ate 26 s',lng<=26); ing=np.array([bool(re.search(r"\b(the|your|isn't|it's|don't|her|she|these|a|of)\b",t.lower())) and not re.search(r'[ãõçáéíóú]',t.lower()) for t in ttl]); cmp('titulo em ingles',ing)
m59=lambda f,a=5,b=10:np.array([f([w for w in q if a-1<=w[1]<b]) for q in tx],float); has=lambda p:(lambda L:sum(bool(re.search(p,w[0].lower())) for w in L))
for n,p in RX.items(): v=m59(has(p)); cmp(f'tem "{n}" entre 4 e 10 s',v>0)
v=m59(lambda L:len(L)); print('  palavras entre 4 e 10 s x fica',round(spearmanr(v,R510)[0],2),'| pergunta entre 4 e 10 s'); cmp('faz pergunta entre 4 e 10 s',m59(lambda L:sum('?' in w[0] for w in L))>0)
gm=np.array([X[(vid==i)&(sec>=4)&(sec<10)].mean(0) for i in range(len(S))]); 
print('(3) 20 titulos em ordem (fica 5-10 s)'); o=np.argsort(-R510); [print(f'   {R510[i]*100:.0f}% {"ABERTA" if ab[i] else "      "} {ttl[i][:58]:58s} | {a4[i][:90]}') for i in list(o[:16])+list(o[-16:])]
