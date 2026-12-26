"""Bandeiras dos videos longos do YouTube (YouNiverse) para o padroes.py. QUAL=longo: views contra os vizinhos do canal. QUAL=longo_ins: inscritos por view na semana do video contra o costume do canal"""
import os,re,gzip,hashlib,collections,time
import numpy as np
CASA=os.path.join(os.environ.get('PIPO_ML') or os.path.join(os.path.expanduser('~'),'pipo_ml'),'longo'); cam=lambda *p:os.path.join(CASA,*p)
MAIS={'numero no comeco':r'^\W*\d','lista (top 10, 5 coisas)':r"\b(top\s*\d+|\d+\s+(things|ways|reasons|facts|tips|best|worst|most|signs|people|times|secrets|mistakes|rules|foods|places|weird|strange|creepy|crazy|amazing|insane))\b",'por que (why)':r'\bwhy\b','como fazer (how to)':r'\bhow to\b','o que (what)':r'\bwhat\b','quem (who)':r'\bwho\b','e se (what if)':r'\bwhat if\b','a verdade, segredo':r'\b(truth|secret|secrets|hidden|exposed|revealed|real reason|nobody|no one)\b','misterio, medo':r'\b(mystery|mysterious|creepy|scary|haunted|horror|terrifying|disturbing|unsolved|ghost)\b','o mais (superlativo)':r'\b(most|best|worst|biggest|largest|smallest|fastest|strongest|deadliest|rarest|weirdest|oldest|greatest)\b','contra (vs)':r'\b(vs|versus)\b','desafio':r'\b(challenge|prank|dare|last to)\b','eu tentei, eu fiz':r'\b(i tried|i made|i built|i bought|i spent|i survived|i ate|trying)\b','eu, meu':r"\b(i|my|me|i'm|we|our)\b",'voce':r'\b(you|your|yours)\b','historia de alguem':r'\b(he|she|they|man|woman|boy|girl|guy|people|kid|family|mom|dad)\b','historia, antigo':r'\b(history|ancient|war|world war|king|queen|empire|century|medieval|roman|egypt)\b','ciencia, espaco':r'\b(science|space|earth|planet|universe|sun|moon|physics|brain|human body|animals?|ocean|dinosaurs?)\b','dinheiro':r'\$|\b(money|rich|million|billion|dollars?|cost|price|expensive|cheap)\b','reacao':r'\breact(ion|s|ing)?\b','trailer, musica':r'\b(official|trailer|lyrics?|remix|music video|audio|cover|ft)\b','ao vivo':r'\b(live|stream)\b','parte, episodio':r'\b(part|ep|episode|season|chapter|day)\s*\.?\s*#?\d+|#\d+','noticia, novo':r'\b(news|new|update|breaking|today|latest)\b','tutorial, dica':r'\b(tutorial|tips?|guide|learn|diy|recipe|easy|review)\b','animacao, desenho':r'\b(animat(ed|ion)|cartoon|anime)\b'}
def _numeros(x):
    try: return float(x)
    except ValueError: return np.nan
def le():
    f=cam('longo.npz'); g=cam('titulos.pkl'); import pickle
    if os.path.exists(f) and os.path.exists(g): Z=np.load(f,allow_pickle=False); return {k:Z[k] for k in Z.files},pickle.load(open(g,'rb'))
    L=[l.rstrip('\n').split('\t') for l in gzip.open(cam('videos.tsv.gz'),'rt',encoding='utf-8')]; L=[z for z in L if len(z)==11 and z[1]>='2013-01-01']; L.sort(key=lambda z:(z[0],z[1])); D=dict(canal=np.array([z[0] for z in L]),data=np.array([z[1] for z in L],dtype='datetime64[D]'),dur=np.array([_numeros(z[3]) for z in L]),views=np.array([_numeros(z[4]) for z in L]),like=np.array([_numeros(z[5]) for z in L]),dis=np.array([_numeros(z[6]) for z in L]),cat=np.array([z[7] for z in L]),ntag=np.array([z[8].count(',')+1 if z[8] else 0 for z in L]),desc=np.array([_numeros(z[9]) for z in L]),coleta=np.array([z[10] for z in L],dtype='datetime64[D]')); T=[z[2] for z in L]; np.savez(f,**D); pickle.dump(T,open(g,'wb'),4); return D,T
def razao(D,viz=12,minimo=8):
    """views contra a mediana dos vizinhos no tempo (12 antes e 12 depois), descontando a idade; so videos com 60 dias ou mais na coleta"""
    c=np.unique(D['canal'],return_inverse=True)[1]; id_=(D['coleta']-D['data']).astype(int); ok=(id_>=60)&(D['views']>=0)&(D['dur']>=61); q=np.where(ok)[0]; cc=c[q]; ini=np.r_[0,np.where(np.diff(cc))[0]+1,len(q)]; v=np.log(D['views'][q]+10); m=np.full(len(q),np.nan)
    for a,z in zip(ini[:-1],ini[1:]):
        n=z-a
        if n<30: continue
        x=v[a:z]
        for i in range(n): j=np.r_[np.arange(max(0,i-viz),i),np.arange(i+1,min(n,i+viz+1))]; m[a+i]=np.median(x[j]) if len(j)>=minimo else np.nan
    r=np.exp(v-m); k=np.isfinite(r)&(np.exp(m)>=200); return q[k],r[k],np.unique(cc[k],return_inverse=True)[1]
