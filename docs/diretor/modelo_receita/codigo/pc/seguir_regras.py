"""Receitas para ganhar inscrito (ou envio, ou salvo): combinacoes de caracteristicas que fazem o video render mais seguidor por view que o resto do proprio canal.
Usa todos os videos escolhidos do Kuaishou. Acha nas partes 0 a 2, confere na 3. Uso: ALVO=seguir python seguir_regras.py [processos]"""
import sys
import seguir_base as SB
from seguir_base import *
import estouro_busca as EB
from estouro_dados import ALVO
def tudo_k(nproc=1):
    f='flags3.npz'
    if temk(f): Z=np.load(k(f)); return Z['F'],[str(x) for x in Z['N']],[str(x) for x in Z['G']]
    B=Kuai(); C,S=pickle.load(open(k('leg.pkl'),'rb')); J=[list(zip(C[a:a+20000],S[a:a+20000])) for a in range(0,B.N,20000)]; O=paralelo(_lote_zh,J,nproc) if '_lote_zh' in globals() else paralelo(SB._lote_zh,J,nproc); X=np.vstack([o[0] for o in O])>0; Y=np.vstack([o[1] for o in O]).astype(np.float32); del O; F,N,G=[],[],[]
    def poe(g,n,x): x=np.asarray(x,bool); s=x.mean(); (F.append(x),N.append(n),G.append(g)) if .0015<s<.7 else None
    [poe('texto',n,X[:,j]) for j,n in enumerate(list(PZ)+['CAPA '+a for a in TZ])]
    for j,n in enumerate(NZ):
        y=Y[:,j]; u=np.unique(y[:20000])
        if len(u)<=2: poe('estilo',n,y>u.min())
        else: lo,hi=np.quantile(y,[.15,.85]); poe('estilo',n+' ALTO',y>hi); poe('estilo',n+' BAIXO',y<lo)
    ns=Y[:,NZ.index('letras na capa')]; [poe('estilo',n,(ns>=a)&(ns<=b)) for a,b,n in((1,6,'capa com 1 a 6 letras'),(7,14,'capa com 7 a 14 letras'),(15,30,'capa com 15 a 30 letras'),(31,80,'capa com mais de 30 letras'))]
    d=B.F[:,0]; [poe('dur',n,(d>a)&(d<=b)) for a,b,n in((0,7,'ate 7 s'),(7,15,'7 a 15 s'),(15,30,'15 a 30 s'),(30,60,'30 a 60 s'),(60,120,'1 a 2 min'),(120,300,'2 a 5 min'),(300,9999,'mais de 5 min'))]; poe('dur','foto',d<=0); ld=np.log(np.clip(d,1,900)); md=np.array([np.median(ld[a:b]) for a,b in zip(B.ini[:-1],B.ini[1:])])[B.can]; [poe('dur',n,q) for n,q in(('bem mais longo que o costume (1,6x)',ld-md>.47),('mais longo que o costume (1,2 a 1,6x)',(ld-md>.18)&(ld-md<=.47)),('mais curto que o costume',ld-md<-.35))]
    w,h=B.F[:,1],np.maximum(B.F[:,2],1); [poe('forma',n,q) for n,q in(('deitado',w/h>=1.05),('quase quadrado',(w/h>=.7)&(w/h<1.05)))]; [poe('forma','envio '+n,B.F[:,4]==j) for j,n in enumerate(UT)]; [poe('forma',f'som tipo {a}',B.F[:,3]==a) for a in(9,4,8,7)]
    Z=np.load(k('cat.npz')); K_=Z['K']; nm=json.load(open(k('cat_nomes.json'),encoding='utf-8')); [poe('assunto','tema '+str(nm.get(f'0_{a}')),K_[:,0]==a) for a,b in collections.Counter(K_[:,0].tolist()).most_common(45)]; [poe('assunto','subtema '+str(nm.get(f'1_{a}')),K_[:,1]==a) for a,b in collections.Counter(K_[:,1].tolist()).most_common(110) if a>=0]
    E=np.load(k('E96.npy')); vz=np.load(k('vazio.npy')); x,g,r=B.taxa(ALVOS[ALVO]); y=np.log((x+r*1000)/(B.pl+1000)/r); M=np.full((B.N,5),np.nan,np.float32)
    for a,b in zip(B.ini[:-1],B.ini[1:]):
        e=E[a:b].astype(np.float32); s=e@e.T; v=~vz[a:b]; s[~v]=-9; s[:,~v]=-9; np.fill_diagonal(s,-9); n=b-a; yv=y[a:b]; mi=(yv.sum()-yv)/max(n-1,1); yy=yv[None]-mi[:,None]      # cada video contra a media dos OUTROS: com a media de todos, quem rendeu bem empurrava os irmaos para baixo e a conta colava ao contrario
        w_=np.where(s>-5,np.exp((s-.55)/.1),0); o=np.argsort(-s,1)[:,:3]; to=np.argsort(-yv)[:4]; sm=np.where(s>-5,s,np.nan); me=np.nanmean(sm,1); b3=np.array([np.nanmean(sm[q,[t for t in to if t!=q][:3]]) if v[q] else np.nan for q in range(n)]); c1=K_[a:b,1]; ig=(c1[:,None]==c1[None])&~np.eye(n,dtype=bool); M[a:b]=np.column_stack([(w_*yy).sum(1)/(w_.sum(1)+1),np.take_along_axis(yy,o,1).mean(1),b3-me,me,(ig*yy).sum(1)/(ig.sum(1)+1.5)])
    for j,n in enumerate(('repete o que ja rendeu (previsao)','os 3 mais parecidos renderam','parecido com os 3 melhores do canal','parecido com o canal','subtema que ja rendeu no canal')): q=M[:,j]; ok=np.isfinite(q); lo,hi=np.quantile(q[ok],[.15,.85]); poe('memo',n+' ALTO',ok&(q>hi)); poe('memo',n+' BAIXO',ok&(q<lo))
    F=np.array(F); np.savez(k(f),F=F,N=np.array(N),G=np.array(G)); diz(len(N),'bandeiras em',B.N,'videos'); return F,N,G
