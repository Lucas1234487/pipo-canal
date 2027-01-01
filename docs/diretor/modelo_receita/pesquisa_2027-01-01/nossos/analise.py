import json,sys,datetime as dt,numpy as np
from scipy.stats import mannwhitneyu
sys.path.insert(0,'/home/user/pesquisa/nossos'); from rotulos import R,IG
rng=np.random.default_rng(0)
D=json.load(open('/home/user/pipo-canal/dados/yt_dias_2026-12-28.json')); CU=json.load(open('/home/user/pipo-canal/dados/yt_curvas_2026-12-26.json'))
yt=[]
for k,v in D.items():
    if k not in R: continue
    s=np.array([[float(x or 0) for x in r[1:6]] for r in v['dias']]).sum(0) if v['dias'] else np.zeros(5)
    q=dt.datetime.fromisoformat(v['publicado'].replace('Z','+00:00'))-dt.timedelta(hours=3)
    if q.date()>dt.date(2026,12,26): continue
    t=(CU.get(k) or {}).get('total') or {}
    se,ge,emo,tit,tipo=R[k]
    yt.append(dict(k=k,t=v['titulo'],q=q,dur=float(v['duracao_s']),v=s[0],lk=s[1],sh=s[2],cm=s[3],sub=s[4],pct=t.get('averageViewPercentage',np.nan),serie=se,gente=ge,emo=emo,tit=tit,tipo=tipo,en=bool(dt.date(2026,12,7)<=q.date()<=dt.date(2026,12,17) and v['titulo'][:1].isascii() and not any(c in v['titulo'] for c in 'ãçéêóáí'))))
DUR={r['k']:r['dur'] for r in yt}
M=json.load(open('/home/user/pesquisa/nossos/ig_reels_metricool_2027-01-01.json')); C=M['headers'][0]['columns']
f=lambda x: float(x) if x not in (None,'','null') else np.nan
ig=[]
for i,row in enumerate(M['rows']):
    x=dict(zip(C,row)); q=dt.datetime.strptime(x['IGRE02'][:14],'%Y%m%d%H%M%S')-dt.timedelta(hours=3)
    if q.date()>dt.date(2026,12,28): continue
    k=IG[i]; se,ge,emo,tit,tipo=R[k]
    ig.append(dict(k=k,t=x['IGRE03'].split('\n')[0][:70],q=q,dur=DUR.get(k,np.nan),alc=f(x['IGRE11']),v=f(x['IGRE23']),lk=f(x['IGRE10']),cm=f(x['IGRE07']),sv=f(x['IGRE12']),sh=f(x['IGRE21']),rp=f(x['IGRE29']),pulo=f(x['IGRE30']),seg=f(x['IGRE24']),serie=se,gente=ge,emo=emo,tit=tit,tipo=tipo))
def prep(L,m):
    L=sorted(L,key=lambda r:r['q']); y=np.log(np.array([max(r[m],1) for r in L]))
    for j,r in enumerate(L):
        viz=np.r_[y[max(0,j-7):j],y[j+1:j+8]]; r['res_'+m]=y[j]-np.median(viz)
        r['sem']=(r['q'].date()-dt.date(2026,11,21)).days//7
    return L
def perm(a,b,blocos=None,k=5000,stat=np.median):
    a,b=np.asarray(a,float),np.asarray(b,float); x=np.r_[a,b]; g=np.r_[np.ones(len(a)),np.zeros(len(b))]; o=stat(a)-stat(b); w=0
    bl=np.zeros(len(x)) if blocos is None else np.asarray(blocos)
    for _ in range(k):
        z=g.copy()
        for u in np.unique(bl): i=np.where(bl==u)[0]; z[i]=z[rng.permutation(i)]
        if z.sum()==0 or z.sum()==len(z): continue
        w+=abs(stat(x[z==1])-stat(x[z==0]))>=abs(o)-1e-12
    return o,w/k
def taxa(L,num,den): n=sum(r[num] for r in L); d=sum(r[den] for r in L); return 1000*n/d if d else np.nan
def perm_taxa(A,B,num,den,blocos=True,k=4000):
    L=A+B; g=np.array([1]*len(A)+[0]*len(B)); o=taxa(A,num,den)-taxa(B,num,den); bl=np.array([r['sem'] for r in L]); w=0
    for _ in range(k):
        z=g.copy()
        for u in np.unique(bl): i=np.where(bl==u)[0]; z[i]=z[rng.permutation(i)]
        a=[L[i] for i in range(len(L)) if z[i]]; b=[L[i] for i in range(len(L)) if not z[i]]
        w+=abs(taxa(a,num,den)-taxa(b,num,den))>=abs(o)-1e-12
    return o,w/k
