"""Relacoes nao obvias na base publica do TikTok (CC BY-NC 4.0, so estudo). Regras fixadas em RELACOES_OCULTAS.md antes de rodar.
Partes 0-1 acham, partes 2-3 conferem, a parte 4 nunca e lida. Uso: python relacoes_ocultas.py"""
import os,json,math,pickle,time,warnings; warnings.filterwarnings('ignore')
import numpy as np
from estouro_base import cam,diz,tem,Base,GEN,passo_tabelas,passo_alvo,passo_textos

SAIDA=os.path.join(os.path.dirname(cam('x')),'..','relacoes_ocultas.md')
L05,L12,L15,L3=math.log(.5),math.log(1.2),math.log(1.5),math.log(3)
REL=[  # nome, de onde vem, o que e
 ('perdeu e mudou a duracao','teoria dos jogos (ganha-fica, perde-muda)','depois de um video fraco, mudar a duracao contra repetir'),
 ('perdeu e mudou o assunto','teoria dos jogos (ganha-fica, perde-muda)','depois de um video fraco, trocar todas as hashtags contra repetir alguma'),
 ('perdeu e trocou o tipo de som','teoria dos jogos (ganha-fica, perde-muda)','depois de um video fraco, trocar entre som proprio e de outro'),
 ('ganhou e manteve a duracao','teoria dos jogos (ganha-fica, perde-muda)','depois de um video bom, manter a duracao contra mudar'),
 ('muito mais longo que o anterior','psicologia (contraste)','dobro ou mais do video anterior'),
 ('muito mais curto que o anterior','psicologia (contraste)','metade ou menos do video anterior'),
 ('duracao em zigue-zague','psicologia (variedade)','sobe, desce, sobe nos ultimos 4 videos'),
 ('tres seguidos do mesmo tamanho','psicologia (cansaco)','este e os 2 anteriores com duracao quase igual'),
 ('canal que mistura duracoes','ecologia (diversidade)','duracoes dos ultimos 10 muito variadas'),
 ('canal que mistura assuntos','ecologia (diversidade)','ultimos 10 quase sem hashtag em comum'),
 ('instabilidade subindo','pontos de virada (Scheffer, Nature 2009)','a variacao dos ultimos 10 ficou 30% maior que a dos 10 antes'),
 ('memoria subindo','pontos de virada (Scheffer, Nature 2009)','um video passou a puxar mais o outro'),
 ('ritmo de relogio','fisica das rajadas (Goh e Barabasi, 2008)','intervalos entre posts muito regulares'),
 ('ritmo em rajadas','fisica das rajadas (Goh e Barabasi, 2008)','muitos posts juntos e depois sumico'),
 ('volta de um sumico','fisica das rajadas','primeiro post depois de uma pausa 3 vezes a de costume'),
 ('canal de cauda longa','resposta a choques (Crane e Sornette, PNAS 2008)','os videos do canal seguem ganhando view depois do 3o dia'),
 ('canal de pico','resposta a choques (Crane e Sornette, PNAS 2008)','os videos do canal ganham quase tudo no 1o dia'),
 ('um antigo reacendeu','resposta a choques','o ultimo video ja maduro cresceu 20% na 2a semana'),
 ('muito envio por curtida','epidemiologia (transmissao)','nos ultimos 5, quem curtiu tambem mandou mais'),
 ('seguidor novo, view parada','epidemiologia (suscetiveis)','o canal ganhou muito seguidor na semana e as views nao subiram'),
 ('texto bem maior que o anterior','psicologia (contraste)','legenda e tela com o dobro do texto'),
 ('texto bem menor que o anterior','psicologia (contraste)','legenda e tela com a metade do texto'),
 ('mesmo som do anterior','musica e memoria (repeticao)','repetiu o som do video anterior'),
 ('dois fracos seguidos','estatistica (maldicao da seca)','os 2 ultimos renderam menos da metade do costume'),
 ('PLACEBO numero do video par','controle','nao pode dar nada'),
 ('PLACEBO lua cheia','controle','nao pode dar nada'),
 ('PLACEBO cara ou coroa','controle','nao pode dar nada'),
]
NOMES=[r[0] for r in REL]; K=len(NOMES)
FUTURO=('muito mais longo que o anterior','muito mais curto que o anterior','texto bem maior que o anterior','texto bem menor que o anterior','mesmo som do anterior','tres seguidos do mesmo tamanho')
BASE_N=['nivel','nivel dos 5','parte com 3x','quantos vistos','melhor dos 20','variacao','videos desde o 3x','duracao','duracao contra o costume','posts em 7 dias','seguidores','seguidores 30 dias','hora sen','hora cos','numero do video','ultimo contra o nivel']

