import sys; sys.argv=['x','n']
import render as V, numpy as np, cv2
from PIL import Image,ImageDraw,ImageFilter
W,H=1280,720; A=(232,170,72); C=V.COR
def sombra(im,fn,b=14,k=1.0):
    s=Image.new('L',im.size,0); fn(ImageDraw.Draw(s),255); s=s.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(b)).point(lambda v:int(v*k)); im.paste((4,5,8),(0,0),s)
# A: folha de outubro de 1582 com o buraco
bg=Image.open('/tmp/lf/src/c169752.jpg').convert('RGB'); w,h=bg.size; bg=bg.crop((int(w*.2),int(h*.42),int(w*.85),int(h*.42)+int(w*.65*H/W))).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
a=V.trata(np.asarray(bg).copy(),V.lut(.42),.55,np.full((H,W,3),255,np.uint8)); im=Image.fromarray(a); d=ImageDraw.Draw(im)
d.text((640,112),'OUTUBRO DE 1582',font=V.corm(86,700),fill=C,anchor='ms')
f=V.corm(150,700); xs=[150,350,550]; 
for x,n in zip((130,300,470),(1,2,3)): d.text((x,330),str(n),font=f,fill=(196,184,160),anchor='ms')
g=V.corm(270,700)
sombra(im,lambda q,c:(q.text((690,372),'4',font=g,fill=c,anchor='ms'),q.text((1010,372),'15',font=g,fill=c,anchor='ms')))
d=ImageDraw.Draw(im); d.text((690,372),'4',font=g,fill=A,anchor='ms'); d.text((1010,372),'15',font=g,fill=A,anchor='ms')
for x,n in zip((130,300,470),(16,17,18)): pass
g=V.corm(178,700); sombra(im,lambda q,c:q.text((640,610),'CADÊ O DIA 5?',font=g,fill=c,anchor='ms'),18)
ImageDraw.Draw(im).text((640,610),'CADÊ O DIA 5?',font=g,fill=(255,250,238),anchor='ms'); im.save('miniatura_a.jpg',quality=92)
# B: papa e vela apagada
p=Image.open('/tmp/lf/src/r200419748.jpg').convert('RGB'); w,h=p.size; cw=int(w*.62); p=p.crop((int(w*.06),int(h*.12),int(w*.06)+cw,int(h*.12)+int(cw*H/W))).resize((W,H),Image.LANCZOS)
y,x=np.mgrid[0:H,0:W].astype(np.float32); m=np.clip(1.15-np.sqrt(((x-900)/620)**2+((y-330)/520)**2),.0,1)**1.1
a=V.trata(np.asarray(p).copy(),V.lut(1.02),.8,np.dstack([(m*255).astype(np.uint8)]*3)); im=Image.fromarray(a)
g=V.corm(250,700); k=V.corm(150,700)
fn=lambda q,c:(q.text((60,300),'10 DIAS',font=V.corm(190,700),fill=c,anchor='ls'),q.text((60,440),'APAGADOS',font=V.corm(128,700),fill=c,anchor='ls'))
sombra(im,fn,20); q=ImageDraw.Draw(im); q.text((60,300),'10 DIAS',font=V.corm(190,700),fill=A,anchor='ls'); q.text((60,440),'APAGADOS',font=V.corm(128,700),fill=(255,250,238),anchor='ls'); im.save('miniatura_b.jpg',quality=92)
