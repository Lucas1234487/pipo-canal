"""Caderno de padroes, em serie: acha o mais forte (partes 0 a 2), confere em canais que nao participaram (parte 3), guarda, desconta o efeito dele e procura o proximo.
O efeito e sempre contra o proprio canal, ja descontando os padroes guardados antes. A parte 4 continua trancada.
Uso: ALVO=estouro python padroes.py [--so conteudo]   |   ALVO=seguir python padroes.py   |   ALVO=viewsk python padroes.py (views no Kuaishou, para conferir em outra rede)   |   ALVO=total (inscritos que o video trouxe)   |   NICHO=1 so animacao, ciencia, historia e coisa estranha"""
import os,sys,json,argparse,collections,time
QUAL=os.environ.get('ALVO','estouro')
if QUAL in('viewsk','total'): os.environ['ALVO']='seguir'      # mesma base do Kuaishou, outra resposta. total = inscritos que o video trouxe (views x inscrito por view)
NICHO=['动画','科学','历史','异事','异象','小众新奇文化','心理猎奇','前沿科技'] if os.environ.get('NICHO') else []      # animacao, ciencia, historia, coisa estranha
if QUAL in('yt','longo','longo_ins'): os.environ['ALVO']='estouro'      # YTShorts-92K (CC0): 340 canais de Shorts, com medidas da imagem
import numpy as np
CONTROLE=('hora sen','hora cos','dia da semana sen','dia da semana cos')
def temas(E,vz,H,n=90,sem=0):
    """assuntos: junta os textos por sentido e da nome pelas hashtags e palavras mais tipicas"""
    r=np.random.default_rng(sem); ok=np.where(~vz)[0]; a=r.choice(ok,min(len(ok),90000),replace=False); X=np.asarray(E[a],np.float32); C=X[r.choice(len(X),n,replace=False)]
    for _ in range(25): g=(X@C.T).argmax(1); C=np.stack([X[g==k].mean(0) if (g==k).any() else X[r.integers(len(X))] for k in range(n)]); C/=np.linalg.norm(C,axis=1,keepdims=True)+1e-9
    g=np.full(len(E),-1,np.int32)
    for k in range(0,len(ok),100000): g[ok[k:k+100000]]=(np.asarray(E[ok[k:k+100000]],np.float32)@C.T).argmax(1)
    tot=collections.Counter(); por=[collections.Counter() for _ in range(n)]
    for i in ok: 
        for h in set(H[i]): tot[h]+=1; por[g[i]][h]+=1
    N=len(ok); nome=[]
    for k in range(n): t=(g==k).sum(); L=sorted(((c/t*np.log((c/t)/(tot[h]/N)),h) for h,c in por[k].items() if c>=20),reverse=True)[:4]; nome.append('assunto: '+', '.join(h for _,h in L) if L else f'assunto {k}')
    return g,nome
