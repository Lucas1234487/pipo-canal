# uma pessoa com pecas trocaveis (pele, cabelo, chapeu, barba, roupa), no traco dos shorts. Pescoco em y=0, pes em y=600, topo da cabeca em y=-384
from greve import *
def _cab_tras(c,P):
    k,q=P.get('cab','curto'),P.get('cabq',(58,40,44))
    if k=='longo': forma(c,[(-150,-300),(-92,-370),(0,-388),(92,-370),(150,-300),(176,-120),(168,60),(96,76),(-96,76),(-168,60),(-176,-120)],q,10,.12)
    elif k=='coque': elip(c,0,-372,62,54,q,10); forma(c,[(-138,-250),(-120,-330),(0,-372),(120,-330),(138,-250),(140,-130),(-140,-130)],q,10,.14)
    elif k=='tranca': forma(c,[(-142,-270),(-100,-354),(0,-378),(100,-354),(142,-270),(140,-120),(-140,-120)],q,10,.14); [elip(c,150-4*i,-110+i*46,30-i*2,28,q,9) for i in range(5)]; elip(c,134,112,20,14,(214,70,84),7)
    elif k=='peruca': cachos_(c,[(-140,-230,46),(-156,-160,46),(-150,-92,42),(140,-230,46),(156,-160,46),(150,-92,42)],q)
    elif k=='eremita': forma(c,[(-196,-250),(-150,-372),(-40,-410),(80,-396),(178,-330),(212,-180),(206,20),(240,170),(120,140),(-110,150),(-236,190),(-204,20)],q,11,.10); [risco(c,[(x,-250),(x*1.18,-40),(x*1.1,120)],6,mc(q,INK,.28)) for x in(-170,-150,150,172)]
    elif k=='pagem': forma(c,[(-148,-290),(-96,-366),(0,-384),(96,-366),(148,-290),(160,-150),(146,-40),(-146,-40),(-160,-150)],q,10,.12)
def cachos_(c,L,q): [elip(c,x,y,r,r,INK,18) for x,y,r in L]; [elip(c,x,y,r,r,q,0) for x,y,r in L]; [(c.new_path(),c.arc(x,y,r*.5,.6,4.6),cor(c,mc(q,INK,.25)),c.set_line_width(7),c.stroke()) for x,y,r in L]
def _cab_frente(c,P):
    k,q=P.get('cab','curto'),P.get('cabq',(58,40,44))
    if k in('longo','coque','tranca'): forma(c,[(-128,-216),(-134,-306),(-70,-356),(20,-360),(110,-332),(134,-240),(120,-216),(60,-296),(-20,-306),(-84,-276)],q,9,.15)
    elif k=='curto': forma(c,[(-126,-218),(-136,-300),(-84,-362),(10,-378),(100,-350),(138,-290),(126,-218),(98,-284),(30,-302),(-50,-300),(-100,-276)],q,9,.15)
    elif k=='pagem': forma(c,[(-132,-312),(0,-350),(132,-312),(128,-230),(0,-246),(-128,-230)],q,8,.12)
    elif k=='peruca': cachos_(c,[(-104,-300,46),(-50,-336,50),(14,-346,52),(74,-326,48),(114,-284,40)],q)
    elif k=='careca': [risco(c,[(s*126,-226),(s*132,-190),(s*122,-150)],30,q) for s in(-1,1)]; [risco(c,[(-20+k*16,-300),(-30+k*22,-326)],6,q) for k in range(3)]
    elif k=='eremita': forma(c,[(-140,-190),(-150,-320),(-60,-392),(60,-392),(156,-310),(142,-190),(100,-250),(60,-286),(20,-240),(-20,-290),(-70,-240),(-110,-262)],q,9,.08)
