import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from soma import *
import pandas as pd
O9={json.loads(l)[0]:json.loads(l)[1] for l in open('/tmp/ml/snap/ocr9.jsonl')}; K,cn,fn,wn=nossos(); An_,_=nomeadas(cn,fn,wn); En,_=exotico(cn,fn,wn); xe=lambda n:En[:,ne.index(n)]; xa=lambda n:An_[:,na.index(n)]
from texto_vale import limpa
def alto(b): return ' '.join(t[0] for t in limpa(b[0]) if t[3]<.45) if b else ''   # so manchete no alto; legenda embaixo nao conta
Tn=[alto(O9.get(k[0])) for k in K]; wn_=[re.findall(r"[a-zà-ÿ']+",t.lower()) for t in Tn]; tem=lambda q:np.array([bool(re.search(q,t.lower())) for t in Tn]); cN=N(cn[:,:]) if False else None
C0=N(cn.mean(1)); d_=np.sort(km.transform(C0),1); mix=-(d_[:,1]-d_[:,0]); Pn=cn.mean(1)@z['e'].astype(np.float32).T; Pb=c.mean(1)@z['e'].astype(np.float32).T; Pn=(Pn-Pb[I].mean(0))/Pb[I].std(0); tn=Pn>1.; rar=np.array([-pm[np.ix_(k,k)].sum()/max(1,len(k)*(len(k)-1)) if len(k)>1 else -9 for k in (np.where(t)[0] for t in tn)]); G2=lambda L:np.max([xa('tela: '+q) for q in L],0)
gn=G2(['pessoa falando para a camera','rosto de perto','grupo de pessoas','crianca','cena de filme ou TV','esporte','desenho animado 2D'])-G2(['paisagem','agua','objeto isolado','carro ou moto','natureza, inseto ou planta','estatua ou pintura antiga','comida','espaco e planetas']); Fn=np.array([len(re.sub(r'\W','',t))>=8 for t in Tn]); db=NOMES.index('db_0.2s')
BN={'frase desde o 1o quadro':Fn,'frase com 6+ palavras':Fn&(np.array([len(q) for q in wn_])>=6),'frase fala com voce':tem(W['pessoa que fala com voce']),'frase com quando/POV/se':tem(r'\b(when|pov|if|quando|se|cuando|si)\b'),'frase com familia/relacao':tem(W['familia e relacao (mae, avo, marido, amigo, chefe, crianca)']),'som alto ja em 0,2 s':fn[:,db]>corte(f[:,db],50),'som comeca forte e depois baixa':xe('vol: 1o segundo / resto')>corte(nz('vol: 1o segundo / resto'),50),'musica com batida marcada':xe('ataque: forca da batida')>corte(nz('ataque: forca da batida'),60),'mistura coisas que nao andam juntas':rar>corte(Q['combinacao rara de elementos'],60),'visual entre dois mundos':mix>corte(Q['mistura de dois mundos'],60),'movimento em rajada (para e anda)':xe('mov: Gini (concentrado?)')>corte(nz('mov: Gini (concentrado?)'),60),'gente/personagem em vez de lugar/objeto':gn>np.median(gl[tr0])}
n=list(BN); XN=np.stack([BN[k] for k in n],1).astype(float); lidn=np.array([k[0] in O9 for k in K]); o=pd.read_pickle('/tmp/ml/nossos.pkl'); o=o[(o.views>=60)&o.pasta.notna()].drop_duplicates('pasta').set_index('pasta'); u=pd.read_pickle('/tmp/ml/yt_fica2.pkl').dropna(subset=['pasta']); u=u[u.v>300].drop_duplicates('pasta').set_index('pasta'); rd=np.array([k[1] for k in K]); pa=[k[0] for k in K]; ig=np.array([o.pulo.get(p,np.nan) if r=='ig' else np.nan for p,r in zip(pa,rd)],float); yt=np.array([u.s.get(p,np.nan) if r=='yt' else np.nan for p,r in zip(pa,rd)],float); vw=np.array([o.views.get(p,np.nan) if r=='ig' else np.nan for p,r in zip(pa,rd)],float)
if __name__=='__main__':
    print('nossos com texto lido',lidn.sum(),'| ig com pulo',np.isfinite(ig).sum(),'| yt com fica',np.isfinite(yt).sum()); XB=np.stack([B[k] for k in n],1)
    print('\npadrao | base que SEGURA tem | nossos tem | IG: pula com x sem (p) | YT: fica com x sem (p)'); from scipy.stats import mannwhitneyu as MW
    for j,k in enumerate(n):
        h=XN[:,j]>0; L=[]; 
        for t in(ig,yt): a,b=t[h&np.isfinite(t)],t[~h&np.isfinite(t)]; L.append(f'{np.median(a) if len(a) else np.nan:4.0f} x {np.median(b) if len(b) else np.nan:4.0f} (n {len(a)}/{len(b)}, p {MW(a,b)[1] if min(len(a),len(b))>4 else np.nan:.2f})')
        print(f'  {k:38s} {XB[lid&(y==2),j].mean()*100:3.0f}% | {XN[lidn,j].mean()*100:3.0f}% | {L[0]} | {L[1]}')
    S_=XN.sum(1); PES=np.array([np.log(q) for q in(1.87,1.49,1.76,1.98,1.47,1.54,2.20,1.05,1.32,1.18,1.59,1.16)]); SP_=XN@PES
    for nm_,q in(('quantos padroes',S_),('conta com pesos da base',SP_)):
        for t,a in((-ig,'IG nao pular'),(np.log10(vw),'IG views'),(yt,'YT ficar')): k=np.isfinite(t)&lidn; r_=spearmanr(q[k],t[k]); print(f'{nm_} x {a}: {r_[0]:+.2f} p {r_[1]:.3f} n {k.sum()}')
    print('distribuicao: base que segura',np.percentile(XB[lid&(y==2)].sum(1),[25,50,75]),'| nossos',np.percentile(S_[lidn],[25,50,75]))
    for a,b in((0,3),(4,5),(6,12)): k=(S_>=a)&(S_<=b); print(f'  {a}-{b} padroes: IG pula {np.nanmedian(ig[k]):.0f}% views {np.nanmedian(vw[k]):.0f} (n {np.isfinite(ig[k]).sum()}) | YT fica {np.nanmedian(yt[k]):.0f}% (n {np.isfinite(yt[k]).sum()})')
    print('\nAGENDADOS'); 
    for i_,(p,r) in enumerate(zip(pa,rd)):
        if p>='2026-12-26' : print(f'  {p} {r} {int(S_[i_])} padroes: '+', '.join(k[:26] for j,k in enumerate(n) if XN[i_,j]))
