"""S = Q x r (Sinatra, Wang, Deville, Song e Barabasi, Science 2016; livro A Formula, de Barabasi): sucesso = habilidade fixa de quem faz x sorte de cada trabalho.
Aqui: views do video = Q do canal x r do video. Tres contas: (1) em que posicao da fila cai o melhor video; (2) quanto do resultado e do canal, quanto e do video; (3) quantas tentativas ate um de 10x.
Usa as partes 0 a 3. Rodar: python3 formula_q.py"""
import numpy as np,time; t0=time.time(); g=np.random.default_rng(0); P='/tmp/pm/estouro/'
def posicao(nome,v,can,minimo):
    ini=np.r_[0,np.where(np.diff(can))[0]+1,len(can)]; pos=[]; ult=[]; rec=np.zeros((3,400)); tam=np.diff(ini)
    for a,b in zip(ini[:-1],ini[1:]):
        n=b-a
        if n<minimo: continue
        x=v[a:b]+g.random(n)*1e-6; pos.append((np.argmax(x)+g.random())/n); m=np.maximum.accumulate(x); r=np.r_[True,x[1:]>m[:-1]][:400]; rec[0,:len(r)]+=r; rec[1,:len(r)]+=1
    pos=np.array(pos); h=np.histogram(pos,5,(0,1))[0]/len(pos); e=np.sqrt(.16/len(pos)); print(f'{nome}: {len(pos)} canais com {minimo}+ videos. Onde cai o melhor video, em 5 pedacos da fila (sorte 20% +- {100*e:.1f}):',' '.join(f'{100*x:.1f}' for x in h))
    print('   chance de o video numero k ser o melhor ate ali (sorte 1/k):',' | '.join(f'{k}: {100*rec[0,lo:hi].sum()/rec[1,lo:hi].sum():.1f}% (sorte {100*np.mean(1/np.arange(lo+1,hi+1)):.1f})' for k,lo,hi in(('5 a 10',4,10),('11 a 20',10,20),('21 a 50',20,50),('51 a 100',50,100),('101 a 200',100,200)) if rec[1,hi-1]>50))
def partes(nome,y,can,minimo=10):   # variancia de log(views): entre canais, dentro
    ini=np.r_[0,np.where(np.diff(can))[0]+1,len(can)]; t=np.diff(ini); q=np.repeat(t>=minimo,t); y,can=y[q],can[q]; ini=np.r_[0,np.where(np.diff(can))[0]+1]; t=np.diff(np.r_[ini,len(can)]); m=np.add.reduceat(y,ini)/t; w=((y-np.repeat(m,t))**2).sum()/(len(y)-len(m)); b=max(0,m.var(ddof=1)-w*np.mean(1/t)); print(f'{nome}: log de views: {100*b/(b+w):.0f}% da diferenca e do canal, {100*w/(b+w):.0f}% e de um video para outro (desvio dentro do canal {np.sqrt(w):.2f}, ou {np.exp(np.sqrt(w)):.1f}x)')
print('=== TikTok, 31 dias de cada video'); A=np.load(P+'alvo.npz'); C=np.load(P+'chave.npz'); f=np.where(A['sel']&(A['fold']<4)&(A['fin']>0))[0]; au,fin,b,nz=C['au'][f],np.log(np.maximum(A['fin'][f],1)),np.log(np.maximum(A['b'][f],1)),A['nossa'][f]
posicao('todos',fin,au,40); posicao('descontando o costume do canal na epoca',fin-b,au,40); partes('todos',fin,au)
ini=np.r_[0,np.where(np.diff(au))[0]+1,len(au)]; y=fin-b
print('\n=== quantos videos ate um de 3x e de 10x o costume (janelas de N videos seguidos)')
for quem,m in(('todos os canais',np.ones(len(y),bool)),('canais do nosso tamanho',nz)):
    p3,p10=np.mean(y[m]>=np.log(3)),np.mean(y[m]>=np.log(10)); s=f'{quem} ({m.sum()} videos): 1 video {100*p3:.1f}% e {100*p10:.1f}%'
    for N in(10,30,90):
        c3=c10=t=0; por=[]
        for a,e in zip(ini[:-1],ini[1:]):
            i=np.where(m[a:e])[0]+a
            for k in range(0,len(i)-N+1,N): z=y[i[k:k+N]]; c3+=z.max()>=np.log(3); c10+=z.max()>=np.log(10); t+=1; por.append((z>=np.log(10)).sum())
        if t>30: s+=f' | {N} videos ({t} janelas): 3x {100*c3/t:.0f}%, 10x {100*c10/t:.0f}% (se fosse so sorte {100*(1-(1-p10)**N):.0f}%), 10x em media {np.mean(por):.1f}'
    print(s)
print('\n=== Kuaishou'); Q=P+'seguir_1k/'; z=np.load(Q+'esc.npz'); w,can,fc=z['w'],z['can'],z['fold']; pl=np.asarray(np.load(Q+'num.npy',mmap_mode='r')[w,2],np.float64); q=(fc[can]<4)&(pl>0); posicao('todos',pl[q],can[q],30); partes('todos',np.log(pl[q]),can[q])
print('\n=== YouTube, videos longos, anos de canal'); L=np.load('/tmp/pm/longo/longo.npz'); print({k:(L[k].shape,str(L[k].dtype)) for k in L.files})
print(round(time.time()-t0),'s')
f=np.where(np.isin(L['canal'],np.unique(L['canal'])))[0]; o=np.lexsort((L['data'],L['canal'])); ch=np.unique(L['canal'][o],return_inverse=True)[1]; vi=L['views'][o]; di=(L['coleta'][o]-L['data'][o]).astype(int); q=(di>=60)&(vi>0); posicao('YouTube, videos com 2 meses ou mais',vi[q],ch[q],40); posicao('YouTube, views por raiz da idade',vi[q]/np.sqrt(di[q]),ch[q],40); partes('YouTube',np.log(vi[q]),ch[q])
import json,os
J='/home/claude/pipo-canal/docs/diretor/modelo_receita/dados/yt_dias_2026-12-27.json'
if os.path.exists(J):
    d=json.load(open(J)); print(type(d),list(d.keys())[:6] if isinstance(d,dict) else d[0])
