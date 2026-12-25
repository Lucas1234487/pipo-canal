# Trecho 1 do longo em 16:9: mesma muralha, plano recomposto (rei, sacerdote e Marduk na mesma parede larga). LONGO16=1 python3 tapa_h.py 0,0.33,... escala colunas
import os; os.environ['LONGO16']='1'
import sys,re
src=open(os.path.dirname(os.path.abspath(__file__))+'/tapa.py').read().split("if __name__=='__main__':")[0]
def R(a,b,n=1):
    global src
    assert src.count(a)>=1,a; src=src.replace(a,b)
# titulo em cima do sacerdote, nome dos tres acima de cada um
R("T1=letras('ANO-NOVO NA BABILÔNIA',540,96,840,58,WHI,12); T2=letras('TAPA NO REI',540,176,960,170,YEL,24)","T1=letras('ANO-NOVO NA BABILÔNIA',40,300,760,52,WHI,12); T2=letras('TAPA NO REI',40,372,860,146,YEL,24)")
R("letras('REI',700,190,330,130,YEL,24,9)","letras('REI',1130,625,300,118,YEL,24,9)"); R("letras('SACERDOTE',190,470,560,96,WHI,22,8)","letras('SACERDOTE',-20,400,620,104,WHI,22,8)"); R("letras('MARDUK',MX+10,100,640,130,YEL,24,9)","letras('MARDUK',MX+640,640,560,118,YEL,24,9)"); R("letras('DEUS DA BABILÔNIA',MX+10,250,640,52,WHI,16,6)","letras('DEUS DA BABILÔNIA',MX+640,780,560,46,WHI,16,6)")
R("INT=letras('?',540,560,430,760,YEL,34,22)","INT=letras('?',540,560,430,760,YEL,34,22)")
i=src.index('CAM=['); j=src.index('ESC=lambda')
src=src[:i]+'''CAM=[(0,(420,905,.84)),(.27,(440,900,.86)),(.36,(470,885,.91)),(1.0,(640,1070,.66)),(3.9,(700,1065,.69)),(4.4,(700,850,1.32)),(5.9,(690,830,1.52)),(6.6,(760,1070,.68)),(8.0,(760,1070,.68)),(9.3,(800,1065,.72)),(9.75,(820,1000,.80)),(10.1,(810,1000,.80)),(10.5,(250,1000,.80)),(11.0,(255,1000,.81)),(11.8,(1900,930,.78)),(12.75,(1920,925,.81)),
 (13.45,(560,1010,.78)),(15.3,(640,1060,.69)),(15.95,(520,980,.88)),(16.15,(560,960,.98)),(17.6,(680,1080,.92)),(19.2,(690,1070,.98)),(20.5,(600,1030,.74)),(21.2,(600,1030,.76)),(22.7,(520,960,.92)),(22.86,(560,940,1.06)),(23.4,(620,890,1.22)),(24.1,(660,850,1.50)),(24.75,(680,870,1.46)),(25.25,(1880,930,.80)),(26.3,(1890,920,.84)),(27.0,(1860,850,1.02)),(28.1,(1850,830,1.12)),(28.9,(900,1070,.64)),(31.2,(700,1070,.66)),(32.2,(640,1070,.68)),(37.2,(760,1050,.72))]
'''+src[j:]
R("v=lambda x0,x1:cx-560/z-60<x1 and cx+560/z+60>x0","v=lambda x0,x1:cx-980/z-80<x1 and cx+980/z+80>x0")
R("range(-500,2900,155)","range(-900,3300,155)"); R("not 1500<x<2050","not 1490<x<2050")
R("(-900,1440,3300,1830)","(-1100,1440,3700,1830)"); R('x="-900"','x="-1100"'); R('width="4200"','width="4800"'); R("range(-920,3300,56)","range(-1112,3700,56)")
R("for k in range(-1,5):\n        X=lx+k*790","for k in range(-2,6):\n        X=lx+k*790")
# portas: quatro folhas fecham a tela larga
R("for e in(1,0): Q.poe(PT[e],gira(0,0,0,1,cxp-760-lim if e else cxp+lim,-360),mais=30)","cxp=760\n        for e in(1,0):\n            for n_ in(1,0): Q.poe(PT[e],gira(0,0,0,1,cxp-760-lim*1.0-760*n_ if e else cxp+lim+760*n_,-360),mais=30)")
R("lim=760*(1-fe)+900*ab","lim=1500*(1-fe)+1700*ab")
R("if v(300,1000):","if v(200,1100):")
R("def rei_baixo","def rei_baixo")
exec(compile(src,'tapa_h_src','exec'),globals())
if __name__=='__main__':
    ims=[cv2.resize(quadro(float(x)),None,fx=float(sys.argv[2]),fy=float(sys.argv[2]),interpolation=3) for x in sys.argv[1].split(',')]; c=int(sys.argv[3]); ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite('/tmp/la01/h_tapa.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,86])
