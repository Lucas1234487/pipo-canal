import json,sys
sys.path.insert(0,"/home/claude/2026-11-29_C")
from lib import *

def termo2(pre,x,y,h,cor,f0,f1,t,dur,cor2=None,som=None):
    base=y+h/2/1920; H0=h*f0; H1=h*f1
    els=[bl(pre+"_tb",x,y,54,h,"#F4F4F4",raio=27),bl(pre+"_bu",x,base+0.012,96,96,cor,raio=48)]
    a=[A(t,"muda",prop="altura",para=H1,dur=dur,curva="linear"),A(t,"move",para=[x,base-H1/2/1920],dur=dur,curva="linear")]
    if som: a[0]["som"]=som
    if cor2: a.append(A(t+dur*0.5,"muda",prop="cor",para=cor2))
    els.append(bl(pre+"_co",x,base-H0/2/1920,32,H0,cor,raio=16,acoes=a))
    return els

cenas=[]
# S0 quadro 1
s0=[tx("t1",0.4,0.235,"AREIA FRITA.\nMAR FRESCO.\nPOR QUÊ?",tam=70,cor=AMA,em=0.05,som="pop2",pode_sobrepor=True)]
s0+=termo("ta",0.17,0.47,300,VERM,0.9)+termo("tm",0.83,0.47,300,AZUL,0.28)
s0+=[tx("la",0.17,0.375,"AREIA",tam=52,cor=VERM,fundo="#FFFFFF",em=0.05),tx("lm",0.83,0.375,"MAR",tam=52,cor=AZUL,fundo="#FFFFFF",em=0.05)]
s0+=puffs("fu0",0.5,0.61,0.0,3)+puffs("fu1",0.5,0.61,0.15,3)
s0.append({"id":"hu","tipo":"humano","preset":"estagiario","x":0.5,"y":0.50,"escala":0.7,"expressao":"surpreso","pose":"comemorando",
  "acoes":[A(0.1,"pula",altura=40,som="pop3"),A(0.7,"pula",altura=40),A(1.3,"pula",altura=40,som="pop3"),A(1.9,"pula",altura=40),A(0.9,"expressao",para="esforco")]})
s0.append(pipo("pipo",0.32,0.56,0.45,0,2.1))
cenas.append({"em":0,"cenario":"praia","luz":"dia","paleta":"mostarda","elementos":s0,"acoes":[A(0.05,"soco",som="pop2")]})
# S1 mar fresquinha
s1=[tx("t",0.5,0.235,"MAR FRESQUINHA",tam=76,cor=BR,em=2.3,jeito="aparece")]
s1+=termo("ta",0.17,0.47,300,VERM,0.9)+termo("tm",0.83,0.47,300,AZUL,0.28)
s1+=[tx("la",0.17,0.375,"AREIA",tam=52,cor=VERM,fundo="#FFFFFF"),tx("lm",0.83,0.375,"MAR",tam=52,cor=AZUL,fundo="#FFFFFF")]
s1.append({"id":"hu","tipo":"humano","preset":"estagiario","x":0.5,"y":0.50,"escala":0.7,"expressao":"feliz","pose":"acenando",
  "acoes":[A(2.3,"pula",altura=20),A(3.0,"squash",forca=0.1),A(3.3,"pula",altura=20)]})
s1.append(pipo("pipo",0.4,0.56,0.45,2.1,4.14))
cenas.append({"em":2.1,"cenario":"praia","luz":"dia","paleta":"cobalto","elementos":s1})
# S2 50 graus
s2=[tx("t",0.5,0.17,"AREIA SECA AO SOL",tam=64,cor=AMA,em="linha1",pode_sobrepor=True)]
s2+=termo2("tg",0.78,0.40,420,VERM,0.2,0.97,4.3,2.4,som=None)
s2+=ondas_calor("oc",[0.50,0.62,0.38],0.58,4.4,6.9)
s2.append(pipo("pipo",0.27,0.50,0.6,4.14,6.95,entra=4.2))
cenas.append({"em":"linha1","cenario":"praia","luz":"tarde","paleta":"tomate","elementos":s2})
# S3 cinquenta
s3=[{"id":"n","tipo":"contador","x":0.5,"y":0.28,"valor":50,"sufixo":" °C","tam":210,"cor":VERM,"fundo":True,
     "acoes":[A("cinquenta","entra",jeito="pop",som="impacto"),A("graus","soco")]},
    tx("t",0.5,0.45,"PODE PASSAR!",tam=64,cor=AMA,em="graus",som="pop"),
    pipo("pipo",0.5,0.54,0.5,6.9,8.17,olhar="cima")]
