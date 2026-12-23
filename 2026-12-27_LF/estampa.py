# estampa bootleg "OUTUBRO / 1582 TOUR": cena 1920x1080 (cheia) e camiseta 4500x5400 transparente. python3 estampa.py
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
P=os.path.dirname(os.path.abspath(__file__)); FD='/tmp/lf/fontes/'; PAP=(237,227,208); INK=(20,18,18); V=(226,62,30)
def arc(s,w=125,g=900): f=ImageFont.truetype(FD+'Archivo.ttf',s); f.set_variation_by_axes([g,w] if f.get_variation_axes()[0]['name'] in (b'Weight','Weight') else [w,g]); return f
def sg(s,g=700): f=ImageFont.truetype(FD+'SpaceGrotesk.ttf',s); f.set_variation_by_axes([g]); return f
got=lambda s:ImageFont.truetype(FD+'UnifrakturCook-Bold.ttf',s); mono=lambda s:ImageFont.truetype(FD+'IBMPlexMono-Medium.ttf',s)
def cabe(fn,t,w,s=600):
    return fn(int(s*w/fn(s).getlength(t)))
def reticula(w,h,cel,cor,claro=False):   # Gregorio XIII em pontos a 45 graus; claro=True: tinta clara em tecido escuro
    import cv2
    g=cv2.imread('/tmp/lf/src/r200419748.jpg',0); H0,W0=g.shape; cw=int(W0*.50); ch=int(cw*h/w); x0=int(W0*.29); y0=int(H0*.105); g=cv2.resize(g[y0:y0+ch,x0:x0+cw],(w,h),interpolation=cv2.INTER_AREA)
    g=cv2.GaussianBlur(g,(0,0),cel*.28); g=cv2.createCLAHE(3.2,(6,6)).apply(g); a=g.astype(np.float32)/255; a=a+.9*(a-cv2.GaussianBlur(a,(0,0),cel*2.2)); lo,hi=np.percentile(a,(3,95)); a=np.clip((a-lo)/(hi-lo),0,1); a=a*a*(3-2*a)
    y,x=np.mgrid[0:h,0:w].astype(np.float32); m=np.clip((1.0-np.sqrt(((x/w-.5)/.50)**2+((y/h-.47)/.55)**2))*4.5,0,1); k=(a if claro else 1-a)*m
    u=(x+y)/cel*2.2214; v=(x-y)/cel*2.2214; lim=.5+.25*(np.cos(u)+np.cos(v)); al=np.clip((k-lim)*cel*.42+.5,0,1)*(k>.05); return Image.fromarray(np.dstack([np.full((h,w),c,np.uint8) for c in cor]+[(al*255).astype(np.uint8)]),'RGBA')
def grade(d,x,y,w,ink,s):                # 1/10/1582 caiu numa segunda; do 4 (quinta) pula para o 15 (sexta)
    cw=w/7; ch=cw*.74; f=arc(int(cw*.44),100,850)
    for k,n in enumerate(('SEG','TER','QUA','QUI','SEX','SÁB','DOM')): d.text((x+cw*(k+.5),y),n,font=mono(int(cw*.20)),fill=ink,anchor='mm')
    d.line((x,y+cw*.2,x+w,y+cw*.2),fill=ink,width=max(2,int(5*s))); y0=y+cw*.2+ch*.55
    for r,L in enumerate(((1,2,3,4,15,16,17),range(18,25),range(25,32))):
        for k,n in enumerate(L):
            c=(x+cw*(k+.5),y0+r*ch)
            if n in(4,15): d.rounded_rectangle((c[0]-cw*.40,c[1]-ch*.42,c[0]+cw*.40,c[1]+ch*.42),int(cw*.08),fill=V)
            d.text(c,str(n),font=f,fill=(255,248,236) if n in(4,15) else ink,anchor='mm')
    return y0+2.5*ch
def par(d,x,y,w,t,f,cor,lh,centro=False):
    L=[];c=''
    for p in t.split():
        if f.getlength((c+' '+p).strip())>w: L.append(c); c=p
        else: c=(c+' '+p).strip()
    L.append(c)
    for l in L: d.text((x+(w/2 if centro else 0),y),l,font=f,fill=cor,anchor='ma' if centro else 'la'); y+=lh
    return y
