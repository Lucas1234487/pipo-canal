# o que derruba e o que segura, segundo a segundo, NO NOSSO canal: compara cada segundo com o esperado para aquele segundo e para aquele video
import json,glob,re,sys,io,contextlib,warnings; warnings.filterwarnings('ignore'); import numpy as np; sys.path.insert(0,'/tmp/ml/run')
with contextlib.redirect_stdout(io.StringIO()): from conceitos import emb
J=json.load(open('/home/claude/pipo-canal/dados/yt_curvas_2026-12-26.json')); n_=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True); PR={'conflito':['two people arguing','a fight','a thief','a trap'],'rosto com emocao':['a person with a shocked face','a cartoon character screaming','a person crying'],'cenario sem ninguem':['an empty room','a landscape','an empty street'],'texto ou numero grande':['big text written on the screen','a big number'],'mapa, grafico ou esquema':['a map','a chart','a diagram','an infographic'],'personagem':['a cartoon character','a cartoon of a person'],'objeto sozinho':['an isolated object on a plain background'],'imagem antiga':['an old black and white photo','an old painting'],'maos':['a hand holding something','hands about to do something']}
ref=n_(np.load('/tmp/ml/clip/cenas.npz')['e'].astype(np.float32)); TP={k:n_(emb(v)).mean(0) for k,v in PR.items()}
import pickle; C=pickle.load(open('/tmp/ml/cache4.pkl','rb')); from sklearn.linear_model import Ridge; I0=np.vstack([n_(C['c'].mean(1)),n_(C['cb'].mean(1))]); yy=np.r_[C['y'],C['yb']]-1.; mi=I0.mean(0); wd_=Ridge(3.).fit(I0-mi,yy).coef_
RX={'virada (mas, so que)':r"^(mas|só|porém|but|only|except|yet)\b",'voce, seu':r"^(você|vocês|seu|sua|seus|suas|you|your|you're)\b",'numero':r"\d|^(mil|milh|cem|thousand|million|percent|por cento)",'pedido (segue, comenta, inscreve)':r"^(segue|siga|inscrev|comenta|coment|curte|compartilh|follow|subscrib|comment|share|like)",'fonte (estudo, pesquisa, segundo)':r"^(estudo|estudos|pesquisa|pesquisadores|cientistas|segundo|study|studies|research|scientists|survey|enquete|universidade|university)",'nao, nunca':r"^(não|nunca|nem|nada|not|no|never|isn't|don't|didn't|nobody|ninguém)\b"}
def linha(k):
    v=J[k]; z=np.load(f'/tmp/ml/seg/{k}.npz'); d=float(z['dur']); cu=v['curva']; 
    if len(cu)!=100: return None
    x=np.arange(1,101)/100*d; a=np.array([p[1] for p in cu]); T=int(min(d*.96,60)); s=np.arange(0,T+1); A=np.interp(s+.0,np.r_[0,x],np.r_[a[0],a]); y=-np.diff(np.log(np.maximum(A,1e-3)))*100; T=len(y)
    W=json.loads(str(z['w'])); E=n_(z['E'].astype(np.float32)); te=z['te']; db,fl=z['db'],z['fl']; mv,t=z['mov'],z['t']; q=E-mi; hold=q@wd_; sc={n:E@TP[n]-(E@ref.T).mean(1) for n in TP}; pul=np.r_[0,1-(E[1:]*E[:-1]).sum(1)]; nov=np.array([1-float(E[i]@n_(E[max(0,i-6):i].mean(0))) if i>1 else 0 for i in range(len(E))]); F=[]
    fr=[]; ini=0; ws=[w for w in W if w[2]>w[1]]
    for j,w in enumerate(ws):
        if re.search(r'[.!?…]$',w[0]) or j==len(ws)-1: fr.append((ws[ini][1],w[2],w[0][-1]=='?')); ini=j+1
    for u in range(T):
        m=(te>=u)&(te<u+1); mm=(t>=u)&(t<u+1); q1=slice(u*10,u*10+10); on=[w for w in ws if w[1]<u+1 and w[2]>u]; fal=sum(min(w[2],u+1)-max(w[1],u) for w in on); f=dict(fala=fal,sem_fala=float(fal<.15),palavras=len([w for w in ws if u<=w[1]<u+1]),fim_frase=float(any(u<=b<u+1 for _,b,_ in fr)),comeca_frase=float(any(u<=a_<u+1 for a_,_,_ in fr)),pergunta=float(any(q_ and a_<u+1 and b>u for a_,b,q_ in fr)),volume=db[q1].mean() if len(db[q1]) else np.nan,pancada=fl[q1].max() if len(fl[q1]) else np.nan,movimento=mv[mm].mean() if mm.any() else np.nan,movimento_pico=mv[mm].max() if mm.any() else np.nan,troca_cena=pul[m].max() if m.any() else np.nan,novidade=nov[m].max() if m.any() else np.nan,nota_da_base=hold[m].mean() if m.any() else np.nan,**{n:sc[n][m].mean() if m.any() else np.nan for n in TP},**{n:float(any(re.search(p,w[0].lower()) for w in on)) for n,p in RX.items()}); F.append(f)
    return y,F,d,v