def curva(B,A):
    k=np.where(A['sel']&(A['fin']>=300)&(A['fold']<4))[0][::7]; P=np.asarray(B.P[k],np.float64)
    return np.clip(np.nanmedian(np.maximum(P,0)/np.maximum(A['fin'][k][:,None],1),0),.03,1.3)

def jac(a,b): return len(a&b)/len(a|b)
def ac1(x):
    x=x-x.mean(); s=(x*x).sum(); return (x[1:]*x[:-1]).sum()/s if s>1e-9 else 0.

def monta():
    f=cam('ocultas.npz')
    if tem('ocultas.npz'): Z=np.load(f); return {k:Z[k] for k in Z.files}
    passo_tabelas(); passo_alvo(); passo_textos(); B=Base(); A=np.load(cam('alvo.npz')); fm=curva(B,A)
    D,ST,HT=pickle.load(open(cam('txt.pkl'),'rb')); M=np.load(cam('mus.npz')); mus,dono=M['mus'],M['dono']; own=(dono==B.au)
    fin,b,fold,sel,f0=A['fin'],A['b'],A['fold'],A['sel'],A['f0']
    sg=B.ct.astype('datetime64[s]').astype(np.int64); du=B.du.astype(np.float64)
    rng=np.random.default_rng(7); cols={k:[] for k in('i','y','X','V','S','T','fV','fS','canal','fold')}
    usa=np.where(sel&(fold<4)&np.isfinite(fin)&np.isfinite(b))[0]; canais=np.unique(B.can[usa]); quero=np.zeros(B.N,bool); quero[usa]=True
    for nc,c in enumerate(canais):
        if nc%500==0: diz('canal',nc,'de',len(canais))
        a,z=B.ini[c],B.ini[c+1]; n=z-a; dia=B.dia[a:z]; P=np.maximum(np.asarray(B.P[a:z]),0).astype(np.float64); S=np.maximum(np.asarray(B.S[a:z]),0).astype(np.float64); Lk=np.maximum(np.asarray(B.L[a:z]),0).astype(np.float64)
        h=[frozenset(x for x in HT[i] if x and not GEN.match(x)) for i in range(a,z)]; tl=np.array([len(D[i] or '')+len(ST[i] or '') for i in range(a,z)]); d=du[a:z]; m=mus[a:z]; t=sg[a:z]/3600.; G=B.G[c]
        for i in range(n):
            g=a+i
            if not quero[g] or i<10: continue
            ini=max(0,i-60); J=np.arange(ini,i); age=dia[i]-dia[J]; J=J[age>=1]
            if len(J)<10: continue
            ag=np.minimum(dia[i]-dia[J]-1,14); v=P[J,ag]; J,ag,v=J[v>0],ag[v>0],v[v>0]
            if len(J)<10: continue
            est=v/fm[ag]; nivel=np.median(est[-20:]); perf=np.log(est/max(nivel,1.)); p=J[-1]; pp=perf[-1]
            u20=perf[-20:]; tr=np.where(perf[-50:]>=L3)[0]; desde=len(perf[-50:])-1-tr[-1] if len(tr) else 60
            d20=d[max(0,i-20):i]; d20=d20[d20>0]; md=np.median(d20) if len(d20) else np.nan; hr=(t[i]%24)*2*np.pi/24
            p7=int((dia[max(0,i-80):i]>=dia[i]-7).sum()); g0=G[min(max(dia[i]-1,0),305)]; g30=G[min(max(dia[i]-31,0),305)]; g7=G[min(max(dia[i]-8,0),305)]
            X=[math.log(nivel+1),float(np.median(perf[-5:])),float((perf[-50:]>=L3).mean()),len(perf),float(u20.max()),float(u20.std()),desde,math.log(max(d[i],1)),math.log(max(d[i],1)/max(md,1)) if md==md else np.nan,p7,math.log(g0+1) if g0==g0 else np.nan,math.log((g0+50)/(g30+50)) if g0==g0 and g30==g30 else np.nan,math.sin(hr),math.cos(hr),i,float(pp)]
            V=np.zeros(K,bool); Sb=np.zeros(K,bool); T=np.full(K,np.nan); fV=np.zeros(K,bool); fS=np.zeros(K,bool)
            def poe(nome,flag,sub=True):
                k=NOMES.index(nome); Sb[k]=bool(sub); V[k]=bool(sub) and bool(flag)
            def nivel_(nome,val):
                T[NOMES.index(nome)]=val
            ruim,bom=pp<L05,pp>=L15
            if d[i]>0 and d[p]>0:
                q=d[i]/d[p]; poe('perdeu e mudou a duracao',not .8<=q<=1.25,ruim); poe('ganhou e manteve a duracao',.8<=q<=1.25,bom)
            if h[i] and h[p]: poe('perdeu e mudou o assunto',not h[i]&h[p],ruim)
            poe('perdeu e trocou o tipo de som',own[g]!=own[a+p],ruim)
            def anterior(j,V,Sb):      # j = i-1 (de verdade) ou i+1 (controle: um video que ainda nao existia)
                def poe2(nome,flag,sub=True):
                    k=NOMES.index(nome); Sb[k]=bool(sub); V[k]=bool(sub) and bool(flag)
                if not 0<=j<n: return
                if d[i]>0 and d[j]>0: poe2('muito mais longo que o anterior',d[i]>=2*d[j]); poe2('muito mais curto que o anterior',d[i]<=.5*d[j])
                poe2('texto bem maior que o anterior',tl[i]>=2*tl[j]+20); poe2('texto bem menor que o anterior',tl[i]<=.5*tl[j],tl[j]>=40)
                poe2('mesmo som do anterior',m[i]==m[j] and m[i]!=0,m[i]!=0)
                j2=2*j-i
                if 0<=j2<n and d[i]>0 and d[j]>0 and d[j2]>0: poe2('tres seguidos do mesmo tamanho',max(d[i],d[j],d[j2])<=1.1*min(d[i],d[j],d[j2]))
            anterior(i-1,V,Sb); anterior(i+1,fV,fS)
            x=d[i-3:i+1]
            if (x>0).all():
                s=np.diff(np.log(x)); poe('duracao em zigue-zague',(np.abs(s)>=L12).all() and s[0]*s[1]<0 and s[1]*s[2]<0)
            x=d[i-10:i]; x=x[x>0]
            if len(x)>=8: nivel_('canal que mistura duracoes',np.log(x).std())
            hs=[q for q in h[i-10:i] if q]
            if len(hs)>=6: nivel_('canal que mistura assuntos',-np.mean([jac(x_,y_) for k_,x_ in enumerate(hs) for y_ in hs[k_+1:]]))
            if len(perf)>=20: poe('instabilidade subindo',perf[-10:].std()>=1.3*perf[-20:-10].std())
            if len(perf)>=30: poe('memoria subindo',ac1(perf[-15:])-ac1(perf[-30:-15])>=.3)
            gaps=np.diff(t[max(0,i-20):i+1])
            if len(gaps)>=10:
                ant=gaps[:-1]; mu,sd=ant.mean(),ant.std()
                if mu+sd>0: Bv=(sd-mu)/(sd+mu); nivel_('ritmo de relogio',-Bv); nivel_('ritmo em rajadas',Bv)
                poe('volta de um sumico',gaps[-1]>=max(3*np.median(ant),72))
            mad=J[dia[i]-dia[J]>=15]
            if len(mad)>=8:
                u=mad[-10:]; u=u[(P[u,3]>0)&(P[u,1]>0)]
                if len(u)>=5: nivel_('canal de cauda longa',np.median(P[u,14]/P[u,3])); nivel_('canal de pico',np.median(P[u,1]/P[u,14]))
                q=mad[-1]
                if P[q,7]>0: poe('um antigo reacendeu',P[q,14]>=1.2*P[q,7])
            u5=J[-5:]; ag5=ag[-5:]; lk=Lk[u5,ag5].sum()
            if lk>=30: nivel_('muito envio por curtida',S[u5,ag5].sum()/lk)
            g1=G[min(max(dia[i]-1,0),305)]
            if g1==g1 and g7==g7: nivel_('seguidor novo, view parada',math.log((g1+50)/(g7+50)))
            if len(perf)>=2: poe('dois fracos seguidos',perf[-1]<L05 and perf[-2]<L05)
            poe('PLACEBO numero do video par',i%2==0); fase=((sg[g]-947182440)/86400.)%29.530588; poe('PLACEBO lua cheia',abs(fase-14.765)<=2); poe('PLACEBO cara ou coroa',rng.random()<.5)
            cols['i'].append(g); cols['y'].append(fin[g]>=3*b[g]); cols['X'].append(X); cols['V'].append(V); cols['S'].append(Sb); cols['T'].append(T); cols['fV'].append(fV); cols['fS'].append(fS); cols['canal'].append(c); cols['fold'].append(fold[g])
    R={k:np.array(v) for k,v in cols.items()}; R['X']=R['X'].astype(np.float32); R['T']=R['T'].astype(np.float32); np.savez_compressed(f,**R); return R

