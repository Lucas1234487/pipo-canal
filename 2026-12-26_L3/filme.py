# decupagem do video inteiro: planos, tempos (vindos da narracao), cameras, etiquetas e capitulos. Sem Blender: usado pelo render e pela montagem
import json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); TJ=json.load(open(D+'/timing.json')); T=TJ['lines']; CAP=[l['cap'] for l in json.load(open(D+'/roteiro.json'))['lines']]
s=lambda i:T[i]['start']; f=lambda i:T[i]['start']+T[i]['dur']; A=lambda i:s(i)-.12
def w(i,p,n=0): return [x[1] for x in T[i]['words'] if x[0].lower().strip('.,?!')==p][n]
FIM=TJ.get('fim_corpo',TJ['total']); DS=dict(sol=.55,amb=.20,cor=(.55,.70,1),fundo=(.30,.42,.62))
inicio=[i for i in range(len(T)) if i==0 or CAP[i]!=CAP[i-1]]; CARTAO=[(f(i-1)+.30,A(i)) for i in inicio[1:]]   # cartao de capitulo ocupa a pausa
B=lambda n:CARTAO[n-1][1]   # inicio do capitulo n
NUM=[w(46,'quatro'),w(46,'quinze'),w(46,'vinte'),w(46,'vinte',1),w(46,'trinta'),w(46,'quarenta')]
c0=A(5); c1=A(23); c2=A(43); c3=A(62); c4=A(90)
# nome -> (funcao em cenas3/cenas4, parametros)
PLANOS={'mar':('mar',{}),'torre':('torre',{}),'folha':('folha',{}),'fila':('fila',{}),'cad0':('caderno',dict(entra=True,te=(w(5,'a')-c0-.3,s(5)-c0,w(5,'o',1)-c0-.2))),'jantar':('jantar',{}),'bandeja':('bandeja',{}),
 'quartinho':('quartinho',{}),'escada':('escada',{}),'tipos':('tipos',{}),'painel':('painel',{}),'painel7':('painel',dict(sobe=(8,17,24,36,41,49,55))),'cad1':('caderno',dict(novo=0,tr=w(23,'riscado')-c1)),'ilhas':('ilhas',{}),
 'globo':('globo',{}),'bolas':('bolas',dict(tempos=tuple(s(26+k)-s(26)+.55 for k in range(6)))),'tabuada':('tabuada',{}),'sozinho':('sozinho',{}),'multidao':('multidao',{}),'fileira':('fileira',{}),'divide':('divide',{}),
 'painel31':('painel',dict(sobe=tuple(range(1,32)))),'cad2':('caderno',dict(riscados=1,novo=1,tr=w(43,'riscado')-c2)),'espera':('espera',{}),'bandejaB':('bandeja',dict(l=DS,n=49,sorteio=(4,15,23,24,35,42))),'painelB':('painel',dict(n=49,sobe=(4,15,23,24,35,42),col=7)),
 'peritos':('peritos',{}),'esteira':('esteira',{}),'festa':('festa',{}),'barras':('barras',dict(ta=2.0,tb=.2,a='fósseis mais antigos: 300 mil anos',b='a sua vez: 960 mil anos',mes=(.05,.21,.24))),'cad3':('caderno',dict(riscados=2,novo=2,tr=w(62,'riscado')-c3)),'livro':('livro',{}),
 'paris':('paris',{}),'titulos':('titulos',{}),'segredo':('segredo',{}),'montanha':('montanha_de_bilhetes',{}),'tribunal':('tribunal',{}),'escrita':('escrita',{}),'mercado':('mercado',{}),'impressora':('impressora',{}),'falta':('falta',{}),'vinte':('vinte',{}),
 'ouro':('barras',dict(a='cada aposta em 2025: R$ 182 mi',b='comprar todas: R$ 300 mi',va=182,vb=300,ca='amarelo',cb='laranja',mes=(.09,.20,.17))),'cem':('cem',{}),'cad4':('caderno',dict(riscados=3,novo=3,quarto='4.  Ler a regra',tr=.55)),
 'crepusculo':('crepusculo',{}),'familia':('familia',{}),'final':('bilhete_final',{})}
