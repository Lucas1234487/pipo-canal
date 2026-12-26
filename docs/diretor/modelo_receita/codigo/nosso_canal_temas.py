"""Quais temas trouxeram inscrito nos nossos shorts (YouTube), descontando a epoca. Temas marcados a mao pelo titulo.
Uso, na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nosso_canal_temas.py"""
import json,re,numpy as np
T={ 'coisa do dia a dia explicada (corpo, casa, comida)':['sorvete d','panetone demora','areia queima','Pernilongo','cheiro da pr','música nova','escuta seu nome','Uva-passa','tickle','sugar rush','apagou na ceia','fruta do panetone','Pisca-pisca','boato de 1919','cranberries'],
 'céu e espaço':['Natal do espaço','Oxigênio','NASA waits','one color','shooting star','Terra perto do Sol','Lua gigante'],
 'dinossauro e bicho':['Asteroide','ossinho da sorte','pombo','Dinossauro com olho','olho fosse do lado','vikings','Schrödinger','cat\'s tower','Extinto há 66'],
 'história e lenda':['virava ouro','Navio fantasma','radioativo','esquecem o nome','envelheceu 10','dialed Santa','despachar pra','nervous one'],
 'dinheiro, compra e golpe':['Metade do dobro','Ela aguenta','13º cai','tira print','voz da sua filha','carrinho não é','money really','custa mais que o aluguel','caixinha','Ano que vem eu','feed comeu'],
 'Natal, família e debate':['Amigo secreto','pickle','Hot Christmas','Secret Santa','petals','aren\'t cheating','torta','regifts','árvore sai','Papai Noel','elf moved','Rojão','bola da vov','replies slow','GTA VI']}
d=json.load(open('dados/yt_curvas_2026-12-26.json')); R=[]
for k,v in d.items():
    t=v.get('total') or {}; vi=t.get('views') or 0
    if vi>=300 and v['duracao_s']<=180: R.append((v['publicado'],v['duracao_s'],vi,t.get('subscribersGained') or 0,v['titulo']))
R.sort(); V=np.array([r[2] for r in R],float); S=np.array([r[3] for r in R],float); D=np.array([r[1] for r in R],float); B=np.digitize(np.arange(len(R)),[16,32,48])
E=np.zeros(len(R))
for b in range(4): z=B==b; E[z]=V[z]*S[z].sum()/V[z].sum()                 # esperado de cada video pela epoca
for b in range(4):                                                         # e pela duracao (29 s ou mais), dentro da epoca
    for l in(0,1):
        z=(B==b)&((D>=29)==bool(l)); 
        if z.sum(): E[z]*=1.
G=np.array([next((g for g,P in T.items() if any(p in r[4] for p in P)),'sem tema') for r in R]); print('sem tema:',[r[4] for r,g in zip(R,G) if g=='sem tema'])
rng=np.random.default_rng(0); print(f"{'tema':<54}{'vid':>4}{'insc':>5}{'/video':>8}{'/mil':>7}{'vezes':>7}  faixa 80%   sorte")
for g in list(T)+(['sem tema'] if (G=='sem tema').any() else []):
    z=G==g; o,e=S[z].sum(),E[z].sum(); I=np.where(z)[0]; x=[S[j].sum()/max(E[j].sum(),1e-9) for j in(rng.choice(I,len(I)) for _ in range(4000))]
    c=0
    for _ in range(4000):
        p=np.arange(len(R))
        for b in range(4): q=np.where(B==b)[0]; p[q]=rng.permutation(q)
        c+=S[p][z].sum()/E[p][z].sum()>=o/e
    print(f"{g:<54}{z.sum():4d}{int(o):5d}{o/z.sum():8.2f}{1000*o/V[z].sum():7.2f}{o/e:7.2f}  {np.percentile(x,10):.2f} a {np.percentile(x,90):.2f}  {100*c/4000:.0f}%")
t=sorted(R,key=lambda r:(-r[3],-r[3]/r[2]))[:10]; print('10 que mais trouxeram:',[(r[3],int(r[1]),r[4][:40]) for r in t]); print('com 30 s ou mais:',sum(r[1]>=30 for r in t),'de 10; no canal:',int((D>=30).sum()),'de',len(R))
