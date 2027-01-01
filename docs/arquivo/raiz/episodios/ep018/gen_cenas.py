import json,sys
sys.path.insert(0,"/home/claude/2026-11-29_M")
from lib import *
AMA="#FFD23F"; VERD="#2FA84F"; PAPEL="#FBF6E6"; MAR="#8C5A2B"
cenas=[]
def hum(id,preset,x,y,esc,expr="neutro",pose="em_pe",acoes=None,**k):
    e={"id":id,"tipo":"humano","preset":preset,"x":x,"y":y,"escala":esc,"expressao":expr,"pose":pose,"segura":"nada","olhar":"camera","acoes":acoes or []}
    e.update(k); return e
def hop(t0,t1,alt=22,passo=0.9,som=None):
    out=[];t=t0;i=0
    while t<t1-0.3:
        out.append(A(round(t,2),"pula",altura=alt,**({"som":som} if som and i==0 else {})));out.append(A(round(t+0.45,2),"squash",forca=0.1));t+=passo;i+=1
    return out
def boneco(id,x,y,cor,t,pap=True,sc=1.0,som="pop3"):
    """bonequinho: cabeca + corpo (+papel)"""
    ac=[A(t,"entra",jeito="pop",som=som,volume=0.5)] if t is not None else []
    els=[bl(id+"c",x,y-0.022*sc,50*sc,50*sc,"#F2C9A0",raio=25*sc,acoes=list(ac)),
         bl(id+"b",x,y+0.012*sc,62*sc,84*sc,cor,raio=22*sc,acoes=list(ac))]
    if pap: els.append(bl(id+"p",x+0.002,y+0.016*sc,34*sc,42*sc,PAPEL,raio=4,rot=-6,acoes=list(ac)))
    return els
CORES=["#E5322D","#2B7BE4","#2FA84F","#FFD23F","#8B4FD0","#F28C28","#16A5B8","#E8508A","#6B7280","#3A8F5C"]

# ---------- S0a 0-2.1  QUADRO 1: roda + pote + tia com o papel "TIA"
def carinha(id,x,y,t):
    ac=[A(t,"entra",jeito="pop")]
    return [bl(id,x,y,74,74,AMA,raio=37,acoes=list(ac)),bl(id+"e1",x-0.017,y-0.006,12,18,"#2B2440",raio=6,acoes=list(ac)),
            bl(id+"e2",x+0.017,y-0.006,12,18,"#2B2440",raio=6,acoes=list(ac)),bl(id+"m",x,y+0.016,16,16,"#2B2440",raio=8,acoes=list(ac)),
            bl(id+"c1",x-0.026,y+0.006,18,12,"#FF7A8A",raio=6,acoes=list(ac)),bl(id+"c2",x+0.026,y+0.006,18,12,"#FF7A8A",raio=6,acoes=list(ac))]
s=[tx("t1",0.42,0.16,"TIREI EU MESMA",tam=64,cor=AMA,em=0.05,som="pop2",pode_sobrepor=True),
   *carinha("ca",0.71,0.155,0.05),
   hum("fi","crianca_terrivel",0.13,0.40,0.62,"feliz","sentado",assento=False,acoes=[A(0.6,"expressao",para="surpreso")]),
   hum("tio","tiozao_do_churrasco",0.87,0.40,0.62,"feliz","em_pe",acoes=[A(0.8,"expressao",para="surpreso")]),
   hum("vo","vovo_turbo",0.70,0.41,0.55,"feliz","em_pe"),
   hum("tia","tia_do_zap",0.34,0.40,0.78,"surpreso","em_pe",acoes=[A(0.3,"soco",som="pop3")]),
   bl("pap",0.41,0.395,200,150,PAPEL,raio=6,rot=-6,texto="TIA",tam=84,cor_texto="#C0261F",acoes=[A(0.1,"entra",jeito="pop",som="slide"),A(0.1,"escala",para=1.1,dur=0.3,curva="elastico")]),
   bl("pote",0.52,0.545,230,170,"#7FC8E8",raio=30,alpha=0.95),
   bl("pote2",0.52,0.545,230,170,"#FFFFFF",raio=30,alpha=0.18),
   bl("pp1",0.47,0.49,52,64,PAPEL,raio=4,rot=-18),bl("pp2",0.52,0.48,52,64,PAPEL,raio=4,rot=6),bl("pp3",0.57,0.49,52,64,PAPEL,raio=4,rot=22),
   pipo("pipo",0.58,0.40,0.5,0,2.1,olhar="esq",entra=0.0)]