r=lambda a,t0=0,v=1:[(a,t0),(a+60,t0+60*v)]   # relogio normal
par=lambda t:[(0,t),(1,t)]                      # parado em t
FT0=[(A(54),0),(s(56),8.6),(s(57)+.3,11.0),(s(58)-.05,17.1),(s(58),17.2),(s(58)+2,17.9)]
MT=[(w(72,'picar'),1.3),(w(72,'comprar'),3.2),(w(72,'repetir'),6.1),(w(72,'repetir',1),7.2),(w(72,'repetir',2),8.3),(s(73),9.6),(s(74),13.1),(s(74)+1.4,14.5)]
TT=[(A(66),0),(w(66,'papel')+.2,1.2),(w(66,'bilhete'),3.3),(w(67,'papel',1),4.9),(w(67,'bilhete',1),5.9),(w(67,'meio'),7.4),(w(67,'meio')+1.6,9)]
CT=[(w(88,'quarenta'),.25),(w(88,'dezessete')-.05,.95),(w(88,'dezessete')+.05,1.0),(w(88,'quase'),1.45),(w(88,'resto'),1.95),(w(88,'resto')+1.2,2.8)]
GERAL=(960,540,1900)
# (plano, inicio, mapa do tempo da animacao, camera de, camera para, foco (centro, meia faixa), luz de vela); o fim e o inicio do seguinte
P=[('mar',0,r(0,.45),(864,470,1728),(850,455,1230),(.5,.36),0),
 ('torre',A(1),[(A(1),.35),(w(1,'neblina'),3.1),(A(2)-.3,5.25)],(690,1130,1330),(960,700,1920),(.5,.42),0),
 ('folha',A(2),r(s(3)+.4,3.0),(900,540,1840),(760,520,1250),(.48,.34),0),
 ('fila',A(4),r(A(4)),(1130,600,1772),(1080,590,1450),(.55,.32),0),
 ('cad0',A(5),r(c0),(960,540,1900),(930,500,1560),(.5,.40),0),('cad0',A(6),par(3.6),(900,470,1250),(900,560,1150),(.5,.36),0),
 ('mar',w(6,'porque')-.1,par(3.0),(864,486,1400),(850,430,780),(.5,.32),0),
 ('jantar',A(8),r(A(8)),(1000,520,1900),(1010,500,1550),(.45,.32),1),
 ('bandeja',A(9),par(0),(960,300,1000),(900,420,1500),(.5,.34),0),
 # 1
 ('bandeja',B(1),r(A(10)-.1),(960,540,1900),(800,620,1450),(.5,.36),0),
 ('quartinho',A(11),[(A(11),0),(A(12),4)],(960,560,1850),(800,520,1150),(.45,.34),0),
 ('escada',A(12),[(w(12,'um')-.1,0),(w(12,'seis'),1.1),(A(14)+.3,1.1),(A(14)+2.2,2.4)],(760,540,1450),(600,620,1100),(.5,.36),0),
 ('escada',A(13),[(A(14)+.3,1.1),(A(14)+2.2,2.4)],(960,540,1900),(980,560,1650),(.5,.38),0),
 ('bandeja',A(15),par(0),(980,300,980),(930,250,760),(.45,.30),0),
 ('escada',A(16),par(2.4),(900,620,1150),(860,600,1000),(.5,.34),0),
 ('tipos',A(17),[(w(17,'compara',1)-.1,0),(f(17),1.9)],(960,540,1900),(960,540,1700),(.5,.38),0),
 ('tipos',A(18),par(1.9),(470,520,1000),(440,510,820),(.5,.34),0),('tipos',w(18,'jogos')-.1,par(1.9),(1250,560,1150),(1080,540,1650),(.5,.36),0),
 ('mar',A(19),par(3.0),(864,480,1150),(850,430,760),(.5,.30),0),
 ('painel',A(20),[(A(20)+.4,0),(w(20,'saem')+1.0,3.0)],(960,540,1900),(980,540,1600),(.5,.38),0),('painel',A(21),par(3.0),(760,450,1150),(640,390,760),(.45,.30),0),
 ('painel7',A(22),[(w(22,'sete')-.2,0),(w(22,'sete')+2.6,3)],(960,540,1900),(930,560,1550),(.5,.38),0),('painel7',w(22,'sete',2)-.1,par(3.0),(760,560,1100),(980,600,1250),(.5,.34),0),
 ('cad1',A(23),r(c1),(930,460,1500),(920,440,1200),(.45,.36),0),
 ('ilhas',A(24),r(A(24)),(1000,600,1800),(900,560,1350),(.5,.32),0),
 # 2
 ('ilhas',B(2),r(B(2),3),(1250,620,1050),(1080,600,1250),(.5,.32),0),('globo',w(25,'noite')-.15,r(w(25,'noite')-.15),(1000,540,1900),(960,500,1450),(.5,.38),0),
 ('bolas',s(26)-.55,r(s(26)-.55),(640,600,1150),(960,560,1720),(.55,.30),0),
 ('tabuada',A(32),r(s(33)-1.78),(1000,520,1900),(1230,430,1350),(.45,.32),0),
 ('sozinho',A(34),r(w(34,'um')-4.15),(960,560,1880),(1090,640,820),(.5,.30),0),('multidao',s(36),r(s(36)),(960,530,1500),(960,540,1920),(.5,.40),0),
 ('divide',A(37),par(0),(960,560,1000),(980,540,1500),(.5,.34),0),
 ('tabuada',A(38),par(4),(1300,480,1000),(1180,520,1500),(.45,.32),0),
 ('fileira',w(38,'dias')-.1,[(w(38,'dias')-.1,0),(w(38,'dias')+2.4,2.4),(w(38,'perderam')-.05,3.95),(w(38,'perderam')+1.0,5.0)],(700,420,1100),(960,540,1800),(.5,.38),0),
 ('divide',A(39),[(w(39,'viraram')-.1,.45),(w(39,'pedaços')+.4,3.3)],(960,540,1900),(960,500,1350),(.5,.38),0),('divide',A(40),par(3.4),(1300,800,1000),(1200,720,800),(.55,.30),0),
 ('painel31',A(41),[(w(41,'quem'),0),(w(41,'quem')+2.4,2.4),(A(42),3.0)],(960,540,1900),(960,600,1450),(.5,.38),0),
 ('fila',A(42),r(A(42),3.6),(1500,760,1000),(1300,700,1250),(.5,.30),0),
 ('cad2',A(43),r(c2),(930,520,1500),(920,500,1200),(.45,.36),0),
 ('espera',A(44),r(A(44)),(960,560,1850),(960,520,1500),(.5,.36),0),
 # 3
 ('espera',B(3),r(B(3),4),(1050,250,1100),(980,400,1550),(.45,.34),0),
 ('bandejaB',A(46),[(A(46),0),(NUM[0]-.45,.2)]+[(t,.67+.55*k) for k,t in enumerate(NUM)]+[(NUM[5]+1,4.0)],(760,480,1500),(720,640,1250),(.55,.32),0),
 ('painelB',A(47),[(w(47,'são')-.1,0),(w(47,'seis')+.7,3.0)],(960,540,1900),(960,540,1550),(.5,.36),0),
 ('globo',A(48),[(A(48),0),(f(48),1.5),(s(49)-.05,2.9)],(1000,560,1800),(930,480,1050),(.5,.36),0),
 ('peritos',s(49)-.05,par(0),(960,700,1500),(980,720,1250),(.6,.30),0),
 ('painelB',w(50,'no')-.1,par(3.0),(900,500,1250),(820,470,1050),(.5,.34),0),
 ('peritos',A(51),r(A(51)),(960,560,1900),(1000,650,1450),(.55,.32),0),
 ('bandejaB',A(53),par(4.0),(760,700,1250),(700,740,1000),(.5,.30),0),('esteira',w(53,'só')-.1,[(w(53,'só')-.1,0),(A(54),3.2)],(960,540,1900),(960,560,1650),(.5,.40),0),
 ('festa',A(54),FT0,(960,540,1900),(960,520,1640),(.5,.36),0),('festa',A(55),FT0,(960,500,1150),(960,480,960),(.5,.34),0),('festa',s(56)-.04,FT0,(1180,470,1420),(1180,470,1380),(.48,.36),0),('festa',A(57),FT0,(960,560,1500),(960,540,1910),(.52,.40),0),('festa',A(58),FT0,(1180,480,1300),(1190,480,1180),(.48,.32),0),
 ('esteira',A(59),[(A(59),0),(w(59,'o'),3.2)],(700,500,1200),(960,560,1800),(.5,.38),0),('esteira',A(60),par(3.2),(1430,640,1150),(1420,660,820),(.5,.32),0),
 ('barras',A(61),[(A(61)+.1,.22),(w(61,'novecentos')+1.4,1.6),(w(61,'trezentos')-.4,1.95),(w(61,'trezentos')+.9,3.3)],(960,540,1900),(950,520,1650),(.5,.40),0),
 ('cad3',A(62),r(c3),(930,600,1500),(920,580,1200),(.45,.36),0),
 ('cad3',A(63),par(3),(960,540,1900),(960,540,1700),(.5,.40),0),('bandejaB',w(63,'parar')-.1,par(0),(900,380,1050),(960,420,1700),(.45,.34),0),
 ('livro',s(64)-.08,r(s(64)-.08),(960,540,1900),(1150,470,1300),(.5,.36),0),
 # 4
 ('paris',B(4),r(B(4)),(960,560,1880),(860,560,1400),(.5,.32),0),
 ('titulos',A(66),TT,(620,560,1150),(560,560,950),(.5,.34),0),('titulos',A(67),TT,(960,560,1880),(1000,540,1600),(.5,.36),0),('titulos',A(68),par(9),(960,500,1500),(980,500,1250),(.5,.34),0),
 ('jantar',A(69),r(A(69)),(1000,520,1900),(1010,500,1600),(.45,.30),1),('segredo',A(70),r(A(70)),(960,540,1900),(1010,540,1480),(.5,.34),1),('segredo',s(71)-.05,r(A(70)),(640,520,1010),(650,515,940),(.5,.34),1),
 ('montanha',A(72),MT,(1130,640,1050),(980,560,1800),(.52,.34),1),('montanha',s(73)-.1,MT,(880,600,1250),(960,590,1420),(.52,.34),1),('montanha',s(74)-.05,MT,(1150,650,1000),(1150,650,860),(.52,.34),1),
 ('tribunal',A(75),r(s(76)-.35,3.2),(960,560,1850),(960,560,1650),(.5,.36),0),('tribunal',s(76)-.75,r(s(76)-.35,3.2),(1040,470,1350),(1000,560,1700),(.5,.34),0),
 ('escrita',A(77),r(A(77)),(960,540,1850),(900,520,1200),(.45,.34),1),('paris',w(77,'o',1)-.1,r(w(77,'o',1),4),(700,420,1150),(860,470,1500),(.45,.34),0),
 ('mercado',A(78),r(A(78)),(960,540,1880),(900,540,1500),(.5,.36),0),
 ('impressora',A(79),r(A(79)),(560,420,1050),(620,460,1150),(.5,.34),0),('impressora',A(80),r(A(79)),(960,540,1850),(1150,560,1450),(.5,.36),0),('mercado',w(80,'e')-.1,r(w(80,'e'),1.5),(760,620,1050),(700,620,1300),(.5,.32),0),
 ('falta',A(81),[(A(81),0),(w(81,'milhões'),3.2),(w(81,'ficou'),3.5),(w(81,'ficou')+1.1,4.7),(w(82,'um')-.3,5.95),(w(82,'um')+.1,6.4),(w(82,'um')+1.4,7.4)],(960,540,1900),(1080,560,1500),(.5,.38),0),('falta',A(82),[(A(82),5.75),(w(82,'um')-.3,5.95),(w(82,'um')+.1,6.4),(w(82,'um')+1.2,7.4)],(960,520,1300),(860,480,900),(.5,.34),0),
 ('vinte',A(83),[(A(83),0),(w(83,'vinte')-.3,.3),(w(83,'vinte')+2.4,3.0),(A(84),5.0)],(700,420,1300),(980,500,1750),(.5,.36),0),
 ('livro',A(84),[(w(84,'o')-.1,1.0),(w(84,'o')+1,1.9)],(960,540,1900),(1150,470,1250),(.5,.36),0),('livro',A(85),par(1.9),(1300,440,1000),(1280,420,850),(.5,.32),0),
 # 5
 ('mar',B(5),r(B(5),.2),(864,470,1300),(864,486,1728),(.5,.38),0),
 ('ouro',A(87),[(w(87,'cada')-.1,1.95),(w(87,'cada')+1.4,3.3)],(960,540,1900),(950,520,1650),(.5,.40),0),
 ('cem',A(88),CT,(960,540,1900),(900,520,1650),(.5,.40),0),('cem',w(88,'dezessete')-.1,CT,(960,560,1350),(1050,560,1200),(.5,.36),0),('cem',w(88,'resto')-.1,CT,(1180,680,1300),(980,560,1900),(.5,.40),0),
 ('fila',A(89),r(A(89),6.4),(960,520,1150),(930,500,1000),(.5,.32),0),
 ('cad4',A(90),r(c4),(930,560,1500),(900,640,1150),(.5,.36),0),
 ('crepusculo',A(91),par(0),(860,960,1500),(860,560,1880),(.5,.38),0),
 ('folha',w(92,'alguém')-.55,r(w(92,'puxa'),3.05),(900,540,1840),(760,520,1200),(.48,.34),0),
 ('familia',A(94)-.25,r(s(95)-.4,5.3),(960,560,1880),(940,560,1420),(.5,.32),2),('final',A(95)-.13,par(0),(960,540,1700),(1010,560,1100),(.52,.34),2)]