cenas.append({"em":"cinquenta","cenario":"chapado","padrao":"raios_hq","paleta":"tomate","energia":0.8,"elementos":s3,"acoes":[A("cinquenta","treme",dur=0.4,forca=10)]})
# S4 mesmo sol
s4=[bl("sol",0.5,0.20,250,250,AMA,raio=125,acoes=[A("linha2","entra",jeito="pop",som="pop"),A(8.6,"pisca",ritmo=3,dur=1.5,brilho=True,cor="#FFF1B8")]),
    {"id":"s1","tipo":"seta","x":0.36,"y":0.31,"vetor":[-150,190],"cor":AMA,"acoes":[A("sol","entra",jeito="pop",som="slide")]},
    {"id":"s2","tipo":"seta","x":0.64,"y":0.31,"vetor":[150,190],"cor":AMA,"acoes":[A("sol","entra",jeito="pop",som="slide")]},
    tx("la",0.2,0.52,"AREIA",tam=56,cor=VERM,fundo="#FFFFFF",em="sol",som="pop2"),
    tx("lm",0.8,0.52,"MAR",tam=56,cor=AZUL,fundo="#FFFFFF",em="sol#1",som="pop2"),
    tx("mesmo",0.5,0.40,"MESMO SOL",tam=70,cor=BR,fundo="#E5322D",em="mesmo",som="impacto",rot=-4),
    pipo("pipo",0.5,0.54,0.45,8.17,9.91)]
cenas.append({"em":"linha2","cenario":"chapado","padrao":"ceu","ceu":"dia","paleta":"cobalto","elementos":s4})
# S5 calor especifico
s5=[bl("pr",0.5,0.30,780,330,"#FFFFFF",raio=26,acoes=[A("nome","entra",jeito="pop",som="pop")]),
    tx("t",0.5,0.30,"CALOR\nESPECÍFICO",tam=96,cor=ESC,em="nome",som="pop2",pode_sobrepor=True),
    tx("t0",0.5,0.145,"O SEGREDO TEM NOME",tam=60,cor=BR,em="segredo",jeito="aparece"),
    {"id":"lu","tipo":"icone","qual":"lupa","x":0.78,"y":0.47,"escala":0.9,"acoes":[A("especifico","entra",jeito="pop",som="pop3")]},
    pipo("pipo",0.24,0.50,0.6,9.91,12.62,sobrancelha=1.1,olhar="dir")]
cenas.append({"em":"linha3","cenario":"praia","luz":"tarde","paleta":"rosa","elementos":s5})
# S6a energia
s6=[tx("t",0.5,0.17,"ENERGIA PRA\nESQUENTAR",tam=70,cor=AMA,em="linha4",jeito="aparece",pode_sobrepor=True),
    {"id":"b","tipo":"barra","x":0.62,"y":0.52,"valor":5,"max":100,"altura":330,"largura":170,"cor":AMA,"nome":"ENERGIA",
     "acoes":[A("quanta","entra",jeito="sobe",som="slide"),A("energia","cresce",para=100,dur=1.4,som="tique")]},
    pipo("pipo",0.24,0.48,0.6,12.62,14.6,entra=None)]
cenas.append({"em":"linha4","cenario":"chapado","padrao":"gradiente_vivo","paleta":"petroleo","elementos":s6})
# S6b 1 grau
s6b=[tx("t",0.5,0.17,"+1 GRAU",tam=96,cor=AMA,em="esquentar",som="pop2",pode_sobrepor=True)]
s6b+=termo2("tt",0.5,0.40,330,VERM,0.35,0.6,14.8,0.6,som="tique")
s6b+=[bl("ar",0.18,0.44,210,160,"#E8C170",raio=70,texto="AREIA",tam=44,acoes=[A("esquentar","entra",jeito="pop",som="pop")]),
      bl("ag",0.82,0.44,170,210,"#4DA3FF",raio=85,texto="ÁGUA",tam=44,acoes=[A("grau","entra",jeito="pop",som="pop")]),
      pipo("pipo",0.5,0.575,0.3,14.6,15.82)]
