# pecas do short do laco: Cuba com pernas, Trump correndo, corda, festa, barco, tesoura
import os,sys,json; _A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_A,os.path.dirname(_A)+'/2026-12-28_SC']
from gabinete import *
AQ=os.path.dirname(os.path.abspath(__file__)); from scipy.ndimage import gaussian_filter1d
# ---------- corda
def corda_(c,P,l=17,k=.17,q=(214,164,98)):
    for w,z in((l+17,INK),(l,q)): suave(c,P,False,k); cor(c,z); c.set_line_width(w); c.stroke()
    c.save(); c.set_dash([l*.9,l*1.0]); c.set_line_cap(cairo.LINE_CAP_BUTT); suave(c,P,False,k); cor(c,(250,216,158)); c.set_line_width(l*.42); c.stroke(); c.restore()
def elipse_pts(x,y,rx,ry,g=0.,n=26,a0=0.): return [(x+math.cos(a+a0)*rx*math.cos(g)-math.sin(a+a0)*ry*math.sin(g),y+math.cos(a+a0)*rx*math.sin(g)+math.sin(a+a0)*ry*math.cos(g)) for a in np.linspace(0,math.tau,n)]
# ---------- a ilha
_P=np.array(json.load(open(os.path.dirname(AQ)+'/2026-12-28_SC/mapa_caribe.json'))['Cuba'][0]); _x=(_P[:,0]+79.54)*.93; _y=-(_P[:,1]-21.5)*1.0
_d=np.r_[0,np.cumsum(np.hypot(np.diff(_x),np.diff(_y)))]; _u=np.linspace(0,_d[-1],420,endpoint=False); _x,_y=np.interp(_u,_d,_x),np.interp(_u,_d,_y); _x,_y=gaussian_filter1d(_x,2.2,mode='wrap'),gaussian_filter1d(_y,2.2,mode='wrap')
_g=-.235; ILX,ILY=(_x*math.cos(_g)-_y*math.sin(_g))*62,(_x*math.sin(_g)+_y*math.cos(_g))*62*1.18; ILX-=(ILX.max()+ILX.min())/2; ILY-=(ILY.max()+ILY.min())/2; LARG=ILX.max()-ILX.min()
def yb(x,t,m): return m*(15*math.sin(x*.013-t*13)*(.25+.75*(LARG/2-x)/LARG)-7*abs(math.sin(t*13)))
def bola(c,x,y,g,r=78): c.save(); c.translate(x,y); c.rotate(g); elip(c,0,0,r,r,(46,46,66),12); elip(c,-r*.34,-r*.40,r*.24,r*.16,(150,156,190),0,-.6); c.restore(); esc_(c,'DITADURA',x,y+4,r*.36,BR)
def elos(c,P,e=1.):
    for i,(a,b) in enumerate(zip(P,P[1:])): x,y,g=(a[0]+b[0])/2,(a[1]+b[1])/2,math.atan2(b[1]-a[1],b[0]-a[0]); c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e if i%2==0 else e*.55); c.new_path(); c.save(); c.scale(23,14); c.arc(0,0,1,0,7); c.restore(); cor(c,INK); c.set_line_width(17); c.stroke_preserve(); cor(c,(190,196,214)); c.set_line_width(8); c.stroke(); c.restore()