_ini=[p[1] for p in P]; assert all(b>a for a,b in zip(_ini,_ini[1:])),[(P[i][0],a,b) for i,(a,b) in enumerate(zip(_ini,_ini[1:])) if b<=a]
SH=[dict(plano=p[0],a=p[1],b=(P[i+1][1] if i+1<len(P) else FIM),mapa=p[2],c0=p[3],c1=p[4],foco=p[5],vela=p[6]) for i,p in enumerate(P)]
def anim(sh,t):   # 12 poses por segundo de video, qualquer que seja o relogio da cena
    t=sh['a']+int((t-sh['a'])*12+1e-6)/12; m=sh['mapa']
    if len(m)==2 and m[1][0]-m[0][0]>=59: v=m[0][1]+(t-m[0][0])*(m[1][1]-m[0][1])/(m[1][0]-m[0][0])
    else: v=float(np.interp(t,[x[0] for x in m],[x[1] for x in m]))
    return max(0,int(round(v*60)))
def usados(n): return sorted({anim(sh,sh['a']+k/12+1e-4) for sh in SH if sh['plano']==n for k in range(int((sh['b']-sh['a'])*12)+1)})
def escala(n): return round(min(1.6,max(1.0,1920/min(min(sh['c0'][2],sh['c1'][2]) for sh in SH if sh['plano']==n))),2)
_R=json.load(open(D+'/roteiro.json'))['lines']
def etiquetas():
    E=[]
    for i,l in enumerate(_R):
        if 'tela' not in l: continue
        x=l['tela']; d=ONDE.get(i,s(i)+.3); a=d[0] if isinstance(d,tuple) else d; b=d[1] if isinstance(d,tuple) else max(f(i)+.1,a+1.6); E.append([x['pt'],x.get('sub',''),a,b])
    for i in range(len(E)-1): E[i][3]=min(E[i][3],E[i+1][2]-.1)
    for e in E:   # some no corte seguinte se faltar pouco
        c=[a for a in _ini if e[2]+.8<a<e[3]+.05]; 
        for k,_ in CARTAO:
            if e[2]<k<e[3]: e[3]=k-.05
    return E