cenas.append({"em":"esquentar","cenario":"chapado","padrao":"gradiente_vivo","paleta":"uva","elementos":s6b})
# S7 pre-estouro
s7=[tx("t",0.5,0.17,"ÁGUA x AREIA",tam=72,cor=AMA,em="linha5",pode_sobrepor=True),
    {"id":"b1","tipo":"barra","x":0.62,"y":0.54,"valor":1,"max":4,"altura":340,"largura":120,"cor":"#E8C170","nome":"AREIA 1","acoes":[A("linha5","entra",jeito="sobe",som="pop")]},
    {"id":"b2","tipo":"barra","x":0.84,"y":0.54,"valor":0.2,"max":4,"altura":340,"largura":120,"cor":"#4DA3FF","nome":"ÁGUA",
     "acoes":[A("precisa","entra",jeito="sobe",som="pop"),A(16.3,"cresce",para=2.8,dur=0.7,som="tique")]},
    pipo("pipo",0.22,0.47,0.8,15.82,17.05,extra=[A(16.4,"treme",dur=0.6,forca=5),A(16.9,"treme",dur=0.3,forca=9)])]
cenas.append({"em":"linha5","cenario":"praia","luz":"tarde","paleta":"laranja","elementos":s7})
# S8 estouro
s8=[tx("t",0.5,0.17,"4x MAIS ENERGIA",tam=70,cor=AMA,em="quatro",som="pop2",pode_sobrepor=True),
    {"id":"b1","tipo":"barra","x":0.62,"y":0.54,"valor":1,"max":4,"altura":340,"largura":120,"cor":"#E8C170","nome":"AREIA 1"},
    {"id":"b2","tipo":"barra","x":0.84,"y":0.54,"valor":2.8,"max":4,"altura":340,"largura":120,"cor":"#4DA3FF","nome":"ÁGUA 4",
     "acoes":[A("quatro","cresce",para=4,dur=0.35,curva="rapido",som="pop3"),A("vezes","soco")]},
    {"id":"pipo","tipo":"pipo","x":0.22,"y":0.47,"escala":0.8,"olhar":"dir",
     "acoes":[A("quatro","estoura",som="estouro",volume=1.0,som_atraso=-0.1),A(17.6,"pula",altura=22),A(18.1,"squash",forca=0.12)]}]
cenas.append({"em":"quatro","cenario":"praia","luz":"tarde","paleta":"laranja","transicao":"zoom_blur","transicao_dur":0.3,"elementos":s8,
   "acoes":[A("quatro","reacao",estilo="ohh",alvo="pipo",dur=0.7,som=False),A("quatro","flash")]})
# S9a corrida
def olhos(pre,x,y,esc=1):
    return []
s9=[tx("t",0.5,0.17,"CORRIDA!",tam=84,cor=BR,em="linha6",pode_sobrepor=True),
    bl("l1",0.5,0.325,900,10,"#FFFFFF",raio=5,alpha=0.7),bl("l2",0.5,0.44,900,10,"#FFFFFF",raio=5,alpha=0.7),
    bl("fim",0.9,0.35,30,300,"#FFFFFF",raio=4,texto=None),
    bl("grao",0.14,0.27,130,130,"#C9922F",raio=65,texto="!",tam=70,acoes=[A("rapidinho","move",para=[0.82,0.27],dur=0.65,curva="rapido",som="whoosh")]),
    bl("gota",0.14,0.385,110,150,"#4DA3FF",raio=55,texto="z",tam=56,acoes=[A("rapidinho","move",para=[0.30,0.385],dur=1.4,curva="linear")]),
    tx("la",0.14,0.215,"AREIA",tam=40,cor=BR,em="areia",som="pop"),tx("lg",0.14,0.45,"ÁGUA",tam=40,cor=BR,em="areia",som="pop"),
    pipo("pipo",0.5,0.54,0.4,18.86,20.78,forma="pipoca")]
cenas.append({"em":"linha6","cenario":"chapado","padrao":"formas","paleta":"cobalto","elementos":s9})
# S9b dia todo
s9b=[tx("t",0.5,0.17,"O DIA TODO...",tam=78,cor=AMA,em="mar",pode_sobrepor=True),
     {"id":"rel","tipo":"relogio","x":0.5,"y":0.38,"escala":0.5,"horas":3,"giro":1.2,"acoes":[A("mar","entra",jeito="pop",som="tique")]},
     bl("gota",0.2,0.50,80,110,"#4DA3FF",raio=40,texto="zzz",tam=30,acoes=[A("demora","move",para=[0.36,0.50],dur=1.5,curva="linear")]),
     tx("zz",0.30,0.43,"ZZZ",tam=56,cor=BR,em="dia",som="pop"),
     pipo("pipo",0.78,0.52,0.5,20.78,22.41,forma="pipoca")]
