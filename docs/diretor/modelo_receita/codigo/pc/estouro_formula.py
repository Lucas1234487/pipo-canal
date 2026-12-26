"""Formulas inventadas pelo computador (regressao simbolica) para escolher o estouro entre os vizinhos do mesmo canal.
Nota de uma formula = de quantos normais o estouro ganha, em media nas partes de desenvolvimento, menos instabilidade e tamanho."""
import numpy as np,time
from numba import njit
NOMES=['T','K','+','-','*','/','max','min','se','tangente','seno','cosseno','sino','tanh','relu','degrau','modulo','quadrado','raiz','log','quebrado','primo','vale','swish','e','ou']
AR=np.array([0,0,2,2,2,2,2,2,3,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2],np.int64); ML=25
FAM={'somas':[2,3],'mult':[2,3,4,5,17,18],'curvas':[2,3,4,9,10,11,12,13,22],'escolhas':[2,3,8,6,7,15,16,14,24,25],'inteiros':[2,3,4,21,20,15,17],'neuronios':[2,3,14,13,10,12,23,19,22,16],'tudo':list(range(2,26))}
PR=np.array([0,0]+[int(all(p%q for q in range(2,int(p**.5)+1))) for p in range(2,4000)],np.float32)
@njit(cache=True,fastmath=True)
def roda(op,f,k,n,X,st,PR):
    sp=0; m=X.shape[1]
    for i in range(n-1,-1,-1):
        o=op[i]
        if o==0: st[sp,:]=X[f[i]]; sp+=1; continue
        if o==1: st[sp,:]=k[i]; sp+=1; continue
        a=st[sp-1]
        if o<=7 or o>=24:
            b=st[sp-2]
            if o==2:
                for j in range(m): b[j]=a[j]+b[j]
            elif o==3:
                for j in range(m): b[j]=a[j]-b[j]
            elif o==4:
                for j in range(m): b[j]=a[j]*b[j]
            elif o==5:
                for j in range(m): b[j]=a[j]/np.sqrt(1+b[j]*b[j])
            elif o==6:
                for j in range(m): b[j]=max(a[j],b[j])
            elif o==7:
                for j in range(m): b[j]=min(a[j],b[j])
            elif o==24:
                for j in range(m): b[j]=1. if a[j]>0 and b[j]>0 else 0.
            else:
                for j in range(m): b[j]=1. if a[j]>0 or b[j]>0 else 0.
            sp-=1; continue
        if o==8:
            b=st[sp-2]; c=st[sp-3]
            for j in range(m): c[j]=b[j] if a[j]>0 else c[j]
            sp-=2; continue
        for j in range(m):
            x=a[j]
            if o==9: a[j]=np.tan(max(-1.5,min(1.5,x)))
            elif o==10: a[j]=np.sin(2*x)
            elif o==11: a[j]=np.cos(2*x)
            elif o==12: a[j]=np.exp(-x*x)
            elif o==13: a[j]=np.tanh(x)
            elif o==14: a[j]=x if x>0 else 0.
            elif o==15: a[j]=1. if x>0 else 0.
            elif o==16: a[j]=abs(x)
            elif o==17: a[j]=x*x
            elif o==18: a[j]=np.sqrt(abs(x))
            elif o==19: a[j]=np.sign(x)*np.log(1+abs(x))
            elif o==20: a[j]=x-np.floor(x)
            elif o==21: v=int(10*abs(x)+.5) if abs(x)<390 else 3999; a[j]=PR[v]
            elif o==22: a[j]=(1-x*x)*np.exp(-x*x/2)
            else: a[j]=x/(1+np.exp(-max(-30.,min(30.,x))))
    return sp
@njit(cache=True,fastmath=True)
def nota(s,ng,q,fd,nf,acc):
    acc[:]=0; ct=np.zeros(nf)
    for g in range(ng):
        a=s[g*q]; v=0.
        for j in range(1,q): b=s[g*q+j]; v+=1. if a>b else .5 if a==b else 0.
        acc[fd[g]]+=v/(q-1); ct[fd[g]]+=1
    m=0.
    for i in range(nf): acc[i]/=ct[i]; m+=acc[i]/nf
    d=0.
    for i in range(nf): d+=(acc[i]-m)**2/nf
    return m,np.sqrt(d)