cenas.append({"em":0,"cenario":"sala_natal","paleta":"tomate","elementos":s,"acoes":[A(0.05,"soco",som="pop2")]})

# ---------- S0b 2.1-3.95 close na tia
s=[tx("t1",0.5,0.16,"É O MEU NOME!",tam=70,cor=AMA,em=2.15,som="pop2",pode_sobrepor=True),
   hum("tia","tia_do_zap",0.42,0.44,1.0,"surpreso","em_pe",acoes=[A(2.3,"treme",dur=0.4,forca=6),A(3.0,"expressao",para="nervoso")]),
   bl("pap",0.62,0.36,250,190,PAPEL,raio=6,rot=8,texto="TIA",tam=110,cor_texto="#C0261F",acoes=[A(2.15,"soco",som="pop3"),A(3.0,"treme",dur=0.5,forca=5)]),
   pipo("pipo",0.82,0.52,0.45,2.1,3.95,olhar="esq",extra=[A(2.5,"treme",dur=0.4,forca=5)])]
cenas.append({"em":2.1,"cenario":"sala_natal","paleta":"rosa","luz":"noite","elementos":s})

# ---------- S1 3.95-5.7 recomeça
s=[tx("t1",0.5,0.16,"DE NOVO!",tam=84,cor=AMA,em="linha1",som="pop2",pode_sobrepor=True),
   {"id":"voo","tipo":"fluxo","de":[0.3,0.36],"para":[0.52,0.50],"ritmo":8,"vida":0.9,"adianta":0.5,"cor":"#FBF6E6"},
   bl("pote",0.52,0.545,230,170,"#7FC8E8",raio=30),bl("pote2",0.52,0.545,230,170,"#FFFFFF",raio=30,alpha=0.18),
   hum("tia","tia_do_zap",0.22,0.40,0.7,"cansado","em_pe",acoes=[A(4.3,"expressao",para="bravo")]),
   hum("tio","tiozao_do_churrasco",0.84,0.40,0.62,"cansado","em_pe",acoes=[A(4.5,"expressao",para="triste"),A(4.5,"treme",dur=0.4,forca=5)]),
   {"id":"rel","tipo":"relogio","x":0.52,"y":0.27,"escala":0.32,"horas":4,"giro":3,"acoes":[A("linha1","entra",jeito="pop",som="tique")]},
   pipo("pipo",0.7,0.50,0.45,3.95,5.7,olhar="esq")]
cenas.append({"em":"linha1","cenario":"sala_natal","paleta":"uva","luz":"tarde","elementos":s})

# ---------- S2 5.7-8.49 azar x matematica
s=[tx("az",0.5,0.25,"AZAR",tam=130,cor=BR,em=5.8,jeito="pop",som="pop2",pode_sobrepor=True),
   bl("risc",0.5,0.25,520,34,VERM,raio=10,rot=-7,alpha=0.0,acoes=[A(7.25,"muda",prop="alpha",para=1.0,dur=0.12,som="slide")]),
   tx("mat",0.5,0.40,"MATEMÁTICA",tam=108,cor=AMA,fundo="#2B2440",em=7.46,jeito="pop",som="impacto",rot=-3,pode_sobrepor=True,extra=[A(7.5,"soco")]),
   tx("s1",0.2,0.30,"+",tam=90,cor=BR,em=7.6,som="pop3"),tx("s2",0.82,0.31,"÷",tam=90,cor=BR,em=7.7,som="pop3"),
   tx("s3",0.78,0.51,"=?",tam=80,cor=AMA,em=7.9,som="pop3"),
   bl("ol1",0.455,0.455,92,92,"#FFFFFF",raio=46,alpha=0.0,acoes=[A(7.5,"muda",prop="alpha",para=0.0,dur=0.1)]),
   pipo("pipo",0.3,0.52,0.6,5.7,8.49,sobrancelha=1.1,olhar="dir")]
cenas.append({"em":"linha2","cenario":"chapado","padrao":"halftone","paleta":"menta","elementos":s,"acoes":[A(7.46,"treme",dur=0.3,forca=8)]})

# ---------- S3a 8.49-11.65 dez pessoas
s=[tx("t",0.5,0.16,"10 PESSOAS",tam=88,cor=AMA,em="dez",som="pop2",pode_sobrepor=True)]
for i in range(10):
    s+=boneco(f"b{i}",0.115+i*0.0865,0.34,CORES[i],round(8.95+i*0.19,2),sc=1.25)