cenas.append({"em":"mar","cenario":"chapado","padrao":"ceu","ceu":"tarde","paleta":"mostarda","elementos":s9b})
# S10 molhada
s10=[tx("t",0.5,0.17,"AREIA MOLHADA",tam=76,cor=BR,em="linha7",pode_sobrepor=True),
     bl("mol",0.5,0.655,1100,130,"#9C7A3A",raio=4,alpha=0.85,acoes=[A("molhada","entra",jeito="aparece",som="slide")]),
     tx("ml",0.5,0.52,"BEM MENOS CALOR",tam=44,cor=ESC,fundo="#FFFFFF",em="perto",som="pop"),
     {"id":"hu","tipo":"humano","preset":"estagiario","x":0.62,"y":0.45,"escala":0.7,"expressao":"neutro","pose":"em_pe",
      "acoes":[A("molhada","expressao",para="feliz"),A("molhada","pula",altura=20,som="pop3")]},
     pipo("pipo",0.25,0.50,0.5,22.41,24.5,forma="pipoca")]
s10+=termo2("tt",0.88,0.37,260,VERM,0.9,0.25,22.9,1.2,cor2=AZUL,som="tique")
cenas.append({"em":"linha7","cenario":"praia","luz":"dia","paleta":"uva","elementos":s10})
# S10b queima menos
s10b=[tx("t",0.5,0.17,"QUEIMA BEM MENOS",tam=70,cor=AMA,em="queima",pode_sobrepor=True)]
s10b+=termo2("tt",0.5,0.40,360,AZUL,0.5,0.15,24.5,1.0,som="tique")
s10b+=[tx("ok",0.78,0.40,"OK",tam=100,cor=BR,fundo="#2FA84F",em="menos",som="certo"),
       pipo("pipo",0.2,0.46,0.65,24.5,25.76,forma="pipoca")]
cenas.append({"em":"queima","cenario":"chapado","padrao":"ondas","paleta":"menta","elementos":s10b})
# S11a dica
s11=[tx("t",0.5,0.17,"DICA!",tam=100,cor=AMA,em="dica",som="pop2",pode_sobrepor=True),
     {"id":"hu","tipo":"humano","preset":"maratonista","x":0.2,"y":0.45,"escala":0.7,"pose":"correndo",
      "acoes":[A("corre","move",para=[0.78,0.45],dur=1.3,curva="suave",som="passos")]},
     {"id":"sa","tipo":"seta","x":0.3,"y":0.55,"vetor":[400,60],"cor":AMA,"acoes":[A("pela","entra",jeito="pop",som="slide")]},
     tx("ml",0.5,0.53,"PELA AREIA MOLHADA",tam=44,cor=ESC,fundo="#FFFFFF",em="areia#2",som="pop"),
     pipo("pipo",0.5,0.40,0.45,25.76,27.8,forma="pipoca",olhar="dir")]
cenas.append({"em":"linha8","cenario":"praia","luz":"dia","paleta":"cobalto","elementos":s11})
# S11b chinelo
def chinelo(id,x,y,rot,t):
    return [bl(id+"s",x,y,150,330,"#2FA84F",raio=70,rot=rot,acoes=[A(t,"entra",jeito="cai",som="pop3")]),
            bl(id+"a",x,y-0.03,130,70,"#FFD23F",raio=30,rot=rot,acoes=[A(t,"entra",jeito="cai")])]
