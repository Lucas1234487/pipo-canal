from com import *
S=2;W,H=1080*S,1920*S; rng=np.random.default_rng(7)
NAVY=(20,27,74);RED=(232,64,38);CR=(247,238,214);YE=(255,196,46)
im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
c=W//2
# amanhecer
d.rectangle([c,0,W,H],fill=RED)
import math
sx,sy=c,1130*S
for k in range(-14,15):
    a0=math.radians(-90+k*12-3);a1=math.radians(-90+k*12+3);R=4200
    if k>=0: d.polygon([(sx,sy),(max(c,sx+R*math.cos(a0)),sy+R*math.sin(a0)),(sx+R*math.cos(a1),sy+R*math.sin(a1))],fill=(244,112,52))
d.pieslice([sx-520*S,sy-520*S,sx+520*S,sy+520*S],-90,90,fill=YE)
d.rectangle([0,0,c-1,H],fill=NAVY)
# fogos da noite
def fogo(x,y,r,col,n=26):
    for k in range(n):
        a=2*math.pi*k/n+rng.uniform(-.05,.05);rr=r*rng.uniform(.8,1.05)
        pts=[(x+rr*t*math.cos(a),y+rr*t*math.sin(a)+r*.18*t*t) for t in np.linspace(.18,1,12)]
        for i in range(11): d.line([pts[i],pts[i+1]],fill=col,width=int((2+4.5*i/11)*S))
        q=pts[-1];z=6*S;d.ellipse([q[0]-z,q[1]-z,q[0]+z,q[1]+z],fill=CR)
fogo(170*S,560*S,205*S,YE,30);fogo(395*S,430*S,120*S,(255,122,150),22);fogo(60*S,905*S,130*S,(120,200,235),24);fogo(300*S,880*S,95*S,CR,18)
for _ in range(130):
    x,y=rng.uniform(0,c),rng.uniform(0,1200*S);z=rng.uniform(1,3)*S;d.ellipse([x-z,y-z,x+z,y+z],fill=(150,165,215))
im.paste(NAVY,(0,0)) if 0 else None
# título
f=font('Anton',318*S);t='JANEIRO';b=d.textbbox((0,0),t,font=f);tw=b[2]-b[0]
L=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(L).text((-b[0],-b[1]),t,font=f,fill=255);L=L.resize((970*S,300*S))
off=((W-970*S)//2,96*S);im.paste((8,9,34),(off[0]+9*S,off[1]+11*S),L);im.paste(CR,off,L)
# cara dupla, moeda real
a=cv2.imread('/tmp/f/den.jpg')[250:1180,420:1420]
P=[(100,284),(118,262),(118,236),(136,232),(180,260),(205,262),(230,192),(250,192),(264,262),(296,260),(312,288),(332,214),(354,214),(356,244),(376,230),(398,238),(402,298),(436,326),(448,362),(464,408),(502,448),(482,468),(456,476),(438,487),(464,518),(464,536),(450,549),(472,570),(472,594),(442,627),(405,634),(372,628),(352,618),(352,650),(378,692),(388,720),(413,726),(413,740),(196,740),(194,728),(216,705),(236,662),(240,630),(208,644),(160,655),(130,643),(92,638),(88,612),(124,598),(98,580),(94,564),(108,551),(94,535),(104,518),(118,503),(68,496),(66,478),(93,466),(103,410),(112,382),(130,358),(134,338),(116,312)]
x0,x1,y0,y1=60,508,186,746;sc=780*S/(x1-x0)
g=cv2.cvtColor(a[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY)
g=cv2.createCLAHE(2.2,(4,4)).apply(g)
g=cv2.resize(g,None,fx=sc,fy=sc,interpolation=cv2.INTER_LANCZOS4).astype('float32')
g=g+.7*(g-cv2.GaussianBlur(g,(0,0),14));g=np.clip((g-38)/(200-38),0,1)
lf=np.arange(g.shape[1])<(272-x0)*sc;g=np.where(lf[None],g**.72,g**.9)
h_,w_=g.shape
m=Image.new('L',(w_,h_),0);ImageDraw.Draw(m).polygon([((x-x0)*sc,(y-y0)*sc) for x,y in P],fill=255)
m=m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:255 if v>127 else 0).filter(ImageFilter.GaussianBlur(1.5))
# retícula a 45 graus
yy,xx=np.mgrid[0:h_,0:w_];p=5.2*S;u=(xx+yy)/1.4142*2*np.pi/p;v=(xx-yy)/1.4142*2*np.pi/p
ht=(np.cos(u)+np.cos(v))/4+.5
k=np.clip((g*1.0-(ht*.62+.14))*5+.5,0,1)[...,None]
mix=np.clip(k*.5+g[...,None]*.5,0,1)
col=lambda A,B:np.array(A)*(1-mix)+np.array(B)*mix
seam=int((272-x0)*sc)
out=np.where((xx<seam)[...,None],col((9,14,52),(176,212,244)),col((92,14,20),(255,232,176))).astype('uint8')
hd=Image.fromarray(np.dstack([out,np.array(m)]),'RGBA')
# arco de Jano, Piranesi: o vão fica no eixo da virada
q=cv2.imread('/tmp/f/pir.jpg')[36:1396,20:2810]
gq=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY)
ink=(cv2.GaussianBlur(gq,(0,0),4)<190).astype('uint8');ink[:12]=0
ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)));ink=cv2.morphologyEx(ink,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13)))
ink[-80:]=1
n,l,s,_=cv2.connectedComponentsWithStats(ink);mk=(l==1+np.argmax(s[1:,4])).astype('uint8')
n,l,s,_=cv2.connectedComponentsWithStats(1-mk)
for i in range(1,n):
    if s[i][4]<90000 : mk[l==i]=1
