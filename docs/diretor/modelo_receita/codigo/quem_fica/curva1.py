# a forma da nossa curva de retencao no YouTube: em que segundo o publico sai
import json,numpy as np; J=json.load(open('/home/claude/pipo-canal/dados/yt_curvas_2026-12-26.json')); V=[(k,v) for k,v in J.items() if isinstance(v,dict) and v.get('curva') and len(v['curva'])==100 and (v['total'].get('views') or 0)>=300 and v.get('duracao_s',0)<=70]; print(len(V),'videos com 300+ views')
A=np.array([[p[1] for p in v['curva']] for _,v in V]); D=np.array([v['duracao_s'] for _,v in V]); vw=np.array([v['total']['views'] for _,v in V]); pc=np.array([v['total']['averageViewPercentage'] for _,v in V])
s=np.arange(.5,40,1.); P=np.full((len(V),len(s)),np.nan)
for i,a in enumerate(A): x=np.arange(1,101)/100*D[i]; m=s<=D[i]*.97; P[i,m]=np.interp(s[m],x,a)
R=P/P[:,:1]; print('quantos % do comeco ainda estao, por segundo (mediana): '+' '.join(f'{int(t)}s:{np.nanmedian(R[:,j])*100:.0f}' for j,t in enumerate(s) if j in(0,1,2,3,4,5,6,7,8,9,10,12,14,17,20,25,30)))
H=-np.diff(np.log(P),axis=1)*100; print('perda por segundo, em % de quem ainda estava (mediana): '+' '.join(f'{j+1}-{j+2}s:{np.nanmedian(H[:,j]):.1f}' for j in range(0,24)))
for a,b in((0,26),(26,40),(40,70)):
    k=(D>a)&(D<=b); print(f'  duracao {a}-{b} s (n {k.sum()}): '+' '.join(f'{j+1}s:{np.nanmedian(H[k,j]):.1f}' for j in range(0,18)))
from scipy.stats import spearmanr,rankdata
ini=1-np.array([P[i,5]/P[i,0] for i in range(len(V))]); mei=1-np.array([np.interp(.5*D[i],np.arange(1,101)/100*D[i],A[i])/P[i,5] for i in range(len(V))]); fim=1-A[:,96]/np.array([np.interp(.5*D[i],np.arange(1,101)/100*D[i],A[i]) for i in range(len(V))])
print('quanto se perde (mediana): ate 5 s %.0f%% | de 5 s ao meio %.0f%% | do meio ao fim %.0f%%'%tuple(np.median(z)*100 for z in(ini,mei,fim))); print('correlacao com views: perda ate 5 s %.2f | 5 s ao meio %.2f | meio ao fim %.2f | %% medio assistido %.2f | duracao %.2f | valor no inicio (loops) %.2f'%tuple(spearmanr(z,vw)[0] for z in(ini,mei,fim,pc,D,A[:,0])))
print('degraus: segundo da MAIOR perda em cada video (contagem): ',np.bincount(np.nanargmax(np.nan_to_num(H,nan=-9),axis=1),minlength=20)[:22])
