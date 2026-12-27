"""Quantos longos por semana? Views de cada video conforme o ritmo do canal, comparando so dentro do mesmo canal e do mesmo ano (YouNiverse, ingles, ate 2019).
Corrige idade e duracao do video. Partes 0 a 3 dos canais; a 4 continua trancada. Rodar: python3 ritmo_dos_longos.py"""
import numpy as np,sys,os; os.environ.setdefault('PIPO_ML','/tmp/pm'); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'pc')); P=os.path.join(os.environ['PIPO_ML'],'longo/'); Z=np.load(P+'longo.npz'); D={k:Z[k] for k in ('canal','data','coleta','dur','views','cat')}; import longo_dados as LD; q,r,c=LD.razao(D); ca=D['canal'][q]; dt=D['data'][q].astype(int); v=D['views'][q]; ct=D['cat'][q]; n=len(q); import hashlib; u=np.unique(ca); fd=np.array([int(hashlib.md5(str(x).encode()).hexdigest(),16)%5 for x in u])[np.searchsorted(u,ca)]
ini=np.r_[0,np.where(np.diff(c))[0]+1,n]; d8=D['dur'][q]
# quantos videos do canal na janela de 28 dias em volta (inclui curtos de 1 min+): ritmo local; e as views de cada um, dentro do mesmo canal
lo=np.empty(n,int); hi=np.empty(n,int)
for a,b in zip(ini[:-1],ini[1:]): t=dt[a:b]; lo[a:b]=a+np.searchsorted(t,t-28); hi[a:b]=a+np.searchsorted(t,t+28,'right')
rit=(hi-lo)/8.; ed=np.isin(ct,['Education','Science & Technology','Film and Animation','Entertainment'])
lv=np.log(v+10); idade=(D['coleta'][q]-D['data'][q]).astype(int)
fx=[(0,.75),(.75,1.5),(1.5,2.5),(2.5,3.5),(3.5,5),(5,9)]; no=['ate 0,75','0,75 a 1,5 (1)','1,5 a 2,5 (2)','2,5 a 3,5 (3)','3,5 a 5 (4)','5 a 9 (7)']
an=D['data'][q].astype('datetime64[Y]').astype(int)
for nome,m in(('todos',np.ones(n,bool)),('educacao, ciencia, animacao e entretenimento',ed)):
    m=m&(fd<4)&(rit<9)&(idade>=90); k=np.where(m)[0]; cc=np.unique(c[k]*100+(an[k]-40),return_inverse=True)[1]; gc=np.unique(c[k],return_inverse=True)[1]; X=np.column_stack([(rit[k]>=a)&(rit[k]<b) for a,b in fx]).astype(float); X=np.column_stack([X[:,[0,1,3,4,5]],np.log(idade[k]),np.log(d8[k])]); y=lv[k]; nc=np.bincount(cc); f=lambda z:z-(np.bincount(cc,z)/nc)[cc]; Xd=np.column_stack([f(X[:,j]) for j in range(X.shape[1])]); yd=f(y); A=Xd.T@Xd; b=np.linalg.solve(A,Xd.T@yd); e=yd-Xd@b; G=np.array([np.bincount(gc,Xd[:,j]*e) for j in range(len(b))]); V=np.linalg.inv(A)@(G@G.T)@np.linalg.inv(A); se=np.sqrt(np.diag(V)); b2=np.insert(b[:5],2,0); s2=np.insert(se[:5],2,0); print(nome); [print(f'   {no[j]:<18} {np.exp(b2[j]):.2f}x +- {np.exp(b2[j])*s2[j]:.2f} | views por semana {np.exp(b2[j])*(sum(fx[j])/2 if j else .5)/2:.2f}x') for j in range(6)]
