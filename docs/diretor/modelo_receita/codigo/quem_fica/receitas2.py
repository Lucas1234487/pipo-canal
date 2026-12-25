import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from cenas_nossas import *
import itertools; from statsmodels.api import OLS
gs_={}; gn_={}
for g_,L in GR_.items(): j=[P_.index(q) for q in L]; gs_[g_]=z_(sm[:,j],sm[tr0][:,j]).mean(1); gn_[g_]=z_(sn[:,j],sm[tr0][:,j]).mean(1)
nm_=list(gs_); al=lambda g_,q:gs_[g_]>np.percentile(gs_[g_][tr0],q); k0,k1,k2,k3,k4,k5,k6=nm_[0],nm_[1],nm_[2],nm_[3],nm_[5],nm_[6],nm_[7]
NV={'CONFLITO na cena':al(k0,65),'EMOCAO no rosto':al(k1,65),'cara de meme com legenda':al(k2,65),'ESCOLA':al(k3,75),'MAOS, algo prestes a acontecer':al(k4,70),'sem cenario vazio':~al(k5,50),'frase de 6+ palavras':B['frase com 6+ palavras'],'frase fala com voce':B['frase fala com voce'],'frase quando/POV/se':B['frase com quando/POV/se'],'frase com familia':B['frase com familia/relacao'],'som forte que depois baixa':B['som comeca forte e depois baixa'],'movimento em rajada':B['movimento em rajada (para e anda)'],'coisas que nao andam juntas':B['mistura coisas que nao andam juntas']}
nv=list(NV); XV=np.stack([NV[k] for k in nv],1).astype(float); q=lid&e; fl=Logit((y[q]==2).astype(float),add_constant(XV[q])).fit(disp=0); fa=Logit((y[q&M['A']]==2).astype(float),add_constant(XV[q&M['A']])).fit_regularized(alpha=.5,disp=0); fb=Logit((y[q&~M['A']]==2).astype(float),add_constant(XV[q&~M['A']])).fit_regularized(alpha=.5,disp=0)
print('CADA PADRAO DESCONTANDO OS OUTROS (vezes mais chance de segurar): metade A | B+prova | junto, p'); [print(f'  {k:34s} {np.exp(fa.params[j+1]):.2f} | {np.exp(fb.params[j+1]):.2f} | {np.exp(fl.params[j+1]):.2f} p {fl.pvalues[j+1]:.4f}  ({XV[lid,j].mean()*100:.0f}% dos videos)') for j,k in enumerate(nv)]
s2=XV.sum(1); print('quantos ao mesmo tempo (so PROVA): '+' | '.join(f'{a}-{b}: {(y[(s2>=a)&(s2<=b)&lid&te]==2).mean()*100:.0f}/{(y[(s2>=a)&(s2<=b)&lid&te]==0).mean()*100:.0f} (n {((s2>=a)&(s2<=b)&lid&te).sum()})' for a,b in((0,1),(2,3),(4,5),(6,7),(8,13))))
R2=[]
for t_ in(2,3,4):
    for cc in itertools.combinations(range(len(nv)),t_):
        k=lid&XV[:,cc].all(1); a=k&M['A']
        if a.sum()>=25 and (k&~M['A']).sum()>=25: R2.append(((y[a]==2).mean()-(y[a]==0).mean()-.6/np.sqrt(a.sum()),cc,k))
R2.sort(key=lambda r:-r[0]); us=[]; print('\nRECEITAS (achadas na metade A; numero = fora da busca)')
for sc_,cc,k in R2:
    if any(len(set(cc)&set(u))>=2 for u in us): continue
    us.append(cc); o_=k&~M['A']; print(f'  segura {(y[o_]==2).mean()*100:3.0f}% solta {(y[o_]==0).mean()*100:3.0f}% (n {o_.sum()}; busca {(y[k&M["A"]]==2).mean()*100:.0f}/{(y[k&M["A"]]==0).mean()*100:.0f}; em animacao {(y[k&ani]==2).mean()*100:.0f}/{(y[k&ani]==0).mean()*100:.0f} n {(k&ani).sum()}) = '+' + '.join(nv[j] for j in cc))
    if len(us)>=12: break
print('\nNOSSOS por tipo (mediana)'); tp=np.array([re.sub(r'\d','',k[0][11:]) for k in K]); mes=np.array([k[0]>='2026-11-24' for k in K])
for t_ in('H','M','C','K','R','LH'): a=(tp==t_); print(f'  {t_:3s} IG pulo {np.nanmedian(ig[a]) if np.isfinite(ig[a]).any() else np.nan:.0f}% views {np.nanmedian(vw[a]) if np.isfinite(vw[a]).any() else np.nan:.0f} (n {np.isfinite(ig[a]).sum()}) | YT fica {np.nanmedian(yt[a]) if np.isfinite(yt[a]).any() else np.nan:.0f}% (n {np.isfinite(yt[a]).sum()})')
cf=gn_[k0]; k=np.isfinite(ig); q3=np.percentile(cf[k],[33,67]); print('CONFLITO nos nossos (IG): pouco/medio/muito -> views',[int(np.median(vw[k&m])) for m in(cf<=q3[0],(cf>q3[0])&(cf<=q3[1]),cf>q3[1])],'pulo',[round(float(np.median(ig[k&m])),1) for m in(cf<=q3[0],(cf>q3[0])&(cf<=q3[1]),cf>q3[1])],'p',[round(spearmanr(cf[k],t[k])[1],4) for t in(vw,-ig)]); H_=(tp=='H'); C_=np.column_stack([np.ones(k.sum()),rankdata(dia[k]),rankdata(du[k]),H_[k]]); f_=lambda x:x-C_@np.linalg.lstsq(C_,x,rcond=None)[0]; print('descontando epoca, duracao E ser tipo H: conflito x views',round(np.corrcoef(f_(rankdata(cf[k])),f_(rankdata(vw[k])))[0,1],2),'x nao pular',round(np.corrcoef(f_(rankdata(cf[k])),f_(rankdata(-ig[k])))[0,1],2))
I_=[i for i in range(len(K)) if k[i]]; I_.sort(key=lambda i:-cf[i]); print('mais conflito:',[f'{K[i][0][5:]} {vw[i]:.0f}' for i in I_[:12]]); print('menos conflito:',[f'{K[i][0][5:]} {vw[i]:.0f}' for i in I_[-12:]])
D_i={'conflito_animacao_segura':[str(a) for a in v[np.argsort(-np.where((y==2)&ani,gs_[k0]+.6*gs_[k2],-99))[:14]]],'cenario_animacao_solta':[str(a) for a in v[np.argsort(-np.where((y==0)&ani,gs_[k5]+gs_[k6],-99))[:14]]]}; json.dump(D_i,open('/tmp/ml/ver_ids.json','w'))
