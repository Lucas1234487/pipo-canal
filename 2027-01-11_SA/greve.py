# Egito dos operarios: operario, chefe, farao, policial, escriba, cenarios. Usa comum.py de ../2027-01-09_SA
import os,sys; P2=os.path.dirname(os.path.abspath(__file__)); F2=os.path.dirname(P2); sys.path[:0]=[P2,F2+'/2027-01-09_SA']
from comum import *
PK=[(196,132,88),(158,98,64),(214,150,104),(130,80,54)]; PRETO=(38,30,46); LINHO=(250,244,230); LINHO2=(222,208,190); OURO=(255,206,84); TURQ=(64,180,176); BR=(255,255,255); AREIA=(246,204,132); AZF_=(52,96,176)
QS=[(226,84,72),(64,150,190),(240,176,60),(110,170,90)]
def boca_(c,b,y=-84,t=0.):
    if b=='serra': ret(c,-38,y-16,76,32,12,BR,8); [risco(c,[(u,y-12),(u,y+12)],4) for u in(-18,0,18)]; risco(c,[(-32,y),(32,y)],4)
    elif b=='grita': forma(c,[(-46,y-26),(0,y-32),(46,y-26),(38,y+24),(0,y+34),(-38,y+24)],(120,20,48),9,.14,lambda c:(cor(c,BR),c.rectangle(-60,y-40,120,24),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,y+40,28,0,7),c.fill()))
    elif b=='fala': (boca_(c,'grita',y) if int(t*9)%2 else boca_(c,'o',y))
    elif b=='o': elip(c,0,y,19,24,(120,20,48),8)
    elif b=='ri': forma(c,[(-46,y-20),(0,y-10),(46,y-20),(28,y+18),(0,y+26),(-28,y+18)],BR,8,.15); risco(c,[(-36,y-2),(0,y+7),(36,y-2)],4)
    elif b=='sorriso': risco(c,[(-36,y-6),(0,y+12),(36,y-6)],9)
    elif b=='brava': risco(c,[(-34,y+8),(0,y-10),(34,y+8)],10)
    elif b=='medo': forma(c,[(-44,y-12),(-16,y-20),(16,y-12),(44,y-20),(40,y+14),(14,y+8),(-14,y+16),(-40,y+10)],BR,8)
    else: risco(c,[(-30,y),(30,y)],9)
