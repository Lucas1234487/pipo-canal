# pecas comuns dos videos de 7 s com texto longo (serie "culpa do cerebro"): faixa de texto, menino que aceita qualquer pose, gato, luz de noite e linha de comando
# python3 <cena>.py folha saida.jpg t t t | grande saida.jpg t t | video saida.mkv
import os,sys; P7=os.path.dirname(os.path.abspath(__file__)); T0=os.path.dirname(P7); sys.path[:0]=[P7,T0+'/7s_porta']
from filme import *
import filme as PORTA
D=6.6; NQ=198
def faixa_txt(TXT,z=52,alvo=1016):   # texto preto na faixa branca, uma linha por item; devolve a imagem e a altura
    f=mont(800,z); lh=int(z*1.27); h=T1+lh*len(TXT)+30; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s)
    for k,l in enumerate(TXT):
        q=letra(l,f,INK); hh,w=q.shape[:2]; e=min(1,alvo/w); q=cv2.resize(q,None,fx=e,fy=e,interpolation=cv2.INTER_AREA) if e<1 else q; hh,w=q.shape[:2]; y=T1-12+k*lh; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
def escreve(c,x,y,t,z,q=INK,g=0.,peso=1,meio=True): c.save(); c.translate(x,y); c.rotate(g); c.select_font_face('Montserrat',0,peso); c.set_font_size(z); e=c.text_extents(t); cor(c,q); c.move_to(-e.width/2-e.x_bearing if meio else 0,0); c.show_text(t); c.restore()
def aro(c,y=-232,q=(236,60,84),r=70):   # oculos no rosto do menino
    for w,k in((22,INK),(10,q)): [ (c.new_path(),c.arc(s*68,y,r,0,7),cor(c,k),c.set_line_width(w),c.stroke()) for s in(-1,1)]; risco(c,[(-6,y-14),(0,y-18),(6,y-14)],w,k); [risco(c,[(s*138,y-10),(s*166,y-18)],w,k) for s in(-1,1)]
    [risco(c,[(s*68-34,y-34),(s*68-12,y-48)],7,(255,255,255,.8)) for s in(-1,1)]
def boneco(c,t,fase=0.,amp=0.,olhar=(0,0),boca='reta',an=False,tomba=0.,pisca=0.,be=None,bd=None,frente=False,ocu=False,mao=True,cx=0.,cy=0.,ag=0.):   # be/bd: pontos do braco, do ombro a mao; frente: braco direito por cima do corpo
    y0=-10*abs(math.sin(fase))*amp; g=.52*math.sin(fase)*amp
    dir_=bd or ([(96,76),(140-60*math.sin(g),170),(120-110*math.sin(g),262)] if amp>=.1 else [(96,76),(142,170),(132,262)]); esq=be or ([(-104,76),(-140+60*math.sin(g),170),(-120+110*math.sin(g),262)] if amp>=.1 else [(-104,76),(-150,170),(-140,264)])
    def braco(P,q): tubo(c,[(x,y+y0) for x,y in P],62,q); (mao_punho(c,P[-1][0],P[-1][1]+y0+8,32,PN) if mao else None)
    for s in(1,-1):
        a=.52*math.sin(fase+(0 if s>0 else math.pi))*amp; hx=s*34; kx,ky=hx+150*math.sin(a),300+y0+140*math.cos(a); b=a-.55*max(0,math.sin(fase+(0 if s>0 else math.pi)+1.2))*amp; fx,fy=kx+140*math.sin(b),min(ky+136*math.cos(b),574); kx,ky,fx,fy=(hx+s*46+36,290+(284-ag)*.46,hx+s*34,574-ag) if ag else (kx,ky,fx,fy); tubo(c,[(hx,290+y0),(kx,ky),(fx,fy)],76,mc(PJ,INK,.16) if s>0 else PJ); pe(c,fx,fy+4,0 if amp<.1 else b*.6,t,.92,1)
        if s>0 and not frente: braco(dir_,mc(PJ,INK,.16))
    c.save(); c.translate(0,y0); forma(c,[(-74,0),(74,0),(136,42),(150,170),(140,330),(-140,330),(-150,170),(-136,42)],PJ,10,.12,lambda c:(cor(c,(58,98,184)),c.rectangle(80,-20,200,420),c.fill(),[elip(c,a,b,14,14,(255,226,120),0) for a,b in EST])); c.restore()
    braco(esq,PJ); tubo(c,[(0,20+y0),(0,-52+y0)],80,PN,10); forma(c,[(-86,2+y0),(-20,50+y0),(0,30+y0),(20,50+y0),(86,2+y0),(60,-22+y0),(-60,-22+y0)],(238,244,255),8,.1)
    c.save(); c.translate(cx,y0+cy); c.rotate(tomba); cabeca(c,t,olhar,17,'nada' if boca in('reta','torta') else boca,an,0.,pisca)
    if boca=='reta': risco(c,[(-34,-96),(34,-96)],9)
    if boca=='torta': risco(c,[(-36,-88),(-6,-98),(36,-104)],9)
    if ocu: aro(c)
    c.restore()
    if frente: braco(dir_,PJ)