def _barba(c,P):
    k,q=P.get('barba'),P.get('barbaq',P.get('cabq',(58,40,44)))
    if k=='curta': forma(c,[(-124,-170),(-96,-116),(-40,-104),(0,-112),(40,-104),(96,-116),(124,-170),(112,-50),(60,16),(0,36),(-60,16),(-112,-50)],q,9,.15)
    elif k=='eremita': n=P.get('cresce',1.); forma(c,[(-126,-180),(-92,-112),(-36,-100),(0,-108),(36,-100),(92,-112),(126,-180),(150,-20),(126,40+210*n),(60,60+300*n),(0,70+340*n),(-64,60+290*n),(-130,40+200*n),(-150,-20)],q,10,.10); [risco(c,[(x,-60),(x*1.1,40+150*n)],6,mc(q,INK,.25)) for x in(-90,-46,46,92)]
    elif k=='bigode': forma(c,[(-6,-104),(-44,-112),(-92,-86),(-104,-60),(-60,-72),(0,-82),(60,-72),(104,-60),(92,-86),(44,-112),(6,-104)],q,7,.15)
    elif k=='cavanhaque': forma(c,[(-26,-44),(26,-44),(20,16),(0,40),(-20,16)],q,8,.14)
def _chapeu(c,P,t):
    k,q=P.get('chapeu'),P.get('chapq',(70,66,84))
    if k=='boina': forma(c,[(-150,-262),(-164,-330),(-80,-398),(50,-404),(150,-350),(160,-270),(60,-292),(-60,-290)],q,10,.15); forma(c,[(-140,-258),(0,-292),(150,-262),(176,-232),(60,-250),(-60,-248)],mc(q,INK,.3),9,.14); elip(c,0,-400,14,10,q,7)
    elif k=='mary': forma(c,[(-122,-270),(-116,-372),(-50,-418),(50,-418),(116,-372),(122,-270)],q,10,.14); forma(c,[(-196,-262),(-100,-300),(100,-300),(196,-262),(100,-236),(-100,-236)],q,10,.14); risco(c,[(-118,-300),(0,-314),(118,-300)],18,(214,70,84)); elip(c,96,-312,24,22,(255,206,84),8)
    elif k=='cartola': ret(c,-104,-470,208,210,16,q,10); ret(c,-104,-318,208,30,4,(196,52,64),0); forma(c,[(-184,-262),(0,-292),(184,-262),(120,-238),(-120,-238)],q,10,.12)
    elif k=='touca': forma(c,[(-136,-250),(-120,-346),(-40,-420),(80,-436),(190,-380),(214,-290),(176,-300),(140,-340),(136,-250)],q,10,.14); risco(c,[(-136,-256),(0,-292),(138,-256)],34,INK); risco(c,[(-136,-256),(0,-292),(138,-256)],18,BR); elip(c,206,-268,30,28,BR,9)
    elif k=='coroa': forma(c,[(-122,-268),(-134,-392),(-70,-336),(0,-424),(70,-336),(134,-392),(122,-268)],OURO,10,.02); [elip(c,x,y,13,13,w,6) for x,y,w in((-134,-398,(214,60,84)),(0,-430,(64,150,214)),(134,-398,(214,60,84)))]; ret(c,-124,-292,248,34,8,(236,170,50),8); [elip(c,x,-275,9,9,w,5) for x,w in((-70,(214,60,84)),(0,(70,170,110)),(70,(64,150,214)))]
    elif k=='tudor': forma(c,[(-186,-268),(-176,-336),(-90,-386),(60,-392),(176,-344),(190,-268),(90,-298),(-90,-298)],q,10,.14); risco(c,[(-168,-280),(0,-316),(172,-280)],14,OURO); [elip(c,x,-296-abs(18-abs(x)*.1),9,9,BR,5) for x in(-120,-60,0,60,120)]; forma(c,[(104,-352),(190,-430),(276,-440),(236,-380),(160,-326)],BR,9,.17); risco(c,[(120,-344),(196,-396),(250,-424)],6,(206,206,222))
    elif k=='capuz': forma(c,[(-160,-90),(-172,-250),(-110,-372),(10,-410),(140,-392),(230,-300),(190,-296),(166,-220),(160,-90),(116,-150),(112,-262),(0,-306),(-112,-262),(-116,-150)],q,10,.14)
    elif k=='palha': forma(c,[(-110,-280),(-94,-366),(0,-392),(94,-366),(110,-280)],(240,206,120),10,.14); forma(c,[(-214,-262),(0,-302),(214,-262),(0,-226)],(240,206,120),10,.14); risco(c,[(-108,-292),(0,-312),(108,-292)],16,(196,72,64))
    elif k=='fone': risco(c,[(-140,-190),(-130,-340),(0,-400),(130,-340),(140,-190)],22,INK); risco(c,[(-140,-190),(-130,-340),(0,-400),(130,-340),(140,-190)],10,(220,70,90)); [elip(c,s*138,-172,26,40,(220,70,90),9) for s in(-1,1)]
