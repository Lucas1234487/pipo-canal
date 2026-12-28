# pecas do short de terror: a sombra de olhos acesos, a mesa-mapa, o mapa de celular, a ilha-jacare, drones, soldados, caixa vazia, 1962
import os,sys,json; _A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_A,os.path.dirname(_A)+'/2026-12-28_SD',os.path.dirname(_A)+'/2026-12-28_SC']
from laco import *
SG,SG2=(170,18,30),(255,60,52); PRETO_=(9,8,16)
def tinge(l,q,k): m=l.copy(); a=m[...,3:].astype(np.uint16); alvo=(np.array(q[::-1],np.uint16)*a//255); m[...,:3]=(m[...,:3].astype(np.uint16)*(256-int(k*256))//256+alvo*int(k*256)//256).astype(np.uint8); return m
def ganho(l,k): m=l.copy(); m[...,:3]=cv2.convertScaleAbs(l[...,:3],alpha=k); return m
# ---------- acabamento de filme: grao, vinheta e listras
_rg=np.random.default_rng(77); GRAO=[cv2.resize(_rg.integers(0,11,(960,540),np.uint8),(W,H),interpolation=cv2.INTER_NEAREST) for _ in range(6)]; GRAO=[cv2.cvtColor(g,cv2.COLOR_GRAY2BGR) for g in GRAO]
VIG=np.repeat((255*np.clip(1.12-.95*(((np.arange(W)[None]-540)/900)**2+((np.arange(H)[:,None]-1000)/1320)**2),.30,1)).astype(np.uint8)[...,None],3,2)
def pelicula(im,t,g=1.,v=True):
    im=cv2.multiply(im,VIG,scale=1/255.) if v else im; k=GRAO[int(t*24)%6]; return cv2.subtract(cv2.add(im,k),np.full_like(im,5))
# ---------- a sombra
_SB={}
def _corpo_s(e,olhar=False):
    if e not in _SB: s,c=S(1500,1900); c.translate(750,900); c.scale(e,e); presid(c,.4,(0,0),.30,1.,0.); l=tinge(ganho(A(s),.10),PRETO_,.60); a=l[...,3].astype(np.int16); r=np.clip(a-cv2.warpAffine(l[...,3],np.float32([[1,0,0],[0,1,15]]),(1500,1900)).astype(np.int16),0,255)+np.clip(a-cv2.warpAffine(l[...,3],np.float32([[1,0,9],[0,1,0]]),(1500,1900)).astype(np.int16),0,255)//2; r=cv2.GaussianBlur(np.clip(r,0,255).astype(np.uint8),(0,0),3.2); r=cv2.min(r,l[...,3]); l[...,:3]=cv2.add(l[...,:3],cv2.merge([cv2.convertScaleAbs(r,alpha=k) for k in(.26,.30,.95)])); _SB[e]=l
    return _SB[e]
def sombra(im,x,y,e,t,olho_=1.,aura=0.,qa=(150,20,40),dx=0.):   # x,y = pescoco
    if aura>0:
        s,c=S(); r=np.random.default_rng(9)
        for j,(esc,q,a) in enumerate(((1.34,mc(qa,(0,0,0),.35),.55),(1.18,qa,.55),(1.05,mc(qa,(255,170,150),.35),.38))):
            P=[]; n=46
            for i in range(n+1):
                u=i/n; g=math.pi*(1.02-1.04*u); bx=math.cos(g)*(330+130*math.sin(math.pi*u)*0)*e*esc; by=-math.sin(g)*520*e*esc+260*e; f=(1+.16*math.sin(t*9+i*2.4+j)+.12*math.sin(t*15+i*1.1))*aura; P.append((x+bx*(.72+.28*aura),y+by-(90+90*(i%2))*e*f*math.sin(math.pi*u)))
            c.new_path(); c.move_to(x-420*e*esc,1960); [c.line_to(*p) for p in P]; c.line_to(x+420*e*esc,1960); c.close_path(); cor(c,(*q,a*min(1,aura))); c.fill()
        for i in range(34): u=(t*r.uniform(.25,.6)+r.random())%1; X=x+r.uniform(-560,560)*e; elip(c,X+20*math.sin(t*3+i),y+620*e-u*1500*e,r.uniform(3,9)*e*(1-u*.6),r.uniform(3,9)*e*(1-u*.6),(255,120,90,(1-u)*aura),0)
        im=poe(im,A(s))
    l=_corpo_s(e); h,w=l.shape[:2]; im=poe(im,cv2.warpAffine(l,np.float32([[1,0,x-750+dx],[0,1,y-900]]),(W,H)))
    if olho_>0:
        L=[]; s,c=S()
        for s_ in(-1,1): X,Y=x+dx+(s_*56-2)*e,y-176*e; r_=23*e*min(1,olho_); elip(c,X,Y,r_,r_*.92,(255,255,250),0); L.append((X,Y,27*e*(1+.25*olho_),(255,220,200),.42*olho_)); L.append((X,Y,120*e,(230,60,50),.15*olho_))
        im=soma(im,L); im=poe(im,A(s))
    return im
# ---------- mesa com o mapa em perspectiva
def prjm(lo,la,W_=1000.,cx=-79.54,cy=21.6,ox=540.,oy=1040.): k=W_/10.82; return ox+(lo-cx)*k,oy-(la-cy)*k/.93
def _maps(k=1.,esc=False):   # mapa claro de celular, sem Cuba
    s,c=S(); c.rectangle(0,0,W,H); cor(c,(158,208,230) if not esc else (10,16,34)); c.fill()
    for n,L in MP.items():
        if n=='Cuba': continue
        for P in L:
            c.new_path(); [c.line_to(*prjm(a,b)) for a,b in P]; c.close_path(); cor(c,(236,240,226) if not esc else (26,32,58)); c.fill_preserve(); cor(c,(190,204,196) if not esc else (70,80,120)); c.set_line_width(3); c.stroke()
    return A(s)[...,:3].copy()
MAPAC,MAPAE=_maps(),_maps(1.,True); CPOL=[[prjm(a,b) for a,b in P] for P in MP['Cuba']]; HAV_=prjm(-82.36,23.12)
def _ilhac(esc=False):
    s,c=S()
    for P in CPOL: c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); cor(c,(206,232,190) if not esc else (34,42,70)); c.fill_preserve(); cor(c,(120,160,120) if not esc else (150,164,210)); c.set_line_width(4); c.stroke()
    if not esc: [risco(c,[prjm(a,b) for a,b in R],7,(255,224,130)) for R in([(-84.2,22.3),(-82.4,23.0),(-80.6,22.7),(-79.0,22.0),(-77.9,21.4),(-76.6,20.9),(-75.8,20.1)],)]; [elip(c,*prjm(a,b),8,8,(250,250,250),5) for a,b in((-79.96,22.4),(-77.92,21.38),(-76.26,20.89),(-75.83,20.05),(-81.58,23.04))]
    return A(s)