s+=[tx("t2",0.5,0.43,"CADA UM TIRA UM PAPEL",tam=52,cor=BR,fundo="#2B2440",em="chance",som="pop",pode_sobrepor=True),
    pipo("pipo",0.5,0.57,0.5,8.49,11.65,sobrancelha=1.0,olhar="cima",extra=[A(10.2,"pula",altura=26),A(10.9,"pula",altura=26)])]
cenas.append({"em":"linha3","cenario":"chapado","padrao":"gradiente_vivo","paleta":"petroleo","elementos":s})

# ---------- S3b 11.65-13.32 37%
s=[tx("t",0.5,0.15,"NINGUÉM SE TIRA:",tam=64,cor=BR,em=11.7,som="pop",pode_sobrepor=True),
   {"id":"n","tipo":"contador","x":0.5,"y":0.30,"valor":0,"sufixo":"%","tam":300,"cor":AMA,"fundo":True,
    "acoes":[A(11.65,"conta",para=37,dur=0.33,som="tique"),A(12.0,"soco",som="impacto")]},
   bl("bar0",0.5,0.44,800,46,"#FFFFFF",raio=23,alpha=0.35),
   bl("bar",0.2,0.44,10,46,VERD,raio=23,acoes=[A(11.65,"muda",prop="largura",para=596,dur=0.33,curva="linear"),A(11.65,"move",para=[0.2+596/2/1080,0.44],dur=0.33,curva="linear")]),
   pipo("pipo",0.5,0.55,0.42,11.65,13.32,olhar="cima",extra=[A(12.95,"pula",altura=14)])]
cenas.append({"em":11.65,"cenario":"chapado","padrao":"raios_hq","paleta":"cobalto","energia":0.7,"elementos":s,"acoes":[A(12.95,"treme",dur=0.3,forca=8)]})

# ---------- S4a 13.32-15.57 dois em cada tres
def pote(id,x,t,xis,t_x,ok=False,cor="#7FC8E8"):
    els=[bl(id,x,0.31,200,230,cor,raio=36,acoes=[A(t,"entra",jeito="pop",som="pop3",volume=0.6)]),
         bl(id+"s",x,0.31,200,230,"#FFFFFF",raio=36,alpha=0.0)]
    for k in range(3): els.append(bl(f"{id}p{k}",x-0.045+0.045*k,0.235,40,52,PAPEL,raio=4,rot=-14+14*k,acoes=[A(t,"entra",jeito="pop")]))
    if xis: els.append(tx(id+"x",x,0.32,"X",tam=190,cor=VERM,em=t_x,jeito="pop",som="impacto2" if False else "pop",pode_sobrepor=True))
    if ok: els.append(tx(id+"o",x,0.32,"OK",tam=100,cor=BR,fundo=VERD,em=t_x,jeito="pop",som="certo",pode_sobrepor=True))
    return els
s=[tx("t",0.5,0.15,"2 EM CADA 3",tam=96,cor=AMA,em="dois",som="pop2",pode_sobrepor=True)]
s+=pote("p1",0.2,13.5,True,14.0)+pote("p2",0.5,13.7,True,14.35)+pote("p3",0.8,13.9,False,None)
s+=[pipo("pipo",0.5,0.52,0.5,13.32,15.57,olhar="cima",sobrancelha=1.2,extra=[A(14.6,"treme",dur=0.5,forca=4),A(15.0,"treme",dur=0.55,forca=8)])]
cenas.append({"em":"linha4","cenario":"chapado","padrao":"espiral","paleta":"noite","velocidade":0.6,"energia":0.5,"elementos":s})

# ---------- S4b 15.57-16.29 ESTOURO
s=[tx("t",0.5,0.15,"2 EM CADA 3",tam=96,cor=AMA,pode_sobrepor=True)]
s+=pote("p1",0.2,None,True,None)+pote("p2",0.5,None,True,None)+pote("p3",0.8,None,False,None)
for e in s:   # potes ja prontos: tira as entradas
    e["acoes"]=[]
s[1]["acoes"]=[]
s+=[{"id":"pipo","tipo":"pipo","x":0.5,"y":0.55,"escala":0.45,"olhar":"cima","acoes":[A("errado","estoura",som="estouro",volume=1.0,som_atraso=-0.1),A(15.95,"pula",altura=24)]},
    tx("e1",0.5,0.40,"ERRADO!",tam=80,cor=BR,fundo=VERM,em="errado",jeito="pop",som="pop2",rot=-5,pode_sobrepor=True)]