def rosto(c,t,P,olhar=(0,0),boca='reta',an=0.,suor=0.,pisca=0.,gira=0.):
    p=P.get('pele',(222,164,124)); c.save(); c.rotate(math.sin(t*1.9)*.014+gira); _cab_tras(c,P); [elip(c,s*128,-172,22,30,p,9) for s in(-1,1)] if P.get('cab')!='pagem' else None
    forma(c,[(-114,-262),(-58,-300),(58,-300),(114,-262),(126,-172),(90,-52),(0,-12),(-90,-52),(-126,-172)],p,10,.17,lambda c:(cor(c,mc(p,INK,.18)),c.new_path(),c.arc(140,-130,96,0,7),c.fill(),cor(c,(236,96,84),.42),c.new_path(),c.arc(-76,-108,26,0,7),c.fill(),c.new_path(),c.arc(76,-108,26,0,7),c.fill()))
    _barba(c,P) if P.get('barba')!='bigode' else None; _cab_frente(c,P); sq=P.get('sobr',mc(P.get('cabq',(58,40,44)),INK,.2))
    for s in(-1,1): olho(c,s*52,-180,39,44,*olhar,13,pisca); risco(c,[(s*92,-238-8*an),(s*54,-242+2*an),(s*18,-228+20*an)],15,sq)
    if P.get('oculos'): [elip(c,s*52,-180,50,52,None,9) for s in(-1,1)]; risco(c,[(-6,-184),(6,-184)],9)
    risco(c,[(-6,-138),(10,-118),(-4,-110)],7)
    if boca=='sopra': [elip(c,s*66,-84,30,26,mc(p,(244,120,110),.45),8) for s in(-1,1)]; elip(c,0,-72,13,13,(120,20,48),8)
    elif boca=='assobia': elip(c,0,-72,12,14,(120,20,48),8); [risco(c,[(s*34,-92),(s*44,-72),(s*34,-54)],6) for s in(-1,1)]
    elif boca=='ronca': o=.5+.5*math.sin(t*2.6); elip(c,0,-70,18,10+14*o,(120,20,48),8)
    else: boca_(c,boca,-70,t)
    _barba(c,P) if P.get('barba')=='bigode' else None; _chapeu(c,P,t)
    if suor>0: [elip(c,x+(-12 if x<0 else 12)*u,y+70*u,10*suor,16*suor,(150,226,255),6) for x,y,a in((-168,-300,0),(172,-316,.45),(-180,-220,.75)) for u in[(t*1.0+a)%1]]
    c.restore()
