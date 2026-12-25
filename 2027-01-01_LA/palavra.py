# Short 2, estilo folhinha de papel. python3 palavra.py folha 0.2,... | via curto.py
import sys
from papel import *
sys.path.insert(0,'/home/claude/pipo-canal/testes/ano_novo_direcoes/fonte'); import com
VERM=(214,44,36);VERD=(20,146,92);ESC=(58,52,70);PAP=(252,247,234);KR=(178,128,78)
F=lambda s:fonte(FRED,s*S)
def tx(d,x,y,t,s,c,a='lm'): d.text((x*S,y*S),t,font=F(s),fill=c,anchor=a)
RASGO=.27; PONHA=4.12; ESCURO=(28.06,28.44)
EVENTOS=dict(silencio=(28.02,28.46),sons=[(.20,'rasgo',1.3),(.30,'vento',.8),(.27,'bate',.7),(2.95,'papel',1.3),(3.15,'papel',.9),(3.72,'toc',.8),(PONHA,'bate',1.),(PONHA,'papel',1.),(5.55,'papel',.9),(6.45,'papel',.8),(6.86,'toc',.7),(8.3,'rasgo',.6),(8.3,'vento',.6),(9.0,'papel',.7),(13.55,'vento',.6),(13.6,'papel',1.),(14.3,'toc',.5),(15.5,'sobe',.8),(18.6,'toc',.5),(19.95,'sobe',1.1),(22.7,'bate',.6),(22.7,'papel',1.),(24.8,'bate',.6),(24.8,'papel',1.),(26.5,'vento',.7),(26.6,'papel',.9),(27.5,'rasgo',.9),(28.47,'bate',1.3),(28.47,'papel',1.),(29.9,'papel',.7)])
PAR=folha(2700,3300,(240,160,72)); PAR.c=np.asarray(PAR.c)
QUA=folha(964,1040,KR,8); BL=folha(884,1000,(238,230,212))
def cab(im,d): d.rectangle((0,0,im.width,im.height),fill=VERM); tx(d,440,72,'TROQUE UMA PALAVRA',74,(255,248,232),'mm')
CAB=folha(884,146,VERM,0,cab)
HW=884; Y0=316; HF=836   # folha de baixo: topo e altura
FX=(172,452)  # faixa da palavra, relativa a folha
def p1(im,d): tx(d,60,92,'Em 2027 eu vou',88,ESC)
F1=folha(HW,HF,PAP,0,p1)
def rasga(w,h,sem):
    r=np.random.default_rng(sem); n=int(w*S); a=np.full((int(h*S),n),255,np.uint8); yy=np.arange(a.shape[0])[:,None]; bor=lambda:sum(np.interp(np.arange(n),np.linspace(0,n,k),r.normal(0,s,k)) for k,s in((12,8),(50,5),(240,2.4))); e=bor()+26; g=a.shape[0]-26+bor(); a[(yy<e)|(yy>g)]=0; br=((yy<e+15)|(yy>g-15))&(a>0); return a,br
AF,BRF=rasga(HW,FX[1]-FX[0],4)
def faixa(txt,cor):
    b=folha(HW,FX[1]-FX[0],PAP); b.c[BRF]=(255,254,249); b.a=np.minimum(b.a,AF); return b
