# desenho vetorial do short da manga: formas suaves com contorno grosso, luz por mapa e brilho de borda
import os,sys,math
os.environ['FMT']='v'; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path[:0]=[REPO+'/fila/2026-12-30_LD/anim',REPO+'/testes/estilo_estampa',REPO+'/kit']
import cairo,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from base import pipo
W,H=(1920,1080) if os.environ.get('L16') else (1080,1920); INK=(20,15,38); EL=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a)))); mix=lambda a,b,u:a+(b-a)*u; mc=lambda a,b,u:tuple(mix(p,q,u) for p,q in zip(a,b))
def mola(t,a,f=16,k=7): d=t-a; return 0 if d<0 else 1-math.exp(-k*d)*math.cos(f*d)
class Ctx(cairo.Context):      # escala zero (objeto que ainda nao abriu) derrubava o render: vira quase zero
    def scale(s,x,y): super().scale(x if abs(x)>1e-4 else 1e-4,y if abs(y)>1e-4 else 1e-4)
def S(w=W,h=H): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=Ctx(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s,c
def A(s): s.flush(); return np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data(),0,(s.get_stride(),4,1)).copy()   # BGRA ja multiplicado
def cor(c,q,a=1.): c.set_source_rgba(q[0]/255,q[1]/255,q[2]/255,q[3] if len(q)>3 else a)
def suave(c,P,fecha=True,k=.17):
    n=len(P); g=(lambda i:P[i%n]) if fecha else (lambda i:P[min(n-1,max(0,i))]); c.new_path(); c.move_to(*P[0])
    for i in range(n if fecha else n-1): a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,*d)
    if fecha: c.close_path()
def pinta(c,q,b=9,tinta=INK):
    if q is not None: cor(c,q) if isinstance(q,tuple) else c.set_source(q); c.fill_preserve() if b else c.fill()
    if b: cor(c,tinta); c.set_line_width(b); c.stroke()
    c.new_path()
def forma(c,P,q,b=9,k=.17,dentro=None):
    if b: suave(c,P,True,k); cor(c,INK); c.set_line_width(b*2); c.stroke()
    suave(c,P,True,k); (cor(c,q) if isinstance(q,tuple) else c.set_source(q)); c.fill()
    if dentro: c.save(); suave(c,P,True,k); c.clip(); dentro(c); c.restore()
def elip(c,x,y,rx,ry,q,b=9,ang=0,a0=0,a1=2*math.pi): c.save(); c.translate(x,y); c.rotate(ang); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,a0,a1); c.restore(); pinta(c,q,b)
def tubo(c,P,l,q,b=9,k=.17):
    for w,z in((l+2*b,INK),(l,q)): suave(c,P,False,k); cor(c,z); c.set_line_width(w); c.stroke()
