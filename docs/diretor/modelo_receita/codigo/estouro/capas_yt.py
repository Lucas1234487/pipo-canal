# 1o quadro (frame0) de estouros 10x e de 2 normais vizinhos do mesmo canal, na base publica YTShorts-92K; guarda so a leitura
exec(open('/tmp/estouro/yt.py').read().split("FE=[")[0].replace('print(','(lambda *a,**k:None)('))
import json,urllib.request,time,os; from concurrent.futures import ThreadPoolExecutor
rng=np.random.default_rng(3); I=rng.permutation(np.where((r>=10)&(v>=10000)&(b<=300000))[0]); q=collections.Counter(); TR=[]
for i in I:
    if q[can[i]]>=8: continue
    a,z=ini[can[i]],ini[can[i]+1]; j=np.r_[np.arange(max(a,i-20),i),np.arange(i+1,min(z,i+21))]; j=j[np.isfinite(r[j])&(r[j]<1.5)&(r[j]>.3)]
    if len(j)<6: continue
    j=j[np.argsort(np.abs(j-i))[:10]]; TR.append((int(i),*map(int,rng.choice(j,2,replace=False)))); q[can[i]]+=1
print('trios',len(TR),'canais',len(q)); W=sorted({x for t in TR for x in t}); vid=d.video_id.values; json.dump(dict(TR=TR,vid={int(i):vid[i] for i in W},can={int(i):int(can[i]) for i in W},r={int(i):float(r[i]) for i in W}),open('trios_yt.json','w')); os.makedirs('q0',exist_ok=True)
def pega(i):
    p=f'q0/{vid[i]}.jpg'
    if os.path.exists(p): return 1
    for k in range(3):
        try:
            x=urllib.request.urlopen(urllib.request.Request(f'https://i.ytimg.com/vi/{vid[i]}/frame0.jpg',headers={'User-Agent':'pesquisa/1.0'}),timeout=15).read(); open(p,'wb').write(x); return 1
        except urllib.error.HTTPError as e:
            if e.code==404: return 0
            time.sleep(3*(k+1))
        except Exception: time.sleep(2)
    return 0
t0=time.time(); 
with ThreadPoolExecutor(6) as ex: k=sum(ex.map(pega,W))
print('quadros',k,'de',len(W),round(time.time()-t0),'s')
