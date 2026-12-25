import io,contextlib,sys,re
with contextlib.redirect_stdout(io.StringIO()): from nossos_soma import *
sys.path.insert(0,'/home/claude/pipo-canal/kit'); import padrao as P_K
from scipy.stats import rankdata,spearmanr; import pickle; C=pickle.load(open('/tmp/ml/cache4.pkl','rb')); assert [str(k) for k in C['K']]==[str(k) for k in K]; ig,vw,yt,dia,du,en=[np.asarray(C[k],float) for k in('ig','vw','yt','dia','du','en')]
tp=[P_K.tipos(t) if len(re.sub(r'\W','',t))>=6 else ['-'] for t in Tn]; from collections import Counter; print(Counter(a for t in tp for a in (t or ['nenhum'])))
kg,ky=np.isfinite(ig),np.isfinite(yt); g=lambda m,x,k:f'{np.median(x[m&k]):.0f} (n {(m&k).sum()})' if (m&k).sum()>2 else f'- (n {(m&k).sum()})'
tem_=lambda a:np.array([a in t for t in tp]); sit=np.array([any(a in('POV','situação','fala de alguém','todo mundo, toda vez, ninguém','tentando e não conseguindo') for a in t) for t in tp]); sem=np.array([t==['-'] for t in tp]); ou=~sit&~sem
print('grupo | pulo IG | views IG | fica YT'); [print(f'  {n_:34s} {g(m,ig,kg)} | {g(m,vw,kg)} | {g(m,yt,ky)}') for n_,m in(('situacao, fala, tentativa',sit),('outra frase',ou),('sem frase',sem),('  so situacao/POV',tem_('situação')|tem_('POV')),('  so fala entre aspas',tem_('fala de alguém')),('  todo mundo/ninguem',tem_('todo mundo, toda vez, ninguém')),('pergunta ?',np.array(['?' in t for t in Tn])),('fala logo',en==0),('fala depois ou nunca',en>0),('fala logo + situacao',(en==0)&sit))]
print('frases nossas com situacao:'); [print('  ',K[i],'|',Tn[i][:90],'| pulo',ig[i],'views',vw[i],'yt',yt[i]) for i in np.where(sit)[0][:40]]