@njit(cache=True)
def fim(op,i,AR):
    q=1
    while q>0: q+=AR[op[i]]-1; i+=1
    return i
@njit(cache=True)
def cresce(op,f,k,at,mx,pf,ops,p,AR):
    # arvore aleatoria escrita a partir de at; devolve onde terminou
    pilha=np.empty(64,np.int64); prof=np.empty(64,np.int64); sp=1; prof[0]=pf; i=at; falta=1
    while falta>0:
        d=prof[sp-1]; sp-=1; falta-=1
        if (i-at)+falta+3>=mx or d<=0 or np.random.random()<.25:
            if np.random.random()<.10: op[i]=1; k[i]=np.random.random()*4-2; f[i]=0
            else: op[i]=0; f[i]=np.random.randint(p); k[i]=0
            i+=1; continue
        o=ops[np.random.randint(len(ops))]; op[i]=o; f[i]=0; k[i]=0; i+=1
        for _ in range(AR[o]): prof[sp]=d-1; sp+=1; falta+=1
    return i
@njit(cache=True)
def evolui(X,ng,q,fd,nf,ops,AR,PR,seg_ger,POP,ML,sem,op,f,k,n,fit,Ho,Hf,Hk,Hfit,novo):
    np.random.seed(sem); p=X.shape[0]; st=np.empty((ML+2,X.shape[1]),np.float32); acc=np.empty(nf); tot=0; Lm=48
    if novo:
        for i in range(POP): n[i]=cresce(op[i],f[i],k[i],0,3+np.random.randint(ML-6),4,ops,p,AR); fit[i]=-1
    for i in range(POP):
        if fit[i]==-1: roda(op[i],f[i],k[i],n[i],X,st,PR); m,s=nota(st[0],ng,q,fd,nf,acc); fit[i]=abs(m-.5)-.5*s-.0004*n[i]; tot+=1
    o2,f2,k2,n2,t2=op.copy(),f.copy(),k.copy(),n.copy(),fit.copy(); bo,bf,bk=np.empty(3*Lm,np.int64),np.empty(3*Lm,np.int64),np.empty(3*Lm,np.float32)
    for g in range(seg_ger):
        e=np.argsort(-fit)[:20]
        for i in range(POP):
            if i<20: j=e[i]; o2[i]=op[j]; f2[i]=f[j]; k2[i]=k[j]; n2[i]=n[j]; t2[i]=fit[j]; continue
            a=np.random.randint(POP)
            for _ in range(5):
                c=np.random.randint(POP)
                if fit[c]>fit[a]: a=c
            na=n[a]; x=np.random.randint(na); r=np.random.random(); fx=fim(op[a],x,AR)
            if r<.55:
                b=np.random.randint(POP)
                for _ in range(5):
                    c=np.random.randint(POP)
                    if fit[c]>fit[b]: b=c
                y=np.random.randint(n[b]); fy=fim(op[b],y,AR); m1=fy-y; bo[:m1]=op[b,y:fy]; bf[:m1]=f[b,y:fy]; bk[:m1]=k[b,y:fy]
            elif r<.70:
                m1=fx-x; bo[:m1]=op[a,x:fx]; bf[:m1]=f[a,x:fx]; bk[:m1]=k[a,x:fx]
                if bo[0]==0: bf[0]=np.random.randint(p)
                elif bo[0]==1: bk[0]+=np.random.random()-.5
                else:
                    for _ in range(20):
                        o=ops[np.random.randint(len(ops))]
                        if AR[o]==AR[bo[0]]: bo[0]=o; break
            elif r<.88: m1=cresce(bo,bf,bk,0,12,3,ops,p,AR)
            else:
                m1=1; bo[0]=0; bf[0]=np.random.randint(p); bk[0]=0
            t=na-(fx-x)+m1
            if t>ML: o2[i]=op[a]; f2[i]=f[a]; k2[i]=k[a]; n2[i]=na; t2[i]=fit[a]; continue
            o2[i,:x]=op[a,:x]; f2[i,:x]=f[a,:x]; k2[i,:x]=k[a,:x]; o2[i,x:x+m1]=bo[:m1]; f2[i,x:x+m1]=bf[:m1]; k2[i,x:x+m1]=bk[:m1]; o2[i,x+m1:t]=op[a,fx:na]; f2[i,x+m1:t]=f[a,fx:na]; k2[i,x+m1:t]=k[a,fx:na]; n2[i]=t
            roda(o2[i],f2[i],k2[i],t,X,st,PR); m,s=nota(st[0],ng,q,fd,nf,acc); t2[i]=abs(m-.5)-.5*s-.0004*t; tot+=1
            if not (t2[i]==t2[i]): t2[i]=-1.
            if t2[i]>Hfit[t]: Hfit[t]=t2[i]; Ho[t]=o2[i]; Hf[t]=f2[i]; Hk[t]=k2[i]
        op[:]=o2; f[:]=f2; k[:]=k2; n[:]=n2; fit[:]=t2
    return tot