ONDE={1:w(1,'neblina')-.2,2:w(2,'cinco'),12:(w(12,'um'),A(13)),18:(s(18)+.6,w(18,'jogos')-.2),20:w(20,'quatro'),21:s(21)+.6,22:(w(22,'sete',1),A(23)),33:(s(33)+.25,A(34)),34:w(34,'uma'),36:(s(36)+.05,A(37)),38:w(38,'duzentas'),39:w(39,'duzentos'),46:(w(46,'seis'),A(47)),49:(s(49)+.7,A(50)),50:w(50,'no',1),53:(w(53,'uma'),w(53,'só')-.2),54:w(54,'vinte'),56:(s(56)+.1,A(57)),57:(w(57,'duzentos'),A(58)),59:(w(59,'quatro'),w(59,'a')),61:w(61,'novecentos'),66:w(66,'um',2) if len([1 for x in T[66]['words'] if x[0].lower()=='um'])>2 else w(66,'bilhete'),67:w(67,'meio'),69:w(69,'la'),77:(w(77,'meio')-.3,w(77,'o',1)-.2),78:(s(78)+.3,A(79)),81:w(81,'compraram'),83:w(83,'quatrocentos'),86:w(86,'trezentos'),87:w(87,'cento'),88:(w(88,'quarenta')-.2,w(88,'dezessete')-.2),92:(s(92)+.4,w(92,'alguém')-.6),95:(s(95)+.1,FIM-.3)}
EXTRA=[('R$ 17,32','seguridade social',w(88,'dezessete'),w(88,'quase')-.15),('R$ 6,80','segurança pública',w(88,'quase'),w(88,'resto')-.2),('R$ 32,09','lotéricas, custeio, cultura, esporte e outros',w(88,'resto'),A(89))]
if __name__=='__main__':
    tot=0
    for n in PLANOS: u=len(usados(n)); tot+=u; print(n,escala(n),u,end=' | ')
    print('\ntotal',tot,'planos',len(P),'max dur',max((round(x['b']-x['a'],1),x['plano']) for x in SH)); [print(round(a,1),round(b,1),t,'/',q) for t,q,a,b in sorted(etiquetas()+[list(e) for e in EXTRA],key=lambda e:e[2])]