def cabeca_eg(c,t,p,olhar=(0,0),boca='reta',an=0.,cab='curta',suor=0.,pisca=0.,faixa_=None,kohl=True):   # an: 1 bravo, -1 preocupado
    c.save(); c.rotate(math.sin(t*1.9)*.014)
    B={'curta':[(-146,-300),(-92,-366),(0,-384),(92,-366),(146,-300),(160,-160),(140,-60),(-140,-60),(-160,-160)],'longa':[(-150,-300),(-92,-370),(0,-388),(92,-370),(150,-300),(178,-120),(172,70),(96,84),(-96,84),(-172,70),(-178,-120)],'rico':[(-158,-300),(-96,-372),(0,-390),(96,-372),(158,-300),(186,-120),(184,40),(100,54),(-100,54),(-184,40),(-186,-120)],'crianca':[(-128,-290),(-70,-336),(0,-344),(70,-336),(128,-290),(132,-200),(-132,-200)],'moderna':[(-124,-236),(-136,-300),(-92,-362),(-10,-384),(84,-366),(136,-306),(124,-236)],'nada':None}[cab]
    if B: forma(c,B,PRETO,10,.12); [risco(c,[(x,-300),(x*1.12,(-70 if cab=='curta' else 40))],5,(74,62,88)) for x in(-140,-122,122,140)] if cab not in('crianca','moderna') else None
    if cab=='crianca': tubo(c,[(118,-270),(168,-200),(150,-120)],24,PRETO,8); ret(c,136,-206,36,18,6,OURO,5)
    [elip(c,s*128,-172,22,30,p,9) for s in(-1,1)]; [elip(c,s*132,-132,9,9,OURO,5) for s in(-1,1)] if cab in('longa','rico') else None
    forma(c,[(-114,-262),(-58,-300),(58,-300),(114,-262),(126,-172),(90,-52),(0,-12),(-90,-52),(-126,-172)],p,10,.17,lambda c:(cor(c,mc(p,INK,.20)),c.new_path(),c.arc(140,-130,96,0,7),c.fill(),cor(c,(236,96,84),.40),c.new_path(),c.arc(-76,-108,26,0,7),c.fill(),c.new_path(),c.arc(76,-108,26,0,7),c.fill()))
    if cab=='moderna': forma(c,[(-120,-250),(-128,-312),(-60,-352),(30,-350),(112,-330),(128,-262),(92,-292),(40,-274),(-10,-296),(-70,-270)],PRETO,9,.14)
    elif cab!='nada' and cab!='crianca': forma(c,[(-132,-316),(0,-352),(132,-316),(126,-240),(0,-256),(-126,-240)],PRETO,8,.12); [risco(c,[(x,-322+abs(x)*.06),(x*1.0,-250+abs(x)*.05)],5,(74,62,88)) for x in(-96,-60,-22,22,60,96)]
    if faixa_: risco(c,[(-138,-296),(0,-326),(138,-296)],24,INK); risco(c,[(-138,-296),(0,-326),(138,-296)],12,faixa_)
    for s in(-1,1): (risco(c,[(s*92,-176),(s*134,-188)],10) if kohl else None); olho(c,s*52,-180,39,44,*olhar,13,pisca); risco(c,[(s*92,-238-8*an),(s*54,-242+2*an),(s*18,-228+20*an)],15,PRETO)
    risco(c,[(-6,-138),(10,-118),(-4,-110)],7); boca_(c,boca,-70,t)
    if suor>0: [elip(c,x+(-12 if x<0 else 12)*u,y+70*u,10*suor,16*suor,(150,226,255),6) for x,y,a in((-168,-300,0),(172,-316,.45),(-180,-220,.75)) for u in[(t*1.0+a)%1]]
    c.restore()
def perna(c,x,y0,y1,p,s=1): tubo(c,[(x,y0),(x*1.05,y1)],46,p); forma(c,[(x*1.05-30,y1-6),(x*1.05+26,y1-8),(x*1.05+s*66+18,y1+22),(x*1.05+s*66+10,y1+38),(x*1.05-34,y1+38)],p,9,.14); risco(c,[(x*1.05-30,y1+38),(x*1.05+s*66+12,y1+38)],12,(150,96,60)); risco(c,[(x*1.05+4,y1+6),(x*1.05+30,y1+34)],8,(150,96,60))
def operario(c,t,k=0,olhar=(0,0),boca='brava',an=1.,be=None,bd=None,frente=True,sentado=False,moderno=False,cab='curta',tinta=True,vestido=False,suor=0.,marcha=0.,pisca=0.,braco=True):
    p=PK[k%4]; q=QS[k%4]
    if not sentado:
        for s in(-1,1): d=26*max(0,math.sin(marcha*9+(0 if s>0 else math.pi)))*(marcha!=0); (perna(c,s*52,400-d,560-d,p,1) if not moderno else (tubo(c,[(s*52,380),(s*56,560)],62,(60,66,100)),forma(c,[(s*56-34,556),(s*56+30,556),(s*56+64,596),(s*56-36,596)],(50,40,54),9,.1)))
    def corpo(c):
        cor(c,mc(p,INK,.18) if not (moderno or vestido) else LINHO2 if vestido else mc(q,INK,.2)); c.rectangle(66,-20,200,420); c.fill()
        if not (moderno or vestido): risco(c,[(-70,96),(-34,112),(-4,96)],6,mc(p,INK,.35)); risco(c,[(4,96),(34,112),(70,96)],6,mc(p,INK,.35)); elip(c,0,226,7,9,mc(p,INK,.4),0); [elip(c,x,y,r,r*.8,w,0) for x,y,r,w in((-84,60,16,(232,74,70)),(-60,150,12,(70,150,210)),(72,190,18,(250,206,80)),(24,60,10,(90,180,110)))] if tinta else None
        if moderno: risco(c,[(0,10),(0,330)],6,mc(q,INK,.3)); risco(c,[(-46,0),(-22,130)],7,(70,90,150)); risco(c,[(46,0),(22,130)],7,(70,90,150)); ret(c,-28,128,56,72,6,BR,6); elip(c,0,152,11,12,p,0)
    if be and not frente: braco_(c,be,p if not moderno else q,p)
    forma(c,[(-62,0),(62,0),(122,34),(142,170),(130,330),(-130,330),(-142,170),(-122,34)],p if not (moderno or vestido) else q if not vestido else LINHO,10,.12,corpo)
    if not moderno and not sentado: forma(c,[(-128,262),(128,262),(172,440),(-172,440)] if not vestido else [(-130,250),(130,250),(150,560),(-150,560)],LINHO,10,.05,lambda c:([risco(c,[(x*.8,262),(x,560)],6,LINHO2) for x in(-120,-80,-40,0,40,80,120)],cor(c,LINHO2),c.rectangle(104,240,120,400),c.fill())); ret(c,-134,248,268,30,8,q,8)
    if sentado: forma(c,[(-190,330),(-120,262),(120,262),(190,330),(210,400),(120,430),(-120,430),(-210,400)],LINHO if not moderno else (60,66,100),10,.16,lambda c:[risco(c,[(x*.6,262),(x,430)],6,LINHO2) for x in(-150,-90,-30,30,90,150)]); [tubo(c,[(s*196,392),(s*60,436)],50,p) for s in(-1,1)]; [elip(c,s*44,440,34,20,p,8) for s in(-1,1)]
    tubo(c,[(0,16),(0,-30)],66,p,10); cabeca_eg(c,t,p,olhar,boca,an,cab if not moderno or cab!='curta' else 'moderna',suor,pisca,None if cab!='longa' else q,kohl=not moderno)
    if braco:
        if be is None and bd is None: # bracos cruzados
            tubo(c,[(-114,70),(-168,176),(-40,214),(60,196)],52,p if not moderno else q); tubo(c,[(114,70),(168,176),(50,176),(-56,190)],52,p if not moderno else q); mao_punho(c,-70,190,28,p); mao_punho(c,78,196,28,p)
        else:
            if frente and be: braco_(c,be,p if not moderno else q,p)
            if bd: braco_(c,bd,p if not moderno else q,p)
