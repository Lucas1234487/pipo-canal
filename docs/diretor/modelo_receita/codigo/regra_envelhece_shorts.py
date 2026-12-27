"""As regras dos shorts valem em outra epoca? TikTok, junho a setembro de 2024 contra outubro de 2024 a janeiro de 2025, sempre dentro do canal. Partes 0 a 3.
Mesma pergunta de regra_envelhece.py (videos longos). Faz tt_band.npz na primeira vez (precisa de pc/estouro_regras.py e das bases). Rodar: python3 regra_envelhece_shorts.py"""
import os,sys
ARQ=os.environ.get('BAND','/tmp/r12/tt_band.npz')
if not os.path.exists(ARQ):
    import numpy as np; os.environ.setdefault('PIPO_ML','/tmp/pm'); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'pc')); import estouro_regras as ER; F,N,G,c,fd,y,y3,no=ER.bandeiras(); A=np.load('/tmp/pm/estouro/alvo.npz'); R=np.where(A['sel'])[0]; q=R[np.where(A['fold'][R]<4)[0]]; os.makedirs(os.path.dirname(ARQ),exist_ok=True); np.savez(ARQ,F=np.packbits(F,axis=1),N=np.array(N),G=np.array(G),c=c,fd=fd,y3=y3,q=q)
import numpy as np
Z=np.load(ARQ,allow_pickle=True); C=np.load('/tmp/pm/estouro/chave.npz'); q=Z['q']; n=len(q); F=np.unpackbits(Z['F'],axis=1)[:,:n].astype(bool); N=[str(x) for x in Z['N']]; G=[str(x) for x in Z['G']]; c=Z['c'].astype(np.int64); y=Z['y3'].astype(bool); m=C['ct'][q].astype('datetime64[M]').astype(int); m-=m.min()
_,c=np.unique(c,return_inverse=True); ch=np.unique(c*20+m,return_inverse=True)[1]; nk=np.bincount(ch); sk=np.bincount(ch,y); nc=np.bincount(c); sc=np.bincount(c,y); pc=(sc+.5)/(nc+12); e=((sk[ch]-y)+12*pc[c])/((nk[ch]-1)+12)
def ef(k): o=np.array([(y&f&k).sum() for f in F],float); s=np.array([e[f&k].sum() for f in F]); b=(y&k).sum()/e[k].sum(); return np.log(np.maximum(o,1)/np.maximum(s,1e-9)/b),1/np.sqrt(np.maximum(o,1)),o
ep={'jun a set/24':m<=3,'out/24 a jan/25':m>=4}; E={k:ef(v) for k,v in ep.items()}; a,b=E['jun a set/24'],E['out/24 a jan/25']; conteudo=np.array([g_ not in('memo','hist') for g_ in G]); g=(a[2]>=60)&(b[2]>=60)
print('grupos',{x:G.count(x) for x in dict.fromkeys(G)})
for nome,g2 in(('todas',g),('so conteudo (sem memoria do canal)',g&conteudo)):
    x,z=a[0][g2],b[0][g2]; v=np.cov(x,z)[0,1]/np.sqrt((x.var()-(a[1][g2]**2).mean())*(z.var()-(b[1][g2]**2).mean())); f=np.abs(x/a[1][g2])>3; w=1/(a[1][g2]**2+b[1][g2]**2); inc=(w*x*z).sum()/((w*x*x).sum()-(w*a[1][g2]**2).sum()); print(nome,g2.sum(),f'correlacao {np.corrcoef(x,z)[0,1]:.2f} (sem ruido {min(v,1):.2f}) | {f.sum()} fortes: {100*np.mean(np.sign(x[f])==np.sign(z[f])):.0f}% mesmo lado, {100*np.mean((np.sign(x[f])==np.sign(z[f]))&(np.abs(z[f]/b[1][g2][f])>2)):.0f}% continuam claras | sobra {100*inc:.0f}%')
o=np.argsort((b[0]-a[0])/np.sqrt(a[1]**2+b[1]**2)); o=o[np.isin(o,np.where(g)[0])]
print('perderam forca'); [print(f'  {N[i]:<46}{np.exp(a[0][i]):5.2f} -> {np.exp(b[0][i]):5.2f}  ({(b[0][i]-a[0][i])/np.hypot(a[1][i],b[1][i]):+.1f})') for i in o[:14]]
print('ganharam forca'); [print(f'  {N[i]:<46}{np.exp(a[0][i]):5.2f} -> {np.exp(b[0][i]):5.2f}  ({(b[0][i]-a[0][i])/np.hypot(a[1][i],b[1][i]):+.1f})') for i in o[-14:]]
print('padroes do caderno'); 
for t in('15 palavras','5 a 7','casal','bebe','quente','foto','carrossel','choro','chorando','rindo','riso','curtas','ele, ela','resposta','responder','primeira pessoa','3 min','embalo','continua'):
    for i,x in enumerate(N):
        if t in x.lower() and g[i]: print(f'  {x:<46}{np.exp(a[0][i]):5.2f} -> {np.exp(b[0][i]):5.2f}')
