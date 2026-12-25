# Trecho 3 do longo em 16:9: a folhinha com a frase fica a esquerda o tempo todo; a direita, um segundo quadro mostra o que muda.
import os; os.environ['LONGO16']='1'
import sys
import palavra as Z
from palavra import *
CAMH=[(0,(700,560,1.30)),(.27,(700,560,1.34)),(.9,(960,540,1.0)),(2.6,(960,540,1.02)),(4.1,(880,520,1.08)),(4.25,(860,515,1.13)),(5.1,(960,540,1.0)),(8.2,(1000,540,1.03)),(9.2,(1080,530,1.06)),(13.4,(1120,520,1.09)),(14.4,(1080,530,1.05)),(17.6,(1110,525,1.09)),(21,(1130,520,1.11)),(22.4,(1100,530,1.05)),(26.3,(1110,525,1.09)),(27.0,(960,540,1.0)),(28.05,(740,520,1.20)),(28.47,(730,515,1.24)),(28.9,(960,540,1.02)),(31.6,(960,540,1.0))]
QUA2=folha(960,900,KR,8); PG2=folha(884,836,PAP,0)
XA,YA=560,150      # folha da esquerda: centro x e topo da pagina
XB,YB=1420,120     # quadro da direita
PARE=folha(3000,2200,(240,160,72))
XISG=svg(760,200,'<path d="M20 40 L740 165 M736 30 L24 172" stroke="#d62c24" stroke-width="24" stroke-linecap="round"/>')
ADE=[letra(s,150,c) for s,c in(('?',VERM),)]
G=[[GEN[(c*5+l*2)%6] for c in range(9)] for l in range(4)]
HP=HF*.0+836
def quadro(t0):
    Q=Z.Q; t=math.floor(t0*15+1e-6)/15; cx,cy,z=tr(t0,CAMH); hit=sum(tremor(t0,g,a) for g,a in((RASGO,18),(PONHA,10),(28.47,15),(22.7,5),(24.8,5)))
    Q.abre(cx+hit+4*math.sin(t0*.8),cy+hit*.6+4*math.sin(t0*.6),z,.35*math.sin(t0*.5)+hit*.03); K=.82
    Q.poe(PARE,M(960,540),-60,0)
    # quadro da esquerda: a frase, em escala K
    E=lambda x,y,g=0,e=1.,ey=None:M(XA+(x-540)*K,YA+(y-Y0)*K,g,e*K,None if ey is None else ey*K)
    Q.poe(QUA,E(540,690),16,.9,5); [Q.poe(BL,E(540+(k%3-1)*2.5,662+k*3),22+k*3,.35) for k in range(4)]; Q.poe(F1,E(540,Y0+HF/2),46,.4); YF=Y0; XF=540
    furo_=(RASGO<=t<PONHA) or 27.5<=t<28.36
    if t>=RASGO: Q.poe(BUR,E(XF,YF+312),44,0,luz=.45); Q.poe(folha_borda,E(XF,YF+FX[0]+14),46,1.,raio=8)
    giro=abs(math.cos(min(1,max(0,(t-4.35)/.4))*math.pi)); Q.poe(L_BEM if t>=4.55 else L_MAL,E(XF-HW/2+56+360,YF+516,0,1,max(.04,giro)),47+30*(1-giro),.4 if giro<.98 else 0,luz=.75+.25*giro)
    def let(r,x,y,g,z_,e=1.): Q.poe(r,E(x,y,g,e),z_,.8,8)
    if t<RASGO: u=t/RASGO; Q.poe(SNAO,E(XF,YF+312,-1.5*u),48+26*u,.7); let(P_PARAR,XF,YF+312,-1.5*u,76+26*u)
    for a,b in((PONHA,27.5),(28.47,99)):
        if a-.16<t<b: u=min(1,max(0,(t-a+.16)/.16)); zz=50+(1-u*u)*620; Q.poe(SSIM,E(XF,YF+312,(1-u)*14),zz,.75); s=1+.10*math.exp(-(t-a)*7)*math.cos((t-a)*24) if t>=a else 1.; let(P_COM,XF-14,YF+314,(1-u)*14,zz+10,s)
    if 27.5<=t<28.36: Q.poe(SSIM,E(XF+60*(t-27.5),YF+312+1500*(t-27.5)**2,40*(t-27.5)),70,.7); let(P_COM,XF+60*(t-27.5),YF+314+1500*(t-27.5)**2,40*(t-27.5),80)
    if t>28.9: e=sai(28.9,29.25,t); Q.poe(AMA,E(XF-30,YF+700,0,1,max(.04,e)),50,.3); v=mola(t,29.95,.35); v>0 and Q.poe(VIS,E(XF-30-350+52,YF+690,0,v),62,.7,5)
    Q.poe(CAB,E(540,245),64,.55); [Q.poe(ARO,E(x,172),70,.6) for x in(300,780)]
    # quadro da direita
    K2=.90; D=lambda x,y,g=0,e=1.,ey=None:M(XB+(x-540)*K2,YB+(y-Y0)*K2,g,e*K2,None if ey is None else ey*K2)
    ent=mola(t,1.15,.5,1.0) if t>1.1 else 0
    if ent>0:
        ds=(1-min(1,ent))*900; D0=D; D=lambda x,y,g=0,e=1.,ey=None:D0(x+ds*1.2,y,g,e,ey); Q.poe(QUA2,D(540,Y0+HF/2),14,.9,5); [Q.poe(PG2,D(540+(k%2)*3,Y0+HF/2+4-k*2),20+k*4,.35) for k in range(3)]
        # PARAR arrancado vem parar aqui
        if t<8.3:
            if t>=2.0 and t<6.75:
                r=1-sm(6.5,6.75,t); Q.poe(SNAO,D(540,Y0+190,-3),44,.6,alfa=r); Q.poe(P_PARAR,D(540,Y0+190,-3),54,.7,7,alfa=r); Q.poe(L_MAL,D(640,Y0+390,-2),42,.3,alfa=r)
                e=mola(t,5.35); e>0 and Q.poe(BURG,D(540,Y0+620,6*math.sin(t*6),e*1.5*r+.01),62,.8,6); e=mola(t,3.0,.35); e>0 and Q.poe(XISG,D(540,Y0+200,0,e*r+.01),66,.5)
            for r,x,yy_,ta,g,es in((MACA,-210,330,6.86,-6,1.5),(CEN,20,300,7.1,16,1.45),(MACA,250,350,7.36,8,1.4)):
                e=mola(t,ta); e>0 and Q.poe(r,D(XF+x,Y0+yy_-10*abs(math.sin(t*4+x)),g+3*math.sin(t*3+x),e*es),62,.8,6)
        elif t<13.9 or t<14.2:
            if t>13.55: pag3(Q,D,t)
            u=(t-8.3)/.6; dx=0
            if u<1: Q.poe(F2,D(540,Y0+HF/2+(1-min(1,u))**2*-1100,(1-u)*6),60+(1-u)*200,.6)
            else:
                sobe=max(0,(t-13.55)/.6)**2*1300; Q.poe(F2,D(540,Y0+HF/2-sobe,-sobe*.006),40+sobe*.2,.5); k=0
                for l in range(4):
                    for c in range(9):
                        e=mola(t,9.45+k*.045+(c%3)*.03,.35); k+=1
                        if e>0: Q.poe(G[l][c],D(XF-HW/2+90+c*88,Y0+314+l*100-(7*abs(math.sin(t*5+c*.9+l)) if t>11.8 else 0)-sobe,3*math.sin(t*3+c+l),1,max(.05,e)),52+sobe*.2,.75,3)
        elif t<27.1: pag3(Q,D,t,max(0,(t-26.5)/.6)**2*1300)
        else:
            e=mola(t,28.75,.5)
            for r,x,yy_,g,es in((MACA,-210,400,-6,1.5),(CEN,20,370,16,1.45),(MACA,250,420,8,1.4)): e>0 and Q.poe(r,D(XF+x,Y0+yy_-10*abs(math.sin(t*4+x)),g+3*math.sin(t*3+x),e*es),62,.8,6)
    Q.poe(PRF,M(700,985+60+160),60,0,luz=.62); Q.poe(PRF,M(1900,985+60+160),60,0,luz=.62); Q.poe(PRAT,M(840,1010),150,.8,luz=1.05); Q.poe(PRAT,M(2100,1010),150,.8,luz=1.05)
    yS=962; Q.poe(LAP,M(620+tr(t,[(0,0.),(.3,0.),(.8,30.),(27,30.),(28.2,0.),(32,0.)]),yS,tremor(t,RASGO,4)),165,.7,3)
    if 6.75<=t<9.6:   # PARAR vira bolinha e cai na prateleira
        d=t-6.75; x=1420-120*d if d<.55 else tr(t,[(7.3,1354.),(7.8,1300.),(8.2,1290.),(9.5,1000.)]); y=330+590*(d/.55)**2 if d<.55 else yS-34-50*abs(math.sin((d-.55)*7))*math.exp(-(d-.55)*3.2); Q.poe(BOLA[int(t*7)%3 if d<.55 else 0],M(x,y,-x*1.1,.85),190,.75)
    p=lambda a,h,d=.45:h*math.sin(min(1,max(0,(t-a)/d))*math.pi) if a<=t<a+d else 0
    x=tr(t,[(0,985.),(.27,985.),(.6,1010.),(7.2,1010.),(7.6,1040.),(8.3,1230.),(9.5,930.),(10.4,930.),(12.5,1080.),(21.7,1080.),(22.6,960.),(26.4,960.),(27.6,1000.),(31.6,1010.)]); an=7.5<t<9.5 or 10.4<t<12.5 or 21.8<t<22.5 or 26.6<t<27.5
    y=yS+14-(p(RASGO,60)+p(PONHA,34)+p(7.3,44)+p(15.6,44)+p(20.1,64)+p(20.6,40)+p(28.47,70)+p(30,40)+(10*abs(math.sin(t*10)) if an else 0)); g=(7*math.sin(t*10) if an else 2.5*math.sin(t*2.4))+(2.2*math.sin(t*46) if 22.7<t<26 else 0); Q.poe(BASE,M(x,yS+16),182,.5); Q.poe(PIPO,M(x,y,g,.82),186,.75,4)
    if RASGO<=t<2.05:   # a tira arrancada voa para a camera e gruda no outro quadro
        d=(t-RASGO)/(2.0-RASGO); u=bz(min(1,d)); x0,y0_=XA,YA+312*K; x1,y1_=XB,YB+190*K2; xx=x0+(x1-x0)*u; yy=y0_+(y1_-y0_)*u-190*math.sin(u*math.pi); zz=60+520*math.sin(min(1,d*1.05)*math.pi)**.8; gg=-16*math.sin(d*9)*(1-u)-3*u; e=K+(K2-K)*u; q=1-.25*abs(math.sin(d*8))*(1-u); Q.poe(SNAO,M(xx,yy,gg,e,e*q),zz,.7); Q.poe(P_PARAR,M(xx,yy,gg,e,e*q),zz+10,.5,7)
    A=np.float32([[1.75,0,-120-30*math.sin(t0*.12)+t0*2.2],[0,1.0,-190+t0*1.2]]); s=math.radians(1.6*math.sin(t0*1.1)); B_=np.float32([[1.7*math.cos(s),-s,-250+9*math.sin(t0*.9)+t0*2.2],[s,1.1*math.cos(s),-170+6*math.sin(t0*1.4)]]); g=cv2.warpAffine(GB,A,(480,270),flags=1,borderMode=1)*cv2.warpAffine(RM,B_,(480,270),flags=1,borderMode=1); g=.10+.90*g
    nuv=1-.62*(sm(21.6,22.6,t0)-sm(25.9,26.8,t0)); esc=1-.93*(sm(ESCURO[0],ESCURO[0]+.16,t0) if t0<28.45 else 0); im=Q.fecha(g,np.array((1.62,1.30,.92))*nuv*esc,np.array((.40,.44,.56))*(1-.25*(1-nuv))*(esc*.95+.05),1.0+.10*math.exp(-(t0-28.47)*5)*(t0>=28.47))
    for (x,y,v,f,r) in po:
        X=int((x*1920+30*math.sin(t0*v+f*6)+t0*14*v)%1920); Y=int((y*1000-t0*(10+20*v))%1000)+20; k=g[min(269,Y//4),min(479,X//4)]*nuv*esc*(.4+.6*math.sin(t0*(1+v*2)+f*9)**2)
        if k>.25: q=im[max(0,Y-3):Y+4,max(0,X-3):X+4]; q[:]=np.clip(q+70*k,0,255)
    return im
def pag3(Q,D,t,sobe=0.):
    Q.poe(F3,D(540,Y0+HF/2-sobe,-sobe*.006),34+sobe*.2,.4)
    for k,(x,v,ta,N) in enumerate(((232,47.1,15.45,N47),(652,58.9,19.95,N59))):
        u=sai(ta,ta+.95,t); n=int(round(v*7.4*u/13))
        for i in range(n): Q.poe(TIRA[k][(i*7+k)%3],D(540-HW/2+x+[0,3,-3,2,-1][i%5],Y0+693-13*i-6-sobe,[0,.7,-.6,.3][i%4]),40+(3 if i%2 else 0)+sobe*.2,.35,raio=3)
        e=mola(t,ta+.8,.4); 
        if n and e>0: Q.poe(N,D(540-HW/2+x,Y0+693-13*n-62-(4*math.sin(t*4+k) if t>ta+1.3 else 0)-sobe,2*math.sin(t*2.2+k),e),58+sobe*.2,.8,7)
    for r,ta,x,y,g in((NT1,22.7,250,560,-5),(NT2,24.8,632,410,4)):
        u=min(1,max(0,(t-ta+.2)/.2))
        if u>0: zz=44+(1-u)*420+sobe*.2; Q.poe(r,D(540-HW/2+x,Y0+y-sobe,g+(1-u)*24,1),zz,.8,luz=1.02); Q.poe(FITA,D(540-HW/2+x,Y0+y-r.h/2-sobe,g-3+(1-u)*24),zz+3,.3)
if __name__=='__main__':
    ims=[cv2.resize(quadro(float(x)),None,fx=float(sys.argv[2]),fy=float(sys.argv[2]),interpolation=3) for x in sys.argv[1].split(',')]; c=int(sys.argv[3]); ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite('/tmp/la01/h_palavra.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,86])