cenas.append({"em":"errado","cenario":"chapado","padrao":"halftone","paleta":"tomate","transicao":"papel","transicao_dur":0.3,"elementos":s,
   "acoes":[A("errado","reacao",estilo="fa",alvo="pipo",dur=0.6,som=False),A("errado","flash")]})

# ---------- S5a 16.29-18.33  20 e 100
s=[{"id":"n","tipo":"contador","x":0.5,"y":0.19,"valor":37,"sufixo":"%","tam":170,"cor":AMA,"fundo":True,
    "acoes":[A(16.35,"entra",jeito="pop",som="pop2")]},
   tx("l20",0.5,0.30,"20 PESSOAS",tam=76,cor=BR,fundo="#2B2440",em="vinte",som="pop",pode_sobrepor=True),
   tx("l100",0.5,0.30,"100 PESSOAS",tam=76,cor=BR,fundo="#2B2440",em="cem",som="pop",pode_sobrepor=True)]
s[2]["acoes"]=[A(17.4,"entra",jeito="pop",som="pop")]; s[1]["acoes"].append(A(17.38,"sai",jeito="some"))
for i in range(20):
    s.append(bl(f"d{i}",0.105+i*0.0415,0.375,32,32,CORES[i%10],raio=16,acoes=[A(round(16.7+i*0.026,2),"entra",jeito="pop",som="pop3",volume=0.2 if i%4==0 else 0.0001)]))
for i in range(100):
    r=i//25;c=i%25
    s.append(bl(f"e{i}",0.105+c*0.0345,0.43+r*0.03,22,22,CORES[(i*3)%10],raio=11,acoes=[A(round(17.42+i*0.0085,3),"entra",jeito="pop",som="pop3",volume=0.2 if i%12==0 else 0.0001)]))
s.append(pipo("pipo",0.5,0.545,0.4,16.29,18.33,forma="pipoca",olhar="cima"))
cenas.append({"em":"linha5","cenario":"chapado","padrao":"papel_rasgado","paleta":"laranja","elementos":s})

# ---------- S5b 18.33-19.95 37% teimoso
s=[tx("t",0.5,0.15,"A CONTA QUASE\nNÃO MUDA",tam=64,cor=BR,em="conta",som="pop2",pode_sobrepor=True),
   {"id":"n","tipo":"contador","x":0.5,"y":0.34,"valor":37,"sufixo":"%","tam":300,"cor":AMA,"fundo":True,
    "acoes":[A("conta","entra",jeito="pop",som="impacto"),A(19.33,"treme",dur=0.5,forca=14,som="pop3"),A(19.7,"soco")]},
   tx("l1",0.5,0.475,"20 = 37%",tam=76,cor=BR,fundo="#2B2440",em="quase",som="pop",pode_sobrepor=True),
   tx("l2",0.5,0.54,"100 = 37%",tam=76,cor=BR,fundo="#2B2440",em="quase#1",som="pop",pode_sobrepor=True),
   pipo("pipo",0.86,0.55,0.32,18.33,19.95,forma="pipoca",olhar="esq",extra=[A(19.3,"treme",dur=0.4,forca=4)])]
cenas.append({"em":"conta","cenario":"chapado","padrao":"raios_hq","paleta":"rosa","energia":0.8,"elementos":s})

# ---------- S6a 19.95-22.3 pergaminho 1708
fx=0.76; fy=0.40
def P(id,dx,dy,w,h,cor,raio):
    return bl(id,fx+dx/1080,fy+dy/1920,w,h,cor,raio=raio,acoes=[A("francês","entra",jeito="pop",som="pop3" if id=="pw" else None) if id=="pw" else A("francês","entra",jeito="pop"),A(21.6,"treme",dur=0.35,forca=3)])
