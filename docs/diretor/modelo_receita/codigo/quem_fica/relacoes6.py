# (1) o que da mais resultado por acao, descontando o visual (AIPW, um jeito de estimar efeito e nao so previsao) (2) idem, dando mais peso aos videos da base parecidos com os nossos (3) quando o arranque deve vir (4) som x imagem alternados, por tipo (5) caminho da imagem
import pickle,warnings,sys,re; warnings.filterwarnings('ignore'); import numpy as np; from scipy.stats import rankdata,spearmanr; from sklearn.linear_model import LogisticRegression,Ridge; from sklearn.decomposition import PCA; from sklearn.metrics import roc_auc_score
globals().update(pickle.load(open('/tmp/ml/cache4.pkl','rb'))); sal=lambda Y,k:((Y[k]==2).mean()-(Y[k]==0).mean())*100 if k.sum()>0 else np.nan
kig=np.isfinite(ig); kyt=np.isfinite(yt); C3=np.column_stack([np.ones(kig.sum()),rankdata(dia[kig]),rankdata(du[kig])]); rs=lambda x:x-C3@np.linalg.lstsq(C3,x,rcond=None)[0]; iv,ip=rs(rankdata(vw[kig])),rs(rankdata(-ig[kig]))
def nosso(q): q=np.asarray(q,float); a=q[kig]; return f'IG views {np.corrcoef(rs(rankdata(a)),iv)[0,1]:+.2f} nao pular {np.corrcoef(rs(rankdata(a)),ip)[0,1]:+.2f} YT {spearmanr(q[kyt],yt[kyt])[0]:+.2f}' if a.std()>0 else 'sem variacao nos nossos'
AC={}
for i,n_ in enumerate(nv): AC[n_]=(XV[:,i]>0,Xb[:,i]>0,None)
BNm={'frase de 6+ palavras':'frase com 6+ palavras'}
for i,n_ in enumerate(evn): AC[n_]=(EV0[:,i],EVP[:,i],EVN[:,i])
AC['fala no 1o meio segundo']=(e0==0,ep==0,en==0); AC['sem fala nenhuma']=(e0==10,ep==10,en==10); lj=np.percentile(j0,40); AC['som e imagem alternados']=(j0<=lj,jp<=lj,jn<=lj)
AC['tem frase na tela']=(F0,Fb,Fn); jd=lambda c_:1-(c_[:,1:]*c_[:,:-1]).sum(2)/np.linalg.norm(c_[:,1:],axis=2)/np.linalg.norm(c_[:,:-1],axis=2); J0,JP,JN=jd(c),jd(cb),jd(cn); q8=np.percentile(J0,85); AC['troca de cena em 1 s']=((J0[:,:2]>q8).any(1),(JP[:,:2]>q8).any(1),(JN[:,:2]>q8).any(1)); AC['nenhuma troca de cena em 5 s']=(~(J0>q8).any(1),~(JP>q8).any(1),~(JN>q8).any(1))
for t in('ironic and sarcastic','relatable everyday problem','angry and complaining','scary and mysterious','cute','bragging and showing off'): j=TO.index(t); l=np.percentile(im0[:,j],67); AC['cara '+{'ironic and sarcastic':'ironica','relatable everyday problem':'de problema do dia a dia','angry and complaining':'de reclamacao','scary and mysterious':'de misterio e medo','cute':'fofa','bragging and showing off':'de ostentacao'}[t]]=(im0[:,j]>l,imb[:,j]>l,imn[:,j]>l)
nm=list(AC); A0=np.column_stack([AC[k][0] for k in nm]).astype(float); AP=np.column_stack([AC[k][1] for k in nm]).astype(float)
Q=lambda c_:np.concatenate([c_.mean(1),c_[:,0]],1); pc=PCA(60,random_state=0).fit(np.vstack([Q(c),Q(cb)])); V0,VP,VN=pc.transform(Q(c)),pc.transform(Q(cb)),pc.transform(Q(cn)); sv=V0.std(0); V0,VP,VN=V0/sv,VP/sv,VN/sv
# parecidos com os nossos
D=np.vstack([V0,VP]); lr=LogisticRegression(C=.02,max_iter=500,class_weight='balanced').fit(np.vstack([D,VN]),np.r_[np.zeros(len(D)),np.ones(len(VN))]); pw=lr.predict_proba(D)[:,1]; wt=pw/(1-pw); wt=np.minimum(wt,np.percentile(wt,97)); wt/=wt.mean(); nef=wt.sum()**2/(wt**2).sum()
def aipw(X,t,Y,semente=0,w=None):
    r=np.random.default_rng(semente); f=r.permutation(len(Y))%5; psi=np.zeros(len(Y))
    for k in range(5):
        a,b=f!=k,f==k; e_=np.clip(LogisticRegression(C=.05,max_iter=300).fit(X[a],t[a]).predict_proba(X[b])[:,1],.04,.96); m1=Ridge(60).fit(X[a&(t==1)],Y[a&(t==1)]).predict(X[b]); m0=Ridge(60).fit(X[a&(t==0)],Y[a&(t==0)]).predict(X[b]); psi[b]=m1-m0+t[b]*(Y[b]-m1)/e_-(1-t[b])*(Y[b]-m0)/(1-e_)
    return psi