def corre(nproc=1,nmin=350,cmin=150,feixe=80,fundo=5,teto=25,nicho=None):
    F,N,G=tudo_k(nproc); B=Kuai(); fd=B.fold[B.can]; x,g,r=B.taxa(ALVOS[ALVO]); mu=B.pl*r; bom=(mu>=3); rz=np.minimum(x/np.maximum(mu,1e-9),8); c=B.can; m=(np.bincount(c[bom],rz[bom],minlength=B.nc)/np.maximum(np.bincount(c[bom],minlength=B.nc),1))[c]; y=np.where(m>0,rz/np.maximum(m,1e-9),1).astype(np.float32); R_=np.random.default_rng(0); q=np.where(bom)[0]; o=q[np.lexsort((R_.random(len(q)),c[q]))]; ini=np.r_[0,np.where(np.diff(c[o]))[0]+1]; pos=np.arange(len(o))-ini[np.cumsum(np.r_[0,np.diff(c[o])!=0])]; cabe=np.zeros(B.N,bool); cabe[o[pos<teto]]=True
    if nicho is not None: cabe&=nicho
    ach,pro=(fd<3)&cabe,(fd==3)&cabe; diz(ALVO,len(N),'bandeiras',ach.sum(),'para achar',pro.sum(),'para conferir'); S=F[:,ach].astype(np.float32); ya,ca=y[ach],c[ach]; y2=ya*ya
    def nota(s,s2,n): md=s/np.maximum(n,1); return md-1.6*np.sqrt(np.maximum(s2/np.maximum(n,1)-md**2,.05)/np.maximum(n,1))
    def mede(kk,z): s=kk&z; n_=np.bincount(c[s],minlength=B.nc); sy=np.bincount(c[s],y[s],minlength=B.nc); md=float(y[s].mean()) if s.any() else 0; return dict(vezes=md,erro=float(np.sqrt(((sy-md*n_)**2).sum())/max(s.sum(),1)),videos=int(s.sum()),canais=int((n_>0).sum()),dobro=float((y[s]>=2).mean()) if s.any() else 0)
    n1=S.sum(1); s1=sorted([(float(v),(i,)) for i,v in enumerate(nota(S@ya,S@y2,n1)) if n1[i]>=nmin],reverse=True); T=list(s1[:60]); B_=s1[:feixe]; vistos=set(); diz('sozinhas',[(N[i[0]],round(v,2)) for v,i in s1[:8]])
    for prof in range(2,fundo+1):
        novo=[]
        for v,idx in B_:
            kk=np.logical_and.reduce(S[list(idx)]>0); Q_=S[:,kk]; n=Q_.sum(1); w=nota(Q_@ya[kk],Q_@y2[kk],n)
            for j in np.where((n>=nmin)&(w>v*1.03))[0]:
                t=tuple(sorted(idx+(int(j),)))
                if j not in idx and t not in vistos: vistos.add(t); novo.append((float(w[j]),t))
        novo.sort(reverse=True); B_=[]; us=collections.Counter()
        for w,t in novo:
            if any(us[i]>feixe//4 for i in t) or len(np.unique(ca[np.logical_and.reduce(S[list(t)]>0)]))<cmin: continue
            us.update(t); B_.append((w,t))
            if len(B_)>=feixe: break
        T+=B_; diz('com',prof,'condicoes: melhor',round(B_[0][0],2) if B_ else '-',[N[i] for i in B_[0][1]] if B_ else '')
        if not B_: break
    T.sort(reverse=True); sai,jac=[],[]
    for w,t in T:
        kk=np.logical_and.reduce(F[list(t)])
        if any((kk&q_).sum()/max((kk|q_).sum(),1)>.55 for q_ in jac): continue
        jac.append(kk); sai.append(dict(receita=[f'{N[i]} [{G[i]}]' for i in t],achar=mede(kk,ach),conferir=mede(kk,pro)))
        if len(sai)>=70: break
    r=[z for z in sai if z['conferir']['videos']>=60]; diz('na conferencia, mediana',round(float(np.median([z['conferir']['vezes'] for z in r])),2),'vezes, em',len(r)); return sai,[(N[i],G[i],mede(F[i],ach|pro)) for i in range(len(N))]
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 1; passo_numeros(); passo_escolha(); passo_legendas(); passo_comum(n); s,u=corre(n); EB.grava('regras',dict(receitas=s,sozinhas=[(a,b,c) for a,b,c in sorted(u,key=lambda z:-z[2]['vezes'])]))
    for x in s[:45]: a,b=x['achar'],x['conferir']; print(' + '.join(x['receita']),f"|| {a['vezes']:.2f}+-{a['erro']:.2f} ({a['videos']} videos, {a['canais']} canais) || CONFERE {b['vezes']:.2f}+-{b['erro']:.2f} ({b['videos']})")
    print('\nSOZINHAS'); L=sorted(u,key=lambda z:-z[2]['vezes']); print(' | '.join(f"{a}: {m['vezes']:.2f}+-{m['erro']:.2f} ({m['videos']})" for a,b,m in L[:45] if m['videos']>=300)); print('...'); print(' | '.join(f"{a}: {m['vezes']:.2f}+-{m['erro']:.2f} ({m['videos']})" for a,b,m in L[-40:] if m['videos']>=300))