ILC,ILE=_ilhac(),_ilhac(True)
_pp=Path(CPOL[0]); _gx,_gy=np.meshgrid(np.arange(30,1052,11),np.arange(840,1260,11)); _ok=_pp.contains_points(np.c_[_gx.ravel(),_gy.ravel()]); PART=np.c_[_gx.ravel(),_gy.ravel()][_ok].astype(float); _rp3=np.random.default_rng(8); PV_=np.c_[_rp3.normal(0,70,len(PART)),_rp3.uniform(-330,-90,len(PART)),_rp3.uniform(.55,1.5,len(PART)),_rp3.uniform(6,14,len(PART))]; PD=np.hypot(PART[:,0]-HAV_[0],PART[:,1]-HAV_[1])
def pino(c,x,y,e,q=(234,67,53)): c.save(); c.translate(x,y); c.scale(e,e); c.new_path(); c.move_to(0,0); c.curve_to(-14,-44,-52,-66,-52,-108); c.arc(0,-108,52,math.pi,0); c.curve_to(52,-66,14,-44,0,0); c.close_path(); cor(c,q); c.fill_preserve(); cor(c,(150,24,20)); c.set_line_width(6); c.stroke(); elip(c,0,-108,19,19,(120,16,16),0); c.restore()
def cartao(c,tit,sub,y=1500,q=(255,255,255),qt=(32,33,36)): ret(c,40,y,1000,230,36,q,0); esc_(c,tit,540,y+84,62,qt); esc_(c,sub,540,y+162,42,mc(qt,q,.42))
def barra_b(c,tx,y=470): ret(c,40,y,1000,104,52,(255,255,255),0); elip(c,104,y+48,20,20,None,8) ; cor(c,(95,99,104)); c.set_line_width(9); c.new_path(); c.arc(104,y+48,20,0,7); c.stroke(); risco(c,[(118,y+63),(134,y+80)],9,(95,99,104)); c.select_font_face('Montserrat',0,1); c.set_font_size(46); cor(c,(32,33,36)); c.move_to(172,y+68); c.show_text(tx); c.new_path()
def _mesa_m():   # o mapa deitado na mesa
    q=MAPAE.copy(); q=poe(q,ILE); q=q[640:1640]; s=np.float32([[0,0],[1080,0],[1080,1000],[0,1000]]); d=np.float32([[210,1290],[870,1290],[1330,1960],[-250,1960]]); P=cv2.getPerspectiveTransform(s,d); im=cv2.warpPerspective(q,P,(W,H),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.full((1000,1080),255,np.uint8),P,(W,H)); im=cv2.multiply(im,cv2.cvtColor(m,cv2.COLOR_GRAY2BGR),scale=1/255.); return np.dstack([im,m]),P