CINT=lambda P:(P.get('cinto'),(ret(None,0,0,0,0,0,None,0) if 0 else None))[0]
def pessoa(c,t,P,olhar=(0,0),boca='reta',an=0.,be=None,bd=None,suor=0.,pisca=0.,marcha=0.,gira=0.,so_cima=False,tras=False):
    p=P.get('pele',(222,164,124)); q=P.get('roupa',(84,120,184)); L=P.get('larg',1.); ca=P.get('calca',(64,66,96)); sa=P.get('sapato',(58,42,46)); q2=P.get('roupa2',mc(q,INK,.22))
    if not so_cima:
        for s in(-1,1):
            d=30*max(0,math.sin(marcha*9+(0 if s>0 else math.pi)))*(marcha!=0); x=s*54*(.8+.2*L); 
            if P.get('meia'): tubo(c,[(x,330),(x*1.03,560-d)],50,P['meia'])
            else: tubo(c,[(x,330),(x*1.03,560-d)],62,ca)
            forma(c,[(x*1.03-36,552-d),(x*1.03+30,552-d),(x*1.03+66,596-d),(x*1.03-38,596-d)],sa,9,.10)
    if tras: [braco_(c,b,q,p,58,34) for b in(be,bd) if b]
    if P.get('saia'): forma(c,[(-110*L,220),(110*L,220),(168*L,540),(60,566),(-60,566),(-168*L,540)],P.get('saiaq',q2),10,.10,lambda c:[risco(c,[(x,240),(x*1.5,560)],6,mc(P.get('saiaq',q2),INK,.25)) for x in(-70,-24,24,70)])
    if P.get('capa'): forma(c,[(-120*L,10),(120*L,10),(230*L,300),(216*L,540),(-216*L,540),(-230*L,300)],P['capa'],10,.12)
    f=330 if not P.get('tunica') else 430
    forma(c,[(-62,0),(62,0),(124*L,34),(146*L,170),(134*L,f),(-134*L,f),(-146*L,170),(-124*L,34)],q,10,.12,lambda c:(cor(c,q2),c.rectangle(70*L,-20,260*L,520),c.fill(),(P['peito'](c) if P.get('peito') else None)))
    if P.get('colete'): forma(c,[(-118*L,20),(-40,30),(-16,150),(-20,f),(-132*L,f),(-142*L,170)],P['colete'],9,.10); forma(c,[(118*L,20),(40,30),(16,150),(20,f),(132*L,f),(142*L,170)],mc(P['colete'],INK,.14),9,.10)
    if P.get('botoes'): [elip(c,0,70+k*66,9,9,P['botoes'],6) for k in range(4)]
    if P.get('avental'): forma(c,[(-84,110),(84,110),(108,f+70),(-108,f+70)],P['avental'],9,.06)
    if P.get('cinto'): ret(c,-138*L,f-64,276*L,36,8,P['cinto'],9); ret(c,-26,f-68,52,44,8,OURO,8)
    if P.get('gola')=='xale': forma(c,[(-96,-6),(96,-6),(170*L,90),(90,130),(0,250),(-90,130),(-170*L,90)],P.get('golaq',(150,90,120)),10,.10); [risco(c,[(x,90+abs(x)*-.2+90),(x*1.02,130+abs(x)*-.2+90)],6,mc(P.get('golaq',(150,90,120)),INK,.3)) for x in(-60,-20,20,60)]
    elif P.get('gola')=='babado': cachos_(c,[(x,8+abs(x)*.05,26) for x in(-72,-36,0,36,72)],BR)
    elif P.get('gola')=='pele': forma(c,[(-150*L,20),(-60,-10),(0,40),(60,-10),(150*L,20),(120*L,150),(60,120),(0,170),(-60,120),(-120*L,150)],(240,232,220),10,.14); [elip(c,x,y,7,12,INK,0) for x,y in((-104,70),(-58,60),(58,60),(104,70),(0,110))]
    elif P.get('gola')=='branca': forma(c,[(-70,-8),(0,40),(70,-8),(92,40),(30,76),(0,44),(-30,76),(-92,40)],BR,8,.10)
    tubo(c,[(0,16),(0,-34)],76,p,10); rosto(c,t,P,olhar,boca,an,suor,pisca,gira)
    if not tras: [braco_(c,b,q,p,58,34) for b in(be if be is not None else [(-126*L,80),(-176*L,200),(-150*L,310)],bd if bd is not None else [(126*L,80),(176*L,200),(150*L,310)]) if b]