def carrega_yt():
    import pickle,hashlib,pandas as pd; from estouro_feat import _texto_lote,PAD
    d=pickle.load(open(os.environ.get('YT','/tmp/ml/base.pkl'),'rb')).sort_values(['channel_id','publishedAt']).reset_index(drop=True); v=d.views.values.astype(float); c,u=pd.factorize(d.channel_id); ini=np.r_[0,np.where(np.diff(c))[0]+1,len(d)]; m=np.full(len(d),np.nan)
    for a,z in zip(ini[:-1],ini[1:]):
        for i in range(z-a): j=np.r_[np.arange(max(0,i-15),i),np.arange(i+1,min(z-a,i+16))]; m[a+i]=np.median(v[a+j]) if len(j)>=10 else np.nan      # contra os 30 vizinhos no tempo
    r=v/np.maximum(m,1); ok=np.isfinite(r); F,N,G=[],[],[]
    def poe(g,n,x): x=np.asarray(x,bool)&ok; s=x[ok].mean(); (F.append(x),N.append(n),G.append(g)) if .003<s<.8 else None
    num=dict(title_word_count='palavras no titulo',speech_rate_wpm='fala rapida',title_sentiment='titulo positivo',mean_frame_diff='muda a imagem (media)',max_frame_diff='muda a imagem (pico)',mean_flow='movimento (media)',max_flow='movimento (pico)',mean_entropy='imagem cheia de detalhe',std_entropy='detalhe varia ao longo do video',mean_brightness='claro',color_variance='cores variadas',text_presence_ratio='texto na tela o tempo todo',person_presence_ratio='gente na tela o tempo todo',mean_person_count='muita gente na tela',thumb_largest_person_ratio='pessoa grande na capa',thumb_largest_face_ratio='rosto grande na capa',thumb_text_ratio='area de texto na capa',thumb_mean_brightness='capa clara',thumb_mean_saturation='capa saturada',thumb_visual_complexity='capa complexa',title_thumbnail_consistency='titulo combina com a capa')
    for n,q in num.items():
        x=d[n].astype(float).values; f=np.isfinite(x)&ok; lo,hi=np.quantile(x[f],[.15,.85]); poe('imagem',q+' ALTO',f&(x>hi)); poe('imagem',q+' BAIXO',f&((x<lo) if lo>x[f].min() else (x<=lo)))
        lm=pd.Series(np.where(f,x,np.nan)).groupby(c).transform('median').values; dm=x-lm; f2=np.isfinite(dm)&ok; lo,hi=np.quantile(dm[f2],[.12,.88]); poe('imagem contra o costume',q+' acima do costume',f2&(dm>hi)&(dm>0)); poe('imagem contra o costume',q+' abaixo do costume',f2&(dm<lo)&(dm<0))
    for n in d.columns:
        if n.startswith(('emotion_','hook_','title_has')) or n in('thumb_has_person','thumb_has_animal','thumb_has_food','thumb_has_text','thumb_has_objects_no_person','thumb_emotion_happy_ratio','thumb_emotion_sad_ratio','has_transcript','title_exclamation_count','title_question_count','title_number_count','title_hashtags_count','title_caps_count'): poe('gancho' if n.startswith('hook_') else 'emocao' if n.startswith('emotion_') else 'capa e titulo',n.replace('hook_','').replace('_',' '),d[n].astype(float).fillna(0).values>0)
    du=d.duration.values.astype(float); [poe('dur',n,(du>a)&(du<=b)) for a,b,n in((0,7,'ate 7 s'),(7,10,'8 a 10 s'),(10,15,'11 a 15 s'),(15,20,'16 a 20 s'),(20,30,'21 a 30 s'),(30,45,'31 a 45 s'),(45,60,'46 a 60 s'),(60,90,'61 a 90 s'),(90,180,'91 a 180 s'),(180,1e6,'mais de 3 min'))]; md=pd.Series(du).groupby(c).transform('median').values; [poe('dur',n,q) for n,q in(('bem mais longo que o costume (1,6x)',du>1.6*md),('mais longo que o costume (1,2 a 1,6x)',(du>1.2*md)&(du<=1.6*md)),('mais curto que o costume',(du<.8*md)&(du>=.62*md)),('bem mais curto que o costume',du<.62*md))]
    X,_,_=_texto_lote([(t or '','') for t in d.title.astype(str)]); [poe('titulo',n,X[:,j]>0) for j,n in enumerate(PAD)]
    fd=np.array([int(hashlib.md5(str(x).encode()).hexdigest(),16)%4 for x in u])[c]; k=np.where(ok)[0]; return np.array(F)[:,k],N,G,c[k],fd[k],((r>=3)*1.+2*(r>=10))[k].astype(np.float32),np.ones(len(k),bool),400,k
