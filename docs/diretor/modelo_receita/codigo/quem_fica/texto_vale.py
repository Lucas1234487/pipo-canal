# o texto escrito no comeco segura gente? quanto, que tamanho, em que lugar e dizendo o que
import sys,json,re,warnings,os; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from snapdados import *; from emb import embute; from sklearn.linear_model import Ridge; from sklearn.metrics import roc_auc_score as AUC; from scipy.stats import spearmanr; from sklearn.model_selection import cross_val_predict,KFold; import lightgbm as lgb
v,y,s,c,f,w=carrega(); ix={a:i for i,a in enumerate(v)}; D={}
for q in(0,1):
    for l in open(f'/tmp/ml/snap/ocr{q}.jsonl'):
        try: a,b=json.loads(l)
        except Exception: continue
        if a in ix and b: D[a]=b
def limpa(L): return [t for t in L if re.search(r'[A-Za-zÀ-ÿ]{3}',t[0]) and not re.search(r'snapchat|tiktok|capcut|^@',t[0].lower())]
def feat(b):
    a=limpa(b[0]) if b else []; e=limpa(b[1]) if len(b)>1 else []; T=' '.join(t[0] for t in a); n=len(re.sub(r'\W','',T)); al=[t[5]-t[3] for t in a]; g=max(al,default=0); y0=min((t[3] for t in a),default=.5); y1=max((t[5] for t in a),default=.5); T2=' '.join(t[0] for t in e); low=T.lower(); k=lambda r:float(bool(re.search(r,low)))
    fica=float(n>=6 and len(set(re.sub(r'\W','',T).lower())&set(re.sub(r'\W','',T2).lower()))>=.7*len(set(re.sub(r'\W','',T).lower())) and abs(len(T)-len(T2))<=.35*len(T)+4)
    return [float(n>=6),n,len(a),g,sum((t[4]-t[2])*(t[5]-t[3]) for t in a),(y0+y1)/2 if a else .5,fica,k(r'\?'),k(r'\d'),k(r'^ *(when|pov|quando|if|cuando)'),k(r'\b(you|your|voc|tu|seu|sua)'),k(r'(wait|watch|end|until|espera)'),k(r'^ *(how|why|what|who|which|guess|como|por ?que|qual)'),k(r'\b(me|my|i|minha|meu|eu)\b')],T
N=['tem texto','letras','linhas','altura da maior letra','area','altura na tela','texto fica 3 s','pergunta','numero','comeca com quando/POV','fala com voce','espere/veja ate o fim','como/por que/adivinhe','eu/meu']
if __name__=='__main__':
    A=list(D); F=[feat(D[a]) for a in A]; X=np.array([a for a,_ in F],float); T=[t for _,t in F]; yy=y[[ix[a] for a in A]]; te=s[[ix[a] for a in A]]=='test'; print('videos com texto lido',len(A),'treino',(~te).sum(),'teste',te.sum()); h=X[:,0]>0
    for nome,k in(('treino',~te),('teste',te)): print(nome,'com texto: segura',round((yy[k&h]==2).mean()*100),'% solta',round((yy[k&h]==0).mean()*100),'% (n',(k&h).sum(),') | sem texto: segura',round((yy[k&~h]==2).mean()*100),'% solta',round((yy[k&~h]==0).mean()*100),'% (n',(k&~h).sum(),')')
    e=yy!=1; print('tem texto entre os que seguram / neutros / soltam:',[round(h[yy==q].mean()*100) for q in(2,1,0)]); 
    for j,n in enumerate(N): k=h if j else np.ones(len(h),bool); print(f'   {n:28s} treino {AUC(yy[k&e&~te]==2,X[k&e&~te,j]):.3f} teste {AUC(yy[k&e&te]==2,X[k&e&te,j]):.3f}')
    for n,(lo,hi) in {'1-15 letras':(6,16),'16-30':(16,31),'31-60':(31,61),'61-100':(61,101),'100+':(101,9999)}.items(): k=(X[:,1]>=lo)&(X[:,1]<hi); print(f'   {n:12s} n {k.sum():4d} segura {(yy[k]==2).mean()*100:.0f}% solta {(yy[k]==0).mean()*100:.0f}%')
    for n,(lo,hi) in {'topo':(0,.33),'meio':(.33,.6),'embaixo':(.6,1)}.items(): k=h&(X[:,5]>=lo)&(X[:,5]<hi); print(f'   posicao {n:8s} n {k.sum():4d} segura {(yy[k]==2).mean()*100:.0f}% solta {(yy[k]==0).mean()*100:.0f}%')
    k=np.where(h)[0]; M=embute([T[i] for i in k]); p=cross_val_predict(Ridge(3),M,yy[k].astype(float),cv=KFold(5,shuffle=True,random_state=0)); q=yy[k]; print('so pelo que esta ESCRITO: correlacao',round(spearmanr(p,q)[0],3),'acerta',round(AUC(q[q!=1]==2,p[q!=1]),3),'n',len(k))
    cat={'situacao (quando/POV)':X[:,9]>0,'promessa (espere/veja)':X[:,11]>0,'como/por que/adivinhe':X[:,12]>0,'pergunta':X[:,7]>0,'fala com voce':X[:,10]>0,'eu/meu':X[:,13]>0}
    for n,k in cat.items(): print(f'   {n:26s} n {k.sum():4d} segura {(yy[k]==2).mean()*100 if k.sum() else 0:.0f}% solta {(yy[k]==0).mean()*100 if k.sum() else 0:.0f}%')
    r=np.random.default_rng(0); i=k_=np.where(h&(yy==2)&(X[:,1]>15))[0]; print('\nEXEMPLOS que seguram:'); [print('   -',T[j][:110]) for j in r.choice(i,min(26,len(i)),replace=False)]; i=np.where(h&(yy==0)&(X[:,1]>15))[0]; print('EXEMPLOS que soltam:'); [print('   -',T[j][:110]) for j in r.choice(i,min(14,len(i)),replace=False)]
    if os.path.exists('/tmp/ml/snap/ocr9.jsonl'):
        O=[json.loads(l) for l in open('/tmp/ml/snap/ocr9.jsonl')]; Z=[(a,*feat(b)) for a,b in O if b]; print('\nNOSSOS:',len(Z),'com texto no comeco',round(np.mean([z[1][0] for z in Z])*100),'% | letras (mediana)',np.median([z[1][1] for z in Z if z[1][0]]),'| texto fica 3 s',round(np.mean([z[1][6] for z in Z])*100),'% (base que segura:',round(X[(yy==2),6].mean()*100),'%)'); [print('   ',z[0],'|',z[2][:90]) for z in Z[::7]]