def tudo(R):
    """tudo o que as MLs do estouro ja mediam antes de postar (memoria do canal, hora, duracao, som, hashtags, texto, estilo). Usa o que ja existe no PC"""
    import estouro_feat as F
    for g in(F.g_hist,F.g_tempo_dur,F.g_som_hash): g()
    F.g_texto(1); sel=np.load(cam('alvo.npz'))['sel']; idx=np.searchsorted(np.where(sel)[0],R['i']); X=[R['X']]
    for g in('hist','tempo','dur','som','hash','texto','estilo'):
        x=np.load(cam(f'f_{g}.npy'),mmap_mode='r'); assert len(x)==sel.sum(),f'f_{g}.npy e de outra base: apague e rode de novo'; z=np.array(x[idx],np.float32); z[~np.isfinite(z)]=np.nan; X.append(z)
    return np.concatenate(X,1)

def costume(R,X):
    """chance esperada pelo que ja se sabe (colunas de X). Treina so nas partes 0-1"""
    from sklearn.ensemble import HistGradientBoostingClassifier as H
    y,fd,c=R['y'].astype(int),R['fold'],R['canal']; e=np.zeros(len(y)); acha=fd<2; meio=(c%2==0)
    mk=lambda:H(max_iter=200,learning_rate=.04,max_leaf_nodes=31,min_samples_leaf=400,l2_regularization=1.,random_state=0)
    for lado in(meio,~meio):
        m=mk().fit(X[acha&~lado],y[acha&~lado]); e[acha&lado]=m.predict_proba(X[acha&lado])[:,1]
    e[~acha]=mk().fit(X[acha],y[acha]).predict_proba(X[~acha])[:,1]
    return np.clip(e,1e-4,1)