s=[tx("t",0.5,0.14,"UM MATEMÁTICO\nFRANCÊS",tam=60,cor=BR,em="matemático",som="pop2",pode_sobrepor=True),
   bl("perg",0.33,0.34,520,420,"#EAD9A8",raio=40,acoes=[A("matemático","entra",jeito="pop",som="slide")]),
   bl("pg1",0.33,0.225,560,34,"#B08A4A",raio=17,acoes=[A("matemático","entra",jeito="pop")]),
   bl("pg2",0.33,0.455,560,34,"#B08A4A",raio=17,acoes=[A("matemático","entra",jeito="pop")]),
   tx("ano",0.33,0.34,"1708",tam=170,cor="#6B3E1F",em=21.2,som="impacto",jeito="pop",pode_sobrepor=True),
   P("pw",0,-70,250,200,"#EDE7E3",100),P("pw1",-112,30,100,130,"#EDE7E3",50),P("pw2",112,30,100,130,"#EDE7E3",50),P("pw3",-112,110,64,64,"#EDE7E3",32),P("pw4",112,110,64,64,"#EDE7E3",32),
   P("pcb",0,-25,150,160,"#F2C9A0",70),P("pol1",-26,-40,16,16,"#2B2440",8),P("pol2",26,-40,16,16,"#2B2440",8),
   P("pbo",0,-0,48,14,"#B5413A",7),P("pgr",0,38,88,38,PAPEL,12),P("pco",0,140,230,120,"#6A3FA0",40),
   pipo("pipo",0.30,0.55,0.4,19.95,22.3,forma="pipoca",olhar="dir")]
cenas.append({"em":"linha6","cenario":"chapado","padrao":"bokeh","paleta":"mostarda","elementos":s})

# ---------- S6b 22.3-23.65 300 anos
s=[{"id":"n","tipo":"contador","x":0.5,"y":0.25,"valor":300,"prefixo":"+","sufixo":" ANOS","tam":150,"cor":AMA,"fundo":True,
    "acoes":[A("anos","squash",forca=0.1,som="impacto")]},
   {"id":"rel","tipo":"relogio","x":0.5,"y":0.45,"escala":0.45,"horas":2,"giro":2.5,"acoes":[A(22.3,"entra",jeito="pop",som="pop")]},
   tx("t",0.5,0.145,"HÁ MAIS DE",tam=60,cor=BR,em=22.32,som="pop",pode_sobrepor=True),
   pipo("pipo",0.2,0.53,0.4,22.3,23.65,forma="pipoca",olhar="dir")]
cenas.append({"em":"trezentos","cenario":"chapado","padrao":"grade_retro","paleta":"uva","elementos":s})

# ---------- S7a 23.65-26.2 nao foi a tia
s=[tx("t",0.5,0.16,"FOI A TIA?",tam=96,cor=AMA,em="linha7",som="pop2",pode_sobrepor=True),
   hum("tia","tia_do_zap",0.40,0.43,0.85,"feliz","em_pe",acoes=[A("roubou","pula",altura=14),A("roubou","expressao",para="charmoso")]),
   bl("pap",0.66,0.38,150,120,PAPEL,raio=6,rot=10,texto="TIA",tam=70,cor_texto="#C0261F",acoes=[A("foi","entra",jeito="pop",som="pop3")]),
   tx("nao",0.5,0.54,"NÃO FOI!",tam=70,cor=BR,fundo=VERD,em="roubou",som="certo",rot=-4,pode_sobrepor=True),
   pipo("pipo",0.82,0.50,0.4,23.65,26.2,forma="pipoca",olhar="esq")]
cenas.append({"em":"linha7","cenario":"sala_natal","paleta":"menta","luz":"tarde","elementos":s})

# ---------- S7b 26.2-27.4 provavelmente + lupa + reacao
s=[tx("t",0.5,0.16,"PROVAVELMENTE...",tam=70,cor=AMA,em=26.25,jeito="aparece",pode_sobrepor=True),
   hum("tia","tia_do_zap",0.40,0.43,0.85,"feliz","em_pe",acoes=[A(26.5,"olha",para="dir")]),
   {"id":"lu","tipo":"icone","qual":"lupa","x":0.95,"y":0.20,"escala":1.1,"acoes":[A(26.25,"move",para=[0.50,0.31],dur=0.5,curva="rapido",som="whoosh",volume=0.5)]},
   pipo("pipo",0.82,0.52,0.4,26.2,27.4,forma="pipoca",olhar="esq")]
cenas.append({"em":"provavelmente","cenario":"sala_natal","paleta":"petroleo","luz":"noite","elementos":s,
   "acoes":[A("provavelmente","reacao",estilo="grilo",alvo="tia",dur=1.0,som=False,forca=0.8)]})