def inscritos(D,q,c):
    """semana do video: inscritos novos por mil views do canal, contra a mediana das outras semanas do canal. So semanas com um unico video novo"""
    S=collections.defaultdict(list); vis=set(np.unique(D['canal'][q]).tolist())
    for l in gzip.open(cam('semanas.tsv.gz'),'rt'):
        z=l.rstrip('\n').split('\t')
        if z[0] in vis: S[z[0]].append((z[1],float(z[2]),float(z[3])))
    y=np.full(len(q),np.nan); ca=D['canal'][q]; dt=D['data'][q].astype(int); ini=np.r_[0,np.where(ca[1:]!=ca[:-1])[0]+1,len(q)]
    for a,z in zip(ini[:-1],ini[1:]):
        s=S.get(str(ca[a]))
        if not s or len(s)<20: continue
        s=sorted(s); t=np.array([x[0] for x in s],dtype='datetime64[D]').astype(int); V=np.array([x[1] for x in s]); I=np.array([x[2] for x in s]); d=dt[a:z]
        dv,di=np.diff(V),np.diff(I); passo=np.diff(t); bom=(passo<=8)&(dv>=0)&(I[:-1]>=500); J=np.arange(len(dv)-1); g2=bom[:-1]&bom[1:]
        if g2.sum()<20: continue
        v2,i2=np.maximum(dv[:-1]+dv[1:],1.),di[:-1]+di[1:]; base=np.array([np.quantile(v2[max(0,j-13):j+14][g2[max(0,j-13):j+14]],.25) if g2[max(0,j-13):j+14].sum()>=8 else np.nan for j in J]); al=np.array([np.median((i2/v2)[max(0,j-13):j+14][g2[max(0,j-13):j+14]]) if g2[max(0,j-13):j+14].sum()>=8 else np.nan for j in J])      # o que o catalogo antigo rende em 2 semanas, na mesma epoca
        k=np.searchsorted(t,d,'right')-1; n14=np.searchsorted(d,d+7,'right')-np.searchsorted(d,d-7,'left'); ro=np.full(z-a,np.nan)
        for i in range(z-a):
            j=k[i]
            if 0<=j<len(J) and g2[j] and np.isfinite(base[j]) and n14[i]<=2 and v2[j]>=1000:
                ve=v2[j]-base[j]
                if ve>=.3*v2[j]: ro[i]=(i2[j]-al[j]*base[j])/ve      # inscritos por view so da parte nova
        f=np.isfinite(ro)
        if f.sum()<8: continue
        md=np.median(ro[f])
        if md>1e-5: y[a:z][f]=np.clip(ro[f]/md,0,6)
    return y