def ilha(c,t,m=1.,olhar=(-.6,.1),boca='medo',suor=0.,festa=0.,estica=0.,feliz=False,band=True,pes=None):   # origem no meio do corpo; olha para a direita, corre para a direita
    c.save(); c.scale(1+estica,1-estica*.8); w=13.
    def perna_(x,f,s):   # f=fase
        y0=yb(x,t,m)+36; 
        if festa: X,Y=x+16*math.sin(t*9+f),150-44*abs(math.sin(t*9+f))
        elif m>0: X,Y=x+88*math.cos(t*w+f),150-78*max(0,math.sin(t*w+f))
        else: X,Y=x+30,150
        kx,ky=(x+X)/2+26,(y0+Y)/2; tubo(c,[(x,y0),(kx,ky),(X,Y)],24,(120,190,104) if s else (92,158,84),8); forma(c,[(X-24,Y-18),(X+14,Y-20),(X+48,Y+4),(X+46,Y+22),(X-26,Y+22)],(226,54,66) if s else (180,34,52),8,.14); risco(c,[(X-24,Y+20),(X+44,Y+20)],9,BR); return X,Y
    a1=perna_(-150,math.pi*.5,0); perna_(132,math.pi*1.5,0)
    if band: yy=yb(-232,t,m); mastro(c,-232,-18+yy,170,b_cuba,150,94,t*1.6,8)
    # palmeira
    yy=yb(-52,t,m)-30; tubo(c,[(-52,yy+26),(-58+6*math.sin(t*9),yy-52),(-70+14*math.sin(t*9),yy-116)],20,(170,112,72),8); X,Y=-70+14*math.sin(t*9),yy-116; [forma(c,[(X,Y),(X+math.cos(a)*48,Y+math.sin(a)*34-14),(X+math.cos(a)*96,Y+math.sin(a)*56+16+6*math.sin(t*13+a)),(X+math.cos(a)*42,Y+math.sin(a)*32+6)],(52,150,92),7,.13) for a in(-2.8,-2.1,-1.25,-.5,.2,3.4)]
    Q=[(x,y+yb(x,t,m)) for x,y in zip(ILX,ILY)]; pt=lambda:(c.new_path(),[c.line_to(*q) for q in Q],c.close_path())
    for l,q in((74,INK),(52,(250,222,160))): pt(); cor(c,q); c.set_line_width(l); c.stroke_preserve(); c.fill()
    pt(); c.set_source(grad(0,-120,0,120,(0,(150,214,116)),(1,(86,168,96)))); c.set_line_width(16); c.stroke_preserve(); c.fill()
    [elip(c,x,yb(x,t,m)+y,r*1.5,r,(74,150,88),0) for x,y,r in((-250,-34,8),(-170,-44,10),(-96,-26,8),(10,-8,9),(70,10,7))]
    b1=perna_(-92,math.pi*1.5,1); perna_(206,math.pi*.5,1)
    # rosto na ponta leste
    fx,fy=206,yb(206,t,m)-8; c.save(); c.translate(fx,fy); c.rotate(-.04+.05*math.sin(t*13)*m)
    for s in(-1,1): olho(c,s*38+4,-62,36,42,*olhar,13); an=1 if boca in('brava',) else -1; risco(c,[(s*72+4,-116+(4 if feliz else 0)),(s*40+4,-124-(8 if feliz else 0)),(s*12+4,-(128 if not feliz else 114)-(0 if feliz else 8))],12,(60,110,60))
    if boca=='grita': forma(c,[(-30,-8),(6,-14),(44,-8),(36,34),(6,42),(-22,34)],(120,20,48),8,.14,lambda c:(cor(c,(244,96,110)),c.new_path(),c.arc(6,46,24,0,7),c.fill()))
    elif boca=='medo': forma(c,[(-34,0),(-12,-8),(10,0),(32,-8),(46,2),(38,22),(14,16),(-8,24),(-30,18)],BR,7)
    elif boca=='ri': forma(c,[(-34,-8),(6,2),(48,-8),(32,28),(6,34),(-20,28)],BR,8,.15); [elip(c,x,-14,15,10,(255,140,130,.6),0) for x in(-52,66)]
    if suor>0: [elip(c,x-60*u,-90-10*k-20*u,8*suor,13*suor,(150,226,255),5,.9) for k,x in enumerate((-60,-40,-78)) for u in[(t*2.1+k*.33)%1]]
    c.restore()
    # bracos
    for s,x in((0,120),(1,262)):
        y=yb(x,t,m)+6; H=(x+(38 if s else -10)+18*math.sin(t*15+s*2),y-(120+24*math.sin(t*15+s*2))) if (festa or boca=='grita') else (x+46*math.cos(t*w+s*math.pi),y+34+24*math.sin(t*w+s*math.pi)); tubo(c,[(x,y),((x+H[0])/2+(16 if s else -16),(y+H[1])/2),H],20,(120,190,104),8); elip(c,*H,17,16,(120,190,104),8)
    c.restore(); return a1
# ---------- o presidente correndo
def corredor(c,t,m=1.,braco='gira',puxa=0.,olhar=(.75,.25)):   # origem no pescoco; escala fora
    w=11.; lean=.11*m-.20*puxa; c.save(); c.rotate(lean)
    for s in(-1,1):
        f=t*w+(0 if s>0 else math.pi); hx=s*84; X,Y=(hx+190*math.cos(f),966-170*max(0,math.sin(f))) if m>0 else (hx+s*96+60,966); kx,ky=(hx+X)/2+70*m+20,(600+Y)/2-20; tubo(c,[(hx,560),(kx,ky),(X,Y)],124,TERNO if s>0 else TERNO2,13); forma(c,[(X-64,Y-30),(X+36,Y-34),(X+128,Y+24),(X+124,Y+58),(X-66,Y+58)],(34,26,36),12,.12)
    # braco de tras
    f=t*w; tubo(c,[(-196,120),(-330,250),(-226+70*math.cos(f)*m,360-40*math.sin(f)*m)],104,TERNO,13); mao_punho(c,-206+70*math.cos(f)*m,372-40*math.sin(f)*m,52,PELE,12)
    presid(c,t,olhar,.26,1.,0.,grav=False)
    G=[(0,46),(-70,64+10*math.sin(t*14)),(-190,40+34*math.sin(t*14-1)),(-330,56+58*math.sin(t*14-2))] if m>0 else [(0,46),(6,160),(0,300),(4,390)]; tubo(c,G,56,(206,30,46),11); forma(c,[(-36,18),(36,18),(24,74),(-24,74)],(222,44,58),9,.10)
    if braco=='gira': E,Hm=(330,-20),(268,-330)
    elif braco=='joga': E,Hm=(380,60),(560,-60)
    else: E,Hm=(330,220),(360,60)
    tubo(c,[(200,120),E,Hm],104,TERNO,13); u=(Hm[0]-E[0],Hm[1]-E[1]); n=math.hypot(*u); u=(u[0]/n,u[1]/n); tubo(c,[(Hm[0]-u[0]*46,Hm[1]-u[1]*46),(Hm[0]-u[0]*14,Hm[1]-u[1]*14)],92,BR,11); mao_punho(c,Hm[0]+u[0]*34,Hm[1]+u[1]*34,56,PELE,12); c.restore()
    hx,hy=Hm[0]+u[0]*34,Hm[1]+u[1]*34; return hx*math.cos(lean)-hy*math.sin(lean),hx*math.sin(lean)+hy*math.cos(lean)