def braco_(c,P,q,p,l=52,r=30): tubo(c,P,l,q); mao_punho(c,P[-1][0],P[-1][1],r,p)
def malho(c,x,y,g,e=1.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-11,-20,22,170,8,(170,112,70),8); ret(c,-62,-86,124,76,14,(196,140,92),9); risco(c,[(-40,-70),(-40,-26)],6,(150,98,62)); c.restore()
def cinzel(c,x,y,g,e=1.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-12,-70,24,96,6,(222,150,80),8); forma(c,[(-14,26),(14,26),(20,70),(-20,70)],(214,170,110),8,.02); c.restore()
def pincel(c,x,y,g,e=1.,q=(232,74,70)): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-8,-90,16,120,6,(196,140,92),7); forma(c,[(-14,30),(14,30),(18,58),(0,92),(-18,58)],q,7,.16); c.restore()
def bolinho(c,x,y,e,mord=0.,brilho=0.,t=0.):
    c.save(); c.translate(x,y); c.scale(e,e); [risco(c,[(math.cos(a)*120,-40+math.sin(a)*100),(math.cos(a)*(150+14*math.sin(t*9)),-40+math.sin(a)*(130+14*math.sin(t*9)))],10,(255,244,160,brilho)) for a in np.arange(9)*math.pi/4.5+t] if brilho>0 else None
    if mord: c.new_path(); c.rectangle(-200,-200,400,400); c.new_sub_path(); c.arc_negative(66,-60,46,7,0); c.arc_negative(88,-16,30,7,0); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    forma(c,[(-84,0),(-92,-40),(-60,-78),(0,-90),(60,-78),(92,-40),(84,0),(0,10)],(222,150,80),10,.17,lambda c:(cor(c,(180,108,58)),c.rectangle(-120,-22,240,60),c.fill())); forma(c,[(-78,-46),(-50,-82),(0,-92),(50,-82),(78,-46),(52,-34),(28,-50),(0,-36),(-28,-50),(-54,-34)],(255,240,206),8,.18); elip(c,0,-96,20,17,(150,50,80),7); risco(c,[(0,-112),(8,-124)],6,(90,140,70)); c.restore()