S=[]; 
for f in sorted(glob.glob('/tmp/ml/seg/*.npz')):
    k=f.split('/')[-1][:-4]; r=linha(k)
    if r and (J[k]['total'].get('views') or 0)>=140: S.append((k,)+r)
nm=list(S[0][2][0]); vid=np.concatenate([[i]*len(s[1]) for i,s in enumerate(S)]); sec=np.concatenate([np.arange(len(s[1])) for s in S]); Y=np.concatenate([s[1] for s in S]); X=np.array([[f[n] for n in nm] for s in S for f in s[2]],float); dur=np.array([s[3] for s in S])[vid]; pos=sec/dur; W_=np.sqrt(np.array([s[4]['total']['views'] for s in S]))[vid]; print(len(S),'videos,',len(Y),'segundos')
for j in range(X.shape[1]):   # troca de cena vira sim/nao; o resto, em desvios dentro do proprio video
    if nm[j]=='troca_cena': X[:,j]=(X[:,j]>np.nanpercentile(X[:,j],80)).astype(float)
    elif nm[j] not in('sem_fala','fim_frase','comeca_frase','pergunta')+tuple(RX):
        for i in range(len(S)): m=vid==i; X[m,j]=(X[m,j]-np.nanmean(X[m,j]))/(np.nanstd(X[m,j])+1e-9)
X=np.nan_to_num(X); ok=(sec>=1)&(pos<.93)
def base_(k): # segundo do video + posicao relativa + video
    D=[(np.minimum(sec,24)==s).astype(float) for s in range(1,25)]+[(np.floor(pos*8)==p).astype(float) for p in range(1,8)]+[(vid==i).astype(float) for i in range(len(S))]; return np.column_stack(D)
B0=base_(None)
def ajusta(x,sel):
    A=np.column_stack([x,B0])[sel]; w=W_[sel]; y_=np.clip(Y,-15,40)[sel]; Aw=A*w[:,None]; G=np.linalg.pinv(Aw.T@Aw); b=G@(Aw.T@(y_*w)); e=(y_-A@b)*w; q=x.shape[1] if x.ndim>1 else 1; M=np.zeros_like(G)
    for i in np.unique(vid[sel]): m=vid[sel]==i; g=Aw[m].T@e[m]; M+=np.outer(g,g)
    V=G@M@G; return b[:q],np.sqrt(np.diag(V)[:q])
lag=lambda j,l:np.where(sec>=l,np.roll(X[:,j],l),0); print('perda media por segundo %.1f%%. Cada linha: quanto a MAIS (+) ou a MENOS (-) se perde por segundo, em pontos, quando isso acontece (no mesmo segundo | 1 s antes | 2 s antes); depois, metade 1 e metade 2 dos videos'%np.average(np.clip(Y,-15,40)[ok],weights=W_[ok])); r=np.random.default_rng(0); h=r.random(len(S))<.5; O=[]
for j,n in enumerate(nm):
    b,s=ajusta(np.column_stack([lag(j,0),lag(j,1),lag(j,2)]),ok); bb,ss=ajusta((lag(j,0)+lag(j,1))[:,None]/2,ok); b1,_=ajusta((lag(j,0)+lag(j,1))[:,None]/2,ok&h[vid]); b2,_=ajusta((lag(j,0)+lag(j,1))[:,None]/2,ok&~h[vid]); O.append((bb[0]/ss[0],n,b,s,bb[0],ss[0],b1[0],b2[0]))
O.sort(); [print(f'  {n:36s} {b[0]:+.2f} | {b[1]:+.2f} | {b[2]:+.2f}   junto {bb:+.2f} (erro {ss:.2f}, z {z:+.1f})   metades {b1:+.2f} {b2:+.2f}') for z,n,b,s,bb,ss,b1,b2 in O]
np.savez('/tmp/ml/curva2.npz',X=X,Y=Y,vid=vid,sec=sec,pos=pos,W=W_,nm=np.array(nm),ids=np.array([s[0] for s in S]))