def compara(nome,L,ga,gb,rede):
    A=[r for r in L if ga(r)]; B=[r for r in L if gb(r)]
    if len(A)<2 or len(B)<2: print(f'  {nome}: n {len(A)} x {len(B)}, pequeno demais'); return
    if rede=='yt':
        va=[r['v'] for r in A]; vb=[r['v'] for r in B]; p_mw=mannwhitneyu(va,vb).pvalue
        ra=[r['res_v'] for r in A]; rb=[r['res_v'] for r in B]; bl=[r['sem'] for r in A+B]; o,p=perm(ra,rb,bl)
        s=[]
        for num in ('sub','sh','lk'):
            d,pp=perm_taxa(A,B,num,'v'); s.append(f"{num}/mil {taxa(A,num,'v'):.2f} x {taxa(B,num,'v'):.2f} (p {pp:.2f})")
        pa=np.nanmedian([r['pct'] for r in A]); pb=np.nanmedian([r['pct'] for r in B])
        print(f"  {nome}: n {len(A)} x {len(B)} | views med {np.median(va):.0f} x {np.median(vb):.0f} (MW p {p_mw:.2f}) | vs vizinhos {np.exp(o):.2f}x (perm semana p {p:.2f}) | {' | '.join(s)} | % visto {pa:.0f} x {pb:.0f}")
    else:
        va=[r['alc'] for r in A]; vb=[r['alc'] for r in B]; p_mw=mannwhitneyu(va,vb).pvalue
        ra=[r['res_alc'] for r in A]; rb=[r['res_alc'] for r in B]; bl=[r['sem'] for r in A+B]; o,p=perm(ra,rb,bl)
        ha=np.mean([x>=800 for x in va]); hb=np.mean([x>=800 for x in vb]); _,ph=perm([x>=800 for x in va],[x>=800 for x in vb],bl,stat=np.mean)
        s=[]
        for num in ('sh','sv','cm'):
            d,pp=perm_taxa(A,B,num,'alc'); s.append(f"{ {'sh':'envio','sv':'salvo','cm':'coment'}[num]}/mil {taxa(A,num,'alc'):.2f} x {taxa(B,num,'alc'):.2f} (p {pp:.2f})")
        pa=np.nanmedian([r['pulo'] for r in A]); pb=np.nanmedian([r['pulo'] for r in B]); _,pp=perm([r['pulo'] for r in A],[r['pulo'] for r in B],bl)
        print(f"  {nome}: n {len(A)} x {len(B)} | alcance med {np.median(va):.0f} x {np.median(vb):.0f} (MW p {p_mw:.2f}) | vs vizinhos {np.exp(o):.2f}x (perm p {p:.2f}) | >=800: {100*ha:.0f}% x {100*hb:.0f}% (p {ph:.2f}) | {' | '.join(s)} | pulo3s {pa:.1f}% x {pb:.1f}% (p {pp:.2f})")
yt=prep(yt,'v'); ig=prep(ig,'alc')
YS=[r for r in yt if r['tipo']=='short']; IS=[r for r in ig if r['tipo']=='short']
print('YouTube shorts:',len(YS),'| Instagram reels:',len(IS),'| total YT views',sum(r['v'] for r in YS),'| IG alcance',sum(r['alc'] for r in IS))
print('IG eventos: envios',sum(r['sh'] for r in IS),'salvos',sum(r['sv'] for r in IS),'coment',sum(r['cm'] for r in IS),'| YT: envios',sum(r['sh'] for r in YS),'inscritos',sum(r['sub'] for r in YS))
for rede,L in (('yt',YS),('ig',IS)):
    print('\n=====',rede)
    print('Q1 serie x avulso'); compara('serie (todas)',L,lambda r:r['serie']!='',lambda r:r['serie']=='',rede)
    for s in ('olhos','clue','arco_pipo'): compara(f'  {s}',L,lambda r,s=s:r['serie']==s,lambda r:r['serie']=='',rede)
    print('Q2 gente'); compara('perto x distante',L,lambda r:r['gente']=='perto',lambda r:r['gente']=='distante',rede)
    compara('perto+voce x distante',L,lambda r:r['gente']!='distante',lambda r:r['gente']=='distante',rede)
    print('Q3 emocao'); 
    for e in ('humor','explica','ternura'): compara(f'assombro x {e}',L,lambda r:r['emo']=='assombro',lambda r,e=e:r['emo']==e,rede)
    compara('ternura x resto',L,lambda r:r['emo']=='ternura',lambda r:r['emo']!='ternura',rede)
    print('Q4 titulo'); compara('aberta x respondida',L,lambda r:r['tit']=='A',lambda r:r['tit']=='R',rede)
    compara('aberta x (respondida+afirmacao)',L,lambda r:r['tit']=='A',lambda r:r['tit']!='A',rede)
    print('Q5 duracao'); compara('>60s x <=60s',L,lambda r:r['dur']>60,lambda r:r['dur']<=60,rede)
    compara('>=45s x <45s',L,lambda r:r['dur']>=45,lambda r:r['dur']<45,rede)
    if rede=='yt':
        P=[r for r in L if not r['en']]; print('  (so periodo em portugues)'); compara('>=45s x <45s PT',P,lambda r:r['dur']>=45,lambda r:r['dur']<45,rede)
        E=[r for r in L if r['en']]; compara('>=45s x <45s EN',E,lambda r:r['dur']>=45,lambda r:r['dur']<45,rede)
    print('Q6 fora da curva (vs mediana dos 14 vizinhos)')
    m='res_v' if rede=='yt' else 'res_alc'
    for r in sorted(L,key=lambda r:-r[m])[:6]: print(f"   +{np.exp(r[m]):.2f}x {r['q']:%d/%m %H:%M} {int(r['v'] if rede=='yt' else r['alc'])} {'views' if rede=='yt' else 'alc'} dur {r['dur']:.0f} {r['serie']}/{r['gente']}/{r['emo']}/{r['tit']} {'ins '+str(int(r['sub'])) if rede=='yt' else 'env '+str(int(r['sh']))+' salv '+str(int(r['sv']))+' pulo '+str(r['pulo'])} | {r['t'][:55]}")
    for r in sorted(L,key=lambda r:r[m])[:5]: print(f"   -{np.exp(r[m]):.2f}x {r['q']:%d/%m %H:%M} {int(r['v'] if rede=='yt' else r['alc'])} dur {r['dur']:.0f} | {r['t'][:55]}")
json.dump(dict(yt=[{k:(str(v) if k=='q' else v) for k,v in r.items()} for r in yt],ig=[{k:(str(v) if k=='q' else v) for k,v in r.items()} for r in ig]),open('/home/user/pesquisa/nossos/base.json','w'),ensure_ascii=False,indent=0,default=float)
