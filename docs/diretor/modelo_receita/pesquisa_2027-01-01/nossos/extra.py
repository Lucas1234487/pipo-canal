import json,numpy as np,datetime as dt,sys
sys.argv=['x']; exec(open('analise.py').read().split("yt=prep(yt,'v')")[0])
yt=prep(yt,'v'); ig=prep(ig,'alc'); YS=[r for r in yt if r['tipo']=='short']; IS=[r for r in ig if r['tipo']=='short']
print('--- YT inscritos/mil: aberta x resto, so avulsos <45s')
L=[r for r in YS if r['serie']=='' and r['dur']<45]; A=[r for r in L if r['tit']=='A']; B=[r for r in L if r['tit']!='A']
print(len(A),len(B),round(taxa(A,'sub','v'),2),round(taxa(B,'sub','v'),2),perm_taxa(A,B,'sub','v'))
print('--- YT inscritos/mil: >=45s x <45s, so avulsos')
L=[r for r in YS if r['serie']=='']; A=[r for r in L if r['dur']>=45]; B=[r for r in L if r['dur']<45]
print(len(A),len(B),round(taxa(A,'sub','v'),2),round(taxa(B,'sub','v'),2),perm_taxa(A,B,'sub','v'))
print('inscritos por video: >=45s',np.mean([r['sub'] for r in A]).round(2),'<45s',np.mean([r['sub'] for r in B]).round(2), perm([r['sub'] for r in A],[r['sub'] for r in B],[r['sem'] for r in A+B],stat=np.mean))
print('--- YT inscritos/mil: assombro x resto so avulsos <45s')
L=[r for r in YS if r['serie']=='' and r['dur']<45]; A=[r for r in L if r['emo']=='assombro']; B=[r for r in L if r['emo']!='assombro']
print(len(A),len(B),round(taxa(A,'sub','v'),2),round(taxa(B,'sub','v'),2),perm_taxa(A,B,'sub','v'))
print('--- YT views perto+voce x distante, so PT e sem Lua (23-25/12)')
L=[r for r in YS if not r['en'] and not (dt.date(2026,12,23)<=r['q'].date()<=dt.date(2026,12,25))]
A=[r for r in L if r['gente']!='distante']; B=[r for r in L if r['gente']=='distante']
from scipy.stats import mannwhitneyu
print(len(A),len(B),np.median([r['v'] for r in A]),np.median([r['v'] for r in B]),mannwhitneyu([r['v'] for r in A],[r['v'] for r in B]).pvalue, perm([r['res_v'] for r in A],[r['res_v'] for r in B],[r['sem'] for r in A+B]))
print('--- IG alcance >=800 por hora e por semana')
for h0,h1 in ((0,10),(10,14),(14,18),(18,21),(21,24)):
    x=[r for r in IS if h0<=r['q'].hour<h1]; print(f'  {h0}-{h1}h: n {len(x)}, >=800 {100*np.mean([r["alc"]>=800 for r in x]):.0f}%' if x else '')
for s in sorted(set(r['sem'] for r in IS)):
    x=[r for r in IS if r['sem']==s]; print(f'  semana {s}: n {len(x)}, >=800 {100*np.mean([r["alc"]>=800 for r in x]):.0f}%, alc med {np.median([r["alc"] for r in x]):.0f}')
a=np.array([r['alc'] for r in IS]); print('IG alcance: <300',(a<300).sum(),'300-800',((a>=300)&(a<800)).sum(),'>=800',(a>=800).sum())
# mesmo video nas duas redes: correlacao de residuos
from scipy.stats import spearmanr
Y={r['k']:r for r in YS}; P=[(Y[r['k']]['res_v'],r['res_alc']) for r in IS if r['k'] in Y]
print('mesmo video YT x IG (residuos): n',len(P),spearmanr([p[0] for p in P],[p[1] for p in P]))
# pulo 3s x alcance
print('IG pulo3s x alcance>=800:',spearmanr([r['pulo'] for r in IS],[r['alc'] for r in IS]))