SNAO,SSIM=faixa(0,0),faixa(0,0)
P_PARAR=letra('PARAR',186,VERM,w=740); P_COM=letra('COMEÇAR',222,VERD,w=790)
furo=folha(HW,FX[1]-FX[0],(92,60,38)); furo.a=AF; BUR=furo
def linha(t): return folha(720,112,PAP,0,lambda im,d:tx(d,4,56,t,98,ESC))
L_MAL,L_BEM=linha('de comer mal'),linha('a comer bem')
BURG=svg(230,200,'<path d="M18 92 C18 30 70 10 115 10 C160 10 212 30 212 92Z" fill="#e0913a"/><path d="M10 100 C30 84 40 112 62 98 C84 84 96 114 118 98 C140 84 152 114 174 98 C192 86 206 110 222 100 L218 122 L12 122Z" fill="#5fae4a"/><rect x="16" y="116" width="198" height="34" rx="16" fill="#7a3f22"/><path d="M20 112 L210 112 L186 136 L160 114 L130 134 L100 114Z" fill="#f6c445"/><path d="M18 154 L212 154 C212 184 196 192 176 192 L54 192 C34 192 18 184 18 154Z" fill="#e0913a"/><g fill="#fff1cf"><ellipse cx="80" cy="42" rx="8" ry="5"/><ellipse cx="118" cy="30" rx="8" ry="5"/><ellipse cx="152" cy="46" rx="8" ry="5"/><ellipse cx="110" cy="58" rx="8" ry="5"/></g>')
MACA=svg(210,220,'<path d="M104 62 C70 34 16 50 14 112 C12 170 54 214 82 210 C96 208 100 202 108 202 C116 202 122 209 136 210 C166 212 200 166 198 112 C196 50 140 34 104 62Z" fill="#d8352c"/><path d="M104 62 C102 40 106 24 118 10" stroke="#6b3d1d" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M116 34 C134 6 170 8 184 20 C172 44 138 52 116 34Z" fill="#3f9d4c"/><path d="M42 92 C48 74 62 68 74 70" stroke="#ff9d8d" stroke-width="10" fill="none" stroke-linecap="round"/>')
CEN=svg(110,250,'<path d="M20 60 C20 44 90 44 90 60 L62 236 C58 250 50 250 46 236Z" fill="#ee7d2b"/><path d="M55 52 C30 30 26 10 30 4 C46 10 54 26 55 40 C56 20 62 6 72 2 C80 14 74 36 58 52Z" fill="#3f9d4c"/><path d="M34 100 L56 104 M50 150 L66 148 M42 180 L54 182" stroke="#c95f17" stroke-width="6" stroke-linecap="round"/>')
RISCO=[svg(620,60,f'<path d="M8 34 C{100*k} 14 {200*k} 52 {600*k+8} 26" stroke="#d62c24" stroke-width="15" fill="none" stroke-linecap="round"/>') for k in(.25,.5,.75,1.)]
# pagina 2: Suecia
def p2(im,d):
    x0,y0,x1,y1=[v*S for v in(60,44,330,212)]; d.rectangle((x0,y0,x1,y1),fill=(0,96,168)); d.rectangle((x0+84*S,y0,x0+118*S,y1),fill=(254,204,2)); d.rectangle((x0,y0+67*S,x1,y0+101*S),fill=(254,204,2))
    tx(d,362,92,'Suécia',112,ESC); tx(d,366,180,'1 ano de estudo',56,(120,108,126)); tx(d,442,742,'mais de 1.000 pessoas',72,VERM,'mm')
F2=folha(HW,HF,PAP,0,p2)
COR=[(214,44,36),(20,146,92),(36,110,190),(240,170,40),(150,80,160),(238,120,130)]
def gente(c): return svg(64,104,f'<circle cx="32" cy="20" r="18" fill="rgb{c}"/><path d="M4 104 L10 56 C12 40 52 40 54 56 L60 104Z" fill="rgb{c}"/>')
GEN=[gente(c) for c in COR]
def p3(im,d):
    tx(d,442,58,'disseram que cumpriram',62,ESC,'mm'); d.line((50*S,696*S,834*S,696*S),fill=(150,138,130),width=int(6*S))
    tx(d,232,738,'EVITAR',62,VERM,'mm'); tx(d,232,794,'parar de…',44,(120,108,126),'mm'); tx(d,652,738,'COMEÇAR',62,VERD,'mm'); tx(d,652,794,'fazer algo',44,(120,108,126),'mm')
F3=folha(HW,HF,PAP,0,p3)
TIRA={k:[folha(230,17,tuple(int(min(255,v*f)) for v in c)) for f in(1.,1.12,.9)] for k,c in((0,VERM),(1,VERD))}
N47,N59=letra('47,1%',96,VERM),letra('58,9%',112,VERD)
def nota(t,c,g=0):
    def p(im,d): [tx(d,190,74+i*62,l,50,ESC,'mm') for i,l in enumerate(t)]
    return folha(380,76+62*len(t)+8,c,4,p)
