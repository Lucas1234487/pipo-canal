# padroes de sim/nao, um descontando o outro; depois as combinacoes; depois os nossos
from estranho import *; import io,contextlib,itertools; from statsmodels.api import Logit,add_constant
Ez,ne=exotico(c,f,w); nz=lambda n:Ez[:,ne.index(n)]; A_,na=nomeadas(c,f,w); an=lambda n:A_[:,na.index(n)]; lid=np.array([a in D for a in v]); tr0=np.where(tr)[0]
corte=lambda x,q:np.nanpercentile(x[tr0],q); gg=lambda L:np.max([an('tela: '+q) for q in L],0); gl=gg(['pessoa falando para a camera','rosto de perto','grupo de pessoas','crianca','cena de filme ou TV','esporte','desenho animado 2D'])-gg(['paisagem','agua','objeto isolado','carro ou moto','natureza, inseto ou planta','estatua ou pintura antiga','comida','espaco e planetas']); PER=gl>np.median(gl[tr0]); F0=np.array([len(re.sub(r'\W','',t))>=8 for t in T])
B={'frase desde o 1o quadro':F0,'frase com 6+ palavras':F0&(np.array([len(q) for q in wd])>=6),'frase fala com voce':np.array([bool(re.search(W['pessoa que fala com voce'],t.lower())) for t in T]),'frase com quando/POV/se':np.array([bool(re.search(r'\b(when|pov|if|quando|se|cuando|si)\b',t.lower())) for t in T]),'frase com familia/relacao':np.array([bool(re.search(W['familia e relacao (mae, avo, marido, amigo, chefe, crianca)'],t.lower())) for t in T]),
 'som alto ja em 0,2 s':f[:,NOMES.index('db_0.2s')]>corte(f[:,NOMES.index('db_0.2s')],50),'som comeca forte e depois baixa':nz('vol: 1o segundo / resto')>corte(nz('vol: 1o segundo / resto'),50),'musica com batida marcada':nz('ataque: forca da batida')>corte(nz('ataque: forca da batida'),60),'mistura coisas que nao andam juntas':np.nan_to_num(Q['combinacao rara de elementos'],nan=-9)>corte(Q['combinacao rara de elementos'],60),'visual entre dois mundos':Q['mistura de dois mundos']>corte(Q['mistura de dois mundos'],60),
 'movimento em rajada (para e anda)':nz('mov: Gini (concentrado?)')>corte(nz('mov: Gini (concentrado?)'),60),'gente/personagem em vez de lugar/objeto':PER}
if __name__=='__main__':
    n=list(B); X=np.stack([B[k] for k in n],1).astype(float); print('\n\n=== PADROES DE SIM/NAO (so videos com texto lido:',lid.sum(),')'); print('tem x nao tem: % que segura / % que solta | peso DESCONTANDO os outros (vezes mais chance), metade A, metade B+prova'); q=lid&e
    m=lambda k:Logit((y[k]==2).astype(float),add_constant(X[k])).fit_regularized(alpha=.5,disp=0).params[1:]; mA,mB=m(q&M['A']),m(q&(M['B']|te)); fl=Logit((y[q]==2).astype(float),add_constant(X[q])).fit(disp=0)
    for j,k in enumerate(n): h=X[:,j]>0; g_=lambda z,a:(y[z&lid]==a).mean()*100; print(f'  {k:38s} {h[lid].mean()*100:3.0f}% dos videos | {g_(h,2):2.0f}/{g_(h,0):2.0f} x {g_(~h,2):2.0f}/{g_(~h,0):2.0f} | {np.exp(mA[j]):.2f} {np.exp(mB[j]):.2f} | junto {np.exp(fl.params[j+1]):.2f} p {fl.pvalues[j+1]:.4f}{"  <<<" if (mA[j]>0)==(mB[j]>0) and fl.pvalues[j+1]<.02 else ""}')
    s_=X.sum(1); print('\nquantos padroes ao mesmo tempo -> segura / solta'); 
    for a,b in((0,1),(2,3),(4,4),(5,5),(6,6),(7,7),(8,12)): k=lid&(s_>=a)&(s_<=b); print(f'  {a}-{b}: n {k.sum():4d} | {(y[k]==2).mean()*100:3.0f}% segura {(y[k]==0).mean()*100:3.0f}% solta | so na prova {(y[k&te]==2).mean()*100:3.0f}/{(y[k&te]==0).mean()*100:3.0f} (n {(k&te).sum()})')
    print('\nRECEITAS curtas (2 a 4 padroes), achadas na metade A, conferidas na B e na prova'); R=[]
    for q_ in(2,3,4):
        for cc in itertools.combinations(range(len(n)),q_):
            k=lid&X[:,cc].all(1); a=k&M['A']; 
            if a.sum()<22: continue
            R.append(((y[a]==2).mean()-(y[a]==0).mean()-.55/np.sqrt(a.sum()),cc,k))
    R.sort(key=lambda r:-r[0]); us=[]; 
    for sc,cc,k in R:
        if any(len(set(cc)&set(u))>=2 for u in us): continue
        us.append(cc); o=k&~M['A']; print(f'  segura {(y[o]==2).mean()*100:3.0f}% solta {(y[o]==0).mean()*100:3.0f}% (n {o.sum()}; na busca {(y[k&M["A"]]==2).mean()*100:.0f}/{(y[k&M["A"]]==0).mean()*100:.0f}) = '+' + '.join(n[j] for j in cc))
        if len(us)>=9: break