mk=mk*255
s2=.53*S;AX=int(540*S-1490*s2)
qq=cv2.resize(q,None,fx=s2,fy=s2,interpolation=cv2.INTER_AREA if s2<1 else cv2.INTER_CUBIC);mk=cv2.resize(mk,(qq.shape[1],qq.shape[0]))
gg=np.clip((cv2.cvtColor(qq,cv2.COLOR_BGR2GRAY).astype('float32')-50)/(215-50),0,1)[...,None]
xx2=np.arange(qq.shape[1])[None,:,None]+AX
o2=np.where(xx2<c,np.array((14,18,60))*(1-gg)+np.array((170,196,236))*gg,np.array((70,14,20))*(1-gg)+np.array((255,214,140))*gg).astype('uint8')
arc=Image.fromarray(np.dstack([o2,np.where(cv2.GaussianBlur(mk,(0,0),3)>127,255,0).astype('uint8')]),'RGBA')
ay=H-arc.height+12*S
base=Image.new('RGB',(W,H));base.paste(im)
sticker(base,hd,((W-hd.width)//2+0,318*S),border=9*S,off=(8*S,14*S),blur=20*S)
ARC=lambda:sticker(base,arc,(AX,ay),border=5*S,off=(0,-6*S),blur=16*S)
ARC()
# folhinhas
def folha(dia,mes,ano,cor,rot):
    w,h=270*S,330*S;f=Image.new('RGBA',(w,h),(252,248,236,255));z=ImageDraw.Draw(f)
    z.rectangle([0,0,w,74*S],fill=cor)
    for k in (.25,.75): z.ellipse([w*k-9*S,16*S,w*k+9*S,34*S],fill=(30,24,30))
    z.text((w/2,46*S),mes,font=font('Archivo Black',40*S),fill=(255,250,238),anchor='mm')
    z.text((w/2,172*S),dia,font=font('Anton',178*S),fill=cor,anchor='mm')
    z.text((w/2,292*S),ano,font=font('Archivo Black',46*S),fill=(30,24,40),anchor='mm')
    return f.rotate(rot,expand=True,resample=3)
sticker(base,folha('31','DEZ','2026',(32,48,130),7),(26*S,1195*S),border=0,off=(8*S,14*S),blur=16*S)
r=folha('1','JAN','2027',(214,44,30),-6);sticker(base,r,(W-28*S-r.width,1195*S),border=0,off=(8*S,14*S),blur=16*S)
# Pipo no vão do arco
pp=pipo();ph=150*S;pp=pp.resize((int(pp.width*ph/pp.height),ph),3)
PX=globals().get('PX',(868,1072));sticker(base,pp,(PX[0]*S,PX[1]*S),border=4*S,off=(4*S,5*S),blur=8*S)
# grão de papel
nz=np.repeat(cv2.GaussianBlur(rng.normal(0,1,(H//2,W//2)).astype('float32'),(0,0),.8)[...,None],3,2);nz=cv2.resize(nz,(W,H))
A=np.asarray(base);A=np.clip(A+nz*9,0,255).astype('uint8')
Image.fromarray(A).resize((1080,1920),3).save('d3.jpg',quality=93)