def carrega():
    if QUAL=='yt': return carrega_yt()
    if QUAL.startswith('longo'): import longo_dados as LD; return LD.carrega(QUAL)
    if QUAL=='estouro':
        import estouro_regras as ER; from estouro_dados import cam,pickle,Base,re,GEN; F,N,G,c,fd,y,y3,no=ER.bandeiras(); A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; q=R[np.where(A['fold'][R]<4)[0]]; f=cam('temas.npz')
        if not os.path.exists(f):
            D,ST,HT=pickle.load(open(cam('txt.pkl'),'rb')); W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); E=np.asarray(np.load(cam('E96.npy'),mmap_mode='r')[inv[pw[q]]],np.float32); vz=np.abs(E).sum(1)<1e-6; pal=re.compile(r'[^\W\d_]{4,}'); H=[[h for h in HT[i] if not GEN.match(h)]+[w.lower() for w in pal.findall(ST[i])[:12]] for i in q]; g,nm=temas(E,vz,H); np.savez(f,g=g,nm=np.array(nm))
        Z=np.load(f); g,nm=Z['g'],[str(x) for x in Z['nm']]; F=np.concatenate([F,np.stack([g==k for k in range(len(nm))])]); N=N+nm; G=G+['assunto']*len(nm); return F,N,G,c,fd,(y3+2*y).astype(np.float32),no,60,q
    import seguir_base as SB,seguir_regras as SR; F,N,G=SR.tudo_k(1); B=SB.Kuai(); c=B.can; fd=B.fold[c]
    if QUAL=='viewsk': md=np.array([np.median(B.pl[a:b]) for a,b in zip(B.ini[:-1],B.ini[1:])])[c]; z=B.pl/np.maximum(md,1); v=((z>=3)*1.+2*(z>=10)).astype(np.float32); ok=np.ones(B.N,bool)
    elif QUAL=='total': x,_,r=B.taxa(SB.ALVOS['seguir']); ok=B.pl*r>=3; m_=np.bincount(c,x*ok,minlength=B.nc)/np.maximum(np.bincount(c,ok,minlength=B.nc),1); v=np.minimum(x/np.maximum(m_[c],1e-9),20).astype(np.float32); ok&=m_[c]>=5
    else: x,_,r=B.taxa(SB.ALVOS[QUAL]); mu=B.pl*r; ok=mu>=3; v=np.minimum(x/np.maximum(mu,1e-9),8).astype(np.float32)
    if NICHO: K=np.load(SB.k('cat.npz'))['K'][:,1]; nm=json.load(open(SB.k('cat_nomes.json'),encoding='utf-8')); fr=np.bincount(c,np.isin(K,[int(q[2:]) for q,w in nm.items() if q.startswith('1_') and w in NICHO]),minlength=B.nc)/np.maximum(np.bincount(c,minlength=B.nc),1); ok=ok&(fr>=.4)[c]
    s=np.where(ok&(fd<4))[0]; u,ci=np.unique(c[s],return_inverse=True); return F[:,s],N,G,ci,fd[s],v[s],np.ones(len(s),bool),25,s
def arquivo_mais():
    from estouro_dados import cam; return cam(f"mais_{os.environ.get('MAIS','perguntas')}_{QUAL}_{os.environ.get('TETO','0')}.npz")
