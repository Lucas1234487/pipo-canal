# guarda tudo o que os proximos testes usam, para abrir em segundos
import io,contextlib,sys,pickle; sys.argv=['x','/tmp/ml/snap/pc1.npz']
s=open('/tmp/ml/run/relacoes4.py').read(); a,b=s.index('# A\n'),s.index('# B gramatica'); s=s[:a]+s[b:]   # pula a curva de aprendizado, que e lenta
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s,'r4','exec'))
D=dict(y=y,te=te,e=e,lid=lid,yb=yb,lb=lb,c=c,cb=cb,cn=cn,XV=XV,Xb=Xb,nv=list(nv),W0=W0,WP=WP,WN=WN,CH=list(CH),EV0=np.column_stack([E0[k] for k in ev]),EVP=np.column_stack([EP[k] for k in ev]),EVN=np.column_stack([EN[k] for k in ev]),evn=list(ev),e0=e0,ep=ep,en=en,j0=j0,jp=jp,jn=jn,im0=im0,imb=imb,imn=imn,TO=TO,ig=ig,vw=vw,yt=yt,dia=dia,du=du,K=K,F0=F0,Fb=Fb,Fn=Fn,T=T,Tb=Tb,npb=npb,L0=L0,LP=LP,LN=LN,ani=ani,GR=list(GR_),gs=np.column_stack([gs_[k] for k in GR_]),gb=np.column_stack([G_b[k] for k in GR_]),gn=np.column_stack([gn_[k] for k in GR_]),wd=[len(q) for q in wd],lidn=lidn,B={k:np.asarray(q) for k,q in B.items()},BN={k:np.asarray(q) for k,q in BN.items()})
pickle.dump(D,open('/tmp/ml/cache4.pkl','wb')); print({k:getattr(q,'shape',len(q) if hasattr(q,'__len__') else q) for k,q in D.items()})
