# ritmo da fala (em silabas, para comparar ingles e portugues), pausa na fala, e a voz lendo a tela
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/ml/run/relacoes8.py').read().split("R2={'pergunta'")[0])
sl=lambda t:sum(max(1,len(re.findall(r"[aeiouyà-ÿ]+",re.sub(r"e$","",w) if len(w)>3 else w))) for w in re.findall(r"[a-zà-ÿ']+",t))
def rit(q,V,D_):
    s3=np.full(len(V),np.nan); gap=np.full(len(V),np.nan); cont=np.zeros(len(V))
    for i,x in enumerate(V):
        d=D.get(q+str(x)); 
        if not d or not D_[i][5]: continue
        W=d['w']; p=re.findall(r"[^\s]+",d['t']); k=[j for j,w in enumerate(W) if w[0]<3]; s3[i]=sl(' '.join(p[:len(k)]).lower())/3; t=[w for w in W if w[0]<4.5]; g=[b[0]-a[1] for a,b in zip(t[:-1],t[1:])]+([4.5-t[-1][1]] if t else []); gap[i]=max(g) if g else 9
    return s3,gap
r0,g0_=rit('0',v0,D0); r1,g1_=rit('1',vb_,D1)
print('RITMO em silabas por segundo nos 3 primeiros segundos'); [prt(f'{a} a {b}',(r0>=a)&(r0<b),(r1>=a)&(r1<b)) for a,b in((0,1.5),(1.5,2.5),(2.5,3.5),(3.5,4.5),(4.5,5.5),(5.5,12))]
print('MAIOR PAUSA na fala entre 0 e 4,5 s'); [prt(n_,(g0_>=a)&(g0_<b),(g1_>=a)&(g1_<b)) for n_,a,b in(('sem pausa (menos de 0,3 s)',-9,.3),('0,3 a 0,8 s',.3,.8),('0,8 a 1,5 s',.8,1.5),('mais de 1,5 s',1.5,10))]
X_a=lambda V,E,F,M,i:np.hstack([V[i],np.column_stack([E[i],F[i],sit(M)[i]]).astype(float)])
for n_,a,b in(('fala rapido (4,5+ silabas/s)',r0>=4.5,r1>=4.5),('sem pausa maior que 0,3 s',g0_<.3,g1_<.3),('a voz le a tela',ig0>.45,ig1>.45)):
    k0,k1=(np.where(f0_&np.isfinite(r0))[0],np.where(f1_&np.isfinite(r1))[0]) if 'le a tela' not in n_ else (np.where(f0_&F0&np.isfinite(ig0))[0],np.where(f1_&Fb&np.isfinite(ig1))[0]); s_=lambda z:(z.mean()*100,z.std()/len(z)**.5*100); u,su=s_(aipw(X_a(V0,EV0,F0,M0,k0),a[k0].astype(float),y[k0]-1.)); v_,sv_=s_(aipw(X_a(VP,EVP,Fb,MP,k1),b[k1].astype(float),yb[k1]-1.)); G,sg=cz(u,su,v_,sv_); print(f'  EFEITO com o mesmo visual, som e frase: {n_:32s} {u:+.0f}|{v_:+.0f} juntas {G:+.1f} +-{sg:.1f}')
print('RITMO dentro de cada tipo: rapido (4,5+) menos lento (ate 2,5)'); [print(f'   {k:18s} {sal(y,a&(r0>=4.5))-sal(y,a&(r0<2.5)):+.0f}|{sal(yb,b&(r1>=4.5))-sal(yb,b&(r1<2.5)):+.0f} (n {(a&(r0>=4.5)).sum()}/{(b&(r1>=4.5)).sum()})') for k,a,b in(('com conflito',XV[:,0]>0,Xb[:,0]>0),('sem conflito',XV[:,0]==0,Xb[:,0]==0),('com frase',F0,Fb),('sem frase',~F0,~Fb),('cenario vazio',XV[:,5]==0,Xb[:,5]==0))]
print('exemplos: tela || voz (le a tela)'); r=np.random.default_rng(1); [print('  ',y[i],t0[i][:70],'||',s0_[i][:80]) for i in r.permutation(np.where(f0_&F0&(ig0>.45))[0])[:14]]
N=json.load(open('/tmp/ml/falas/nossas.json')); L=[]
for k,d in N.items():
    W=d.get('w') or []; p=re.findall(r"[^\s]+",d['t']); n3=len([w for w in W if w[0]<3]); t=[w for w in W if w[0]<4.5]; g=[b[0]-a[1] for a,b in zip(t[:-1],t[1:])]+([4.5-t[-1][1]] if t else [4.5]); L.append((k,sl(' '.join(p[:n3]).lower())/3,max(g),W[0][0] if W else 9))
q=np.array([l[1] for l in L]); print(f'NOSSOS ({len(L)}): silabas/s nos 3 primeiros segundos: mediana {np.median(q):.1f}; abaixo de 2,5: {(q<2.5).mean()*100:.0f}%; 4,5 ou mais: {(q>=4.5).mean()*100:.0f}%; pausa maior que 0,8 s: {(np.array([l[2] for l in L])>.8).mean()*100:.0f}%'); print('  novos:',[(l[0],round(l[1],1),round(l[2],1)) for l in L if l[0][-2:] in('SA',)])
mp={l[0]:l for l in L}; kk=[(i,mp[str(k[0])]) for i,k in enumerate(K) if str(k[0]) in mp]; ii=np.array([a for a,_ in kk]); q2=np.array([b[1] for _,b in kk]); g2=np.array([min(b[2],4) for _,b in kk]); a_=np.isfinite(ig[ii]); C_=np.column_stack([np.ones(a_.sum()),rankdata(dia[ii][a_]),rankdata(du[ii][a_])]); rz=lambda x:x-C_@np.linalg.lstsq(C_,x,rcond=None)[0]; b_=np.isfinite(yt[ii]); print(f'  no nosso Instagram (n {a_.sum()}): ritmo x views {np.corrcoef(rz(rankdata(q2[a_])),rz(rankdata(vw[ii][a_])))[0,1]:+.2f}, x nao pular {np.corrcoef(rz(rankdata(q2[a_])),rz(rankdata(-ig[ii][a_])))[0,1]:+.2f}; YouTube (n {b_.sum()}) x fica {spearmanr(q2[b_],yt[ii][b_])[0]:+.2f}; pausa x nao pular {np.corrcoef(rz(rankdata(g2[a_])),rz(rankdata(-ig[ii][a_])))[0,1]:+.2f}, YouTube {spearmanr(g2[b_],yt[ii][b_])[0]:+.2f}')
