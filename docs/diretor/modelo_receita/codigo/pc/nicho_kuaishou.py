"""O que rende view e inscrito so nos canais parecidos com o nosso: animacao, ciencia, historia, coisas estranhas (Kuaishou). Uso: ALVO=seguir python nicho_kuaishou.py | ALVO=viewsk ..."""
import sys,json,os
import padroes as P,numpy as np,seguir_base as SB
s=P.Serie(None); s.S=None; Z=np.load(SB.k('cat.npz'))['K']; nm=json.load(open(SB.k('cat_nomes.json'),encoding='utf-8')); B=SB.Kuai(); K1=Z[s.lin,1]; K0=Z[s.lin,0]; R={}
G={'animacao':['动画'],'ciencia, historia, estranho':['科学','历史','异事','异象','小众新奇文化','心理猎奇','前沿科技'],'tudo junto':['动画','科学','历史','异事','异象','小众新奇文化','心理猎奇','前沿科技']}; cod={n:[int(k[2:]) for k,v in nm.items() if k.startswith('1_') and v==n] for L in G.values() for n in L}; e=s.V[s.c]/np.bincount(s.c,minlength=s.nc)[s.c]; TR={'tema 二次元':'tema anime','os 3 mais parecidos renderam ALTO':'parecido com os que renderam','repete o que ja rendeu (previsao) ALTO':'repete o que ja rendeu'}
for g,L in G.items():
    c=[x for n in L for x in cod[n]]; m=np.isin(K1,c); fr=np.bincount(s.c,m,minlength=s.nc)/np.bincount(s.c,minlength=s.nc); z=(fr>=.4)[s.c]; O=[]; print(f'\n== {P.QUAL} | {g}: {int((fr>=.4).sum())} canais, {int(z.sum())} videos')
    for i,n in enumerate(s.N):
        k=s.F[i]&z
        if k.sum()<120 or n.startswith(('tema ','subtema ')): continue
        t=s.mede(k,z,e); b=s.mede(k,z&s.p,e); O.append((t['z'],n,t,b))
    O.sort(key=lambda x:-x[0]); R[g]=[(n,t['vezes'],t['erro'],t['videos'],b['vezes'],b['erro']) for _,n,t,b in O]; f=lambda L:' | '.join(f"{TR.get(n,n)} {t['vezes']:.2f}+-{t['erro']:.2f} (conf {b['vezes']:.2f}, {t['videos']})" for _,n,t,b in L); print('+',f([x for x in O if x[0]>1.9][:26])); print('-',f([x for x in O if x[0]<-1.9][-22:]))
json.dump(R,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
