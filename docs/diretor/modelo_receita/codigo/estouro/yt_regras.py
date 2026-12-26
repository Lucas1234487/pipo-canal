import sys,pickle,numpy as np,pandas as pd,warnings,hashlib; warnings.filterwarnings('ignore'); sys.path.insert(0,'/home/claude/pipo-canal/docs/diretor/modelo_receita/codigo/pc'); import estouro_regras as ER
d0=pickle.load(open('/tmp/ml/base.pkl','rb')); T0=np.load('/tmp/ml/emb_titulo.npy',mmap_mode='r'); print(T0.shape,len(d0)); o=np.lexsort((d0.publishedAt.values.astype(str),d0.channel_id.values.astype(str))); d=d0.iloc[o].reset_index(drop=True); E=np.asarray(T0[o],np.float32) if len(T0)==len(d0) else None; v=d.views.values.astype(float); can=pd.factorize(d.channel_id)[0]; ini=np.r_[0,np.where(np.diff(can))[0]+1,len(d)]; m=np.full(len(d),np.nan); L=np.log(v+1); M=np.full((len(d),3),np.nan,np.float32)
if E is not None: E/=np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-6)
for a,z in zip(ini[:-1],ini[1:]):
    y=v[a:z]
    for i in range(z-a):
        j=np.r_[np.arange(max(0,i-15),i),np.arange(i+1,min(z-a,i+16))]; m[a+i]=np.median(y[j]) if len(j)>=10 else np.nan
        if E is not None and i>=10: k=np.arange(max(0,i-20),i); s=E[a+k]@E[a+i]; r=L[a+k]-np.median(L[a+k]); t=np.argsort(-r)[:3]; M[a+i]=[s[t].mean()-s.mean(),(np.exp((s-.5)/.1)*r).sum()/(np.exp((s-.5)/.1).sum()+1),s.max()]
r=v/np.maximum(m,1); ok=np.isfinite(r); y=(r>=10)&ok; y3=(r>=3)&ok; F,N,G=[],[],[]
def poe(g,n,x): x=np.asarray(x,bool)&ok; s=x[ok].mean(); (F.append(x),N.append(n),G.append(g)) if .003<s<.75 else None
num=['title_word_count','speech_rate_wpm','title_sentiment','mean_frame_diff','max_frame_diff','mean_flow','max_flow','mean_entropy','std_entropy','mean_brightness','color_variance','text_presence_ratio','person_presence_ratio','mean_person_count','thumb_largest_person_ratio','thumb_face_count','thumb_largest_face_ratio','thumb_text_ratio','thumb_mean_brightness','thumb_mean_saturation','thumb_visual_complexity','title_thumbnail_consistency']
for n in num:
    x=d[n].astype(float).values; f=np.isfinite(x)&ok; lo,hi=np.quantile(x[f],[.15,.85]); poe('num',n+' ALTO',f&(x>hi)); poe('num',n+' BAIXO',f&(x<lo) if lo>x[f].min() else f&(x<=lo))
for n in d.columns:
    if n.startswith(('emotion_','hook_','thumb_has','title_has','thumb_emotion')) or n in('has_transcript','title_exclamation_count','title_question_count','title_number_count','title_hashtags_count','title_caps_count'): poe('sim/nao',n,d[n].astype(float).fillna(0).values>0)
du=d.duration.values.astype(float); [poe('dur',n,(du>a)&(du<=b)) for a,b,n in((0,7,'ate 7 s'),(7,10,'8 a 10 s'),(10,15,'11 a 15 s'),(15,30,'16 a 30 s'),(30,60,'31 a 60 s'),(60,999,'mais de 60 s'))]; md=np.array([np.median(du[a:z]) for a,z in zip(ini[:-1],ini[1:])])[can]; poe('dur','bem mais longo que o costume',du>1.6*md); poe('dur','bem mais curto que o costume',du<.62*md); tt=d.thumb_text_ratio.fillna(0).values; poe('texto','muito texto na capa (mais de 8%)',tt>.08); poe('texto','sem texto na capa',tt==0)
for j,n in enumerate(('parecido com os 3 melhores','repete o que ja deu certo','quase igual a um anterior')): x=M[:,j]; f=np.isfinite(x); lo,hi=np.quantile(x[f],[.15,.85]); poe('memo',n+' ALTO',f&(x>hi)); poe('memo',n+' BAIXO',f&(x<lo))
fd=np.array([int(hashlib.md5(str(c).encode()).hexdigest(),16)%4 for c in pd.factorize(d.channel_id)[1]])[can]; k=np.where(ok)[0]; D=(np.array(F)[:,k],N,G,can[k],fd[k],y[k].astype(np.float32),y3[k].astype(np.float32),np.zeros(len(k),bool)); print(len(N),'bandeiras',len(k),'videos',D[5].mean(),D[6].mean())
S=ER.corre(nmin=200,cmin=25,feixe=80,teto=250,dados=D,nome='regras_youtube')
for x in S[:36]: a,b=x['achar'],x['conferir']; print(' + '.join(x['receita']),f"|| 10x {a['vezes']:.2f} 3x {a['vezes3']:.2f}+-{a['erro3']:.2f} ({a['acima3']} de {a['videos']}, {a['canais']} canais) || CONFERE 10x {b['vezes']:.2f} 3x {b['vezes3']:.2f}+-{b['erro3']:.2f} ({b['acima3']} de {b['videos']})")