NT1=nota(('cada um deu','a própria nota'),(255,226,110)); NT2=nota(('não prova que','foi a palavra'),(255,190,200)); FITA=folha(120,36,(236,222,176))
def pam(im,d): d.rounded_rectangle([v*S for v in(8,18,82,92)],int(12*S),outline=ESC,width=int(8*S)); tx(d,116,56,'amanhã cedo',84,ESC)
AMA=folha(700,112,PAP,0,pam); VIS=svg(120,110,'<path d="M14 58 L46 92 L108 12" stroke="#14925c" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
# folha 1 com furo (para o buraco ter fundo) e bolinha de papel
def bola(k):
    r=np.random.default_rng(k); n=170; yy,xx=np.mgrid[0:n,0:n]-n/2; a=np.arctan2(yy,xx); R_=62+sum(r.normal(0,1.3)*np.cos(a*j+r.random()*6) for j in range(2,9)); m=(np.hypot(xx,yy)<R_).astype(np.uint8)*255; pts=r.uniform(-70,70,(26,2)); d=np.stack([np.hypot(xx-p[0],yy-p[1])+r.uniform(0,14) for p in pts]); i=d.argmin(0); v=r.uniform(.68,1.12,26)[i]; q=Rec(np.broadcast_to(np.uint8(PAP),(n,n,3)).copy(),cv2.GaussianBlur(m,(0,0),1)); q.c[(i%7==0)&(m>0)]=VERM; q.l=cv2.GaussianBlur(v.astype(np.float32),(0,0),1.); return q
BOLA=[bola(k) for k in range(3)]
ARO=svg(24,70,'<path d="M12 6 C2 6 2 60 12 62" stroke="#46424f" stroke-width="9" fill="none" stroke-linecap="round"/>')
PRAT=folha(1700,70,(134,78,48),4,g=.05); PRF=folha(1700,320,(104,58,36),0,g=.05)
LAP=svg(420,44,'<rect x="0" y="4" width="40" height="36" rx="10" fill="#ee828c"/><rect x="36" y="4" width="26" height="36" fill="#c9ced6"/><rect x="60" y="4" width="270" height="12" fill="#3f86d4"/><rect x="60" y="16" width="270" height="12" fill="#2a6cba"/><rect x="60" y="28" width="270" height="12" fill="#1f5698"/><path d="M330 4 L396 18 L396 26 L330 40Z" fill="#e8c492"/><path d="M392 17 L416 22 L392 27Z" fill="#28242c"/>')
def pipo_():
    pp=com.pipo(); k=(178*S)/pp.height; pp=pp.resize((int(pp.width*k),int(178*S)),3); pd=20; a=np.pad(np.array(pp),((pd,pd),(pd,pd),(0,0))); m=cv2.dilate(a[...,3],cv2.getStructuringElement(2,(19,19))); m=np.where(cv2.GaussianBlur(m,(0,0),4)>127,255,0).astype(np.uint8); f=a[...,3:]/255.; c=a[...,:3]*f+np.array([255,253,246])*(1-f); r=Rec(c,cv2.GaussianBlur(m,(0,0),.8)); r.ay=r.a.shape[0]-6; return r
PIPO=pipo_(); BASE=folha(84,14,KR,2)
# sol de janela
def gobo():
    g=np.zeros((620,420),np.float32); cv2.fillPoly(g,[np.array([(-60,20),(250,-60),(420,300),(420,640),(90,640)])],1.); g[:]*=1
    for a,b in(((95,-20),(330,640)),((-20,250),(440,120)),((40,470),(440,345))): cv2.line(g,a,b,0.,13)
    return cv2.GaussianBlur(g,(0,0),3.2)
def ramo():
    r=np.random.default_rng(6); g=np.ones((620,420),np.float32)
    for bx,by,an in((430,40,200),(430,330,190),(440,560,215)):
        x,y=bx,by; a=math.radians(an)
        for k in range(17):
            x+=13*math.cos(a); y+=13*math.sin(a); a+=r.normal(0,.07)
            for s in(-1,1): b=a+s*1.0; cv2.ellipse(g,(int(x+17*math.cos(b)),int(y+17*math.sin(b))),(18,6),math.degrees(b),0,360,.18,-1)
    return cv2.GaussianBlur(g,(0,0),2.6)
GB,RM=gobo(),ramo()
po=np.random.default_rng(9).uniform(0,1,(46,5))
CAM=[(0,(540,815,1.16)),(.27,(540,815,1.20)),(.9,(540,955,1.0)),(2.6,(540,960,1.02)),(4.1,(540,915,1.06)),(4.25,(540,905,1.10)),(5.1,(540,955,1.01)),(8.2,(540,955,1.05)),(9.2,(540,960,1.0)),(13.4,(540,945,1.05)),(14.4,(540,960,1.0)),(17.6,(500,955,1.05)),(21,(560,945,1.07)),(22.4,(540,960,1.01)),(26.3,(540,955,1.04)),(27.0,(540,955,1.02)),(28.05,(540,875,1.12)),(28.47,(540,865,1.16)),(28.9,(540,935,1.05)),(31.2,(540,960,1.0))]
Q=Mesa()
def tremor(t,g,a): d=t-g; return a*math.exp(-d*9)*math.sin(d*60) if d>=0 else 0
def vira(r,t,a,b):   # folha que sobe e some por cima, com curva
    u=min(1,max(0,(t-a)/(b-a))); 
    if u<=0: return r
    if u>=1: return None
    return dobra(r,lambda v:np.clip((v-(1-u*1.5))*5.5*u,0,1)*0+np.interp(v,[0,1],[u*1.45,u*1.45+2.2*math.sin(u*math.pi)]))
def quadro(t0):
    t=math.floor(t0*15+1e-6)/15; cx,cy,z=tr(t0,CAM); hit=sum(tremor(t0,g,a) for g,a in((RASGO,20),(PONHA,11),(28.47,16),(22.7,5),(24.8,5)))
    Q.abre(cx+hit+4*math.sin(t0*.8),cy+hit*.6+4*math.sin(t0*.6),z,.35*math.sin(t0*.5)+hit*.03)
    Q.poe(PAR,M(540,960),-60,0); Q.poe(QUA,M(540,690),16,.9,5); 
    for k in range(4): Q.poe(BL,M(540+(k%3-1)*2.5,662+k*3),22+k*3,.35)
    XF=540; YF=Y0; frente=lambda r:M(XF,YF+HF/2)
    # paginas de tras
    def pag3():
        Q.poe(F3,frente(F3),34,.4)
        for k,(x,v,ta,N) in enumerate(((232,47.1,15.45,N47),(652,58.9,19.95,N59))):
            tot=v*7.4; u=sai(ta,ta+.95,t); n=int(round(tot*u/13)); 
            for i in range(n): Q.poe(TIRA[k][(i*7+k)%3],M(XF-HW/2+x+[0,3,-3,2,-1][i%5],YF+693-13*i-6,[0,.7,-.6,.3][i%4]),40+(3 if i%2 else 0),.35,raio=3)
            if n:
                e=mola(t,ta+.8,.4); 
                if e>0: Q.poe(N,M(XF-HW/2+x,YF+693-13*n-62-(4*math.sin(t*4+k) if t>ta+1.3 else 0),2*math.sin(t*2.2+k),e),58,.8,7)
        for r,ta,x,y,g in((NT1,22.7,250,560,-5),(NT2,24.8,632,410,4)):
            u=min(1,max(0,(t-ta+.2)/.2))
            if u>0: zz=44+(1-u)*420; Q.poe(r,M(XF-HW/2+x,YF+y,g+(1-u)*24,1),zz,.8,luz=1.02); Q.poe(FITA,M(XF-HW/2+x,YF+y-r.h/2,g-3+(1-u)*24),zz+3,.3)
    def pag2():
        Q.poe(F2,frente(F2),40,.4); k=0
        for l in range(4):
            for c in range(9):
                ta=9.45+k*.045+ (c%3)*.03; e=mola(t,ta,.35); k+=1
                if e>0: Q.poe(GEN[(c*5+l*2)%6],M(XF-HW/2+90+c*88,YF+262+l*100+52-(7*abs(math.sin(t*5+c*.9+l)) if t>11.8 else 0),3*math.sin(t*3+c+l),1,max(.05,e)),52,.75,3)
    def pag1(tela):
        com_=t>=PONHA-.12 if tela==1 else t>=28.36
        Q.poe(F1,frente(F1),46,.4)
        if (tela==1 and t>=RASGO) or tela==2 and t>=27.5: 
            Q.poe(BUR,M(XF,YF+(FX[0]+FX[1])/2),44,0,luz=.45)
            m=folha_borda; Q.poe(m,M(XF,YF+FX[0]+14),46,1.,raio=8)
        # linha de baixo
        bem=tela==2 or t>=4.55; giro=1. if tela==2 else abs(math.cos(min(1,max(0,(t-4.35)/.4))*math.pi)); 
        Q.poe(L_BEM if bem else L_MAL,M(XF-HW/2+56+360,YF+516,0,1,max(.04,giro)),47+30*(1-giro),.4 if giro<.98 else 0,luz=.75+.25*giro)
        if tela==1:
            if t<RASGO: u=t/RASGO; Q.poe(SNAO,M(XF,YF+312,-1.5*u),48+26*u,.7); letra_na(P_PARAR,XF,YF+312,-1.5*u,76+26*u)
        elif t<27.5: Q.poe(SSIM,M(XF,YF+312),48,.4); letra_na(P_COM,XF-14,YF+314,0,56)
        if com_:
            ta=PONHA if tela==1 else 28.47; u=min(1,max(0,(t-ta+.16)/.16)); zz=50+(1-u**2)*620; Q.poe(SSIM,M(XF,YF+312,(1-u)*14),zz,.75); s=1+.10*math.exp(-(t-ta)*7)*math.cos((t-ta)*24) if t>=ta else 1.; letra_na(P_COM,XF-14,YF+314,(1-u)*14,zz+10,s)
        if tela==1 and t>5.0:
            if t<6.75: e=mola(t,5.35); 
            else: e=1-sm(6.55,6.85,t)
            yb=YF+712
            if t<6.85 and e>0.02:
                Q.poe(BURG,M(XF+270,yb,6*math.sin(t*6),e),62,.8,6)
                Q.poe(SL,M(XF-130,yb+6,-2.,1,max(.05,e)),50,.6); u=(t-6.0)/.35
                if u>0: Q.poe(RISCO[min(3,int(u*4))],M(XF-130,yb+4,-2,.9*1,e),54,.3)
            for r,x,ta,g in((MACA,-200,6.86,-6),(CEN,30,7.1,18),(MACA,250,7.36,8)):
                e=mola(t,ta)
                if e>0: Q.poe(r,M(XF+x,yb-9*abs(math.sin(t*4+x)),g+3*math.sin(t*3+x),e),62,.8,6)
        if tela==2:
            e=sai(28.9,29.25,t)
            if e>0:
                Q.poe(AMA,M(XF-30,YF+700,0,1,max(.04,e)),50,.3); v=mola(t,29.95,.35)
                if v>0: Q.poe(VIS,M(XF-30-350+52,YF+690,0,v),62,.7,5)
    # ordem: a folha que vira fica por cima das de tras
    if t<9.05:
        if t>8.3: pag2(); vir(1,t,8.3,9.0,pag1)
        else: pag1(1)
    elif t<14.2:
        if t>13.55: pag3(); vir(2,t,13.55,14.2,pag2)
        else: pag2()
    elif t<27.1:
        if t>26.45: pag1(2); vir(3,t,26.45,27.1,pag3)
        else: pag3()
    else: pag1(2)
    Q.poe(CAB,M(540,245),64,.55); 
    for x in(300,780): Q.poe(ARO,M(x,172),70,.6)
    # prateleira, lapis, Pipo
    Q.poe(PRF,M(540,1535+70+160),60,0,luz=.62); Q.poe(PRAT,M(540,1570),150,.8,luz=1.05)
    lx=tr(t,[(0,300.),(.35,300.),(.8,330.),(9,330.),(12,360.),(21,330.),(27.2,330.),(28.2,300.),(31,300.)]); lg=tremor(t,RASGO,4); Q.poe(LAP,M(lx,1520,lg),165,.7,3)
    # bolinha: PARAR amassado
    if 2.9<=t<8.4:
        if t<3.75: u=(t-3.15)/.57; x=300+430*max(0,u); y=1090+380*max(0,u)**2 if u>0 else 1090; g=300*max(0,u); e=1.25-.35*min(1,max(0,u))
        else: x=tr(t,[(3.75,730.),(4.4,770.),(5.2,770.),(7.4,250.),(8.3,-180.)]); y=1484-46*abs(math.sin((t-3.75)*7))*math.exp(-(t-3.75)*3.2); g=(x-730)*1.1; e=.8
        if t>=3.12 or t>2.95: Q.poe(BOLA[int(t*7)%3 if t<3.75 else 0],M(x,y,g,e),190,.75)
    px,py,pg=pipo_h(t); Q.poe(BASE,M(px,1531),182,.5); Q.poe(PIPO,M(px,py,pg),186,.75,4)
    # faixa PARAR arrancada voa para a camera, plana e cai
    if RASGO<=t<3.0:
        d=t-RASGO; u=min(1,d/.42)
        if d<1.0: x=540+110*math.sin(d*4.2); y=YF+312-150*math.sin(min(1,d/.8)*math.pi)+90*d; g=-16*math.sin(d*5); zz=70+560*math.sin(min(1,d/1.0)*math.pi)**.8; e=1.
        else: k=(t-RASGO-1.0); x=540+110*math.sin(4.2)+ -150*sm(0,1.2,k)+60*math.sin(k*4); y=YF+402+sm(0,1.5,k)*330; g=-16*math.sin(5)+10*math.sin(k*5); zz=70+60*(1-k/2); e=1-.35*sm(0,1.3,k)
        if t>2.93: e*=.6
        Q.poe(SNAO,M(x,y,g,e,e*(1-.25*abs(math.sin(d*6)))),zz,.7,luz=.95+.1*math.sin(d*6)); Q.poe(P_PARAR,M(x,y,g,e,e*(1-.25*abs(math.sin(d*6)))),zz+10,.5,7)
    # luz: janela que anda, folhas que balancam, nuvem, pausa escura
    a=Aff(t0); g=cv2.warpAffine(GB,a[0],(270,480),flags=1,borderMode=1)*cv2.warpAffine(RM,a[1],(270,480),flags=1,borderMode=1); g=.10+.90*g
    nuv=1-.62*(sm(21.6,22.6,t0)-sm(25.9,26.8,t0)); esc=1-.93*(sm(ESCURO[0],ESCURO[0]+.16,t0) if t0<28.45 else 0); 
    sol=np.array((1.62,1.30,.92))*nuv*esc; amb=np.array((.40,.44,.56))*(1-.25*(1-nuv))*(esc*.95+.05); im=Q.fecha(g,sol,amb,1.0+.10*math.exp(-(t0-28.47)*5)*(t0>=28.47))
    for (x,y,v,f,r) in po:   # poeira no sol
        X=int((x*1080+30*math.sin(t0*v+f*6)+t0*14*v)%1080); Y=int((y*1500-t0*(10+20*v))%1500)+100; k=g[min(479,Y//4),min(269,X//4)]*nuv*esc*(.4+.6*math.sin(t0*(1+v*2)+f*9)**2)
        if k>.25: q=im[max(0,Y-3):Y+4,max(0,X-3):X+4]; q[:]=np.clip(q+70*k,0,255)
    return im
def Aff(t): c,s=1.0,math.radians(1.6*math.sin(t*1.1)); return np.float32([[1,0,-60-26*math.sin(t*.12)+t*2.2],[0,1,-40+t*1.2]]),np.float32([[math.cos(s),-s,-90+9*math.sin(t*.9)+t*2.2],[s,math.cos(s),-50+6*math.sin(t*1.4)]])
def letra_na(r,x,y,g,z,e=1.): Q.poe(r,M(x,y,g,e),z,.8,9)
_b=np.zeros((int(30*S),int(HW*S)),np.uint8); folha_borda=Rec(np.broadcast_to(np.uint8((255,253,246)),(*_b.shape,3)).copy(),_b)
folha_borda.a[:]=AF[:_b.shape[0]]*0; _e=(AF>0).argmax(0)
for _x in range(_b.shape[1]): folha_borda.a[:min(_b.shape[0],_e[_x]),_x]=255
SL=folha(520,96,(250,232,226),6,lambda im,d:tx(d,260,48,'parar de comer mal',52,VERM,'mm'))
FOT={}
def vir(n,t,a,b,pag):   # fotografa a pagina pronta e vira por cima
    global Q
    if n not in FOT:
        q0=Q; Q=Mesa(); Q.abre(540,960,1.); Q.CO[:]=PAP; tt=globals()['_tt']; pag(*({1:(1,),2:(),3:()}[n])); x0,y0=int(540-HW/2),Y0; c=Q.CO[y0:y0+HF,x0:x0+HW]; l=(.45+.55*Q.LM[y0:y0+HF,x0:x0+HW])[...,None]; f=np.clip(c*l,0,255).astype(np.uint8); Q=q0; FOT[n]=Rec(cv2.resize(f,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC),np.full((int(HF*S),int(HW*S)),255,np.uint8))
    u=(t-a)/(b-a); u=min(.999,max(0,u))**1.25; r=dobra(FOT[n],lambda v:u*1.5+np.clip(v*1.2,0,1)*2.3*math.sin(u*math.pi)**.8); Q.poe(r,M(540,Y0,0),60+260*u,.6)
_tt=0
def pipo_h(t):   # susto no rasgo, a bolinha cai do lado, ela empurra a bolinha ate cair, comemora as barras, treme na sombra
    y=1530.; pulo=lambda a,h,d=.45:h*math.sin(min(1,max(0,(t-a)/d))*math.pi) if a<=t<a+d else 0
    x=tr(t,[(0,860.),(.27,860.),(.6,880.),(3.6,870.),(3.9,890.),(4.9,890.),(5.2,850.),(7.4,335.),(8.3,120.),(8.7,120.),(10.6,560.),(13.2,800.),(21.7,860.),(22.6,640.),(26.4,640.),(27.5,560.),(31.2,860.)]); an=abs(x-tr(t-.07,[(0,860.),(8,860.)]))*0
    vx=5.2<t<8.2 or 8.7<t<13 or 21.8<t<22.5 or 26.6<t<31
    y-=pulo(RASGO,70)+pulo(3.72,46)+pulo(PONHA,34)+pulo(15.6,44)+pulo(20.1,64)+pulo(20.6,40)+pulo(28.47,70)+pulo(30.0,40)+(10*abs(math.sin(t*10)) if vx else 0); g=(7*math.sin(t*10) if vx else 2.5*math.sin(t*2.4))+(2.2*math.sin(t*46) if 22.7<t<26 else 0)-(10 if 5.3<t<8 else 0); return x,y,g
if __name__=='__main__':
    import time; ims=[]
    for x in sys.argv[2].split(','): a=time.time(); ims.append(quadro(float(x))); print(x,round(time.time()-a,2))
    e=float(sys.argv[3]); c=int(sys.argv[4]); ims=[cv2.resize(i,None,fx=e,fy=e,interpolation=3) for i in ims]; ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite('/tmp/la01/folha_palavra.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,88])
