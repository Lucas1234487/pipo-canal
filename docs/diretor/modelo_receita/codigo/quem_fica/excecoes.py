import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from soma import *
n=list(B); XX=np.stack([B[k] for k in n],1).astype(float); PES=np.log([1.87,1.49,1.76,1.98,1.47,1.54,2.20,1.05,1.32,1.18,1.59,1.16]); sc=XX@PES; q1,q2=np.percentile(sc[lid],[35,70]); g2=prep(np.hstack([A_,Ez]),tr0); ZZ=g2(np.hstack([A_,Ez])); nn=na+ne; tem_e=lid&e
import pickle; R=pickle.load(open('/tmp/ml/gp/evolui.pkl','rb')); print('formulas testadas pela evolucao:',sum(int(r[1].split()[0]) for r in R))
for nome,k in(('POUCOS padroes e mesmo assim segura (x solta)',tem_e&(sc<=q1)),('MUITOS padroes e mesmo assim solta (x segura)',tem_e&(sc>=q2))):
    a,b=k&me,k&~me; L=[(AUC(y[a]==2,ZZ[a,j]),AUC(y[b]==2,ZZ[b,j]),m) for j,m in enumerate(nn)]; L=[l for l in L if (l[0]-.5)*(l[1]-.5)>0]; L.sort(key=lambda l:-min(abs(l[0]-.5),abs(l[1]-.5))); print(f'\n{nome}: n {k.sum()} seguram {(y[k]==2).sum()} soltam {(y[k]==0).sum()}\n   mais disso em quem SEGURA: '+'; '.join(f'{m} {p:.2f}/{q:.2f}' for p,q,m in L if p>.5)[:900]+'\n   mais disso em quem SOLTA: '+'; '.join(f'{m} {p:.2f}/{q:.2f}' for p,q,m in L if p<.5)[:900])
print('\nTRUQUE/MAGICA e CENA CLARA, por faixa: segura/solta'); 
for m in('tela: truque ou magica','tela: cena clara e colorida','tela: cena escura','tela: esporte'):
    x=ZZ[:,nn.index(m)]; qs=np.percentile(x[tr0],[0,25,50,75,90,100]); print(f'  {m:32s}',' | '.join(f'{(y[(x>=a)&(x<=b)&te]==2).mean()*100:.0f}/{(y[(x>=a)&(x<=b)&te]==0).mean()*100:.0f}' for a,b in zip(qs[:-1],qs[1:])),'(so na prova: 25% mais baixos ... 10% mais altos)')
t_=ZZ[:,nn.index('tela: truque ou magica')]; cl=ZZ[:,nn.index('tela: cena clara e colorida')]; import json as js; js.dump({'magica':[str(a) for a in v[np.argsort(-np.where(y==2,t_,-9))[:14]]],'clara':[str(a) for a in v[np.argsort(-np.where(y==0,cl,-9))[:14]]]},open('/tmp/ml/ver_ids.json','w')); print(str(v[0]))
h2=np.where(F0&(y==2)&(B['frase com quando/POV/se']|B['frase com familia/relacao']|B['frase fala com voce'])&(XX[:,1]>0))[0]; r_=np.random.default_rng(2); print('\nFRASES que seguram (so para aprender a forma)'); [print('  -',T[j][:105]) for j in r_.choice(h2,26,replace=False)]