# ---------- S8 27.4-30.12 celular grupo
DK="#2B2440"
s=[bl("cab",0.5,0.12,860,120,DK,raio=30,acoes=[A(27.45,"entra",jeito="desce",som="slide")]),
   tx("g",0.38,0.12,"FAMÍLIA",tam=62,cor=BR,em=27.5,som="pop",pode_sobrepor=True),
   {"id":"arv","tipo":"arvore_natal","x":0.70,"y":0.12,"altura":130,"luzes":1.0,"camada":"topo","acoes":[A(27.5,"entra",jeito="pop")]},
   bl("m1",0.37,0.235,600,110,DK,raio=34,texto="Sorteio amanhã!",tam=46,acoes=[A("grupo","entra",jeito="desliza_esq",som="pop3")]),
   bl("m2",0.63,0.345,600,110,"#1E8A4C",raio=34,texto="Vou mandar um vídeo",tam=44,acoes=[A("família","entra",jeito="desliza_dir",som="pop3")]),
   bl("m3",0.37,0.455,600,110,DK,raio=34,texto="Manda antes!",tam=46,acoes=[A("antes","entra",jeito="desliza_esq",som="pop3")]),
   bl("env",0.5,0.545,420,96,"#E5322D",raio=48,texto="ENVIAR",tam=50,acoes=[A("sorteio","entra",jeito="pop",som="pop2"),A(29.7,"soco",som="pop")]),
   {"id":"sa","tipo":"seta","x":0.80,"y":0.50,"vetor":[-130,40],"cor":"#E5322D","acoes":[A("sorteio","entra",jeito="pop",som="slide")]},
   pipo("pipo",0.84,0.56,0.35,27.4,30.12,forma="pipoca",pose="apontando",aponta_para=[-120,-40])]
cenas.append({"em":"linha8","cenario":"celular","hora":"20:15","cor_tela":"#E6F2EA","paleta":"menta","elementos":s})

# ---------- S9a 30.12-32.26 refaz
def botao(id,x,y,w,cor,txt,tam,acoes):
    return bl(id,x,y,w,300,cor,raio=48,texto=txt,tam=tam,acoes=acoes)
s=[tx("t",0.5,0.15,"E NA SUA?",tam=100,cor=AMA,em=30.17,som="pop2",pode_sobrepor=True),
   botao("b1",0.5,0.36,600,"#E5322D","REFAZ",84,[A("refaz","entra",jeito="pop",som="pop2"),A(31.9,"soco",som="pop3")]),
   pipo("pipo",0.5,0.56,0.45,30.12,32.26,forma="pipoca",pose="apontando",aponta_para=[-150,-130],olhar="cima",extra=[A(31.0,"pula",altura=24)])]
cenas.append({"em":"linha9","cenario":"chapado","padrao":"luzes","paleta":"uva","elementos":s})
# ---------- S9b 32.26-fim
s=[tx("t",0.5,0.15,"OU...",tam=100,cor=AMA,em=32.3,som="pop2",pode_sobrepor=True),
   botao("b1",0.26,0.36,440,"#E5322D","REFAZ",70,[]),
   botao("b2",0.74,0.36,440,"#2B7BE4","FINGE QUE NÃO VIU",48,[A("finge","entra",jeito="pop",som="pop2"),A(33.2,"squash",forca=0.08,som="pop3")]),
   pipo("pipo",0.5,0.56,0.45,32.26,34.2,forma="pipoca",pose="apontando",aponta_para=[160,-130],olhar="dir",extra=[A(32.9,"pula",altura=24)])]
cenas.append({"em":"ou","cenario":"chapado","padrao":"luzes","paleta":"noite","elementos":s})

# ---------- som
cortes=[2.1,3.95,5.7,8.49,11.65,13.32,16.29,18.33,19.95,22.3,23.65,26.2,27.4,30.12,32.26]
WH="assets/sfx/air-whoosh/whoosh_1passada.ogg"
sfx=[[WH,round(c-0.12,2),0.22] for c in cortes]
sfx+=[[["/home/claude/2026-11-29_M/som/percussao_nivelada.wav",0,37,1.0],0,1.0],
      ["assets/sfx/memes/riser.ogg",13.5,0.5],
      ["assets/sfx/3-pop-sounds/pop2.ogg",15.57,3.7],
      ["assets/sfx/pop-effect-sounds/p_4.ogg",15.57,2.26],
      ["assets/sfx/memes/boing.ogg",15.68,0.6],
      ["assets/sfx/memes/certo.ogg",24.9,0.5],
      ["assets/sfx/memes/grilo.ogg",26.4,0.5]]
out={"paleta":"tomate","musica":"percussao","musica_inicio":0,"whoosh_nos_cortes":False,"cauda":0.08,
     "silencios":[[0,40]],"sfx":sfx,"cenas":cenas}
json.dump(out,open(W+"/cenas.json","w"),ensure_ascii=False,indent=1)
print("ok",len(cenas))
