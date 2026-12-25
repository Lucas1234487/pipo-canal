import sys,subprocess,os,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from exotico import *
OPS='T K + - * / tan atan sen cos sino tanh SE min max degrau abs primo quebrado raiz quad log'.split(); AR=[0,0,2,2,2,2,1,1,1,1,1,1,3,2,2,1,1,1,1,1,1,1]; FAM=['só somas','aritmética (× ÷ raiz)','trigonometria (tan, seno, sino)','lógica (se, maior, menor)','números (primos, quebrados)','tudo junto']; EP=np.array([a in SP for a in range(4000)])
def ex(tok,X):
    st=[]
    for o,f,k in reversed(tok):
        if o==0: st.append(X[:,f].astype(np.float64)); continue
        if o==1: st.append(np.full(len(X),k)); continue
        a=st.pop(); b=st.pop() if AR[o]>1 else None; c=st.pop() if AR[o]>2 else None
        st.append({2:lambda:a+b,3:lambda:a-b,4:lambda:a*b,5:lambda:a/np.sqrt(1+b*b),6:lambda:np.tan(a.clip(-1.5,1.5)),7:lambda:np.arctan(a),8:lambda:np.sin(2*a),9:lambda:np.cos(2*a),10:lambda:np.exp(-a*a),11:lambda:np.tanh(a),12:lambda:np.where(a>0,b,c),13:lambda:np.minimum(a,b),14:lambda:np.maximum(a,b),15:lambda:(a>0).astype(float),16:lambda:np.abs(a),17:lambda:EP[np.minimum(3999,np.round(10*np.abs(a)).astype(int))].astype(float),18:lambda:a-np.floor(a),19:lambda:np.sqrt(np.abs(a)),20:lambda:a*a,21:lambda:np.log1p(np.abs(a))}[o]())
    return np.nan_to_num(st[0])
def txt(tok,nm):
    st=[]
    for o,f,k in reversed(tok):
        if o==0: st.append('['+nm[f]+']'); continue
        if o==1: st.append(f'{k:.2f}'); continue
        A=[st.pop() for _ in range(AR[o])]; st.append(f'({A[0]} {OPS[o]} {A[1]})' if o in(2,3,4,5) else f'{OPS[o]}({", ".join(A)})')
    return st[0]
def dados():
    v,y,s,c,f,w=carrega(); O=le_ocr(v); E_,ne=exotico(c,f,w,O); A,na=nomeadas(c,f,w); from texto_vale import N as NT
    X=np.hstack([A,E_,O]); n=na+ne+['texto: '+q for q in NT][:O.shape[1]]; te=s=='test'; r=np.random.default_rng(1); tr=np.where(~te)[0]; r.shuffle(tr); g=prep(X,tr); Z=np.nan_to_num(g(X)).astype(np.float32); ok=Z[tr].std(0)>1e-3; return v,y,s,c,f,w,Z[:,ok],[q for q,k in zip(n,ok) if k],tr[:int(len(tr)*.75)],tr[int(len(tr)*.75):],np.where(te)[0]
def grava(Z,y,i,p,nf=4,emb=None):
    y=y[i].astype(float); y=np.random.default_rng(emb).permutation(y) if emb is not None else y; fd=np.arange(len(i))%nf; from scipy.stats import rankdata; yc=np.zeros(len(i),np.float32)
    for q in range(nf): k=fd==q; r=rankdata(y[k]); r=r-r.mean(); m=k.sum(); yc[k]=r/(np.sqrt((r**2).sum())*np.sqrt((m**3-m)/12))
    with open(p,'wb') as h: np.array([len(i),Z.shape[1],nf],np.int32).tofile(h); Z[i].T.astype(np.float32).copy(order='C').tofile(h); fd.astype(np.int32).tofile(h); yc.tofile(h)
def le(p): return [(int(q[0]),float(q[1]),float(q[2]),[(int(a),int(b),float(k)) for a,b,k in (t.split(':') for t in q[3:])]) for q in (l.split() for l in open(p))]