def bandeja(c,x,y,e,tampa,t,bol=1.):   # tampa 0 fechada .. 1 no alto
    c.save(); c.translate(x,y); c.scale(e,e); elip(c,0,8,150,26,OURO,10); elip(c,0,2,118,15,(255,232,150),0)
    if tampa>.05 and bol>0: bolinho(c,0,-2,.56*bol,0,min(1,tampa*1.5),t)
    c.translate(60*tampa,-210*tampa); c.rotate(.5*tampa); forma(c,[(-112,0),(-108,-60),(-62,-112),(0,-126),(62,-112),(108,-60),(112,0)],(206,214,230),10,.17,lambda c:(cor(c,(160,170,196)),c.rectangle(30,-140,140,160),c.fill(),risco(c,[(-70,-30),(-60,-70),(-30,-96)],10,BR))); elip(c,0,-138,17,17,OURO,8); c.restore()
def chefe(c,t,olhar=(.8,.2),boca='ri',an=-.4,mx=300,my=170,tampa=0.,bol=1.,moderno=False,outro=None,suor=0.,colou=0.,sem=False,esq=None):   # mx,my: bandeja; esq: pontos do braco esquerdo
    p=PK[2] if not outro else PK[0]; R=LINHO if not moderno else (74,80,120); R2=LINHO2 if not moderno else (50,54,88)
    for s in(-1,1): (perna(c,s*70,520,600,p,1) if not moderno else (tubo(c,[(s*70,470),(s*72,590)],70,(56,60,96)),forma(c,[(s*72-38,586),(s*72+34,586),(s*72+72,628),(s*72-40,628)],(40,32,46),9,.1)))
    braco_(c,esq or [(-128,80),(-226,200),(-150,300)],R,p,62,34)
    forma(c,[(-70,-6),(70,-6),(146,44),(206,220),(198,430),(150,540),(-150,540),(-198,430),(-206,220),(-146,44)],R,11,.14,lambda c:(cor(c,R2),c.rectangle(96,-20,260,700),c.fill(),*([risco(c,[(x*.4,20),(x,560)],6,R2) for x in(-170,-120,-70,-20,30,80)] if not moderno else [forma(c,[(-60,-10),(0,250),(60,-10)],BR,8,.03),risco(c,[(0,250),(0,540)],7,R2),forma(c,[(-20,10),(20,10),(26,150),(0,186),(-26,150)],(214,60,66),8,.04)])))
    if not moderno: 
        for r,q in((150,TURQ),(124,OURO),(98,(214,70,66)),(74,TURQ)): c.save(); c.new_path(); c.arc(0,-24,r,.12,math.pi-.12); c.set_line_width(28); cor(c,INK); c.stroke(); c.arc(0,-24,r,.12,math.pi-.12); c.set_line_width(20); cor(c,q); c.stroke(); c.restore()
        ret(c,-200,330,400,34,10,OURO,8)
    tubo(c,[(0,14),(0,-34)],80,p,10); cabeca_eg(c,t,p,olhar,boca,an,'rico' if not moderno else 'moderna',suor,0.,OURO if not moderno else None,kohl=not moderno); forma(c,[(-16,-18),(16,-18),(10,26),(-10,26)],PRETO,7,.05) if not moderno else None
    if colou>0: bolinho(c,-6,-196,1.0*colou)
    if not sem:
        braco_(c,[(128,80),(mix(128,mx,.55),max(210,my+80)),(mx-60,my+26)],R,p,62,34); bandeja(c,mx+40,my,1.,tampa,t,bol)