# elenco
MARY=dict(pele=(236,188,160),cab='coque',cabq=(150,140,150),chapeu='mary',chapq=(52,48,66),roupa=(96,72,104),saia=True,saiaq=(60,54,76),gola='xale',golaq=(166,96,110),avental=(236,226,214))
FILHA=dict(pele=(236,188,160),cab='tranca',cabq=(150,88,52),roupa=(70,130,140),saia=True,saiaq=(50,92,104),avental=(240,232,220))
OPER=dict(pele=(222,164,124),cab='curto',cabq=(84,54,40),chapeu='boina',chapq=(110,96,84),roupa=(206,196,176),colete=(104,84,70),calca=(84,76,72))
OPER2=dict(pele=(160,104,72),cab='curto',cabq=(40,30,34),chapeu='boina',chapq=(74,90,104),roupa=(150,170,186),colete=(70,84,104),calca=(60,60,74),barba='bigode')
VARA=dict(pele=(206,146,108),cab='careca',cabq=(150,146,150),barba='bigode',barbaq=(170,166,170),chapeu='cartola',chapq=(44,40,54),roupa=(74,70,92),botoes=OURO,calca=(56,52,68))
RUDGE=dict(pele=(232,180,150),cab='careca',cabq=(200,196,206),chapeu='touca',chapq=(120,150,200),barba='curta',barbaq=(214,210,220),roupa=(240,236,228))
HAMIL=dict(pele=(240,192,162),cab='peruca',cabq=(238,234,240),roupa=(72,116,96),botoes=OURO,gola='babado',calca=(236,226,206),meia=(246,242,236),larg=1.12)
EREM=dict(pele=(206,150,116),cab='eremita',cabq=(150,142,138),barba='eremita',roupa=(140,112,84),tunica=True,calca=(206,150,116),sapato=(206,150,116),cinto=None)
HENR=dict(pele=(240,186,154),cab='curto',cabq=(176,90,44),barba='curta',chapeu='tudor',chapq=(40,34,52),roupa=(170,40,58),tunica=True,gola='pele',larg=1.62,calca=(60,40,60),meia=(240,232,224),cinto=(60,40,50))
NOBRE=dict(pele=(232,178,146),cab='pagem',cabq=(92,60,44),chapeu='tudor',chapq=(52,84,120),roupa=(60,96,140),tunica=True,gola='branca',calca=(40,52,80),meia=(226,220,214),cinto=(70,50,50))
NOBR2=dict(pele=(170,112,80),cab='pagem',cabq=(40,30,34),chapeu='tudor',chapq=(120,52,64),roupa=(136,60,84),tunica=True,gola='branca',calca=(70,40,60),meia=(236,226,206),cinto=(60,44,44),barba='cavanhaque')
REIM=dict(pele=(226,168,134),cab='longo',cabq=(196,140,72),barba='curta',chapeu='coroa',roupa=(110,60,140),tunica=True,capa=(180,44,62),gola='pele',larg=1.2,cinto=(90,60,40))
ROLA=dict(pele=(222,160,122),cab='curto',cabq=(170,96,50),chapeu='capuz',chapq=(80,150,90),roupa=(80,150,90),roupa2=(214,150,50),tunica=True,calca=(196,72,64),cinto=(110,70,46))
AGNES=dict(pele=(240,196,168),cab='tranca',cabq=(190,120,60),roupa=(196,84,104),tunica=True,saia=True,saiaq=(160,60,84),cinto=(236,190,90))
CORTE=[dict(pele=(214,154,118),cab='pagem',cabq=(70,46,38),roupa=(70,110,150),tunica=True),dict(pele=(150,98,70),cab='longo',cabq=(38,28,34),roupa=(190,120,60),tunica=True),dict(pele=(238,190,160),cab='tranca',cabq=(210,150,80),roupa=(120,80,140),tunica=True),dict(pele=(226,170,134),cab='curto',cabq=(120,70,44),barba='curta',roupa=(90,130,90),tunica=True)]
HOJE=[dict(pele=(150,98,70),cab='curto',cabq=(36,28,34),roupa=(236,150,60),calca=(70,90,140)),dict(pele=(236,186,156),cab='longo',cabq=(150,84,50),roupa=(120,190,170),calca=(60,60,90),oculos=True),dict(pele=(206,146,110),cab='curto',cabq=(60,44,40),chapeu='fone',roupa=(120,90,200),calca=(44,44,60),barba='curta')]