CIT='“dormi quinta, acordei dez dias depois.”'
TXT='Em 1582, o papa Gregório XIII apagou dez dias do calendário para acertar as contas com o Sol. Em Roma, Madri e Lisboa, a noite do dia 4 terminou na manhã do dia 15.'
CAN='5  6  7  8  9  10  11  12  13  14'
def marca(im,x,y,l): m=Image.open(P+'/marca_eco_estatica.png').convert('RGBA').resize((l,l),Image.LANCZOS); im.paste(m,(int(x),int(y)),m)
def cena():
    im=Image.new('RGB',(1920,1080),PAP); d=ImageDraw.Draw(im); T='OUTUBRO'; f=cabe(arc,T,1780); h=int(f.size*.70)
    d.text((960,62),CIT,font=got(50),fill=INK,anchor='mm')
    yb=112+h; d.text((960,yb),T,font=f,fill=V,anchor='ms')
    for k in(2,1): contorno(im,(960,yb+int(h*.21*k)),T,f,3,(150,136,118) if k==1 else (200,187,165))
    d.text((960,yb),T,font=f,fill=V,anchor='ms')
    r=reticula(700,790,8,INK); im.paste(r,(22,290),r)
    X=745; W=1110; yy=grade(d,X,yb+122,W,INK,1)
    d.text((X,yy+34),'1582 TOUR',font=arc(50),fill=V,anchor='lm'); d.text((X+W,yy+34),'10 DATAS CANCELADAS',font=arc(34,110),fill=INK,anchor='rm')
    f2=mono(39); d.text((X,yy+92),CAN,font=f2,fill=INK,anchor='lm'); d.line((X-6,yy+94,X+f2.getlength(CAN)+6,yy+94),fill=V,width=6)
    par(d,X,yy+132,W-150,TXT,sg(24,600),INK,32); marca(im,X+W-118,yy+122,112); im.save(P+'/estampa_cena_1920x1080.png'); return im
def contorno(im,xy,t,f,lw,cor):
    m=Image.new('L',im.size); a=ImageDraw.Draw(m); a.text(xy,t,font=f,fill=255,stroke_width=lw,anchor='ms'); a.text(xy,t,font=f,fill=0,anchor='ms'); im.paste(cor+((255,) if im.mode=='RGBA' else ()),(0,0),m)
def camisa():                            # tecido escuro: tinta clara
    C=(242,239,232); im=Image.new('RGBA',(4500,5400),(0,0,0,0)); T='OUTUBRO'; f=cabe(arc,T,4200); h=int(f.size*.70); d=ImageDraw.Draw(im)
    d.text((2250,170),CIT,font=got(190),fill=C+(255,),anchor='mm'); yb=360+h
    for k,c in((3,(70,68,66)),(2,(110,107,103)),(1,(170,166,160))): contorno(im,(2250,yb+k*int(h*.62)),T,f,8,c)
    r=reticula(2700,2700,30,C,True)
    im.alpha_composite(r,(900,yb-120)); d=ImageDraw.Draw(im); d.text((2250,yb),T,font=f,fill=V+(255,),anchor='ms')
    yy=grade(d,500,yb+2560,3500,C+(255,),3); d.text((500,yy+110),'1582 TOUR',font=arc(170),fill=V+(255,),anchor='lm'); d.text((4000,yy+110),'10 DATAS CANCELADAS',font=arc(112,110),fill=C+(255,),anchor='rm')
    f2=cabe(mono,CAN,3500); d.text((500,yy+290),CAN,font=f2,fill=C+(255,),anchor='lm'); d.line((480,yy+296,4020,yy+296),fill=V+(255,),width=18); print('fim',yy+296)
    if yy+640<5400: par(d,500,yy+420,3080,TXT,sg(72,600),C+(255,),94); marca(im,3660,yy+390,330)
    im.save(P+'/estampa_costas_4500x5400.png'); return im
if __name__=='__main__':
    a=cena(); b=camisa(); s=Image.new('RGB',(1920,1500),(28,28,30)); s.paste(a.resize((1280,720),Image.LANCZOS),(0,0)); b.thumbnail((640,768)); s.paste(b,(1280,0),b); s.crop((0,0,1920,770)).save('/tmp/lf/thumb/EST.jpg',quality=92)