def risco(c,P,l,q=INK,k=.17): suave(c,P,False,k); cor(c,q); c.set_line_width(l); c.stroke()
def ret(c,x,y,w,h,r,q,b=9): c.new_path(); [c.arc(X,Y,r,a,a+math.pi/2) for X,Y,a in((x+w-r,y+r,-math.pi/2),(x+w-r,y+h-r,0),(x+r,y+h-r,math.pi/2),(x+r,y+r,math.pi))]; c.close_path(); pinta(c,q,b)
def grad(x0,y0,x1,y1,*st): g=cairo.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(p,q[0]/255,q[1]/255,q[2]/255,q[3] if len(q)>3 else 1) for p,q in st]; return g
def rgrad(x,y,r,*st,r0=0): g=cairo.RadialGradient(x,y,r0,x,y,r); [g.add_color_stop_rgba(p,q[0]/255,q[1]/255,q[2]/255,q[3] if len(q)>3 else 1) for p,q in st]; return g
def poe(im,l,M=None):   # im RGB->BGR uint8; l BGRA multiplicado
    if M is not None: l=cv2.warpAffine(l,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.cvtColor(255-l[...,3],cv2.COLOR_GRAY2BGR); return cv2.add(cv2.multiply(im,a,scale=1/255.),l[...,:3])
def cam(cx=540,cy=960,z=1.,rot=0.,dx=0,dy=0): M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[0,2]+=dx+540-cx; M[1,2]+=dy+960-cy; return M
def ilumina(l,mapa,rim=None,lado=(12,3),esp=10,forca=1.):   # mapa multiplica a cor; rim = brilho por dentro do contorno
    q=l.copy(); q[...,:3]=cv2.multiply(l[...,:3],mapa,scale=1/255.)
    if rim:
        a=cv2.resize(l[...,3],(W//2,H//2)); a=cv2.erode(a,EL(esp//2)); r=cv2.subtract(a,cv2.warpAffine(a,np.float32([[1,0,lado[0]/2],[0,1,lado[1]/2]]),(W//2,H//2))); r=cv2.resize(cv2.GaussianBlur(r,(3,3),0),(W,H)); q[...,:3]=cv2.add(q[...,:3],cv2.merge([cv2.multiply(r,int(v),scale=forca/255.) for v in rim[::-1]]))
    return q
# ---------- pecas
def flor(c,x,y,r,q,m): 
    for k in range(5): a=k*1.2566+x; c.arc(x+math.cos(a)*r*.75,y+math.sin(a)*r*.75,r*.55,0,7); cor(c,q); c.fill()
    c.arc(x,y,r*.42,0,7); cor(c,m); c.fill()
def chinelo(c,x,y,e,ang,amassa=0.):
    c.save(); c.translate(x,y); c.rotate(math.radians(ang)); c.scale(e,e*(1-amassa)); P=[(-44,-152),(4,-176),(52,-146),(58,-62),(42,26),(47,112),(2,160),(-44,112),(-40,26),(-56,-62)]
    forma(c,[(a+9,b+13) for a,b in P],(150,22,44),10); forma(c,P,(238,58,66),10,dentro=lambda c:(cor(c,(255,122,110)),[ (c.new_path(),c.arc(-24+16*(k%4),-120+k//4*22,3.6,0,7),c.fill()) for k in range(48)]))
    for s in(-1,1): tubo(c,[(2,-92),(s*30,-50),(s*50,8)],20,(255,208,64),7)
    elip(c,2,-94,12,12,(255,232,140),6); c.restore()
def copo(c,x,y,ang,nivel=.72,e=1.,mao=None,canudo=0):   # (x,y) = meio da boca do copo; ang>0 = fundo vai para a esquerda
    c.save(); c.translate(x,y); c.rotate(math.radians(ang)); c.scale(e,e); G=[(-60,0),(60,0),(47,196),(-47,196)]
    if mao: elip(c,-52,112,46,58,mao,9)
    pt=lambda:(c.new_path(),[c.line_to(*q) for q in G],c.close_path()); pt(); cor(c,INK); c.set_line_width(18); c.stroke(); pt(); cor(c,(214,240,250),.62); c.fill(); c.save(); pt(); c.clip(); c.translate(0,196*(1-nivel)); c.rotate(-math.radians(ang)); cor(c,(255,184,58)); c.rectangle(-400,0,800,700); c.fill(); cor(c,(255,236,186)); c.rectangle(-400,-3,800,17); c.fill()
    for k in range(5): c.new_path(); c.arc(-60+k*30,52+(k*37)%60,22,.4,3.6); cor(c,(255,226,150)); c.set_line_width(9); c.stroke()
    c.restore(); risco(c,[(-42,18),(-34,150)],9,(255,255,255,.75)); risco(c,[(-60,0),(60,0)],8,(240,252,255))
    if mao:
        for k in range(4): tubo(c,[(-54,64+k*32),(-10,58+k*32),(20,64+k*32)],24,mao,7)
        tubo(c,[(-66,70),(-60,30),(-34,20)],25,mao,7)
    c.restore()
def olho(c,x,y,rx,ry,lx,ly,pr,pisca=0,b=8,iris=None):
    if pisca>.9: risco(c,[(x-rx,y),(x,y+ry*.25),(x+rx,y)],b*1.4); return
    elip(c,x,y,rx,ry*(1-pisca*.9),(255,255,255),b); px,py=x+lx*(rx-pr-6),y+ly*(ry-pr-6)
    if iris: elip(c,px,py,pr*1.7,pr*1.7,iris,5)
    elip(c,px,py,pr,pr,INK,0); elip(c,px-pr*.35,py-pr*.4,pr*.33,pr*.33,(255,255,255),0)
def bobe(c,x,y,a,e=1.):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(e,e); ret(c,-37,-25,74,50,18,(255,116,164),8); [risco(c,[(u,-19),(u,19)],5,(214,66,122)) for u in(-20,-4,12)]; elip(c,30,0,8,18,(255,188,212),5); c.restore()
def oculos(c,y,dx,r,brilho,t,lx=0.,ly=0.,pr=13):
    for s in(-1,1):
        x=s*dx
        if brilho<1: olho(c,x,y,r-6,r-6,lx,ly,pr,b=0)
        if brilho>0: elip(c,x,y,r-4,r-4,(255,252,232,brilho),0); c.save(); c.new_path(); c.arc(x,y,r-6,0,7); c.clip(); risco(c,[(x-r+10,y+14),(x+8,y-r)],11,(255,214,120,brilho)); risco(c,[(x-r+26,y+30),(x+30,y-r+6)],6,(255,214,120,brilho)); c.restore()
        elip(c,x,y,r+3,r+3,None,19); elip(c,x,y,r+3,r+3,None,9,0); cor(c,(255,204,78)); c.new_path(); c.arc(x,y,r+3,0,7); c.set_line_width(8); c.stroke()
    for w,q in((18,INK),(8,(255,204,78))): risco(c,[(-dx+r+3,y-6),(0,y-16),(dx-r-3,y-6)],w,q)
def mao_punho(c,x,y,r,q,b=9): elip(c,x,y,r,r*.94,q,b); [risco(c,[(x-r*.55+k*r*.5,y-r*.5),(x-r*.5+k*r*.5,y+r*.1)],b*.7) for k in range(3)]
PV,PN=(222,168,132),(190,120,80)   # pele da vo e do neto
FL=[(int(a),int(b),k) for k,(a,b) in enumerate(np.random.default_rng(5).uniform((-200,20),(200,620),(30,2)))]
def vo(c,t,pose='chinelo',arma=0.,brilho=1.,boca='serra',olhar=(0,0),copo_ang=40,nivel=.72,treme=0.,chin=True,pisca=0):
    """pose 'chinelo': braco erguido (arma 0..1 leva para tras); 'copo': copo na boca"""
    R=(132,74,172); sb=math.sin(t*2.1)*3
    if pose=='chinelo': o,m=(214-arma*10,-30+arma*16),(158+arma*70+treme,-232-arma*8+treme*.6)
    B=[(-58,-8),(58,-8),(126,34),(168,180),(192,420),(212,660),(-212,660),(-192,420),(-168,180),(-126,34)]
    if pose=='chinelo': tubo(c,[(-112,72),(-232,206),(-150,322)],64,R); tubo(c,[(-226,214),(-150,322)],46,PV); mao_punho(c,-142,322,38,PV)
    forma(c,B,R,10,.12,lambda c:(cor(c,(92,46,132)),c.rectangle(88,0,200,700),c.fill(),[flor(c,a,b,15,((255,176,206),(255,226,130),(188,232,220))[k%3],(255,246,220) if k%3 else (255,206,90)) for a,b,k in FL],risco(c,[(0,0),(4,660)],7,(74,34,110)),[elip(c,2,90+k*110,9,9,(255,226,150),5) for k in range(6)]))
    forma(c,[(-70,-6),(0,34),(70,-6),(54,40),(0,66),(-54,40)],(246,238,250),8)
    c.save(); c.translate(0,sb*.5); c.rotate(math.sin(t*1.7)*.012)
    for x,y,r in((0,-318,62),(-112,-196,58),(112,-196,58),(-86,-258,62),(86,-258,62),(0,-282,74)): elip(c,x,y,r,r,INK,18)
    for x,y,r in((0,-318,62),(-112,-196,58),(112,-196,58),(-86,-258,62),(86,-258,62),(0,-282,74)): elip(c,x,y,r,r,(214,208,230),0)
    for s in(-1,1): elip(c,s*124,-128,25,34,PV,9); elip(c,s*130,-84,12,12,(255,252,240),6)
    forma(c,[(-122,-190),(-70,-244),(0,-256),(70,-244),(122,-190),(126,-110),(88,-24),(0,8),(-88,-24),(-126,-110)],PV,10,.17,lambda c:(cor(c,(196,132,108)),c.new_path(),c.arc(120,-100,92,0,7),c.fill(),cor(c,(240,128,120),.55),c.new_path(),c.arc(-82,-72,28,0,7),c.fill(),c.new_path(),c.arc(82,-72,28,0,7),c.fill()))
    risco(c,[(-122,-200),(-80,-236),(-20,-228),(0,-250),(30,-228),(84,-236),(122,-200)],16,(214,208,230))
    for k in range(5): a=math.radians(-162+k*36); bobe(c,math.cos(a)*138,-178+math.sin(a)*132,a+math.pi/2)
    for s in(-1,1): risco(c,[(s*112,-62),(s*100,-44)],5); risco(c,[(s*58,-52),(s*70,-30),(s*62,-8)],6)
    oculos(c,-142,52,45,brilho,t,*olhar); an=0 if pose=='copo' else 1
    for s in(-1,1): risco(c,[(s*112,-214-an*14+(1-an)*-14),(s*64,-222+an*8-(1-an)*20),(s*20,-196+an*10-(1-an)*42)],19,(170,162,192))
    risco(c,[(-10,-104),(4,-88),(16,-100)],8)
    if boca=='serra': ret(c,-46,-62,92,40,16,(255,255,255),8); [risco(c,[(u,-56),(u,-28)],5) for u in(-24,0,24)]; risco(c,[(-40,-42),(40,-42)],5)
    elif boca=='grita': forma(c,[(-50,-66),(0,-72),(50,-66),(42,-14),(0,0),(-42,-14)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-60,-80,120,26),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,8,32,0,7),c.fill()))
    elif boca=='meia': forma(c,[(-34,-54),(0,-58),(34,-54),(26,-26),(-26,-26)],(120,20,48),8)
    c.restore()
    if pose=='chinelo':
        tubo(c,[(108,72),(178,44),o],64,R)
        if chin: chinelo(c,m[0]+2,m[1]-78,.98,6+arma*34+treme)
        tubo(c,[o,m],46,PV); mao_punho(c,*m,40,PV)
    else: tubo(c,[(-112,72),(-214,214),(-176,96)],64,R); tubo(c,[(-206,190),(-150,64)],46,PV); copo(c,-14,-26,copo_ang,nivel,.98,PV)
CB=[(-152,-318,58),(-104,-388,64),(-34,-420,70),(46,-420,70),(112,-384,64),(158,-316,56),(-172,-262,38),(176,-258,38),(-62,-362,60),(20,-376,62),(84,-354,56)]
def neto(c,t,pose='copo',arma=0.,olhar=(0,0),pr=17,copo_ang=38,nivel=.72,boca='copo',suor=0.,fantasia=False,treme=0.,chin=True,encolhe=0.,pisca=0):
    R=(240,92,78)
    if pose=='chinelo': o,m=(232-arma*10,-44+arma*16),(186+arma*70+treme,-268-arma*8+treme*.6); tubo(c,[(-140,82),(-252,214),(-164,336)],72,R); tubo(c,[(-246,222),(-164,336)],54,PN); mao_punho(c,-156,336,44,PN)
    forma(c,[(-78,2),(78,2),(166,44),(210,190),(222,440),(232,700),(-232,700),(-222,440),(-210,190),(-166,44)],R,10,.12,lambda c:(cor(c,(176,44,58)),c.rectangle(112,0,200,800),c.fill(),cor(c,(255,244,226)),c.rectangle(-300,206,600,34),c.fill(),c.rectangle(-300,262,600,14),c.fill()))
    tubo(c,[(0,24),(0,-54)],88,PN,10); risco(c,[(-76,6),(0,44),(76,6)],20,INK); risco(c,[(-74,5),(0,40),(74,5)],8,(255,244,226)); c.save(); c.translate(0,encolhe*26); c.rotate(math.sin(t*1.9+1)*.01)
    for s in(-1,1): elip(c,s*170,-212,30,42,PN,10)
    for x,y,r in CB: elip(c,x,y,r,r,INK,20)
    forma(c,[(-152,-322),(-80,-384),(0,-396),(80,-384),(152,-322),(170,-214),(124,-92),(0,-42),(-124,-92),(-170,-214)],PN,10,.17,lambda c:(cor(c,(152,86,62)),c.new_path(),c.arc(172,-150,116,0,7),c.fill(),cor(c,(232,96,84),.45),c.new_path(),c.arc(-104,-140,32,0,7),c.fill(),c.new_path(),c.arc(104,-140,32,0,7),c.fill()))
    for x,y,r in CB: elip(c,x,y,r,r,(48,30,52),0)
    for x,y,r in CB[:6]: c.new_path(); c.arc(x-4,y-4,r*.55,3.6,5.2); cor(c,(96,66,104)); c.set_line_width(9); c.stroke()
    if fantasia: oculos(c,-226,68,60,1.,t); [bobe(c,x,y,a,1.15) for x,y,a in((-120,-404,-.7),(0,-466,0),(122,-400,.7))]
    else:
        for s in(-1,1): olho(c,s*68,-232,56,66,*olhar,pr,pisca)
    an=pose=='chinelo'
    for s in(-1,1): risco(c,[(s*126,-318-(8 if an else -10)),(s*78,-330+(8 if an else -12)),(s*28,-306+(18 if an else -44))],20,(48,30,52))
    risco(c,[(-4,-182),(14,-160),(-4,-152)],8)
    if boca=='medo': forma(c,[(-54,-108),(-20,-118),(20,-110),(54,-118),(48,-82),(16,-88),(-18,-78),(-50,-84)],(255,255,255),8); risco(c,[(-50,-97),(-18,-101),(18,-97),(50,-101)],5)
    elif boca=='grita': forma(c,[(-56,-124),(0,-130),(56,-124),(46,-68),(0,-54),(-46,-68)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-60,-140,120,30),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,-48,34,0,7),c.fill()))
    elif boca=='serra': ret(c,-50,-118,100,42,16,(255,255,255),8); [risco(c,[(u,-112),(u,-82)],5) for u in(-26,0,26)]; risco(c,[(-44,-97),(44,-97)],5)
    if suor>0:
        for x,y,a in((-196,-330,0),(204,-344,.4),(-214,-250,.7)): u=(t*.9+a)%1; elip(c,x+(-14 if x<0 else 14)*u,y+60*u,11*suor,17*suor,(150,226,255),6)
    c.restore()
    if pose=='copo': tubo(c,[(-150,86),(-262,250),(-206,150)],72,R); tubo(c,[(-252,236),(-170,-6)],54,PN); copo(c,-16,-108+encolhe*26,copo_ang,nivel,1.08,PN)
    else:
        tubo(c,[(140,82),(222,46),o],72,R)
        if chin: chinelo(c,m[0]+2,m[1]-86,1.04,6+arma*34+treme)
        tubo(c,[o,m],54,PN); mao_punho(c,*m,46,PN)

def lentes(c,y,dx,r,a=1.):   # brilho dos oculos, somado por cima
    for s in(-1,1): c.set_source(rgrad(s*dx,y,r*2.6,(0,(255,244,206,a)),(.33,(255,236,180,.85*a)),(.42,(255,200,110,.35*a)),(1,(255,170,80,0)))); c.new_path(); c.arc(s*dx,y,r*2.6,0,7); c.fill()
