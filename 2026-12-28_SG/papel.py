# teatrinho de papel: tudo recortado, com borda creme, sombra e vara. Usa os desenhos de ../2026-12-28_SC e ../2026-12-28_SD
import os,sys; _A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_A,os.path.dirname(_A)+'/2026-12-28_SD']
from laco import *
CRE=(253,247,232); OX,OY,OW,OH=80,650,920,850; PAD=34
_g=cv2.GaussianBlur(np.random.default_rng(4).normal(0,1,(1000,1500)).astype(np.float32),(0,0),1.2); _f=cv2.GaussianBlur(np.random.default_rng(9).normal(0,1,(1000,1500)).astype(np.float32),(0,0),sigmaX=14,sigmaY=1.3); GRAO=np.clip(246+_g/_g.std()*3.4+_f/_f.std()*3.4,222,255).astype(np.uint8)
def grao(a): h,w=a.shape[:2]; g=cv2.resize(GRAO,(w,h)) if h>1000 or w>1500 else GRAO[:h,:w]; a=a.copy(); a[...,:3]=cv2.multiply(a[...,:3],cv2.merge([g]*3),scale=1/255.); return a
def borda(a,b,q): d=cv2.GaussianBlur(cv2.dilate(a[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*b+1,2*b+1))),(0,0),.9); return poe_l(np.dstack([(d.astype(np.uint16)*v//255).astype(np.uint8) for v in q[::-1]]+[d]),a)
def cut(a,b=9,tinta=0,so=.46):   # (peca, sombra)
    a=cv2.copyMakeBorder(a,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=borda(a,tinta,INK) if tinta else a; a=grao(borda(a,b,CRE) if b else a); s=cv2.GaussianBlur(cv2.resize(a[...,3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),3.4); z=np.zeros_like(a); z[...,3]=(cv2.resize(s,(a.shape[1],a.shape[0]))*so).astype(np.uint8); return a,z
def rec(f,w,h,ox,oy,*a,b=9,e=1.,tinta=0,**k): s,c=S(w,h); c.translate(ox,oy); c.scale(e,e); f(c,*a,**k); return cut(A(s),b,tinta)
def vara(P,l=460): a,z=P; h,w=a.shape[:2]; s,c=S(w,h+l); risco(c,[(w/2,h-80),(w/2,h+l-6)],27,(120,84,52)); risco(c,[(w/2,h-80),(w/2,h+l-6)],18,(214,168,112)); n=A(s); n[:h]=poe_l(n[:h],a); zz=np.zeros_like(n); zz[:h]=z; return n,zz
def gruda(im,P,x,y,e=1.,g=0.,so=(9,14)): return im if e<=.02 else cola(cola(im,P[1],x+so[0],y+so[1],e,g),P[0],x,y,e,g)
def boneco(im,P,x,y,e=1.,g=0.): h=P[0].shape[0]/2*e; r=math.radians(g); return gruda(im,P,x+math.sin(r)*h,y-math.cos(r)*h,e,g)      # pivo embaixo
def fio(im,a,b,l=3): cv2.line(im,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(214,226,238),l,cv2.LINE_AA); return im
def pende(im,P,x,y,e=1.,g=0.,topo=OY,dx=0): h=(P[0].shape[0]/2-PAD)*e; r=math.radians(g); im=fio(im,(x+dx,topo),(x,y+10)); return gruda(im,P,x-math.sin(r)*h,y+math.cos(r)*h,e,g)      # pivo em cima, preso num fio
def grao3(a): return cv2.multiply(a,cv2.merge([cv2.resize(GRAO,(a.shape[1],a.shape[0]))]*3),scale=1/255.)
def fundo(f): s,c=S(); f(c); return grao3(A(s)[...,:3].copy())
def nuvem(c,x,y,e=1.,q=(255,252,244)): [elip(c,x+dx*e,y+dy*e,rx*e,ry*e,q,0) for dx,dy,rx,ry in((0,0,70,44),(66,-26,74,58),(140,0,66,42),(70,16,120,30))]
# ---------- parede e boca do palco
def _par(c): c.rectangle(0,0,W,H); c.set_source(rgrad(540,980,1300,(0,(44,142,152)),(1,(14,64,88)))); c.fill(); [(c.rectangle(k*120+30,0,60,H),cor(c,(255,255,255,.05)),c.fill()) for k in range(9)]
def _mol(c):
    ret(c,26,604,1028,976,30,grad(0,604,0,1580,(0,(255,204,92)),(1,(228,146,58))),0); cor(c,(190,104,40)); c.set_line_width(7); c.rectangle(48,626,984,932); c.stroke()
    ret(c,40,1500,1000,72,12,(150,92,62),9); esc_(c,'A PIPO RESPONDE',540,1537,47,(255,232,170)); [est5(c,x,1537,20,(255,206,84),0) for x in(196,884)]; c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(OX,OY,OW,OH); c.fill(); c.restore()
def _base(): im=fundo(_par); s,c=S(); _mol(c); a,z=cut(A(s),0); a,z=a[PAD:-PAD,PAD:-PAD],z[PAD:-PAD,PAD:-PAD]; im=poe(im,z,np.float32([[1,0,0],[0,1,18]])); return poe(im,a)
BASE=_base(); LAMP=[(54,630+k*106) for k in range(9)]+[(1026,630+k*106) for k in range(9)]
def _bando():
    s,c=S(OW,150); n=8; r=OW/n/2; [(c.new_path(),c.move_to(2*r*i,-10),c.line_to(2*r*i,40),c.arc_negative(r+2*r*i,40,r,math.pi,0),c.line_to(2*r*(i+1),-10),c.close_path(),pinta(c,(206,40,54) if i%2 else (184,28,46),0),c.new_path(),c.arc_negative(r+2*r*i,40,r-7,math.pi,0),cor(c,(255,206,96)),c.set_line_width(11),c.stroke()) for i in range(n)]; a=grao(A(s)); z=np.zeros_like(a); z[...,3]=(cv2.GaussianBlur(a[...,3],(0,0),12)*.5).astype(np.uint8); z=np.roll(z,16,0); z[:16]=0; return poe_l(z,a)
BANDO=_bando(); _sx=np.minimum(np.arange(OW),np.arange(OW)[::-1])[None]; _sy=np.minimum(np.arange(OH)[:,None],np.arange(OH)[::-1][:,None]+30); VAO=np.dstack([np.clip(120+135*np.minimum(1,np.minimum(_sx/54.,_sy/60.)),0,255).astype(np.uint8)]*3)
def _cort(): s,c=S(480,OH); [(c.rectangle(i*48,0,49,OH),c.set_source(grad(i*48,0,i*48+48,0,(0,(120,14,34)),(.35,(222,50,62)),(.7,(196,34,50)),(1,(118,12,32)))),c.fill()) for i in range(10)]; c.rectangle(0,OH-54,480,20); cor(c,(255,206,96)); c.fill(); return grao(A(s))
CORT=_cort()
def cortina(ce,k):   # 1 fechada, 0 aberta
    w=int(468*(.13+.87*k)); l=cv2.resize(CORT,(w,OH),interpolation=cv2.INTER_AREA)[...,:3]
    for x,p in((OX,l),(OX+OW-w,l[:,::-1])): ce[OY:OY+OH,x:x+w]=p
    for s,x in((1,OX+w),(-1,OX+OW-w)):
        if .02<k<.99:
            for j in range(0,30,3): a=x+s*j; ce[OY:OY+OH,min(a,a+s*3):max(a,a+s*3)]=(ce[OY:OY+OH,min(a,a+s*3):max(a,a+s*3)]*(.62+.38*j/30)).astype(np.uint8)
    return ce
# ---------- o comentario
FT_,LH=mont(760,47),64; TXT='[...] O Trump tirou motivo do # pra justificar um ataque contra um país fraco militarmente e economicamente, só por ódio ao comunismo.'.split()
def _lay():
    x,y,B=44,104,[]
    for w in TXT:
        l=150 if w=='#' else FT_.getlength(w)
        if x+l>956: x,y=44,y+LH
        B.append((x,y,l,LH)); x+=l+14
    return B
CX_=_lay(); CH_=CX_[-1][1]+LH+34
def _cartao0():
    s,c=S(1000,CH_); ret(c,6,6,988,CH_-12,30,(255,251,240),0); elip(c,74,56,31,31,(176,186,200),0); elip(c,74,47,12,13,(255,251,240),0); c.save(); c.new_path(); c.arc(74,56,31,0,7); c.clip(); elip(c,74,84,25,22,(255,251,240),0); c.restore(); a=A(s); l=letra('comentário no nosso vídeo',mont(700,31),(120,116,130)); h,w=l.shape[:2]; a[34:34+h,118:118+w]=poe_l(a[34:34+h,118:118+w],l); return a
CAR0=_cartao0(); _car={}
def _adesivo(): s,c=S(250,190); elip(c,125,95,112,80,(255,212,70),0); [elip(c,125+math.cos(a)*112,95+math.sin(a)*80,17,17,(255,212,70),0) for a in np.arange(0,6.28,.42)]; a=A(s); l=letra('PÍ!',mont(900,92),(214,34,50),7,(255,255,255)); h,w=l.shape[:2]; a[95-h//2:95-h//2+h,125-w//2:125-w//2+w]=poe_l(a[95-h//2:95-h//2+h,125-w//2:125-w//2+w],l); return cut(a,7)
ADES=_adesivo(); XA,YA=CX_[6][0]+75,CX_[6][1]+28
def cartao(ids=(),q=(255,232,96),ade=True):
    k=(tuple(ids),q,ade)
    if k not in _car:
        a=CAR0.copy()
        for i in ids:
            x,y,l,h=CX_[i]; x0=int(x-8); x1=int(x+l+8+(14 if i+1 in ids and CX_[i+1][1]==y else 0)); v=a[int(y)+3:int(y)+h-5,x0:x1]; v[...,:3]=cv2.multiply(v[...,:3],np.full_like(v[...,:3],q[::-1]),scale=1/255.)
        for w,(x,y,l,h) in zip(TXT,CX_):
            if w=='#': cv2.rectangle(a,(int(x),int(y)+8),(int(x+l),int(y)+h-10),(*INK[::-1],255),-1); continue
            p=letra(w,FT_,(150,146,156) if w=='[...]' else INK); hh,ww=p.shape[:2]; yy=int(y)+(h-hh)//2; a[yy:yy+hh,int(x)-8:int(x)-8+ww]=poe_l(a[yy:yy+hh,int(x)-8:int(x)-8+ww],p)
        P=cut(a,0); b=P[0]
        if ade: g=cv2.warpAffine(ADES[0],cv2.getRotationMatrix2D((ADES[0].shape[1]/2,ADES[0].shape[0]/2),9,.66),ADES[0].shape[1::-1]); h,w=g.shape[:2]; y0,x0=int(YA+PAD-h/2-12),int(XA+PAD-w/2+8); x1=min(b.shape[1],x0+w); b[y0:y0+h,x0:x1]=poe_l(b[y0:y0+h,x0:x1],g[:,:x1-x0])
        _car[k]=P
    return _car[k]
CARY=150+CH_/2
def pregador(c): ret(c,-15,-46,30,84,7,(226,180,118),8); risco(c,[(-15,-8),(15,-8)],8,(150,110,70))
PREG=rec(pregador,60,110,30,60,b=0)
def selo(tx,q,z=58): return cut(carimbo(tx,q,z)*1,0,so=.0)
def placa(L,q=(255,251,240),z=62,qt=INK,l=460): f=mont(900,z); P=[letra(x,f,qt) for x in L]; w=max(p.shape[1] for p in P)+64; h=int(len(P)*z*1.16)+52; s,c=S(w,h); ret(c,5,5,w-10,h-10,20,q,9); a=A(s); [a.__setitem__((slice(y,y+p.shape[0]),slice(w//2-p.shape[1]//2,w//2-p.shape[1]//2+p.shape[1])),poe_l(a[y:y+p.shape[0],w//2-p.shape[1]//2:w//2-p.shape[1]//2+p.shape[1]],p)) for i,p in enumerate(P) for y in[26+int(i*z*1.16)+(int(z*1.16)-p.shape[0])//2]]; P=cut(a,7); return vara(P,l) if l else P
# ---------- bonecos
def _corta(a,y): a=a.copy(); a[y:]=0; return a
def _trump(olhar,an=.5,pal=.30): s,c=S(620,800); c.translate(310,430); presid(c,.3,olhar,pal,an); return vara(cut(_corta(A(s),770)))
TRC,TRS,TRB=_trump((0,-.7),.1,.12),_trump((.7,0),.3,.26),_trump((0,.05),.8,.32)
MADP=dict(pele=(206,148,110),cab='curto',cabq=(36,28,34),barba='bigode',barbaq=(36,28,34),roupa=(70,84,120),larg=1.18)
def _mad(boca='reta',an=-.2,ol=(0,0)): s,c=S(620,800); c.translate(310,430); pessoa(c,.3,MADP,ol,boca,an,so_cima=True); return cut(_corta(A(s),760))
MAD0,MAD1=_mad('reta',-.4,(.5,0)),_mad('o',.2,(0,0)); MADV=vara(MAD1)
def _ofi(ol): s,c=S(700,860); c.translate(350,500); pessoa(c,.3,dict(pele=(196,140,104),cab='curto',cabq=(150,146,150),roupa=(112,124,74),larg=1.1),ol,'reta',.8,so_cima=True); c.translate(0,-292); c.scale(.86,.86); quepe(c,(112,124,74),(78,88,52),True); return vara(cut(_corta(A(s),830)))
OFI=[_ofi((-.6,0)),_ofi((.6,0))]
def _ilh(ol,b): s,c=S(900,520); c.translate(440,290); ilha(c,.3,0.,ol,b); return vara(cut(A(s)),380)
ILC,ILM=_ilh((-.2,-.6),'medo'),_ilh((0,0),'grita')
def _gente(P,k): s,c=S(520,760); c.translate(260,420); pessoa(c,.3+k,P,((0,.05),(.3,-.3),(-.3,-.2))[k%3],'reta',-.35,be=[(-126,80),(-176,200),(-150,300)],bd=[(126,80),(176,190),(118,190)],so_cima=True); vela(c,112,196,.62,.3,0.); return cut(_corta(A(s),740),7)
POV=[_gente(P,k) for k,P in enumerate((MULH,HOMV,MOCO,VOC,JOVE,MOCA,NET))]      # vela apagada; pavio em (112,112) do pescoco
def chama_(c,k): forma(c,[(-20,0),(-26,-34),((-6,7,0)[k],-104),(26,-34),(20,0),(0,10)],(255,146,40),0,.14); forma(c,[(-10,2),(-12,-24),((-3,4,0)[k],-66),(12,-24),(10,2)],(255,240,170),0,.14)
CHAM=[rec(chama_,80,140,40,118,k,b=0) for k in range(3)]
# ---------- coisas
def onda_(q,q2):
    s,c=S(1500,430); n=13; r=1500/n/2; c.new_path(); c.move_to(0,430); c.line_to(0,70); [c.arc(r+2*r*i,70,r,math.pi,2*math.pi) for i in range(n)]; c.line_to(1500,430); c.close_path(); cor(c,q); c.fill(); [(c.new_path(),c.arc(r+2*r*i,76,r*f,math.pi,2*math.pi),cor(c,q2),c.set_line_width(8),c.stroke()) for i in range(n) for f in(.66,.34)]; return cut(A(s),7)
OND=[onda_((58,140,196),(120,190,226)),onda_((38,108,174),(96,164,214)),onda_((24,78,144),(72,132,194))]
def _fl():
    s,c=S(700,560); P=[p for p in MP['United States of America'] if min(b for _,b in p)<26][0]; c.new_path(); [c.line_to((a+84)*.93*84+300,-(b-28)*84+270) for a,b in P]; c.close_path(); c.set_source(grad(0,0,0,540,(0,(246,206,120)),(1,(236,170,92)))); c.fill(); a=A(s); a[:22]=0; a[:,:16]=0; return cut(a,9,8)
FLO=_fl()
def _cu(): s,c=S(960,460); c.new_path(); [c.line_to(x+480,y+230) for x,y in zip(ILX,ILY)]; c.close_path(); c.set_source(grad(0,90,0,360,(0,(158,220,122)),(1,(88,170,98)))); c.fill(); [elip(c,480+x,230+y,r*1.5,r,(74,150,88),0) for x,y,r in((-250,-34,8),(-170,-44,10),(-96,-26,8),(10,-8,9),(70,10,7))]; return cut(A(s),9,8)
CUB=_cu()
def drone_(c,q=(120,130,150)): forma(c,[(-150,10),(-96,-6),(-20,-60),(26,-64),(52,-14),(120,-26),(138,-10),(132,12),(52,18),(30,70),(-14,66),(-92,22)],q,8,.05,lambda c:(cor(c,mc(q,INK,.24)),c.rectangle(-200,6,400,100),c.fill())); elip(c,-104,2,15,12,(226,54,66),6); elip(c,142,-4,9,44,(236,240,250,.75),5)
def missil_(c): forma(c,[(-34,150),(-34,-70),(0,-150),(34,-70),(34,150)],(238,240,246),8,.08,lambda c:(cor(c,(214,50,60)),c.rectangle(-60,-200,120,118),c.fill(),cor(c,(150,160,184)),c.rectangle(-60,96,120,22),c.fill())); [forma(c,[(s*34,84),(s*76,150),(s*34,146)],(214,50,60),8,.04) for s in(-1,1)]
DRO,MIS=rec(drone_,340,200,170,100),vara(rec(missil_,200,340,100,165),300)
def _foto(k):
    s,c=S(330,380); c.rectangle(8,8,314,364); cor(c,(252,250,244)); c.fill(); c.rectangle(30,30,270,250); c.set_source(rgrad(150,130,230,(0,(150,152,156)),(1,(70,72,80)))); c.fill(); c.save(); c.rectangle(30,30,270,250); c.clip(); c.translate(165,160)
    if k==0: c.scale(.72,.72); drone_(c,(98,100,108))
    elif k==1: forma(c,[(-84,-24),(50,-28),(108,0),(50,28),(-84,24)],(96,98,106),7,.14); [forma(c,[(-84,s*20),(-116,s*60),(-50,s*24)],(80,82,92),7,.03) for s in(-1,1)]; elip(c,-104,0,9,34,(150,152,160),6); [risco(c,[(-120,84+k*14),(110,84+k*14)],6,(60,62,70)) for k in(0,1)]
    else: [(c.save(),c.translate(x,y),c.scale(.42,.42),drone_(c,(104,106,114)),c.restore()) for x,y in((-46,-50),(40,40))]; risco(c,[(-140,92),(140,92)],10)
    c.restore(); a=A(s); r=np.random.default_rng(k); v=a[30:280,30:300]; v[...,:3]=np.clip(v[...,:3].astype(int)+r.normal(0,13,(250,270,1)),0,255).astype(np.uint8); l=letra('?',mont(900,62),(214,34,50)); h,w=l.shape[:2]; a[284:284+h,165-w//2:165-w//2+w]=poe_l(a[284:284+h,165-w//2:165-w//2+w],l); return cut(a,0)
FOT=[_foto(k) for k in range(3)]
def lupa_(c): risco(c,[(78,78),(190,190)],52); risco(c,[(78,78),(190,190)],32,(214,120,60)); c.new_path(); c.arc(0,0,104,0,7); cor(c,(190,226,255,.30)); c.fill(); c.new_path(); c.arc(0,0,104,0,7); cor(c,INK); c.set_line_width(38); c.stroke(); c.new_path(); c.arc(0,0,104,0,7); cor(c,(255,206,84)); c.set_line_width(20); c.stroke(); risco(c,[(-58,-30),(-30,-58)],12,(255,255,255,.9))
LUP=rec(lupa_,440,440,150,150,b=0)
def aviaozao(c):   # bico para a direita
    forma(c,[(-330,-20),(-392,-190),(-318,-196),(-206,-62)],(214,60,66),10,.05); forma(c,[(-350,20),(-250,-76),(220,-86),(330,-40),(356,10),(300,58),(-240,74)],(244,246,250),11,.14,lambda c:(cor(c,(70,110,180)),c.rectangle(-420,26,900,18),c.fill())); forma(c,[(-60,30),(70,30),(-70,190),(-150,190)],(176,190,216),10,.05); [elip(c,x,-28,17,20,(140,190,226),6) for x in(-190,-136,170,222)]; forma(c,[(276,-62),(326,-38),(338,-10),(276,-12)],(140,190,226),7,.06)
def _av(): s,c=S(860,470); c.translate(440,240); aviaozao(c); elip(c,20,-34,96,92,(140,190,226),11); a=A(s); m=MAD0[0]; m=cv2.resize(m,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA); h,w=m.shape[:2]; k=np.zeros((470,860),np.uint8); cv2.circle(k,(460,206),88,255,-1); y0,x0=206-int(h*.36),460-w//2; L=np.zeros_like(a); L[y0:y0+h,x0:x0+w]=m; L=cv2.multiply(L,cv2.merge([k]*4),scale=1/255.); return cut(poe_l(a,L))
AVI=_av()
def martelo_(c): risco(c,[(0,0),(0,300)],46); risco(c,[(0,0),(0,300)],28,(196,128,74)); ret(c,-120,-62,240,124,16,(168,98,58),10); [ret(c,x,-70,26,140,8,(255,206,96),8) for x in(-104,78)]
MART=rec(martelo_,300,420,150,80)
def _ny():
    s,c=S(700,760); 
    for x,w,h,q in((250,96,420,(120,132,176)),(340,84,560,(146,150,190)),(416,110,470,(104,118,168)),(520,80,620,(134,142,184)),(594,110,400,(112,124,172))): c.rectangle(x,760-h,w,h); cor(c,q); c.fill(); [(c.rectangle(x+14+a*24,760-h+22+b*34,12,17),cor(c,(255,226,140) if (a*3+b*5)%4 else (90,100,150)),c.fill()) for a in range(int((w-14)/24)) for b in range(int(h/34))]
    c.rectangle(376,150,10,60); cor(c,(146,150,190)); c.fill(); G=(120,190,170); forma(c,[(60,760),(80,600),(200,600),(220,760)],(200,180,150),0,.02); forma(c,[(92,604),(104,430),(120,360),(166,360),(182,440),(194,604)],G,0,.08); elip(c,143,330,24,30,G,0); [risco(c,[(143+math.cos(a)*24,322+math.sin(a)*24),(143+math.cos(a)*52,322+math.sin(a)*52)],8,G) for a in np.linspace(-2.7,-.44,6)]; tubo(c,[(170,390),(196,320),(206,240)],24,G,0); forma(c,[(190,240),(224,240),(216,206),(198,206)],(230,180,80),0,.02); forma(c,[(192,206),(207,160),(222,206)],(255,150,50),0,.1); return cut(A(s),9,6)
NYC=_ny()
def b_ven(c,x,y,w,h): [(c.rectangle(x,y+h*i/3,w,h/3+1),cor(c,q),c.fill()) for i,q in enumerate(((255,206,40),(30,60,150),(206,34,50)))]; [est5(c,x+w*(.26+.08*i),y+h*(.56-.10*math.sin(math.pi*i/6)),h*.045,BR) for i in range(7)]; cor(c,INK); c.set_line_width(8); c.rectangle(x,y,w,h); c.stroke()
def _ve(): s,c=S(560,560); forma(c,[(0,560),(20,380),(120,280),(230,360),(330,250),(450,380),(540,560)],(96,170,110),0,.14); forma(c,[(0,560),(60,460),(200,420),(360,470),(540,560)],(70,140,96),0,.14); risco(c,[(150,330),(150,60)],22); risco(c,[(150,330),(150,60)],11,(214,220,234)); b_ven(c,156,60,210,140); return cut(A(s),9,6)
VEN=_ve()
def dossie_(c): forma(c,[(-150,-190),(-40,-190),(-14,-160),(150,-160),(150,190),(-150,190)],(240,200,120),10,.02); ret(c,-116,-120,232,276,6,(252,250,244),7); [risco(c,[(-86,y),(86,y)],8,(170,170,184)) for y in(-10,30,70,110)]; esc_(c,'PROCESSO',0,-74,38,(206,34,50))
DOS=rec(dossie_,340,420,170,210)
def balx(q,tx,z=70): return cut(balao([tx],z,q,BR if q!=(255,255,255) else INK,-1),7)
BOL=[balx(q,tx,z) for q,tx,z in(((226,72,84),'EU ACHO...',52),((66,132,206),'SERÁ?',56),((60,164,110),'CONCORDO',50),((240,150,50),'DISCORDO',50),((140,96,190),'DEPENDE',52),((40,150,160),'OPA!',58))]
# rua de Havana, janelas a parte
CAS=((40,250,560,(244,170,96)),(292,300,700,(226,110,110)),(596,250,600,(96,176,170)),(850,230,500,(240,206,110))); JAN=[(x+w*(.27+.46*a),y0+96+b*150) for x,w,h,q in CAS for y0 in[OH-h] for a in(0,1) for b in range(int((h-250)/150)+1)]
def _hav():
    s,c=S(1120,OH)
    for x,w,h,q in CAS:
        y=OH-h; ret(c,x,y,w,h+20,4,q,9); ret(c,x-10,y-22,w+20,34,6,mc(q,BR,.5),8)
        for a in(0,1):
            X=x+w*(.27+.46*a); [ret(c,X-34,y+40+b*150,68,108,6,(60,46,66),8) or ret(c,X-46,y+150+b*150,92,14,3,mc(q,BR,.45),6) for b in range(int((h-250)/150)+1)]
        c.new_path(); X=x+w/2; c.move_to(X-44,OH+10); c.line_to(X-44,OH-92); c.arc(X,OH-92,44,math.pi,0); c.line_to(X+44,OH+10); c.close_path(); pinta(c,(74,50,66),9)
    return cut(A(s),8)
HAV=_hav()
def relogio_(c): elip(c,0,0,124,124,(255,251,240),12); [risco(c,[(math.cos(a)*98,math.sin(a)*98),(math.cos(a)*(84 if k%3 else 72),math.sin(a)*(84 if k%3 else 72))],8 if k%3 else 12) for k,a in enumerate(np.arange(12)*math.pi/6)]
REL=rec(relogio_,280,280,140,140)
def _bar(): s,c=S(OW+60,OH+80); [ret(c,x-17,-20,34,OH+60,8,grad(x-17,0,x+17,0,(0,(120,130,160)),(.4,(206,214,232)),(1,(84,92,122))),8) for x in range(70,OW+40,126)]; [ret(c,0,y,OW+60,40,8,(110,120,150),8) for y in(150,OH-140)]; return cut(A(s),0)
BARR=_bar()
def bomba_(c): forma(c,[(-70,-150),(70,-150),(104,-222),(46,-196),(0,-230),(-46,-196),(-104,-222)],(214,60,66),10,.03); forma(c,[(-58,-150),(58,-150),(112,-20),(92,110),(0,190),(-92,110),(-112,-20)],(64,70,96),11,.16,lambda c:(cor(c,(255,206,84)),c.rectangle(-200,-44,400,34),c.fill())); risco(c,[(-62,20),(-54,80)],14,(150,160,196))
def pomba_(c): forma(c,[(-210,-20),(-120,10),(-60,-20),(-70,60),(-150,110),(-250,90)],(236,240,248),9,.06); forma(c,[(-120,30),(-30,-50),(80,-84),(150,-130),(206,-118),(214,-80),(180,-50),(140,40),(20,104),(-90,90)],BR,10,.16); forma(c,[(-60,-10),(-150,-150),(-170,-250),(-60,-210),(40,-120),(70,-10),(10,40)],(244,247,252),9,.12); [risco(c,[(-120+k*44,-196+k*10),(-30+k*24,-30)],6,(196,206,226)) for k in range(3)]; elip(c,170,-94,9,9,INK,0); forma(c,[(210,-104),(256,-88),(212,-76)],(255,176,60),7,.02); risco(c,[(250,-88),(290,-60),(300,-20)],8,(60,140,80)); [elip(c,x,y,17,9,(90,180,100),4,g) for x,y,g in((276,-82,.5),(306,-48,1.),(284,-30,2.2))]
BOM,POM=rec(bomba_,260,460,130,245),rec(pomba_,620,420,275,275)
def _varal():
    s,c=S(980,190); P=[(10,14),(250,60),(490,76),(730,60),(970,14)]; risco(c,P,7,(250,244,226))
    for i in range(9): x=70+i*105; y=14+62*(1-((x-490)/480)**2); (b_cuba(c,x-38,y,76,56,i,5) if i%2==0 else forma(c,[(x-36,y),(x+36,y),(x,y+74)],((255,206,84),(226,72,84),(66,132,206),(255,255,255))[i//2%4],6,.0))
    return cut(A(s),6)
VAR=_varal()
if __name__=='__main__':
    im=BASE.copy(); im[OY:OY+OH,OX:OX+OW]=cortina(np.zeros((H,W,3),np.uint8),1.)[OY:OY+OH,OX:OX+OW]; v=im[OY:OY+150,OX:OX+OW]; v[:]=poe(v,BANDO); im=gruda(im,cartao((3,4,5,6)),540,CARY); im=boneco(im,TRC,330,1800,.62,0); im=boneco(im,ILC,740,1720,.62,0)
    M=[im]; f=lambda:np.full((H,W,3),(150,120,60),np.uint8); im=f(); [gruda(im,P,x,y,e) for P,x,y,e in((FLO,250,220,.7),(CUB,700,250,.8),(DRO,160,520,1.),(MIS,380,620,.7),(FOT[0],620,560,1),(FOT[1],900,560,1),(FOT[2],300,900,1),(LUP,640,900,1),(AVI,540,1250,1),(MART,180,1550,.9),(DOS,460,1600,.9),(BOL[0],760,1560,1),(BOL[2],860,1720,1),(BOL[4],500,1830,.9))]; M.append(im); im=f(); [gruda(im,P,x,y,e) for P,x,y,e in((NYC,760,330,.8),(VEN,250,330,.8),(HAV,540,900,.8),(REL,150,1000,1),(BOM,200,1450,1),(POM,620,1420,1),(VAR,540,1700,1),(OND[0],540,1800,.7))]; M.append(im); im=f(); [gruda(im,P,150+(i%4)*260,360+(i//4)*520,.6) for i,P in enumerate(POV+[OFI[0],MADV,TRB,placa(['O MOTIVO'])])]; [gruda(im,P,200+i*200,1700,1) for i,P in enumerate(CHAM)]; M.append(im); cv2.imwrite(sys.argv[1],np.hstack([cv2.resize(m,(486,864),interpolation=cv2.INTER_AREA) for m in M]),[1,88])