def farao(c,t,olhar=(-.7,.3),boca='brava',an=1.,pe=0.):
    p=PK[0]; forma(c,[(-70,-6),(70,-6),(146,40),(170,190),(150,420),(190,640),(-190,640),(-150,420),(-170,190),(-146,40)],LINHO,11,.12,lambda c:([risco(c,[(x*.7,240),(x*1.1,660)],7,LINHO2) for x in(-150,-90,-30,30,90,150)],cor(c,LINHO2),c.rectangle(96,-20,260,800),c.fill(),cor(c,OURO),c.rectangle(-60,300,120,360),c.fill(),[risco(c,[(-60,330+k*44),(60,330+k*44)],16,AZF_ if k%2 else (214,70,66)) for k in range(8)]))
    for s in(-1,1): forma(c,[(s*72-40,640),(s*72+40,640),(s*72+66,690-(pe*22 if s>0 else 0)),(s*72-44,690)],p,9,.14)
    for r,q in((158,AZF_),(130,OURO),(102,(214,70,66)),(76,AZF_)): c.new_path(); c.arc(0,-24,r,.10,math.pi-.10); c.set_line_width(30); cor(c,INK); c.stroke(); c.arc(0,-24,r,.10,math.pi-.10); c.set_line_width(22); cor(c,q); c.stroke()
    N=[(-134,-318),(-70,-372),(0,-388),(70,-372),(134,-318),(196,-120),(206,60),(150,96),(92,70),(-92,70),(-150,96),(-206,60),(-196,-120)]; forma(c,N,OURO,11,.12,lambda c:[risco(c,[(-230,-330+k*46),(0,-352+k*46),(230,-330+k*46)],21,AZF_) for k in range(12)])
    tubo(c,[(0,14),(0,-34)],74,p,10); c.save(); c.rotate(math.sin(t*1.7)*.012); cabeca_eg(c,t,p,olhar,boca,an,'nada'); forma(c,[(-134,-300),(0,-336),(134,-300),(130,-256),(0,-284),(-130,-256)],OURO,9,.12); tubo(c,[(0,-300),(-12,-340),(14,-366),(0,-394)],15,(90,170,110),7); elip(c,0,-398,16,12,(90,170,110),7); c.restore(); forma(c,[(-20,-20),(20,-20),(26,70),(0,92),(-26,70)],AZF_,8,.08,lambda c:[risco(c,[(-30,k*20-10),(30,k*20-10)],7,OURO) for k in range(6)])
    for s in(-1,1): tubo(c,[(s*132,76),(s*186,210),(s*30,226),(-s*76,150)],58,p); 
    tubo(c,[(-60,170),(-120,-10),(-150,-60),(-112,-92),(-84,-56)],18,OURO,8); tubo(c,[(60,170),(126,-20)],18,AZF_,8); [tubo(c,[(126,-20),(126+d,56)],11,OURO,6) for d in(-26,4,34)]; [mao_punho(c,s*66,156,32,p) for s in(-1,1)]; [ret(c,s*150-26,150,52,26,8,OURO,7) for s in(-1,1)]