sx=np.vstack([A0,AP]); sai=[]
der=lambda a:{'alto_no_1o':['alto_e_parado_no_1o','alto_e_mexe_no_1o','mudo_no_1o','cai_ate_mudo_depois','som forte que depois baixa'],'parado_no_1o':['alto_e_parado_no_1o','mexe_forte_no_1o'],'tem frase na tela':['frase de 6+ palavras','frase quando/POV/se','frase com familia','cara de meme com legenda'],'fala no 1o meio segundo':['sem fala nenhuma'],'sem fala nenhuma':['fala no 1o meio segundo'],'troca de cena em 1 s':['nenhuma troca de cena em 5 s'],'nenhuma troca de cena em 5 s':['troca de cena em 1 s'],'alto_e_parado_no_1o':['alto_no_1o','parado_no_1o'],'alto_e_mexe_no_1o':['alto_no_1o','mexe_forte_no_1o'],'pancada_no_1o':['pancada_so_depois'],'pancada_so_depois':['pancada_no_1o'],'frase de 6+ palavras':['tem frase na tela'],'frase quando/POV/se':['tem frase na tela'],'frase com familia':['tem frase na tela']}.get(a,[])
for i,n_ in enumerate(nm):
    ou=[j for j in range(len(nm)) if j!=i and nm[j] not in der(n_)]; r_=[]
    for V,A,Y in((V0,A0,y),(VP,AP,yb)):
        t=A[:,i]
        if min(t.sum(),(1-t).sum())<25: r_.append((np.nan,)*4+(None,)); continue
        p1=aipw(V,t,Y-1.); p2=aipw(np.hstack([V,A[:,ou]*1.]),t,Y-1.); r_.append((p1.mean()*100,p1.std()/len(p1)**.5*100,p2.mean()*100,p2.std()/len(p2)**.5*100,p2))
    if r_[0][4] is None or r_[1][4] is None: continue
    pt=np.r_[r_[0][4],r_[1][4]]; lw=(wt*pt).sum()/wt.sum()*100; sw=np.sqrt((wt**2*(pt-lw/100)**2).sum())/wt.sum()*100; cz=lambda a,sa,b,sb:((a/sa**2+b/sb**2)/(1/sa**2+1/sb**2),1/np.sqrt(1/sa**2+1/sb**2)); g,sg=cz(r_[0][2],r_[0][3],r_[1][2],r_[1][3]); ours=AC[n_][2]; sai.append((g,sg,r_[0],r_[1],lw,sw,n_,A0[:,i].mean()*100,ours.mean()*100 if ours is not None else np.nan))
sai.sort(key=lambda t:-t[0]); print(f'(1) EFEITO DE CADA ACAO em pontos (segura menos solta), com o mesmo visual. bruto-visual base|PC ; descontando tudo base|PC ; juntas (+- erro) ; nos parecidos com os nossos (peso efetivo {nef:.0f} videos)')
for g,sg,a,b,lw,sw,n_,m0,mn in sai: print(f'  {n_:32s} {a[0]:+4.0f}|{b[0]:+4.0f} ; {a[2]:+4.0f}|{b[2]:+4.0f} ; {g:+5.1f} +-{sg:.1f} {"***" if abs(g)>4*sg else "**" if abs(g)>3*sg else "*" if abs(g)>2*sg else "   "} ; nossos {lw:+4.0f} +-{sw:.0f} | na base {m0:.0f}% dos videos, nos nossos {mn:.0f}%')
pickle.dump(sai,open('/tmp/ml/efeitos.pkl','wb'))
# 3
print('(3) ARRANQUE depois de imagem parada: em que segundo'); 
def arr(M_):
    r=np.full(len(M_),99)
    for i,m in enumerate(M_):
        for t in range(2,10):
            if m[t]=='M' and m[t-1]!='M' and m[t-2]!='M' and '.' in(m[t-1],m[t-2]): r[i]=t; break
    return r
