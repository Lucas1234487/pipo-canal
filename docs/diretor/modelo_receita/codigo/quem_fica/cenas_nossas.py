import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from cenas import *
from scipy.stats import rankdata
R_=np.array([[(r[0]+r[1]+r[2])/3-.5,r[3]-.5,r[4],r[5]] for r in R]); rep=np.array([len({np.sign(q-.5) for q in r[:3]})==1 and min(abs(q-.5) for q in r[:3])>.03 for r in R]); rng=np.random.default_rng(0); dia=np.array([(np.datetime64(k[0][:10])-np.datetime64('2026-11-20')).astype(int) for k in K],float); du=fn[:,NOMES.index('duracao')]
print('O MAPA DE CENAS DA BASE BATE COM O NOSSO? (correlacao entre cenas; p por embaralhar os nossos numeros 4000 vezes)')
def res(t,ctrl=True):
    k=np.isfinite(t); a=rankdata(t[k]); C=np.column_stack([np.ones(k.sum()),rankdata(dia[k]),rankdata(du[k])]); f_=lambda x:x-C@np.linalg.lstsq(C,x,rcond=None)[0]; G_=np.apply_along_axis(rankdata,0,sn[k]); 
    if ctrl: a=f_(a); G_=f_(G_)
    a=a-a.mean(); G_=G_-G_.mean(0); return k,a/np.linalg.norm(a),G_/np.linalg.norm(G_,axis=0)
for nome,t in(('IG nao pular',-ig),('IG views',np.log10(np.where(np.isfinite(vw),vw,np.nan))),('YT ficar',yt)):
    for ct in(False,True):
        k,a,G_=res(t,ct); L=[]
        for alvo,w_ in(('base toda',R_[:,0]),('so animacao da base',R_[:,1])):
            ob=np.corrcoef(a@G_,w_)[0,1]; nu=np.array([np.corrcoef(rng.permutation(a)@G_,w_)[0,1] for _ in range(4000)]); L.append(f'{alvo} {ob:+.2f} (p {(np.sum(nu>=ob)+1)/4001:.3f})')
        # nota por video: soma ponderada das cenas
        w_=R_[:,0]*rep; sc=(G_@w_); r_=np.corrcoef(a,sc)[0,1]; w2=R_[:,1]*rep; sc2=G_@w2; print(f'  {nome:13s} {"sem epoca e duracao" if ct else "direto             "} n {k.sum()} | '+' | '.join(L)+f' | por video: {r_:+.2f}, com o mapa da animacao {np.corrcoef(a,sc2)[0,1]:+.2f}')
# grupos de cenas com sentido
GR_={'conflito (briga, discussao, ladrao, armadilha, perigo)':['two people arguing','a fight','a thief','a trap','a cartoon character in danger','a chase','a prison cell'],'emocao no rosto':['a person thinking','a person crying','a person laughing','a person with a shocked face','a cartoon character screaming','a person looking at the camera surprised','a person with a serious face'],'meme com legenda':['a meme with a caption'],'escola':['a teacher in a classroom','a cartoon of a school','a student at school'],'comparacao lado a lado':['two things compared side by side','a split screen comparison','before and after'],'algo prestes a acontecer com as maos':['a hand about to press a button','a tool pressing an object','a science experiment in progress','a finger pointing at something','someone doing a magic trick'],'cenario sem ninguem':['a sunset','a beach','flowers in a garden','a city street at night','the sun','the planet Earth from space','a volcano erupting','a view from above','a city skyline'],'fundo liso, poucos elementos':['a minimalist illustration with one color background','a very simple image with few elements','an object centered on a plain background'],'imagem antiga':['an old painting','an old photograph','a black and white photo','a statue','an engraving'],'fogos e festa':['fireworks','New Year fireworks','Christmas decorations','a birthday party']}
z_=lambda x,b:(x-b.mean(0))/b.std(0); print('\nGRUPOS: base A/B/prova | animacao | nossos IG nao pular, YT ficar (sem epoca e duracao) | 15% mais fortes fora da busca: segura/solta')
mm=[]
for g_,L in GR_.items():
    j=[P_.index(q) for q in L]; x=z_(sm[:,j],sm[tr0][:,j]).mean(1); xn=z_(sn[:,j],sm[tr0][:,j]).mean(1); hi=(x>=np.percentile(x[tr0],85))&~M['A']; o_=[]
    for t in(-ig,yt): k=np.isfinite(t); C=np.column_stack([np.ones(k.sum()),rankdata(dia[k]),rankdata(du[k])]); f_=lambda q:q-C@np.linalg.lstsq(C,q,rcond=None)[0]; o_.append(np.corrcoef(f_(rankdata(xn[k])),f_(rankdata(t[k])))[0,1])
    mm.append((g_,xn)); print(f'  {g_:56s} {AUC(y[M["A"]&e]==2,x[M["A"]&e]):.2f}/{AUC(y[M["B"]&e]==2,x[M["B"]&e]):.2f}/{AUC(y[te&e]==2,x[te&e]):.2f} | {AUC(y[ani&e]==2,x[ani&e]):.2f} | {o_[0]:+.2f} {o_[1]:+.2f} | {(y[hi]==2).mean()*100:.0f}/{(y[hi]==0).mean()*100:.0f}')
print('\nnossos com mais e menos conflito+emocao+meme - cenario - fundo liso (so Instagram)'); D_=dict(mm); sc=sum(D_[g_] for g_ in list(GR_)[:3])-sum(D_[g_] for g_ in ('cenario sem ninguem','fundo liso, poucos elementos')); I_=[i for i,k in enumerate(K) if k[1]=='ig']; I_.sort(key=lambda i:-sc[i]); [print(f'  {sc[i]:+.1f} {K[i][0]} pulo {ig[i]:.0f} views {vw[i]:.0f}') for i in I_[:9]+I_[-9:]]; fu=[i for i in I_ if K[i][0]>='2026-12-26']; print('agendados:',', '.join(f'{K[i][0][5:]} {sc[i]:+.1f} (lugar {I_.index(i)+1}/{len(I_)})' for i in fu)); np.savez('/tmp/ml/sai2/cenas_nossas.npz',p=np.array([k[0] for k in K]),r=rd,sc=sc)