def bandeiras(D,T,q,c):
    import sys; from estouro_feat import _texto_lote,PAD
    F,N,G=[],[],[]
    def poe(g,n,x): x=np.asarray(x,bool); s=x.mean(); (F.append(x),N.append(n),G.append(g)) if .002<s<.8 else None
    t=[T[i] for i in q]; tl=[x.lower() for x in t]
    for n,p in MAIS.items(): p=re.compile(p,re.I); poe('titulo',n,[bool(p.search(x)) for x in tl])
    np_=np.array([len(re.findall(r'\w+',x)) for x in t]); nc=np.array([len(x) for x in t]); [poe('titulo',n,(np_>=a)&(np_<=b)) for a,b,n in((1,3,'1 a 3 palavras'),(4,6,'4 a 6 palavras'),(7,9,'7 a 9 palavras'),(10,13,'10 a 13 palavras'),(14,99,'14 ou mais palavras'))]
    med=lambda x:np.array([np.median(x[a:b]) for a,b in zip(ini[:-1],ini[1:])])[c]; ini=np.r_[0,np.where(np.diff(c))[0]+1,len(c)]; dif=np_-med(np_.astype(float)); poe('titulo','titulo bem mais longo que o costume',dif>=3); poe('titulo','titulo bem mais curto que o costume',dif<=-3); up=np.array([sum(ch.isupper() for ch in x)/max(1,sum(ch.isalpha() for ch in x)) for x in t]); poe('titulo','titulo todo em MAIUSCULAS',up>.8); poe('titulo','uma palavra em MAIUSCULAS',[bool(re.search(r'\b[A-Z]{4,}\b',x)) and u<.6 for x,u in zip(t,up)]); poe('titulo','interrogacao',['?' in x for x in t]); poe('titulo','exclamacao',['!' in x for x in t]); poe('titulo','reticencias',['...' in x or '…' in x for x in t]); poe('titulo','parenteses ou colchetes',[bool(re.search(r'[\(\[]',x)) for x in t]); poe('titulo','barra ou traco (serie | canal)',[bool(re.search(r'\s[\|\-–—:]\s|\|',x)) for x in t]); poe('titulo','dois pontos',[':' in x for x in t]); poe('titulo','emoji',[bool(re.search('[\U0001F300-\U0001FAFF\u2600-\u27BF]',x)) for x in t]); poe('titulo','hashtag',['#' in x for x in t]); poe('titulo','aspas',[bool(re.search('["“”]',x)) for x in t]); poe('titulo','numero',[bool(re.search(r'\d',x)) for x in t])
    X=np.vstack([_texto_lote([(x,'') for x in t[k:k+20000]])[0] for k in range(0,len(t),20000)]); [poe('texto',n,X[:,j]>0) for j,n in enumerate(PAD) if n not in('eu, meu','voce','numero')]
    du=D['dur'][q]; md=med(du); [poe('dur',n,(du>a)&(du<=b)) for a,b,n in((60,120,'1 a 2 min'),(120,180,'2 a 3 min'),(180,300,'3 a 5 min'),(300,480,'5 a 8 min'),(480,600,'8 a 10 min'),(600,720,'10 a 12 min'),(720,900,'12 a 15 min'),(900,1200,'15 a 20 min'),(1200,1800,'20 a 30 min'),(1800,3600,'30 a 60 min'),(3600,1e9,'mais de 1 hora'))]; [poe('dur',n,k) for n,k in(('bem mais longo que o costume (1,6x)',du>1.6*md),('mais longo que o costume (1,2 a 1,6x)',(du>1.2*md)&(du<=1.6*md)),('mais curto que o costume',(du<.8*md)&(du>=.6*md)),('bem mais curto que o costume',du<.6*md))]
    dw=(D['data'][q].astype(int)+3)%7; [poe('tempo',n,dw==j) for j,n in enumerate(('segunda','terca','quarta','quinta','sexta','sabado','domingo'))]; dt=D['data'][q].astype(int); g=np.r_[999,np.diff(dt)]; g[ini[:-1]]=999; [poe('tempo',n,k) for n,k in(('no mesmo dia de outro video',g==0),('1 a 2 dias depois do anterior',(g>=1)&(g<=2)),('3 a 5 dias depois',(g>=3)&(g<=5)),('6 a 8 dias depois',(g>=6)&(g<=8)),('9 a 20 dias depois',(g>8)&(g<=20)),('mais de 20 dias sem postar',(g>20)&(g<900)))]
    nt=D['ntag'][q]; ds=D['desc'][q]; poe('capricho','sem etiquetas',nt==0); poe('capricho','muitas etiquetas (15 ou mais)',nt>=15); poe('capricho','descricao curta (ate 100 letras)',ds<=100); poe('capricho','descricao longa (mais de 1000)',ds>1000); ct=D['cat'][q]; [poe('categoria','categoria '+str(x),ct==x) for x in np.unique(ct)]
    # memoria do canal pelo titulo: palavras em comum com o melhor dos 10 anteriores e com o anterior
    return np.array(F),N,G
def carrega(qual):
    D,T=le(); q,r,c=razao(D); print(time.strftime('%H:%M:%S'),'videos longos',len(q),'canais',c.max()+1,'3x',round(float((r>=3).mean()),3),'10x',round(float((r>=10).mean()),4),flush=True)
    if qual=='longo_ins': y=inscritos(D,q,c); k=np.isfinite(y); print('com inscritos medidos',k.sum(),flush=True); q,r,y=q[k],r[k],y[k]; c=np.unique(c[k],return_inverse=True)[1]; n=np.bincount(c)[c]>=8; q,y=q[n],y[n]; c=np.unique(c[n],return_inverse=True)[1]; v=y.astype(np.float32)
    else: v=((r>=3)*1.+2*(r>=10)).astype(np.float32)
    f=cam(f'band_{qual}_{len(q)}.npz')
    if os.path.exists(f): Z=np.load(f); F=np.unpackbits(Z['F'],axis=1)[:,:len(q)].astype(bool); N,G=[str(x) for x in Z['N']],[str(x) for x in Z['G']]
    else: F,N,G=bandeiras(D,T,q,c); np.savez(f,F=np.packbits(F,axis=1),N=np.array(N),G=np.array(G))
    u=D['canal'][q][np.r_[0,np.where(np.diff(c))[0]+1]]; fd=np.array([int(hashlib.md5(str(x).encode()).hexdigest()[8:16],16)%5 for x in u])[c]; k=fd<4; return F[:,k],N,G,np.unique(c[k],return_inverse=True)[1],fd[k],v[k],np.ones(k.sum(),bool),150,q[k]