def razao(y,e,canal,v,s):
    """(acontecido/esperado com a relacao) / (acontecido/esperado sem ela), erro por canal"""
    g1,g0=s&v,s&~v; n1,n0=int(g1.sum()),int(g0.sum())
    if n1<200 or n0<200 or y[g1].sum()<20 or y[g0].sum()<20: return None
    nc=canal.max()+1; soma=lambda w,q:np.bincount(canal[q],w[q],minlength=nc)
    O1,E1,O0,E0=soma(y,g1),soma(e,g1),soma(y,g0),soma(e,g0); R1,R0=O1.sum()/E1.sum(),O0.sum()/E0.sum()
    inf=(O1-R1*E1)/O1.sum()-(O0-R0*E0)/O0.sum(); ep=math.sqrt(float((inf**2).sum())); lr=math.log(R1/R0); p=math.erfc(abs(lr)/max(ep,1e-9)/math.sqrt(2))
    return dict(vezes=math.exp(lr),baixo=math.exp(lr-1.96*ep),alto=math.exp(lr+1.96*ep),p=p,n=n1,canais=int(len(np.unique(canal[g1]))))

def bh(ps):
    ps=np.array(ps); o=np.argsort(ps); q=ps[o]*len(ps)/np.arange(1,len(ps)+1); q=np.minimum.accumulate(q[::-1])[::-1]; r=np.empty_like(q); r[o]=np.minimum(q,1); return r