def gatinho(c,x,y,e,t,ol=(0,0),alerta=0.,q=(120,112,140),pata=None,boca='nada',pisca=0.,rabo=1.,esp=1):   # gato sentado de frente; (x,y) = chao; pata: ponto para onde levanta a pata direita
    q2=mc(q,INK,.22); c.save(); c.translate(x,y); c.scale(e*esp,e); g=math.sin(t*2*math.pi/3.3)*rabo; tubo(c,[(70,-18),(130,-30-10*g),(150,-86-26*g),(128,-120-30*g)],24,q,9)
    forma(c,[(-78,0),(-86,-60),(-52,-130),(0,-150),(52,-130),(86,-60),(78,0)],q,10,.16,lambda c:(cor(c,(214,208,226)),c.new_path(),c.save(),c.translate(0,-62),c.scale(38,58),c.arc(0,0,1,0,7),c.restore(),c.fill())); [elip(c,s*34,-4,30,17,q,8) for s in(-1,1)]
    if pata: tubo(c,[(52,-92),((52+pata[0])/2+18,(-92+pata[1])/2+10),pata],30,q,8); elip(c,*pata,20,19,(214,208,226),7)
    c.translate(0,-176); [forma(c,[(s*64,-26),(s*(66+10*(1-alerta)),-88+26*(1-alerta)),(s*16,-56)],q,9,.03,lambda c,s=s:forma(c,[(s*54,-34),(s*60,-70+20*(1-alerta)),(s*28,-52)],(255,170,180),0,.03)) for s in(-1,1)]; elip(c,0,0,82,64,q,10); [risco(c,[(k*16,-58),(k*13,-40)],7,q2) for k in(-1,0,1)]
    for s in(-1,1):
        if pisca>.5: risco(c,[(s*34-18,-2),(s*34,8),(s*34+18,-2)],8)
        else: elip(c,s*34,-4,23,25,(206,240,120),7); elip(c,s*34+ol[0]*11,-4+ol[1]*11,6+9*alerta,15+3*alerta,INK,0); elip(c,s*34+ol[0]*11-4,-11+ol[1]*11,4,4,(255,255,255),0)
    elip(c,0,20,8,6,(255,150,160),5); [risco(c,[(s*44,20+k*9),(s*98,12+k*14)],4) for s in(-1,1) for k in(0,1)]
    if boca=='mia': elip(c,0,40,11,13,(150,30,60),6)
    else: risco(c,[(-16,32),(-6,38),(0,30),(6,38),(16,32)],6)
    c.restore()
_mk={}
def marca(lado):   # logo animada (1,95 s, depois parada), ja no tamanho; BGRA multiplicado
    if lado not in _mk:
        r=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-t','1.95','-i',T0[:-7]+'/assets/marca/marca_animada_eco.webm','-vf',f'fps=30,scale={lado}:{lado}:flags=area','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True,check=True).stdout; a=np.frombuffer(r,np.uint8).reshape(-1,lado,lado,4).copy(); a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8); _mk[lado]=a
    return _mk[lado]
def poe_marca(im,x,y,w,h,lado,t):   # logo dentro de um quadro (x,y,w,h), com o meio do desenho no meio do quadro; o que passa da moldura e cortado
    F=marca(lado); l=F[min(len(F)-1,int(t*30+.5))]; ox,oy=w//2-lado//2,h//2-int(lado*.40); d=np.zeros((h,w,4),np.uint8); a,b=max(0,oy),max(0,ox); e,f=min(h,oy+lado),min(w,ox+lado); d[a:e,b:f]=l[a-oy:e-oy,b-ox:f-ox]; im[y:y+h,x:x+w]=poe(im[y:y+h,x:x+w],d); return im
def cena_7(quadro,argv=sys.argv):
    m,o=argv[1:3]
    if m in('folha','grande'):
        import time; t0=time.time(); sz,n=((360,640),6) if m=='folha' else ((720,1280),2); F=[cv2.resize(quadro(float(t)),sz,interpolation=cv2.INTER_AREA) for t in argv[3:]]; print(round((time.time()-t0)/len(F),2),'s por quadro'); F+=[F[0]*0]*(-len(F)%n); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]),[1,86])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        [p.stdin.write(np.ascontiguousarray(quadro(i/30)).tobytes()) for i in range(NQ)]; p.stdin.close(); assert p.wait()==0; print('OK',o)