r0,rp,rn=arr(L0[1]),arr(LP[1]),arr(LN[1]); print('   '+' | '.join(f'{n_}: {sal(y,(r0>=a)&(r0<=b)):+.0f}/{sal(yb,(rp>=a)&(rp<=b)):+.0f} (n {((r0>=a)&(r0<=b)).sum()}/{((rp>=a)&(rp<=b)).sum()})' for n_,a,b in(('em 1 s',2,2),('1,5 a 2 s',3,4),('2,5 a 3 s',5,6),('3,5 a 4,5 s',7,9),('nunca',99,99))),f'| nossos com arranque {(rn<99).mean()*100:.0f}%', nosso(rn<99))
S=lambda L_,r_:np.array([L_[0][i][t] if t<99 else 'x' for i,t in enumerate(r_)]); s0_,sp_=S(L0,r0),S(LP,rp); B_=lambda L_,r_:np.array([L_[2][i][t] if t<99 else 'x' for i,t in enumerate(r_)]); b0_,bp_=B_(L0,r0),B_(LP,rp); print('   som no instante do arranque: '+' | '.join(f'{n_}: {sal(y,s0_==k):+.0f}/{sal(yb,sp_==k):+.0f} (n {(s0_==k).sum()}/{(sp_==k).sum()})' for n_,k in(('alto','A'),('medio','m'),('mudo','_')))+' | '+' | '.join(f'{n_}: {sal(y,b0_==k):+.0f}/{sal(yb,bp_==k):+.0f} (n {(b0_==k).sum()}/{(bp_==k).sum()})' for n_,k in(('com pancada junto','!'),('sem pancada','-'))))
# 4
print('(4) SOM E IMAGEM ALTERNADOS (20% mais alternados menos 20% mais juntos)'); hi,lo=np.percentile(j0,80),np.percentile(j0,20); G=dict(todos=(np.ones(len(y),bool),np.ones(len(yb),bool)),com_fala_cedo=(e0==0,ep==0),sem_fala=(e0==10,ep==10),fala_depois=((e0>0)&(e0<10),(ep>0)&(ep<10)),com_frase=(F0,Fb),sem_frase=(~F0,~Fb),conflito=(XV[:,0]>0,Xb[:,0]>0),sem_conflito=(XV[:,0]==0,Xb[:,0]==0)); [print(f'   {k:16s} base {sal(y,a&(j0<=lo))-sal(y,a&(j0>=hi)):+4.0f} | PC {sal(yb,b&(jp<=lo))-sal(yb,b&(jp>=hi)):+4.0f}') for k,(a,b) in G.items()]
# 5
print('(5) CAMINHO DA IMAGEM (0,50 = nada)'); cs=lambda a,b:1-(a*b).sum(1)/np.linalg.norm(a,axis=1)/np.linalg.norm(b,axis=1); eu=yb!=1
def cam(c_): J=jd(c_); return {'muda no 1o meio segundo':J[:,0],'muda entre 1 e 2 s':J[:,2],'muda entre 3 e 4,5 s':J[:,4],'caminho total':J.sum(1),'distancia do inicio ao fim':cs(c_[:,0],c_[:,5]),'volta para perto do inicio':J.sum(1)/3-cs(c_[:,0],c_[:,5]),'a maior mudanca vem tarde':J.argmax(1).astype(float),'uma mudanca so, grande':J.max(1)/(J.sum(1)+1e-6)}
a_,b_,n_=cam(c),cam(cb),cam(cn); [print(f'   {k:32s} {roc_auc_score(y[e]==2,a_[k][e]):.2f}/{roc_auc_score(yb[eu]==2,b_[k][eu]):.2f} | {nosso(n_[k])}') for k in a_]