def analisa(R,e,simples):
    y=R['y'].astype(float); _,canal=np.unique(R['canal'],return_inverse=True); acha=R['fold']<2; conf=~acha; V,S,T=R['V'].copy(),R['S'].copy(),R['T']
    for k,nome in enumerate(NOMES):      # relacoes de nivel: terco de cima (seguidor: decimo de cima), corte tirado so das partes 0-1
        x=T[:,k]
        if np.isfinite(x).sum()<1000: continue
        corte=np.nanquantile(x[acha],.9 if nome=='seguidor novo, view parada' else 2/3); S[:,k]=np.isfinite(x); V[:,k]=S[:,k]&(x>corte)
        if nome=='seguidor novo, view parada': V[:,k]&=R['X'][:,1]<L12
    A=[razao(y,e,canal,V[:,k],S[:,k]&acha) for k in range(K)]
    reais=[k for k in range(K) if A[k] and not NOMES[k].startswith('PLACEBO')]
    q=dict(zip(reais,bh([A[k]['p'] for k in reais]))) if reais else {}
    passou=[k for k in reais if q[k]<.05 and abs(math.log(A[k]['vezes']))>=math.log(1.1)]
    out=[]
    for k,nome in enumerate(NOMES):
        r=dict(nome=nome,de=REL[k][1],oque=REL[k][2],achou=A[k],q=q.get(k),passou=k in passou)
        r['conferiu']=razao(y,e,canal,V[:,k],S[:,k]&conf) if A[k] else None
        r['so_historico']=razao(y,simples,canal,V[:,k],S[:,k]&conf) if A[k] else None
        if nome in FUTURO: r['controle_futuro']=razao(y,e,canal,R['fV'][:,k],R['fS'][:,k]&conf)
        c=r['conferiu']; ok=r['passou'] and c and math.log(c['vezes'])*math.log(A[k]['vezes'])>0 and c['p']<.05/len(passou) and abs(math.log(c['vezes']))>=math.log(1.1)
        fu=r.get('controle_futuro')
        if ok and fu and math.log(fu['vezes'])*math.log(c['vezes'])>0 and abs(math.log(fu['vezes']))>=.7*abs(math.log(c['vezes'])): ok=False; r['caiu_no_controle']=True
        r['resistiu']=bool(ok); out.append(r)
    return out

def tabela(out,R):
    fm=lambda r:'-' if not r else f"{r['vezes']:.2f} ({r['baixo']:.2f} a {r['alto']:.2f})"
    L=['# Relacoes nao obvias: resultado','',f"Videos: {int((R['fold']<2).sum())} para achar, {int((R['fold']>=2).sum())} para conferir. Parte 4 nao lida.",'','Vezes = chance de passar de 3x o costume. Achou, conferiu e controle sao contra o que as MLs do estouro ja previam.','A coluna "so contra o historico" compara apenas com o historico simples do canal: se so ela mexe, as MLs ja sabiam disso.','','| Relacao | Achou | Conferiu | Controle do futuro | So contra o historico | Resistiu |','|---|---|---|---|---|---|']
    ordem=sorted(out,key=lambda r:(not r['resistiu'],not r['passou'],-abs(math.log(r['achou']['vezes'])) if r['achou'] else 0))
    for r in ordem: L.append(f"| {r['nome']} | {fm(r['achou'])} | {fm(r['conferiu'])} | {fm(r.get('controle_futuro'))} | {fm(r['so_historico'])} | {'SIM' if r['resistiu'] else 'nao'} |")
    L+=['',f"Passaram na busca: {sum(r['passou'] for r in out)}. Resistiram na conferencia: {sum(r['resistiu'] for r in out)}."]
    return '\n'.join(L)+'\n'

if __name__=='__main__':
    R=monta(); diz('linhas',len(R['y']),'com 3x',int(R['y'].sum())); simples=costume(R,R['X']); diz('historico simples pronto'); e=costume(R,tudo(R)); diz('tudo o que ja se media pronto'); out=analisa(R,e,simples); txt=tabela(out,R)
    open(SAIDA,'w',encoding='utf-8').write(txt); json.dump(out,open(SAIDA[:-3]+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(txt); diz('gravado em',os.path.abspath(SAIDA))
