"""Expressoes: quais palavras, duplas e trios de palavras (na tela, na legenda, nas hashtags) aparecem mais nos videos que passaram do costume do proprio canal.
Desconta os padroes ja guardados. Acha nas partes 0 a 2, confere na 3, com controle de achado falso (BH). Uso: ALVO=estouro python expressoes.py   |   ALVO=yt (titulos do YouTube)"""
import os,re,sys,json,collections,pickle
import padroes as P
import numpy as np
from scipy.sparse import csr_matrix
PALAVRA=re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)?|\d+|[\U0001F300-\U0001FAFF\u2600-\u27BF]|[?!]+|\.\.\.")
def pedacos(t,pre,mx=70,n=3):
    w=[('0' if x.isdigit() else x.lower().replace('’',"'")) for x in PALAVRA.findall(t)][:mx]; o=set()
    for k in range(1,n+1): o.update(pre+' '.join(w[i:i+k]) for i in range(len(w)-k+1))
    if w: o.add(pre+'^ '+w[0]); o.add(pre+'^ '+' '.join(w[:2])) if len(w)>1 else None; o.add(pre+w[-1]+' $')
    return o
def textos():
    if P.QUAL=='yt':
        import pandas as pd; d=pickle.load(open(os.environ.get('YT','/tmp/ml/base.pkl'),'rb')).sort_values(['channel_id','publishedAt']).reset_index(drop=True); return [[('TIT ',re.sub(r'#\S+',' ',str(t)),3),('# ',' '.join(re.findall(r'#(\w+)',str(t))),1)] for t in d.title]
    from estouro_dados import cam,GEN,LK; D,ST,HT=pickle.load(open(cam('txt.pkl'),'rb')); return D,ST,HT,GEN,LK
def matriz(lin,c,mn=120,mc=50):
    T=textos(); voc={}; I,J=[],[]; tot=collections.Counter()
    def gera(i):
        if P.QUAL=='yt': return set().union(*[pedacos(t,p,n=n) for p,t,n in T[i]])
        D,ST,HT,GEN,LK=T; o=pedacos(ST[i].replace('\xa0',' '),'TELA '); o|=pedacos(re.sub(r'#\S+',' ',LK.sub(' ',D[i])),'LEG ',30,2); o|={'# '+h for h in HT[i] if not GEN.match(h)}; return o
    O=[gera(i) for i in lin]; [tot.update(o) for o in O]; bom={w for w,n in tot.items() if n>=mn}; voc={w:j for j,w in enumerate(sorted(bom))}
    for r,o in enumerate(O): j=[voc[w] for w in o if w in voc]; J+=j; I+=[r]*len(j)
    M=csr_matrix((np.ones(len(I),np.float32),(I,J)),shape=(len(O),len(voc))); del O; cc=csr_matrix((np.ones(len(c),np.float32),(c,np.arange(len(c)))),shape=(c.max()+1,len(c))); n=np.asarray((cc@M>0).sum(0)).ravel(); k=n>=mc; w=np.array(sorted(bom)); return M[:,k].tocsc(),w[k]
def corre(saida,json_padroes=None):
    s=P.Serie('conteudo' if P.QUAL!='yt' else None); s.S=None
    if json_padroes and os.path.exists(json_padroes):
        ix={f'{n} [{g}]':i for i,(n,g) in enumerate(zip(s.N,s.G))}
        for r in json.load(open(json_padroes,encoding='utf-8'))['guardados']:
            if all(x in ix for x in r['receita']): s.M.append(np.logical_and.reduce(s.F[[ix[x] for x in r['receita']]]))
        s.beta=s.ajusta(s.a)[0] if s.M else s.beta
    print('padroes descontados',len(s.M),flush=True); M,W=matriz(s.lin,s.c,*((120,50) if P.QUAL!='yt' else (150,20))); print(M.shape,'expressoes',flush=True); e=s.esp(); L=[]
    def nota(z): v,x=(s.v*z),(e*z); o,f=np.asarray(M.T@v),np.asarray(M.T@x); q=np.asarray(M.T@((s.v**2)*z)); r=o/np.maximum(f,1e-6); return r,np.sqrt(np.maximum(q,1))/np.maximum(f,1e-6),f
    r,er,f=nota(s.a); cand=np.where((f>=4)&(np.abs(np.log(np.maximum(r,1e-3)))>np.log(1.25))&(np.abs(r-1)>2.2*er))[0]; print(len(cand),'candidatas',flush=True)
    for j in cand:
        k=np.zeros(len(s.v),bool); k[M.indices[M.indptr[j]:M.indptr[j+1]]]=True; a=s.mede(k,s.a,e)
        if abs(a['z'])<2.6 or a['canais']<40*(P.QUAL!='yt')+15: continue
        b=s.mede(k,s.p,e); L.append(dict(expressao=str(W[j]),achou=a,conferiu=b,k=np.where(k)[0]))
    L.sort(key=lambda x:-abs(x['achou']['z'])); fica=[]      # tira as que sao quase o mesmo conjunto de videos
    for x in L:
        if any(len(np.intersect1d(x['k'],y['k'],True))/min(len(x['k']),len(y['k']))>.6 for y in fica): continue
        fica.append(x)
    from scipy.stats import norm
    p=np.array([norm.sf(x['conferiu']['z']*np.sign(x['achou']['z'])) if x['conferiu']['videos']>=20 else 1. for x in fica]); o=np.argsort(p); m=len(p); ok=np.zeros(m,bool); u=np.where(p[o]<=.10*np.arange(1,m+1)/m)[0]; ok[o[:u.max()+1]]=True if len(u) else False
    for x,q,z in zip(fica,ok,p): x['passou']=bool(q); x['p']=float(z); x.pop('k')
    print(m,'diferentes,',ok.sum(),'passaram (ate 10% de achado falso)'); json.dump(fica,open(saida,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    for x in sorted([x for x in fica if x['passou']],key=lambda x:-x['conferiu']['z']): a,b=x['achou'],x['conferiu']; print(f"{x['expressao']:45s} {a['vezes']:.2f}+-{a['erro']:.2f} ({a['videos']}/{a['canais']}c) -> {b['vezes']:.2f}+-{b['erro']:.2f} ({b['videos']})")
    print('mesma direcao na conferencia:',round(float(np.mean([(x['conferiu']['vezes']-1)*(x['achou']['vezes']-1)>0 for x in fica])),2))
if __name__=='__main__':
    import estouro_busca as EB; pj=os.path.join(EB.RES,f'padroes_{P.QUAL}_conteudo.json'); corre(sys.argv[1] if len(sys.argv)>1 else os.path.join(EB.RES,f'expressoes_{P.QUAL}.json'),pj)