MESAM,PMES=_mesa_m()
def na_mesa(x,y): v=PMES@np.array([x,y-640,1.]); return v[0]/v[2],v[1]/v[2]
def _sala_s():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,900,1000,(0,(120,22,34)),(.5,(56,10,24)),(1,(10,6,14)))); c.fill(); return A(s)[...,:3].copy()
SALAS=_sala_s()
# ---------- a ilha-jacare
def _costas():
    k=1.72; X,Y=ILX*k,ILY*k*1.0; s,c=S(1300,560); c.translate(650,360); c.new_path(); [c.line_to(a,b) for a,b in zip(X,Y)]; c.close_path(); cor(c,(8,12,16)); c.set_line_width(60); c.stroke_preserve(); c.fill(); l=A(s); return l
COSTAS=_costas()
def mar_negro(c,t,y0=1180,q0=(20,34,44),q1=(4,8,14)):
    c.rectangle(0,y0,W,H-y0); c.set_source(grad(0,y0,0,H,(0,q0),(1,q1))); c.fill(); r=np.random.default_rng(12)
    for _ in range(80): v=r.uniform(0,1)**1.4; y=y0+8+v*700; w=30+v*150; x=(r.uniform(-60,W)+18*math.sin(t*1.4+y)); risco(c,[(x,y),(x+w,y)],2.4+4*v,(120,160,170,.10+.16*abs(math.sin(t*1.8+y))))
def drone_ar(c,e,t,q=(16,14,24)):   # asa em delta, de frente para baixo
    c.save(); c.scale(e,e); forma(c,[(0,-90),(26,-20),(150,70),(150,92),(34,74),(30,104),(-30,104),(-34,74),(-150,92),(-150,70),(-26,-20)],q,0,.03); [risco(c,[(s*150,66),(s*150,40)],10,q) for s in(-1,1)]; k=.6+.4*math.sin(t*22+e*40); elip(c,0,-52,13,13,(255,50*k,40*k),0); elip(c,0,104,40*abs(math.sin(t*60)),6,(90,90,110,.6),0); c.restore(); return k
