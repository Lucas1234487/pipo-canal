# conta simples v2: escolhe itens e pontos inteiros na base 0 (validacao cruzada), prova no PC
import warnings,re,pickle; warnings.filterwarnings('ignore'); s=open('/tmp/ml/run/frases2.py').read().split("for n_ in M0:\n    a,b=M0[n_][i0]")[0]; exec(s)
IT={k:(np.asarray(v[0],bool),np.asarray(v[1],bool),v[2]) for k,v in AC.items()}
for k in('"POV: voce..."','FALA de alguem entre aspas','SITUACAO (qualquer uma das 5 primeiras)','tenta e nao consegue','"Todo mundo / toda vez / ninguem"','situacao + virada','pergunta com ?','amor, saudade, beleza','longa sem situacao, sem voce, sem fala (9+)','fala (aspas ou nome:)'): IT['F '+k]=(M0[k]&F0,MP[k]&Fb,None)
IT['F situacao ou fala']=((sit(M0)|M0['fala (aspas ou nome:)'])&F0,(sit(MP)|MP['fala (aspas ou nome:)'])&Fb,None); IT['F situacao, fala, tentando ou todo mundo']=((sit(M0)|M0['fala (aspas ou nome:)']|M0['tenta e nao consegue']|M0['"Todo mundo / toda vez / ninguem"'])&F0,(sit(MP)|MP['fala (aspas ou nome:)']|MP['tenta e nao consegue']|MP['"Todo mundo / toda vez / ninguem"'])&Fb,None); IT['F 5+ palavras']=(F0&(n0>=5),Fb&(nb>=5),None)
IT['frase + fala logo']=(F0&(e0==0),Fb&(ep==0),Fn&(en==0)); IT['arranque depois de 1,5 s']=None
def arr(M_):
    r=np.zeros(len(M_),bool)
    for i,m in enumerate(M_): r[i]=any(m[t]=='M' and m[t-1]!='M' and m[t-2]!='M' and '.' in(m[t-1],m[t-2]) for t in range(3,10))
    return r
IT['arranque depois de 1,5 s']=(arr(L0[1]),arr(LP[1]),arr(LN[1])); IT['pausa parada no meio (som baixo e imagem parada)']=(((L0[0][:,2:7]!='A')&(L0[1][:,2:7]=='.')).any(1),((LP[0][:,2:7]!='A')&(LP[1][:,2:7]=='.')).any(1),((LN[0][:,2:7]!='A')&(LN[1][:,2:7]=='.')).any(1)); IT['conflito forte']=(gs[:,0]>np.percentile(gs[:,0],85),gb[:,0]>np.percentile(gs[:,0],85),None); IT['meme forte']=(gs[:,2]>np.percentile(gs[:,2],85),gb[:,2]>np.percentile(gs[:,2],85),None); IT['cenario vazio forte']=(gs[:,5]>np.percentile(gs[:,5],80),gb[:,5]>np.percentile(gs[:,5],80),None)
nm=list(IT); A=np.column_stack([IT[k][0] for k in nm]).astype(float); P=np.column_stack([IT[k][1] for k in nm]).astype(float); eu=yb!=1; au=lambda Y,X:roc_auc_score(Y==2,X)
r=np.random.default_rng(3); I=np.where(e)[0]; fo=r.permutation(len(I))%4
def nota(S,A_,Y): return au(Y,S)
sel=[]; S=np.zeros(len(y)); best=.5; hist=[]
for passo in range(16):
    c_=[]
    for j in range(len(nm)):
        if any(j==a for a,_ in sel): continue
        for p in(-2,-1,1,2):
            q=S+p*A[:,j]; v_=np.mean([au(y[I[fo==k]],q[I[fo==k]]) for k in range(4)])-.4*np.std([au(y[I[fo==k]],q[I[fo==k]])-au(y[I[fo==k]],S[I[fo==k]]+1e-9*r.random((fo==k).sum())) for k in range(4)]); c_.append((v_,j,p))
    v_,j,p=max(c_)
    if v_<best+.0015: break
    best=v_; sel.append((j,p)); S=S+p*A[:,j]; hist.append((nm[j],p,au(y[e],S[e]),au(yb[eu],(P[:,[a for a,_ in sel]]*np.array([b for _,b in sel])).sum(1)[eu])))
print('CONTA v2 (escolhida so na base 0). item, pontos, acerto acumulado base | PC'); [print(f'  {p:+d}  {n_:52s} {a:.3f} | {b:.3f}') for n_,p,a,b in hist]
SP=(P[:,[a for a,_ in sel]]*np.array([b for _,b in sel])).sum(1); velho=lambda X:(X>0).sum(1); print(f'conta antiga de 13 itens: base {au(y[e],velho(XV)[e]):.3f} | PC {au(yb[eu],velho(Xb)[eu]):.3f}')
q=np.percentile(S,[0,15,35,55,75,90,100]); print('pontos: '+' | '.join(f'{a:+.0f} a {b:+.0f}: base {(y[(S>=a)&(S<=b)]==2).mean()*100:.0f}/{(y[(S>=a)&(S<=b)]==0).mean()*100:.0f} PC {(yb[(SP>=a)&(SP<=b)]==2).mean()*100:.0f}/{(yb[(SP>=a)&(SP<=b)]==0).mean()*100:.0f} (n {((S>=a)&(S<=b)).sum()}/{((SP>=a)&(SP<=b)).sum()})' for a,b in zip([q[0]]+[t+1 for t in q[1:-1]],q[1:]) if b>=a))
# inverso: escolher no PC e provar na base 0, para ver quais itens saem nas duas
def escolhe(A_,Y,max_=12):
    I=np.where(Y!=1)[0]; fo=np.random.default_rng(5).permutation(len(I))%4; S=np.zeros(len(Y)); sel=[]; best=.5
    for _ in range(max_):
        c_=[(np.mean([au(Y[I[fo==k]],(S+p*A_[:,j])[I[fo==k]]) for k in range(4)]),j,p) for j in range(len(nm)) if not any(j==a for a,_ in sel) for p in(-1,1)]; v_,j,p=max(c_)
        if v_<best+.002: break
        best=v_; sel.append((j,p)); S=S+p*A_[:,j]
    return sel
s2=escolhe(P,yb); S3=(A[:,[a for a,_ in s2]]*np.array([b for _,b in s2])).sum(1); print(f'\nescolhendo no PC e provando na base: {au(y[e],S3[e]):.3f}. itens: '+' | '.join(f'{b:+d} {nm[a]}' for a,b in s2)); s3=escolhe(np.vstack([A,P]),np.r_[y,yb],14); print('escolhendo nas duas juntas: '+' | '.join(f'{b:+d} {nm[a]}' for a,b in s3)); pickle.dump(dict(sel=sel,nm=nm,s2=s2,s3=s3),open('/tmp/ml/conta2.pkl','wb'))