def texto(op,f,k,n,nomes):
    st=[]
    for i in range(n-1,-1,-1):
        o=op[i]
        if o==0: st.append(f'[{nomes[f[i]]}]')
        elif o==1: st.append(f'{k[i]:.2f}')
        elif o in(2,3,4,5): a,b=st.pop(),st.pop(); st.append(f'({a} {NOMES[o]} {b})')
        elif o in(6,7,24,25): a,b=st.pop(),st.pop(); st.append(f'{NOMES[o]}({a}, {b})')
        elif o==8: a,b,c=st.pop(),st.pop(),st.pop(); st.append(f'se({a}>0, {b}, {c})')
        else: st.append(f'{NOMES[o]}({st.pop()})')
    return st[0]
def busca(X,ng,q,fd,nomes,familia='tudo',seg=60,sem=0,POP=1500):
    """X: caracteristicas x linhas (grupos em fila, estouro primeiro)"""
    X=np.ascontiguousarray(X,np.float32); nf=int(fd.max())+1; ops=np.array(FAM[familia],np.int64); H=(np.zeros((ML+1,ML),np.int64),np.zeros((ML+1,ML),np.int64),np.zeros((ML+1,ML),np.float32),np.full(ML+1,-1.)); t0=time.time(); tot=0; ilha=0
    while time.time()-t0<seg:
        P=(np.zeros((POP,ML),np.int64),np.zeros((POP,ML),np.int64),np.zeros((POP,ML),np.float32),np.zeros(POP,np.int64),np.full(POP,-1.)); lim=time.time()+max(8,seg/5); novo=True
        while time.time()<min(lim,t0+seg): tot+=evolui(X,ng,q,fd,nf,ops,AR,PR,4,POP,ML,sem*1000+ilha*37+tot%997,*P,*H,novo); novo=False
        ilha+=1
    L=[]
    for t in range(1,ML+1):
        if H[3][t]>0: L.append((float(H[3][t]),t,H[0][t,:t].tolist(),H[1][t,:t].tolist(),H[2][t,:t].tolist(),texto(H[0][t],H[1][t],H[2][t],t,nomes)))
    return sorted(L,key=lambda z:-z[0]),tot
def aplica(F,X):
    st=np.empty((ML+2,X.shape[1]),np.float32); roda(np.array(F[2]),np.array(F[3]),np.array(F[4],np.float32),F[1],np.ascontiguousarray(X,np.float32),st,PR); return np.nan_to_num(st[0]).copy()
if __name__=='__main__':   # teste com resposta conhecida: o estouro e quem tem x0*x1 maior
    r=np.random.default_rng(0); X=r.normal(size=(30,1500*4)).astype(np.float32); s=X[0]*X[1]+.5*X[2]; I=np.arange(6000).reshape(-1,4); m=s[I].argmax(1); I[np.arange(1500),0],I[np.arange(1500),m]=I[np.arange(1500),m].copy(),I[np.arange(1500),0].copy(); X=X[:,I.ravel()]; t=time.time(); L,n=busca(X,1500,4,np.arange(1500)%3,[f'x{i}' for i in range(30)],'tudo',20); print(n,'formulas em',round(time.time()-t),'s'); [print(round(a[0],3),a[1],a[5]) for a in L[:3]]