def policial(c,t,olhar=(.7,0),boca='ri',an=-.3,mx=-190,my=40,aponta=None,pl=None):
    p=pl or (112,68,46); c.save(); [perna(c,s*60,420,610,p,1) for s in(-1,1)]; forma(c,[(-70,-4),(70,-4),(146,36),(162,190),(136,340),(-136,340),(-162,190),(-146,36)],p,11,.12,lambda c:(cor(c,mc(p,INK,.22)),c.rectangle(76,-20,200,420),c.fill(),risco(c,[(-90,110),(-40,128),(-4,108)],7,mc(p,INK,.4)),risco(c,[(4,108),(40,128),(90,110)],7,mc(p,INK,.4)),risco(c,[(-140,20),(150,330)],34,INK),risco(c,[(-140,20),(150,330)],24,(170,70,56))))
    forma(c,[(-134,290),(134,290),(170,470),(-170,470)],(222,170,96),10,.05,lambda c:[elip(c,-140+(k%6)*56+(28 if (k//6)%2 else 0),320+(k//6)*44,13,10,(150,96,56),0) for k in range(24)]); ret(c,-140,276,280,34,8,(170,70,56),9)
    tubo(c,[(0,16),(0,-34)],78,p,10); cabeca_eg(c,t,p,olhar,boca,an,'curta',0,0,(214,70,66)); forma(c,[(60,-330),(88,-440),(128,-500),(126,-420),(96,-318)],BR,8,.12); c.restore()
    c.save(); c.translate(mx,my); risco(c,[(0,-420),(0,560)],26,INK); risco(c,[(0,-420),(0,560)],13,(170,112,70)); forma(c,[(-34,-420),(0,-520),(34,-420),(0,-396)],(206,214,230),9,.05); c.restore(); braco_(c,[(-130,76),(-216,170),(mx,my+80)],p,p,58,34)
    braco_(c,aponta or [(130,76),(226,60),(320,-10)],p,p,58,34)
def bode(c,x,y,e,t,pipo=False):
    c.save(); c.translate(x,y); c.scale(e,e); [tubo(c,[(a,20),(a+12*math.sin(t*11+f),110)],18,(240,232,220),7) for a,f in((-70,0),(-40,2.),(50,3.1),(80,1.1))]; forma(c,[(-110,-40),(-60,-76),(70,-70),(112,-30),(96,36),(-90,40)],(250,244,234),9,.17); forma(c,[(92,-60),(130,-130),(196,-128),(214,-90),(160,-60),(126,-10)],(250,244,234),9,.14); [tubo(c,[(134+k*16,-128),(118+k*16,-178),(92+k*16,-190)],10,(170,140,110),6) for k in(0,1)]; elip(c,166,-104,6,8,INK,0); tubo(c,[(196,-84),(202,-52)],8,(214,200,180),5); tubo(c,[(-108,-40),(-136,-70)],14,(250,244,234),7); c.restore()
def saco_g(c,x,y,e,tx,q=(216,180,126),vazio=0.):
    c.save(); c.translate(x,y); c.scale(e,e*(1-.45*vazio)); forma(c,[(-116,-110),(-66,-166),(66,-166),(116,-110),(146,50),(116,140),(-116,140),(-146,50)],q,11,.14,lambda c:(cor(c,mc(q,INK,.18)),c.rectangle(70,-200,160,400),c.fill())); forma(c,[(-66,-164),(-92,-212),(0,-194),(92,-212),(66,-164)],q,9,.14); risco(c,[(-72,-158),(0,-148),(72,-158)],13,(196,72,64)); c.select_font_face('Montserrat',0,1); c.set_font_size(46); z=c.text_extents(tx); cor(c,INK); c.move_to(-z.width/2-z.x_bearing,10); c.show_text(tx); [ (tubo(c,[(a,118),(a+b*8,60)],6,(230,170,60),4),[elip(c,a+b*8+s*7,64+k*14,7,10,(246,200,80),4,s*.5) for k in range(3) for s in(-1,1)]) for a,b in((-26,-1),(0,0),(26,1))]; c.restore()
# ---------- cenarios
def _colina(c,P,q): forma(c,P,q,11,.10)
def _vale():
    s,c=S(1080,1920); c.rectangle(0,0,W,H); c.set_source(grad(0,300,0,1250,(0,(255,176,104)),(.6,(255,222,150)),(1,(255,238,190)))); c.fill(); elip(c,214,700,86,86,(255,250,214),0); elip(c,214,700,112,112,(255,250,214,.35),0)
    _colina(c,[(-60,1260),(120,1080),(330,960),(470,800),(560,740),(650,812),(800,960),(990,1060),(1160,1240),(1160,1420),(-60,1420)],(222,150,104)); [risco(c,P,8,(190,118,84)) for P in([(560,760),(540,900),(470,1010)],[(560,760),(610,920),(700,1040)],[(330,980),(300,1090),(210,1180)],[(820,990),(860,1080),(960,1150)])]
    # templo com colunas
    ret(c,676,1000,470,42,4,(240,204,146),10); ret(c,664,964,494,40,4,(250,220,166),10); [ (ret(c,694+k*92,1040,48,260,4,(236,196,138),9),ret(c,684+k*92,1030,68,24,4,TURQ if k%2 else (214,84,70),8),risco(c,[(706+k*92,1070),(706+k*92,1280)],6,(200,154,104))) for k in range(5)]; ret(c,664,1290,500,40,4,(222,178,122),9)
    [ (risco(c,[(x,964),(x,790)],15,INK),risco(c,[(x,964),(x,790)],7,(150,96,60)),forma(c,[(x,796),(x+70,812),(x+56,836),(x+72,862),(x,850)],q,8,.08)) for x,q in((716,(214,70,66)),(900,TURQ),(1060,OURO))]
    c.rectangle(0,1324,W,620); c.set_source(grad(0,1324,0,1920,(0,(250,214,144)),(1,(222,160,100)))); c.fill(); risco(c,[(0,1324),(W,1324)],11); [risco(c,[(x,y),(x+110,y-10),(x+210,y+6)],7,(222,170,108)) for x,y in((60,1420),(760,1470),(330,1560),(820,1700),(80,1760),(480,1830))]; [forma(c,[(x,y),(x+20,y-22),(x+52,y-16),(x+60,y)],(200,140,98),7,.14) for x,y in((180,1500),(930,1590),(610,1450))]; return A(s)
def _tumba():
    s,c=S(1080,1920); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1500,(0,(232,178,106)),(1,(206,140,84)))); c.fill(); c.rectangle(0,0,W,380); cor(c,(38,52,116)); c.fill(); r=np.random.default_rng(2)
    for k in range(44): x,y=20+(k%11)*102+(50 if (k//11)%2 else 0),50+(k//11)*90; forma(c,[(x+math.cos(i*math.pi/5-1.57)*(20 if i%2==0 else 8),y+math.sin(i*math.pi/5-1.57)*(20 if i%2==0 else 8)) for i in range(10)],(255,214,96),0,.0)
    [ret(c,-20+k*62,376,62,34,0,((214,70,66),TURQ,OURO,AZF_)[k%4],6) for k in range(19)]
    for k in range(24): hiero(c,120+(k%6)*170,500+(k//6)*150,k,1.0)
    c.rectangle(0,1500,W,440); c.set_source(grad(0,1500,0,1920,(0,(150,98,78)),(1,(96,58,60)))); c.fill(); risco(c,[(0,1500),(W,1500)],12); return A(s)
def hiero(c,x,y,k,e):   # desenhos inventados, no jeito de hieroglifo
    c.save(); c.translate(x,y); c.scale(e,e); q=((190,64,56),(40,110,120),(60,70,140),(120,70,50))[k%4]; m=k%6
    if m==0: elip(c,0,0,40,20,None,0); c.new_path(); c.save(); c.scale(42,20); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(8); cor(c,q); c.stroke(); elip(c,0,0,12,12,q,0); risco(c,[(10,20),(16,46),(34,50)],8,q)
    if m==1: risco(c,[(-46,0),(-28,-14),(-10,4),(8,-14),(26,4),(44,-12)],9,q); risco(c,[(-46,24),(-28,10),(-10,28),(8,10),(26,28),(44,12)],9,q)
    if m==2: elip(c,0,-26,20,26,None,0); c.new_path(); c.save(); c.translate(0,-28); c.scale(17,24); c.arc(0,0,1,0,7); c.restore(); c.set_line_width(9); cor(c,q); c.stroke(); risco(c,[(0,-4),(0,52)],10,q); risco(c,[(-30,12),(30,12)],10,q)
    if m==3: elip(c,0,-8,30,30,q,0); [risco(c,[(math.cos(a)*38,-8+math.sin(a)*38),(math.cos(a)*52,-8+math.sin(a)*52)],7,q) for a in np.arange(8)*math.pi/4]
    if m==4: forma(c,[(-40,30),(-20,-10),(-26,-40),(4,-50),(14,-30),(40,10),(56,34),(10,34)],q,0,.16); risco(c,[(4,34),(0,54)],7,q); risco(c,[(-28,-40),(-44,-34)],7,q)
    if m==5: forma(c,[(-30,48),(-34,-10),(0,-50),(34,-10),(30,48)],q,0,.14); risco(c,[(-20,10),(20,10)],7,AREIA)
    c.restore()
def _casa():
    s,c=S(1080,1920); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1400,(0,(226,168,116)),(1,(198,130,90)))); c.fill(); r=np.random.default_rng(6)
    for j in range(12):
        for k in range(-1,8): x,y=k*170+(85 if j%2 else 0),200+j*104; ret(c,x,y,162,96,10,None,0); c.new_path(); c.rectangle(x,y,162,96); c.set_line_width(5); cor(c,(180,116,82)); c.stroke()
    ret(c,120,420,220,240,10,(60,52,110),13); [elip(c,x,y,5,5,BR,0) for x,y in((160,470),(220,520),(290,460),(260,600))]; elip(c,280,540,26,26,(255,244,200),0)
    ret(c,640,560,340,26,6,(150,96,66),9); [ (forma(c,[(680+k*110-34,560),(680+k*110-44,510),(680+k*110-20,474),(680+k*110+20,474),(680+k*110+44,510),(680+k*110+34,560)],((206,110,76),(226,180,110),(120,150,140))[k],8,.16),ret(c,680+k*110-22,458,44,18,6,(150,96,66),7)) for k in range(3)]
    c.rectangle(0,1440,W,500); c.set_source(grad(0,1440,0,1920,(0,(176,116,86)),(1,(120,74,66)))); c.fill(); risco(c,[(0,1440),(W,1440)],12); return A(s)
def _fundos():   # muro atras do templo, com um farao enorme entalhado
    s,c=S(1080,1920); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1400,(0,(246,206,146)),(1,(222,168,108)))); c.fill()
    for j in range(8):
        for k in range(-1,5): c.new_path(); c.rectangle(k*270+(135 if j%2 else 0),120+j*160,270,160); c.set_line_width(6); cor(c,(206,152,98)); c.stroke()
    q=(214,156,102); forma(c,[(380,1080),(340,700),(380,420),(540,320),(700,420),(740,700),(700,1080)],q,0,.14); q2=(190,130,84); [risco(c,[(372,470+k*70),(330,520+k*74)],14,q2) for k in range(7)]; [risco(c,[(708,470+k*70),(750,520+k*74)],14,q2) for k in range(7)]; risco(c,[(430,560),(480,530),(520,560)],16,q2); risco(c,[(570,560),(610,530),(660,560)],16,q2); elip(c,476,586,24,14,q2,0); elip(c,614,586,24,14,q2,0); risco(c,[(546,600),(530,690),(566,700)],14,q2); risco(c,[(480,780),(540,800),(606,780)],16,q2); ret(c,512,850,60,170,20,q2,0)
    ret(c,-20,60,1120,76,4,(250,220,166),12); [ret(c,k*96-20,86,48,26,2,TURQ if k%2 else (214,84,70),0) for k in range(13)]
    c.rectangle(0,1390,W,540); c.set_source(grad(0,1390,0,1920,(0,(250,214,144)),(1,(222,160,100)))); c.fill(); risco(c,[(0,1390),(W,1390)],12); return A(s)
def _escritorio():
    s,c=S(1080,1920); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1400,(0,(214,226,240)),(1,(186,204,226)))); c.fill(); ret(c,40,560,420,520,10,(150,206,244),14); [ret(c,60+k*96,1080-h,84,h,2,q,7) for k,(h,q) in enumerate(((260,(120,140,180)),(360,(150,166,200)),(220,(110,130,170)),(320,(140,156,196))))]; c.save(); c.rectangle(47,567,406,506); c.clip(); [ret(c,72+k*96+(j%2)*34,1080-200+(j//2)*44,20,24,2,(255,236,160),0) for k in range(4) for j in range(8)]; c.restore(); risco(c,[(250,560),(250,1080)],12,BR); risco(c,[(40,820),(460,820)],12,BR); ret(c,40,560,420,520,10,None,14)
    ret(c,560,560,460,330,10,BR,13); c.select_font_face('Montserrat',0,1); c.set_font_size(50); cor(c,(214,60,66)); c.move_to(600,640); c.show_text('SALÁRIO'); risco(c,[(600,700),(700,730),(790,716),(880,810),(980,840)],14,(214,60,66),.02); forma(c,[(1000,850),(960,852),(986,816)],(214,60,66),0,.02)
    c.rectangle(0,1324,W,620); c.set_source(grad(0,1324,0,1920,(0,(150,166,196)),(1,(104,118,156)))); c.fill(); risco(c,[(0,1324),(W,1324)],11); return A(s)
VALE,TUMBA,CASA,FUNDOS,ESCR=_vale(),_tumba(),_casa(),_fundos(),_escritorio()
