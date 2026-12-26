"""Ganho de verdade ou sorte? Pedido do Lucas (26/12, 13h21). Tres provas sobre todas as contas ja medidas:
1) mesmos videos, canais sorteados de novo mil vezes; 2) escolhe o vencedor (ou a mistura) em metade dos canais e mede na outra metade; 3) respostas embaralhadas: ate onde se chega no chute.
Uso: ALVO=estouro python real_ou_sorte.py"""
import warnings; warnings.filterwarnings('ignore')
import estouro_busca as EB,estouro_mistura as MIS
from estouro_dados import *
def ganhos(Z,certo=None):   # Z: contas x mesas x 6; quanto dos 5 comuns o certo vence
    if certo is None: a=Z[:,:,:1]; b=Z[:,:,1:]; return ((a>b)+.5*(a==b)).mean(2)
    a=np.take_along_axis(Z,certo[None,:,None].repeat(len(Z),0),2); return (((a>Z)+.5*(a==Z)).sum(2)-.5)/(Q-1)
def corre(d,Z,N,base,rodadas=300,misturas=24,sem=0):
    r=np.random.default_rng(sem); u,c=np.unique(d.canal,return_inverse=True); nc=len(u); W=ganhos(Z); G=np.stack([np.bincount(c,w,minlength=nc) for w in W],1); n=np.bincount(c,minlength=nc).astype(float); ac=W.mean(1); o=np.argsort(-ac); ib=N.index(base); out={}
    P=r.multinomial(nc,np.ones(nc)/nc,1000).astype(float); A=(P@G)/(P@n)[:,None]; dif=A-A[:,ib:ib+1]; out['contra '+base]=[dict(conta=N[j],acerto=float(ac[j]),vantagem=float(ac[j]-ac[ib]),de=float(np.quantile(dif[:,j],.025)),ate=float(np.quantile(dif[:,j],.975)),chance_de_ser_melhor=float((dif[:,j]>0).mean())) for j in o[:14]]
    def metades(G_):
        a_,b_,q_,esc=[],[],[],collections.Counter()
        for _ in range(rodadas): m=r.random(nc)<.5; x=G_[m].sum(0)/n[m].sum(); y=G_[~m].sum(0)/n[~m].sum(); j=int(x.argmax()); a_.append(x[j]); b_.append(y[j]); q_.append(y[ib]); esc[N[j]]+=1
        return dict(na_metade_que_escolheu=float(np.mean(a_)),na_outra_metade=float(np.mean(b_)),a_conta_de_base_na_outra=float(np.mean(q_)),vantagem_real=float(np.mean(np.array(b_)-q_)),erro=float(np.std(np.array(b_)-q_)),mais_escolhidas=esc.most_common(6))
    out['melhor sozinha: escolhe e confere']=metades(G)
    def mist(Zx,ganha):
        L=[]
        for _ in range(misturas):
            m=(r.random(nc)<.5)[c]; e=escolhe(Zx[:,m],ganha[:,m] if ganha is not None else None); s=Zx[e].sum(0)[None]; w=ganhos(s)[0]; L.append((w[m].mean(),w[~m].mean(),W0[~m].mean() if ganha is None else 0,len(e)))
        L=np.array(L); return dict(na_metade_que_escolheu=float(L[:,0].mean()),na_outra_metade=float(L[:,1].mean()),a_conta_de_base_na_outra=float(L[:,2].mean()),vantagem_real=float((L[:,1]-L[:,2]).mean()),erro=float((L[:,1]-L[:,2]).std()),vezes_que_ganhou=float((L[:,1]>L[:,2]).mean()),contas_na_mistura=float(L[:,3].mean()))
    def escolhe(z,_=None,passos=14,ini=4):
        g=ganhos(z).mean(1); e=list(np.argsort(-g)[:ini]); s=z[e].sum(0); top=np.argsort(-g)[:60]
        for _ in range(passos):
            v=ganhos(s[None]+z[top]).mean(1); j=int(v.argmax())
            if v[j]<=ganhos(s[None]).mean()+1e-5: break
            e.append(int(top[j])); s=s+z[top[j]]
        return e
    W0=W[ib]; out['mistura: escolhe e confere']=mist(Z,None)
    # respostas embaralhadas: em cada mesa, um dos 6 vira 'certo' por sorteio
    b1,b2,m1,m2=[],[],[],[]
    for t in range(12):
        cer=r.integers(0,Q,Z.shape[1]); Zf=np.take_along_axis(Z,np.stack([(np.arange(Q)[None]+cer[:,None])%Q for _ in range(1)])[0][None].repeat(len(Z),0),2); Wf=ganhos(Zf); m=(r.random(nc)<.5)[c]; x,y=Wf[:,m].mean(1),Wf[:,~m].mean(1); j=int(np.abs(x-.5).argmax()); b1.append(.5+abs(x[j]-.5)); b2.append(.5+np.sign(x[j]-.5)*(y[j]-.5)); e=escolhe(Zf[:,m]); w=ganhos(Zf[e].sum(0)[None])[0]; m1.append(w[m].mean()); m2.append(w[~m].mean())
    out['respostas embaralhadas']=dict(melhor_de_todas_na_metade_que_escolheu=float(np.mean(b1)),melhor_de_todas_na_outra=float(np.mean(b2)),mistura_na_metade_que_escolheu=float(np.mean(m1)),mistura_na_outra=float(np.mean(m2)),pior_caso_mistura_na_outra=float(np.max(m2))); return out
if __name__=='__main__':
    d=EB.dados(); N,Z=MIS.notas(d); q=[j for j,n in enumerate(N) if not n.startswith(('mistura','alvoalg'))]; N=[N[j] for j in q]; Z=Z[q].astype(np.float32); base=next(x for x in('LightGBM__tudo','r1 LightGBM__tudo') if x in N); diz(len(N),'contas,',d.ng,'mesas,',len(set(d.canal.tolist())),'canais'); R=corre(d,Z,N,base); EB.grava('real_ou_sorte',dict(contas=len(N),**R)); print(json.dumps(R,ensure_ascii=False,indent=1))