def drone_mar(c,e,t,q=(10,26,34)): c.save(); c.scale(e,e); forma(c,[(-260,-34),(-210,-58),(150,-60),(240,-30),(262,0),(240,30),(150,60),(-210,58),(-260,34)],q,0,.10); forma(c,[(-240,-20),(-330,-90),(-350,-90),(-310,0),(-350,90),(-330,90),(-240,20)],q,0,.02); forma(c,[(-20,-56),(20,-56),(8,-120),(-26,-120)],q,0,.05); elip(c,238,0,18,24,(255,80,60),0); c.restore()
def _soldado():
    s,c=S(320,760); c.translate(160,190); q=(10,8,14); elip(c,0,-6,43,54,q,0); forma(c,[(-80,-36),(-78,-92),(-46,-128),(46,-128),(78,-92),(80,-36)],q,0,.16); elip(c,0,-36,104,15,q,0); forma(c,[(-24,30),(24,30),(30,70),(-30,70)],q,0,.02); forma(c,[(-112,70),(-58,46),(58,46),(112,70),(98,300),(-98,300)],q,0,.10); [risco(c,[(sx*44,290),(sx*48,560)],64,q) for sx in(-1,1)]; [forma(c,[(sx*48-40,540),(sx*48+40,540),(sx*48+50,572),(sx*48-50,572)],q,0,.05) for sx in(-1,1)]; risco(c,[(-96,280),(118,-20),(138,-110)],20,q); risco(c,[(84,40),(110,76)],16,q); return A(s)
SOLD=_soldado()
def caixa(c,ab):   # caixa de provas; ab 0..1 tampa aberta
    forma(c,[(-300,0),(300,0),(270,300),(-270,300)],(120,84,58),13,.01,lambda c:(cor(c,(0,0,0,.25)),c.rectangle(90,-10,300,400),c.fill())); forma(c,[(-300,0),(300,0),(236,-74),(-236,-74)],(22,14,16),12,.01); esc_(c,'PROVAS',0,160,96,(250,236,206)); c.save(); c.translate(-236,-74); c.rotate(-1.9*ab); forma(c,[(0,0),(472,0),(536,74),(-64,74)] if ab<.05 else [(0,0),(472,0),(500,-60),(-30,-60)],(150,106,72),12,.01); c.restore()
def mariposa(c,x,y,t): c.save(); c.translate(x,y); [forma(c,[(0,0),(s*(20+34*abs(math.sin(t*20))),-40),(s*(24+40*abs(math.sin(t*20))),-6),(s*(10+20*abs(math.sin(t*20))),24)],(206,196,180),6,.16) for s in(-1,1)]; elip(c,0,0,7,20,(120,108,96),5); c.restore()
def missil(c,q=(26,20,16)): forma(c,[(0,-560),(44,-440),(50,-300),(50,260),(-50,260),(-50,-300),(-44,-440)],q,0,.08); [forma(c,[(s*50,120),(s*120,250),(s*120,300),(s*50,262)],q,0,.02) for s in(-1,1)]
def palma(c,x,y,h,q=(24,18,14),t=0.): tubo(c,[(x,y),(x+20,y-h*.5),(x+4,y-h)],18,q,0); [forma(c,[(x+4,y-h),(x+4+math.cos(a)*90,y-h+math.sin(a)*62-22),(x+4+math.cos(a)*180,y-h+math.sin(a)*104+26),(x+4+math.cos(a)*82,y-h+math.sin(a)*60+8)],q,0,.13) for a in(-2.8+.04*math.sin(t*2),-2.1,-1.2,-.5,.2,3.4)]
# ---------- quarto da ilha (versao B)
def _quarto_b():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,300,0,1500,(0,(20,32,46)),(1,(10,14,26)))); c.fill(); [risco(c,[(x,424),(x,1360)],4,(28,44,60)) for x in range(60,1080,120)]; c.rectangle(0,1360,W,600); cor(c,(10,9,16)); c.fill(); risco(c,[(0,1360),(W,1360)],9,(4,4,9)); ret(c,60,560,230,300,6,(6,10,20),0); ret(c,76,576,198,268,4,grad(76,576,274,844,(0,(60,96,120)),(1,(24,40,62))),0); risco(c,[(175,576),(175,844)],9,(6,10,20)); risco(c,[(76,710),(274,710)],9,(6,10,20)); return A(s)[...,:3].copy()
QTB=_quarto_b()