s11b=[]
s11b+=chinelo("c1",0.36,0.42,-12,"vai")+chinelo("c2",0.64,0.42,12,"chinelo")
s11b+=[pipo("pipo",0.5,0.50,0.4,27.8,28.99,forma="pipoca")]
cenas.append({"em":"ou","cenario":"chapado","padrao":"bokeh","paleta":"mostarda","elementos":s11b})
# S12a manda
s12=[tx("t",0.5,0.17,"MANDA PRA ELE",tam=80,cor=AMA,em="linha9",pode_sobrepor=True),
     {"id":"hu","tipo":"humano","preset":"marombeiro","x":0.2,"y":0.48,"escala":0.7,"pose":"muque",
      "acoes":[A(29.2,"pula",altura=110,som="pop3"),A(29.2,"move",para=[0.4,0.48],dur=0.5),A(29.85,"pula",altura=110,som="pop3"),A(29.85,"move",para=[0.6,0.48],dur=0.5),
               A(30.5,"pula",altura=110,som="pop3"),A(30.5,"move",para=[0.78,0.48],dur=0.5)]},
     {"id":"pipo","tipo":"pipo","x":0.3,"y":0.30,"escala":0.45,"forma":"pipoca","olhar":"dir",
      "acoes":[A(29.2,"pula",altura=110),A(29.2,"move",para=[0.5,0.30],dur=0.5),A(29.85,"pula",altura=110),A(29.85,"move",para=[0.7,0.30],dur=0.5),
               A(30.5,"pula",altura=110),A(30.5,"move",para=[0.62,0.30],dur=0.5)]}]
cenas.append({"em":"linha9","cenario":"praia","luz":"tarde","paleta":"laranja","elementos":s12})
# S12b pulando feito pipoca
s12b=[tx("t",0.5,0.17,"PULANDO FEITO\nPIPOCA!",tam=72,cor=BR,em="pulando",som="pop2",pode_sobrepor=True),
      {"id":"hu","tipo":"humano","preset":"marombeiro","x":0.35,"y":0.46,"escala":0.7,"pose":"comemorando",
       "acoes":[A(31.0,"pula",altura=110,som="pop3"),A(31.6,"pula",altura=110,som="pop3"),A(32.1,"pula",altura=110)]},
      pipo("pipo",0.68,0.48,0.6,30.89,32.42,forma="pipoca",extra=[A(31.0,"pula",altura=110),A(31.6,"pula",altura=110),A(32.1,"pula",altura=110)])]
cenas.append({"em":"pulando","cenario":"chapado","padrao":"formas","paleta":"rosa","elementos":s12b})
# S13 final
def botao(id,x,cor,t,tx_):
    return bl(id,x,0.34,270,150,cor,raio=40,texto=tx_,tam=50,acoes=[A(t,"entra",jeito="pop",som="pop2")])
s13=[tx("t",0.5,0.17,"E VOCÊ?",tam=96,cor=AMA,em="linha10",pode_sobrepor=True),
     botao("b1",0.2,"#E5322D","corre","CORRE"),botao("b2",0.5,"#2B7BE4","pula","PULA"),botao("b3",0.8,"#2FA84F","chinelo","CHINELO"),
     pipo("pipo",0.5,0.52,0.6,32.42,35.0,forma="pipoca",pose="apontando",aponta_para=[-200,-160],
          extra=[A("chinelo","pula",altura=24)])]
cenas.append({"em":"linha10","cenario":"chapado","padrao":"gradiente_vivo","paleta":"tomate","elementos":s13})

# ordenar por tempo nao necessario; musica/sfx no sound.py
cortes=[2.1,4.24,6.95,8.27,10.01,12.72,14.69,15.92,18.95,20.92,22.51,24.5,25.86,27.8,29.09,30.89,32.52]
WH="assets/sfx/air-whoosh/whoosh_1passada.ogg"
sfx=[[WH,round(c-0.12,2),0.22] for c in cortes]
sfx+=[[["/home/claude/2026-11-29_C/som/viagem_nivelada.wav",0,37,0.05],0,1.0],
      ["assets/sfx/fire-crackling/fire-1_0.ogg",4.3,1.8],
      ["assets/sfx/memes/riser.ogg",14.98,0.5],
      ["assets/sfx/3-pop-sounds/pop2.ogg",17.02,2.6],
      ["assets/sfx/memes/boing.ogg",17.12,0.7],
      ["assets/sfx/pop-effect-sounds/p_4.ogg",17.08,1.6],
      ["assets/sfx/memes/apito_desce.ogg",24.55,0.4],
      ["assets/sfx/memes/certo.ogg",25.2,0.5]]
out={"paleta":"mostarda","musica":"viagem","musica_inicio":0,"whoosh_nos_cortes":False,"cauda":0.08,
     "silencios":[[0,40]],"sfx":sfx,"cenas":cenas}
json.dump(out,open(W+"/cenas.json","w"),ensure_ascii=False,indent=1)
print("ok",len(cenas))