# ---------- por do sol
def _poente():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,380,0,1330,(0,(70,40,120)),(.34,(206,62,130)),(.68,(255,132,92)),(1,(255,214,120)))); c.fill(); c.set_source(rgrad(620,1180,760,(0,(255,240,180,.75)),(1,(255,200,120,0)))); c.paint(); elip(c,620,1130,268,268,(255,238,170),0)
    c.save(); c.new_path(); c.arc(620,1130,268,0,7); c.clip()
    for k in range(6): y=1080+k*42; c.rectangle(330,y,600,6+k*4.4); cor(c,(255,158,100)); c.fill()
    c.restore()
    return A(s)[...,:3].copy()
POENTE=_poente()
def _nuvens():
    s,c=S(2160,1920); r=np.random.default_rng(5)
    for k in range(9): x,y=k*240+r.uniform(-40,40),r.uniform(520,900); e=r.uniform(.7,1.5); [elip(c,x+dx*e,y+dy*e,rx*e,ry*e,((255,170,170),(255,196,170),(236,120,160))[k%3]+(.85,),0) for dx,dy,rx,ry in((0,0,90,22),(60,-14,70,24),(130,4,80,18))]
    return A(s)
def _ilhotas():
    s,c=S(2160,1920)
    for x0,e in((160,1.),(760,.7),(1300,1.15),(1860,.8)):
        forma(c,[(x0-150*e,1340),(x0-90*e,1306-20*e),(x0+20*e,1290-24*e),(x0+110*e,1310-14*e),(x0+170*e,1340)],(96,40,96),0,.16)
        for dx,h,s_ in((-30,150,1),(40,200,-1)): X=x0+dx*e; tubo(c,[(X,1310),(X+s_*12*e,1310-h*.5*e),(X+s_*4*e,1310-h*e)],9*e,(96,40,96),0); [forma(c,[(X+s_*4*e,1310-h*e),(X+math.cos(a)*42*e,1310-h*e+math.sin(a)*30*e-10*e),(X+math.cos(a)*84*e,1310-h*e+math.sin(a)*50*e+14*e),(X+math.cos(a)*38*e,1310-h*e+math.sin(a)*28*e+5*e)],(96,40,96),0,.13) for a in(-2.8,-2.1,-1.2,-.5,.2,3.4)]
    return A(s)
NUV,ILHO=_nuvens(),_ilhotas()
def rola(l,dx,dy=0): dx=int(dx)%l.shape[1]; return np.roll(l,-dx,1)[:,:W] if dy==0 else np.roll(l,-dx,1)[:,:W]
def mar_(c,t,d,y0=1330):   # faixas de agua com brilho
    for j,(y,q) in enumerate(((y0,(216,84,120)),(y0+90,(160,56,124)),(y0+210,(104,44,116)),(y0+380,(62,34,98)))):
        X=np.linspace(-40,1120,22); c.new_path(); [c.line_to(x,y+(9+4*j)*math.sin((x+d*(.45+.22*j))*.011*(1.25-.13*j)+j*1.7+t*2)) for x in X]; c.line_to(1120,1960); c.line_to(-40,1960); c.close_path(); cor(c,q); c.fill()
        r=np.random.default_rng(j+3); [risco(c,[(x,yy),(x+(46+22*j),yy)],4.5+j,(255,206,150,.62-.10*j)) for i in range(11) for x,yy in[(((r.uniform(0,1300)-d*(.45+.22*j))%1300)-110,y+26+r.uniform(0,64+26*j))]]
def pingos(c,x,y,t,n=9,e=1.,sem=0): r=np.random.default_rng(sem); [elip(c,x-(u*150+r.uniform(0,60))*e,y-(r.uniform(60,170)*u*(1-u)*3.2)*e,(11-7*u)*e,(12-7*u)*e,(255,236,226,1-.6*u),0) for i in range(n) for u in[(t*2.6+r.uniform(0,1))%1]]
def tesoura(c,ab,e=1.):   # origem no parafuso, lamina para cima
    c.save(); c.scale(e,e)
    for s in(-1,1): c.save(); c.rotate(s*ab); forma(c,[(-s*4,20),(s*26,0),(s*20,-250),(-s*10,-300)],(214,222,238),10,.05); c.rotate(-s*.04); risco(c,[(0,10),(-s*30,90)],42); risco(c,[(0,10),(-s*30,90)],24,(226,54,66)); elip(c,-s*52,168,58,78,(226,54,66),11,s*.2); elip(c,-s*52,168,30,48,(255,226,190),9,s*.2); c.restore()
    elip(c,0,0,17,17,OURO,8); c.restore()