class Serie:
    def __init__(s,so=None,sem=0):
        F,N,G,c,fd,v,no,teto,lin=carrega(); teto=int(os.environ.get('TETO',teto)); r=np.random.default_rng(sem); o=np.lexsort((r.random(len(c)),c)); pos=np.arange(len(c))-np.r_[0,np.where(np.diff(c[o]))[0]+1][np.cumsum(np.r_[0,np.diff(c[o])!=0])]; k=np.zeros(len(c),bool); k[o[pos<teto]]=True; tot=np.bincount(c[k],v[k],minlength=c.max()+1); k&=tot[c]>0      # canal sem nenhum acerto nao ensina nada aqui
        g=[j for j in range(len(N)) if (so is None or (so=='conteudo' and G[j]!='memo')) and not N[j].startswith(CONTROLE)]; s.F=F[g][:,k]; s.N=[N[j] for j in g]; s.G=[G[j] for j in g]; _,s.c=np.unique(c[k],return_inverse=True); s.fd,s.v,s.no,s.lin=fd[k],v[k].astype(np.float64),no[k],lin[k]; s.nc=s.c.max()+1
        if os.environ.get('MAIS'):      # bandeiras a mais, ja na ordem das linhas escolhidas
            Z=np.load(arquivo_mais()); assert (Z['lin']==s.lin).all(); s.F=np.concatenate([s.F,Z['F']]); s.N+=[str(x) for x in Z['N']]; s.G+=['pergunta']*len(Z['N'])
        s.V=np.bincount(s.c,s.v,minlength=s.nc); s.a=s.fd<3; s.p=s.fd==3; s.M=[]; s.beta=np.zeros(0); s.S=s.F[:,s.a].astype(np.float32); s.fora=[]; print(time.strftime('%H:%M:%S'),QUAL,len(s.N),'bandeiras |',s.a.sum(),'videos para achar em',len(np.unique(s.c[s.a])),'canais |',s.p.sum(),'para conferir em',len(np.unique(s.c[s.p])),flush=True)
    def esp(s,b=None):
        b=s.beta if b is None else b; f=np.exp(sum((bk*m for bk,m in zip(b,s.M)),np.zeros(len(s.v)))); return s.V[s.c]*f/np.bincount(s.c,f,minlength=s.nc)[s.c]
    def ajusta(s,q):
        """efeito de cada padrao com todos juntos (dentro do canal), so nas linhas q, com erro por canal"""
        K=len(s.M); b=np.zeros(K); X=[m[q].astype(np.float64) for m in s.M]; c,v=s.c[q],s.v[q]; V=np.bincount(c,v,minlength=s.nc)
        for _ in range(25):
            f=np.exp(sum((bk*x for bk,x in zip(b,X)),np.zeros(len(v)))); e=V[c]*f/np.maximum(np.bincount(c,f,minlength=s.nc),1e-12)[c]; U=np.array([x@(v-e) for x in X]); P=[np.bincount(c,x*e,minlength=s.nc) for x in X]; iv=1/np.maximum(V,1e-9); H=np.array([[(X[i]*X[j])@e-(P[i]*P[j]*iv).sum() for j in range(K)] for i in range(K)])+1e-6*np.eye(K); d=np.linalg.solve(H,U); b+=np.clip(d,-1,1)
            if np.abs(d).max()<1e-5: break
        J=np.stack([np.bincount(c,x*(v-e),minlength=s.nc) for x in X]); Hi=np.linalg.inv(H); return b,np.sqrt(np.diag(Hi@(J@J.T)@Hi)),e
    def mede(s,k,z,e):   # 1 passo exato do modelo condicional: efeito de um candidato por cima dos guardados
        q=k&z; c=s.c[q]; n=int(q.sum())
        if n<5: return dict(vezes=1.,erro=9.,z=0.,videos=n,canais=0)
        ez=np.bincount(s.c[z],e[z],minlength=s.nc); b=0.; x=k[z].astype(np.float64); cz,vz,ee=s.c[z],s.v[z],e[z]
        for _ in range(20):
            f=ee*np.exp(b*x); w=ez[cz]*f/np.maximum(np.bincount(cz,f,minlength=s.nc),1e-12)[cz]; P=np.bincount(cz,x*w,minlength=s.nc); U=x@(vz-w); H=P.sum()-(P*P/np.maximum(ez,1e-9)).sum()+1e-6; d=np.clip(U/H,-1,1); b+=d
            if abs(d)<1e-5: break
        J=np.bincount(cz,x*(vz-w),minlength=s.nc); er=np.sqrt((J*J).sum())/H; return dict(vezes=float(np.exp(b)),erro=float(np.exp(b)*er),z=float(b/max(er,1e-9)),videos=n,canais=int(len(np.unique(c))))
    def procura(s,sinal=1,nmin=250,cmin=90,feixe=36,fundo=4,quantos=60,desde=1):
        """sinal 1: o que ajuda. sinal -1: o que derruba. desde: so guarda receita com pelo menos esse tanto de condicoes"""
        e=s.esp()[s.a]; v=s.v[s.a]; ca=s.c[s.a]; Q=np.column_stack([v,e,v*v,v*e,e*e,np.ones(len(v))]).astype(np.float32)
        def nota(T): o,x,vv,ve,ee,n=[T[...,j] for j in range(6)]; r=o/np.maximum(x,1e-6); er=np.sqrt(np.maximum(vv-2*r*ve+r*r*ee,1.)*1.6)/np.maximum(x,1e-6); return np.where((n>=nmin)&(x>=12),sinal*(r-1)-1.6*er,-9)
        s1=nota(s.S@Q); o=np.argsort(-s1); B=[(float(s1[i]),(int(i),)) for i in (o[:feixe] if desde<2 else o[:4*feixe])]; T=list(B) if desde<2 else []; vistos=set()
        for prof in range(2,fundo+1):
            novo=[]
            for w0,idx in B:
                if w0<-5: continue
                k=np.logical_and.reduce(s.S[list(idx)]>0); w=nota(s.S[:,k]@Q[k])
                for j in np.where(w>w0+.03+.03*abs(w0))[0]:
                    t=tuple(sorted(idx+(int(j),)))
                    if j not in idx and t not in vistos: vistos.add(t); novo.append((float(w[j]),t))
            novo.sort(reverse=True); B=[]; us=collections.Counter()
            for w,t in novo:
                if any(us[i]>feixe//4 for i in t): continue
                us.update(t); B.append((w,t))
                if len(B)>=feixe: break
            T+=B
            if not B: break
        T.sort(reverse=True); e=s.esp(); L=[]; jac=[]
        for w,t in T[:220]:
            k=np.logical_and.reduce(s.F[list(t)]); ka=k&s.a
            if len(np.unique(s.c[ka]))<cmin or any((k&m).sum()/max((k|m).sum(),1)>.5 for m in s.fora+jac): continue
            jac.append(k); m=s.mede(k,s.a,e); L.append((-9 if (m['vezes']-1)*sinal<=0 else .1*abs(m['z']) if fundo==1 else abs(m['vezes']-1)-1.6*m['erro'],t,m))
            if len(L)>=quantos: break
        return sorted(L,key=lambda x:-x[0])
    def simplifica(s,t,m,e,sinal):   # tira condicao que nao faz falta
        t=list(t); nota=lambda m:sinal*(m['vezes']-1)-1.3*m['erro']
        while len(t)>1:
            o=[(nota(x),i,x) for i in range(len(t)) for x in [s.mede(np.logical_and.reduce(s.F[[q for q in t if q!=t[i]]]),s.a,e)]]; b=max(o)
            if b[0]<nota(m)-.02: break
            t.pop(b[1]); m=b[2]
        return tuple(t),m
def corre(so=None,maximo=60,sai=None,zmin=2.33):
    """1o as caracteristicas sozinhas, da mais segura para a menos; depois as duplas que valem mais que a soma das partes; depois as de 3 e 4"""
    s=Serie(so); D=[]; rec=[]; gr=not NICHO and (QUAL in('seguir','viewsk','total','enviar','salvar','comentar') or len(s.v)>400000); cm=30 if QUAL=='yt' else 0
    def grava(): json.dump(dict(alvo=QUAL,so=so,guardados=D,nao_passaram=rec),open(sai+'.t','w',encoding='utf-8'),ensure_ascii=False,indent=1); os.replace(sai+'.t',sai)
    for etapa,(fundo,desde,nmin,cmin,ganho,lim) in enumerate(((1,1,4000 if gr else 900,300 if gr else 150,1.10,26),(2,2,1200 if gr else 400,200 if gr else 120,1.2,16),(4,2,350 if gr else 200,120 if gr else 80,1.3,14))):
        falhas={1:0,-1:0}; ini=len(D); s.fora=[] if etapa==0 else s.fora
        while len(D)<maximo and len(D)-ini<lim and any(falhas[q]<10 for q in(1,-1)):
            for sg in(1,-1):
                if falhas[sg]>=10 or len(D)-ini>=lim: continue
                L=s.procura(sg,nmin,cm or cmin,36 if etapa else 80,fundo,desde=desde); achou=False; e=s.esp()
                for w,t,m in L[:12]:
                    if m['z']*sg<(3. if etapa==0 else 3.5): continue
                    if etapa==0 and not(m['vezes']>=ganho or m['vezes']<=1/ganho): continue
                    if etapa: t,m=s.simplifica(t,m,e,sg)
                    k=np.logical_and.reduce(s.F[list(t)])
                    if any((k&q).sum()/max((k|q).sum(),1)>.5 for q in s.fora): continue
                    c=s.mede(k,s.p,e); g_=ganho if etapa==0 else 1+(ganho-1)*.7; ok=c['z']*sg>zmin and (c['vezes']>=g_ if sg>0 else c['vezes']<=1/g_) and c['videos']>=40; r=dict(etapa=etapa+1,receita=[f'{s.N[i]} [{s.G[i]}]' for i in t],sentido='ajuda' if sg>0 else 'derruba',achou=m,conferiu=c,nossa=s.mede(k&s.no,s.a|s.p,e)); print(time.strftime('%H:%M:%S'),etapa+1,'GUARDOU' if ok else 'nao passou','|',' + '.join(r['receita']),f"| {m['vezes']:.2f}+-{m['erro']:.2f} ({m['videos']}) -> {c['vezes']:.2f}+-{c['erro']:.2f} ({c['videos']}, z {c['z']:.1f})",flush=True)
                    if ok: s.M.append(k); s.beta=s.ajusta(s.a)[0]; D.append(r); falhas[sg]=0; achou=True; break
                    s.fora.append(k); rec.append(r); falhas[sg]+=1
                if not achou: falhas[sg]+=3 if L else 99
                if sai: grava()
    if D:
        b,er,_=s.ajusta(s.a); b2,er2,_=s.ajusta(s.p)
        for r,x,y,x2,y2 in zip(D,b,er,b2,er2): r['junto_com_os_outros']=dict(achou=[float(np.exp(x)),float(np.exp(x)*y)],conferiu=[float(np.exp(x2)),float(np.exp(x2)*y2)])
        if sai: grava()
    print('guardados',len(D),'recusados',len(rec),flush=True); return D,s
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--so',default=None); a.add_argument('--maximo',type=int,default=60); a.add_argument('--sai',default=None); a.add_argument('--processos',default=1); g=a.parse_args()
    import estouro_busca as EB; corre(g.so,g.maximo,g.sai or os.path.join(EB.RES,f'padroes_{QUAL}{"_"+g.so if g.so else ""}{"_"+os.environ["MAIS"] if os.environ.get("MAIS") else ""}{"_c"+os.environ["TETO"] if os.environ.get("TETO") else ""}{"_nicho" if NICHO else ""}.json'))
