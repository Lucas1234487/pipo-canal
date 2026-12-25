# combinacoes simples e feitas por nos: manchete de situacao + personagem + som. Quanto segura cada uma?
import re,sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from conta import *; from texto_vale import feat,limpa; from emb import embute; from sklearn.cluster import KMeans
v,y,s,c,f,w=carrega(); D={}
for z in(0,1):
    for l in open(f'/tmp/ml/snap/ocr{z}.jsonl'):
        try: k,x=json.loads(l)
        except Exception: continue
        if x: D[k]=x
ix=np.array([i for i,k in enumerate(v) if k in D]); X,n=nomeadas(c,f,w); X=X[ix]; e=y[ix]; te=s[ix]=='test'; F=[feat(D[v[i]]) for i in ix]; FT=np.array([a for a,_ in F]); T=[t for _,t in F]; z=np.load('/tmp/ml/clip/conceitos.npz'); nm=z['n'].tolist(); S=c[ix].mean(1)@z['e'].T.astype(np.float32); g=lambda L:S[:,[nm.index(a) for a in L]].max(1)
gente=g(['pessoa falando para a camera','rosto de perto','grupo de pessoas','crianca','cena de filme ou TV','esporte','desenho animado 2D']); lugar=g(['paisagem','agua','objeto isolado','carro ou moto','natureza, inseto ou planta','estatua ou pintura antiga','comida','espaco e planetas']); per=(gente-lugar)>np.median(gente-lugar)
man=np.zeros(len(ix),bool); leg=man.copy()
for i,k in enumerate(ix):
    a=limpa(D[v[k]][0]) if D[v[k]] else []; L=sum(len(re.sub(r'\W','',t[0])) for t in a if t[3]<.45); man[i]=L>=12; leg[i]=(not man[i]) and FT[i,0]>0
import re
som=X[:,n.index('db_0.2s')]>np.percentile(X[:,n.index('db_0.2s')],40); r=lambda k:f'segura {(e[k]==2).mean()*100:3.0f}% solta {(e[k]==0).mean()*100:3.0f}% (n {k.sum()})'
print('videos',len(ix)); 
for q,k in(('manchete em cima/meio',man),('so legenda embaixo',leg),('sem texto',~man&~leg)): print(f'{q:24s} treino {r(k&~te)} | teste {r(k&te)}')
print('\nmanchete x personagem x som desde o inicio')
for a in(1,0):
    for b in(1,0):
        for d in(1,0): k=(man==a)&(per==b)&(som==d); print(f'  manchete {"sim" if a else "nao"} personagem {"sim" if b else "nao"} som {"sim" if d else "nao"}: treino {r(k&~te)} | teste {r(k&te)}')
h=np.where(man)[0]; M=embute([T[i] for i in h]); km=KMeans(14,n_init=10,random_state=0).fit(M); print('\ntipos de manchete (grupos de sentido)'); R=[]
for q in range(14): j=h[km.labels_==q]; d=((M[km.labels_==q]-km.cluster_centers_[q])**2).sum(1); R.append(((e[j]==2).mean()-(e[j]==0).mean(),len(j),(e[j]==2).mean(),(e[j]==0).mean(),[T[a][:60] for a in j[np.argsort(d)][:5]]))
[print(f'  segura {b*100:.0f}% solta {c_*100:.0f}% n {a} | {t}') for _,a,b,c_,t in sorted(R,key=lambda r:-r[0])]
print('\nRESUMO (treino+teste e so teste)')
for q,k in (('os 3 juntos',man&per&som),('manchete+som',man&som),('2 dos 3',(man.astype(int)+per+som)==2),('1 dos 3',(man.astype(int)+per+som)==1),('nenhum',~man&~per&~som)): print(f'{q:14s} {r(k)} | teste {r(k&te)}')
low=[t.lower() for t in T]; k_=lambda rx:np.array([bool(re.search(rx,t)) for t in low]); tipos={'pergunta':k_(r'\?'),'fala com voce':k_(r"\b(you|your|you're|voc|tu)\b"),'situacao':k_(r'^ *(when|pov|quando|if )|when you|when your|that one '),'promessa/espera':k_(r'\b(wait|watch|end|until|bet|try|challenge)\b'),'adivinhe/como/por que':k_(r'^ *(how|why|what|who|which|guess|can you|could)')}
for a,k in tipos.items(): k=k&(FT[:,1]>=8); print(f'   {a:22s} {r(k)} | teste {r(k&te)}')
