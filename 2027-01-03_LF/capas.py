# 3 ideias de capa, 1280x720: python3 capas.py -> miniatura_a/b/c.jpg e /tmp/pf/capas.jpg (miniaturas de conferencia)
from cap8 import *
def T_(tx,z,q=(255,255,255),b=30): return tt(tx,z,q,b,True)
def capa_a():   # 1 pum = uma fazenda inteira
    im=luzes(500,430,(255,240,150),(255,170,30)); f=np.zeros((H,W,3),np.uint8); g=cv2.resize(FAZ[190:830,560:1420],(1451,1080)); f[:,W-1000:]=g[:,200:1200]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[1130,0],[W,0],[W,H],[1000,H]])],255); im=np.where(m[...,None]>0,f,im); im=solto(im,lambda c:(risco(c,[(1130,-20),(1000,H+20)],46,INK,0),risco(c,[(1130,-20),(1000,H+20)],26,(255,255,255),0)))
    im=cena(im,((lambda c:(ret(c,-150,-60,300,200,8,(252,244,226),13),forma(c,[(-200,-50),(0,-220),(200,-50)],(206,70,66),14,.02),ret(c,-34,30,68,110,6,(130,84,62),11),[ret(c,x-26,-20,52,46,4,(150,200,236),9) for x in(-90,90)])),1500,430,1.45),((lambda c:arvore(c,e=1.15)),1790,640,1.),((lambda c:arvore(c,(110,176,96),.9)),1215,560,1.))
    im=cena(im,((lambda c:(c.translate(150,330),c.scale(1.55,1.55),nuvem_pum(c,1.1,.3))),420,330,1.),((lambda c:pessoa(c,.4,ROLA,(1,.1),'ri',0.,[(-126,80),(-220,150),(-160,260)],[(126,80),(230,60),(220,-60)],gira=-.05)),330,440,1.0,-.10)); im=cola(im,T_('1 PUM',256,(255,255,255),36),505,900,1.,-4); im=cola(im,T_('=',430,(255,255,255),36),1070,560,1.,0); return im
def capa_b():   # contratado pelo nariz
    im=luzes(1300,460,(170,228,255),(20,110,200)); im=cena(im,((lambda c:CF.dona(c,.2,'o',(-1,.0),False,0.)),1600,520,1.18),((lambda c:CF.narigao(c,-90,0,1.,.2,1.)),400,400,3.55)); im=cola(im,T_('EMPREGO?',245,(255,232,90),36),838,945,1.,-3); return im
def capa_c():   # precisa-se: quatro caras e a pergunta
    im=luzes(960,460,(255,120,110),(190,20,50)); im=cena(im,((lambda c:pessoa(c,.4,MARY,(.8,-.2),'sopra',0.,[(-126,80),(-190,150),(96,-46)],[(126,80),(230,60),(170,-70)])),330,520,1.05),((lambda c:canudo(c,(0,0),(260,-60))),335,520-72*1.05,1.05),((lambda c:pessoa(c,.4,erem(.6),(0,0),'o',-1.)),800,520,1.05),((lambda c:CF.farejador(c,.4,(.4,.2),'serra',1.,'baixo')),1240,480,1.05),((lambda c:pessoa(c,.4,HENR,(-.4,.1),'brava',1.)),1680,540,.98)); im=cola(im,T_('ACEITA?',300,(255,255,255),38),960,900,1.,-3); return im
if __name__=='__main__':
    L=[]
    for k,f in (('a',capa_a),('b',capa_b),('c',capa_c)):
        im=cv2.resize(f(),(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(os.path.dirname(os.path.abspath(__file__))+f'/miniatura_{k}.jpg',im,[1,93]); L.append(im)
    v=np.vstack([np.hstack([cv2.resize(x,(800,450),interpolation=cv2.INTER_AREA) for x in L[:2]]),np.hstack([cv2.resize(L[2],(800,450),interpolation=cv2.INTER_AREA),np.pad(np.hstack([cv2.resize(x,(246,138),interpolation=cv2.INTER_AREA) for x in L]),((0,312),(0,62),(0,0)))])]); cv2.imwrite('/tmp/pf/capas.jpg',v,[1,90])
