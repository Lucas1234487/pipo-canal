# Montador do longo 16:9: mesa de papel com fotos, videos e pecas de museu, portas entre capitulos e os 3 trechos proprios.
# python3 longo.py lista | folha 12.5,40,... [escala colunas] | parte N | partes
import os; os.environ['LONGO16']='1'
import sys,json,math,subprocess
import numpy as np,cv2
import papel as PP
from papel import *
P0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,P0); B='/tmp/la01'; SRC=B+'/src/'; FPS=30
from roteiro_fonte import CENAS,CAPS
from edl import EDL
R=json.load(open(P0+'/roteiro.json')); RL=R['lines']; TT=json.load(open(B+'/work/timing.json')); L=TT['lines']; NL=len(L)-1   # a ultima fala vem pronta do encerramento
FECHO=11.0; FIMC=round((L[NL-1]['start']+L[NL-1]['dur']+.9)*FPS)/FPS; TOTAL=FIMC+FECHO
bounds=[0.]+[round((L[i]['start']-.12)*FPS)/FPS for i in range(1,NL)]+[FIMC]
DENTRO={i:k for k,(a,b) in CENAS.items() for i in range(a,b+1)}; CART=[]   # (fecha, abre, capitulo novo)
for i in range(NL-1):
    if RL[i+1]['cap']!=RL[i]['cap'] and RL[i]['cap']>0: CART.append((L[i]['start']+L[i]['dur']+.35,bounds[i+1],RL[i+1]['cap']))
SH=[]
for i in range(NL):
    if i in DENTRO: continue
    a,b=bounds[i],bounds[i+1]; e=next((c[0]+.5 for c in CART if a<c[0]<b),b); E_=EDL[RL[i]['trecho']]; s=sum(x[0] for x in E_); t=a
    for j,(w,tp,m,o) in enumerate(E_): t2=t+(e-a)*w/s; SH.append(dict(a=t,b=b if j==len(E_)-1 else t2,tp=tp,m=m,o=o,i=i,cap=RL[i]['cap'],n=len(SH))); t=t2
FUNDO={1:((24,33,84),(255,196,46)),2:((190,128,74),(28,84,150)),3:((150,34,32),(247,214,140)),4:((196,168,122),(132,46,38)),5:((26,112,106),(255,206,84)),7:((226,140,58),(22,52,110))}
PORTA={2:(24,72,140),3:(96,24,30),4:(92,58,34),5:(18,84,82),6:(196,60,40),7:(22,40,92)}
CLARO=(255,250,238); ESCU=(28,24,40)
_mem={}
def mem(k,f):
    if k not in _mem: _mem[k]=f()
    return _mem[k]
# ---------- recortes de papel
def tira(t,h,cor,tinta,fn='Archivo Black',pad=26):
    f=fonte(fn,h*.62*S); w=f.getlength(t)/S+2*pad; r=folha(w,h,cor,0,lambda im,d:d.text((im.width/2,im.height*.51),t,font=f,fill=tinta,anchor='mm')); n=r.a.shape[1]; rr=np.random.default_rng(len(t)); j=r.a.shape[0]
    for s in(0,1):
        e=np.interp(np.arange(j),np.linspace(0,j,9),rr.uniform(0,9*S,9))
        for y in range(j): r.a[y,slice(0,int(e[y])) if s==0 else slice(n-int(e[y]),n)]=0
    return r
def borda_tesoura(img,ma,b): pd=int(b*1.0)+4; img=np.pad(img,((pd,pd),(pd,pd),(0,0))); ma=np.pad(ma,pd); e=cv2.dilate(ma,cv2.getStructuringElement(2,(2*b+1,)*2)); e=np.where(cv2.GaussianBlur(e,(0,0),b*.5)>127,255,0).astype(np.uint8); f=ma[...,None]/255.; return img*f+np.float32(CLARO)*(1-f),cv2.GaussianBlur(e,(0,0),.9)
def objeto(n,alt):
    if n=='moeda_jano':
        d=cv2.imread(SRC+'den3.jpg')[230:1200,215:1190]; fm=(np.abs(d.astype(int)-cv2.imread(SRC+'den3.jpg')[20,20].astype(int)).sum(2)>26).astype(np.uint8); fm=cv2.morphologyEx(cv2.morphologyEx(fm,3,np.ones((41,41),np.uint8)),2,np.ones((21,21),np.uint8)); cs,_=cv2.findContours(fm,0,1); fm[:]=0; cv2.drawContours(fm,[max(cs,key=cv2.contourArea)],-1,255,-1); a=np.dstack([d,cv2.GaussianBlur(fm,(0,0),2)])
    elif n.startswith('rec_'): a=cv2.imread(SRC+n+'.png',-1)
    else: d=cv2.imread(SRC+n+'.jpg'); a=np.dstack([d,np.full(d.shape[:2],255,np.uint8)])
    k=alt*S/a.shape[0]; k=min(k,1150*S/a.shape[1]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); c,e=borda_tesoura(a[...,2::-1].astype(np.float32),a[...,3],int(7*S)); return Rec(np.clip(c,0,255),e)
BO=26
class Impresso:   # foto ou video dentro de uma copia com margem branca
    def __init__(s,mw,mh): s.mw,s.mh=mw,mh; c=np.full((mh+2*BO,mw+2*BO,3),CLARO,np.uint8); a=np.full(c.shape[:2],255,np.uint8); a[:2]=a[-2:]=0; a[:,:2]=a[:,-2:]=0; s.r=Rec(c,a,s_=1.)
    def poe(s,f): s.r.c[BO:BO+s.mh,BO:BO+s.mw]=f
LUTM=np.clip(((np.arange(256)/255.)[:,None]**np.float32([.96,1.0,1.05])*.97+.012)*255,0,255).astype(np.uint8).reshape(256,1,3)
class Video:
    def __init__(s,m,ini,w,h):
        s.w,s.h=w,h; s.p=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,ini):.3f}','-i',SRC+m+'.mp4','-an','-vf',f'fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,crop={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); s.k=-1; s.f=None; s.falta=0
    def ate(s,k):
        while s.k<k:
            b=s.p.stdout.read(s.w*s.h*3); s.k+=1
            if len(b)==s.w*s.h*3: s.f=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
            else: s.falta+=1; s.k=k
        return s.f
    def fim(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
def imagem(m): 
    a=cv2.imread(SRC+m+'.jpg')[...,::-1]; k=min(1.,4200/max(a.shape)); return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else a
def recorta(a,w,h,z,fx,fy):
    H0,W0=a.shape[:2]; b=max(w/W0,h/H0)*z; vw,vh=w/b,h/b; x=min(max(fx*W0-vw/2,0),W0-vw); y=min(max(fy*H0-vh/2,0),H0-vh)
    if b<.6: q=.5; a=mem(('meia',id(a)),lambda:cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); b*=2; x/=2; y/=2
    return cv2.warpAffine(a,np.float32([[b,0,-x*b],[0,b,-y*b]]),(w,h),flags=1 if b<1 else 2,borderMode=1)
VID={}; IMP={}
def copia(s,t):   # devolve o Rec do plano s no tempo t
    cheio=s['tp']=='F'; w,h=(1920,1080) if cheio else (1376,774); k=max(0,int(round((min(t,s['b'])-s['a'])*FPS))); im=IMP.setdefault(s['n'],Impresso(w,h)); im.e=.717 if cheio else 1.
    if t>s['b']+.03 and getattr(im,'pronto',0): return im
    if s['m'][0]=='v':
        v=VID.get(s['n'])
        if v is None: v=VID[s['n']]=Video(s['m'],s['o'].get('s',0)+(k/FPS if k>3 else 0),w,h); s['k0']=k if k>3 else 0
        f=v.ate(k-s['k0']); 
        if f is None: raise SystemExit(f"video sem quadro {s['m']}")
    else:
        a=mem(('im',s['m']),lambda:imagem(s['m'])); o=s['o']; u=bz(min(1,max(0,(t-s['a'])/(s['b']-s['a']))))*.5+.5*min(1,max(0,(t-s['a'])/(s['b']-s['a']))); z0,z1=o.get('z',(1,1.15)); fa=o.get('f',(.5,.5)); fb=o.get('f2',fa); f=recorta(a,w,h,z0*(z1/z0)**u,fa[0]+(fb[0]-fa[0])*u,fa[1]+(fb[1]-fa[1])*u)
    im.poe(cv2.LUT(f,LUTM)); im.pronto=t>=s['b']-.04; return im
def pose(n): r=np.random.default_rng(1000+n); return 960+r.uniform(-46,46),500+r.uniform(-20,20),r.uniform(1.1,2.8)*(1 if n%2 else -1)
def solto():
    for n in list(VID):
        if n<ATUAL-1: VID.pop(n).fim()
    for n in list(IMP):
        if n<ATUAL-3: IMP.pop(n)
ATUAL=0
def pipo_():
    sys.path.insert(0,'/home/claude/pipo-canal/testes/ano_novo_direcoes/fonte'); import com; pp=com.pipo(); k=(150*S)/pp.height; pp=pp.resize((int(pp.width*k),int(150*S)),3); a=np.array(pp); r=Rec(*borda_tesoura(a[...,:3].astype(np.float32),a[...,3],int(5*S))); r.ay=r.a.shape[0]-6; return r
PIPO=pipo_(); BILH={1:'EU VOU…',2:'EU VOU…',3:'EU VOU?',4:'1. …',5:'SEGUNDA!',7:'COMEÇAR'}
def fundo(c): return mem(('f',c),lambda:folha(2300,1500,FUNDO[c][0],0,g=.045))
def raios(c):
    b=FUNDO[c][0]; cl=tuple(int(min(255,v*1.16+8)) for v in b); return mem(('r',c),lambda:svg(2600,2600,''.join(f'<path d="M1300 1300 L{1300+1900*math.cos(math.radians(a)):.0f} {1300+1900*math.sin(math.radians(a)):.0f} L{1300+1900*math.cos(math.radians(a+7.5)):.0f} {1300+1900*math.sin(math.radians(a+7.5)):.0f}Z" fill="rgb{cl}"/>' for a in range(0,360,15)),0.))
def cola(Q,r,x,y,t,a,g=0,z=30,e=1.,fim=9e9,esp=0,alto=480):
    if t<a-.17 or t>fim+.5: return
    u=min(1.,max(0,(t-a+.17)/.17)); zz=z+(1-u*u)*alto; dy=0; gg=g+(1-u)*14
    if t>fim: d=t-fim; dy=1900*d*d; gg+=70*d
    Q.poe(r,M(x,y+dy,gg+.7*math.sin(t*2.1+x),e),zz,.75,esp)
Q=Mesa((.62,.9)); YG,XG=np.mgrid[0:270,0:480].astype(np.float32)
def porta_luz(t):   # luz de uma porta entreaberta andando pela mesa
    x=(np.float32(XG)-(-60+((t*9)%640)))-(YG-135)*.34; w=74+10*math.sin(t*.4); g=np.clip((w-np.abs(x))/16,0,1); g*=1-.55*np.clip((4.5-np.abs(x))/3,0,1)*1.; return cv2.GaussianBlur(.58+.55*g,(0,0),3.5)
PALA=lambda i:L[i]['words']
def palavra_t(i,w,n=0): k=[x[1] for x in PALA(i) if x[0].lower().strip('.,:?!')==w]; return k[min(n,len(k)-1)]
def num(t,h,c): return mem(('n',t,h,c),lambda:letra(t,h,c,'Anton',None,6))
def T_(t,h,cor=CLARO,tinta=ESCU): return mem(('t',t,h,cor,tinta),lambda:tira(t,h,cor,tinta))
SEC=mem('dummy',lambda:0)
def especial(s,t):
    c=s['cap']; ac=FUNDO[c][1]; a=s['a']; u=t-a
    if s['tp']=='R':
        lado=1 if s['o'].get('lado') else -1; X=960-lado*0+lado*250; ob=mem(('o',s['m']),lambda:objeto(s['m'],760)); base=mem(('base',c),lambda:folha(1500,830,ac,0,g=.04)); g=1.6*(1 if s['n']%2 else -1); cola(Q,base,960,500,t,a+.12,g,24); 
        disco=mem(('d',c),lambda:svg(760,760,'<circle cx="380" cy="380" r="372" fill="rgb%s"/>'%(tuple(int(v*.82) for v in ac),))); cola(Q,disco,X,500,t,a+.2,0,28,1+.02*math.sin(t*2)); cola(Q,ob,X,498,t,a+.38,-lado*3+2.2*math.sin(t*.9),64,(1.0+.035*min(8,u)/4),esp=0,alto=620)
        if 'tag' in s['o']: cola(Q,T_(s['o']['tag'],62),960-lado*330,770,t,a+.75,-2,70,1.)
    elif s['tp']=='L':
        for k,(m,y,d) in enumerate((('m322586',300,1),('m322585',705,-1))):
            r=mem(('lp',m),lambda m=m:(lambda im:Rec(*borda_tesoura(im.astype(np.float32),np.full(im.shape[:2],255,np.uint8),10),s_=S))(cv2.resize(imagem(m),(int(900*S),int(390*S)),interpolation=cv2.INTER_AREA)))
            for j in range(-2,4): Q.poe(r,M(960+j*980+d*(u*120-200)+(k*300),y,.8*d+.6*math.sin(t+j),1.),40,.75)
    elif s['tp']=='N':
        pg=mem('pag',lambda:folha(1180,860,(250,243,226),4,lambda im,d:[d.line((60*S,(y)*S,1120*S,y*S),fill=(206,196,176),width=int(2*S)) for y in range(200,850,92)],g=.03)); cola(Q,pg,960,500,t,a+.12,-1.6,30); i=s['i']; esc=lambda tx,h,cor:mem(('m',tx,cor),lambda:(lambda f:(lambda w:svgt(tx,f,w,h,cor))(f.getlength(tx)/S))(fonte('/tmp/lf/fontes/CormorantGaramond-Italic%5Bwght%5D.ttf',h*S)))
        for tx,h,cor,x,y,ta in(('Resoluções',150,(60,34,24),960,165,a+.45),('O que não farei mais',92,(140,40,34),900,345,palavra_t(i,'faria')-.25),('O que tentarei fazer',92,(24,84,70),900,625,palavra_t(i,'tentaria')-.25)):
            if t>ta: escreve(Q,esc(tx,h,cor),x,y,min(1,(t-ta)/.7),44)
        for k in range(2):
            for j,(ta,cor) in enumerate(((palavra_t(i,'faria')+.4,(140,40,34)),(palavra_t(i,'tentaria')+.3,(24,84,70)))):
                q=min(1,max(0,(t-ta-k*.35)/.5)); r=mem(('ln',k,cor),lambda:svg(620,40,f'<path d="M6 24 C120 {8+k*8} 220 34 340 20 S540 {30-k*6} 612 18" stroke="rgb{cor}" stroke-width="7" fill="none" stroke-linecap="round"/>'))
                if q>0: escreve(Q,r,830,435+j*280+k*85,q,44)
    elif s['tp']=='C':
        i=s['i']; ts=[palavra_t(i,'ano')-.1,palavra_t(i,'mês')-.1,palavra_t(i,'semana')-.1]
        for k,(tp,cor,d,ta) in enumerate(zip(('ANO','MÊS','SEMANA'),((214,44,30),(36,96,176),(232,150,30)),('1/1','DIA 1','SEG'),ts)):
            def pg(im,dr,tp=tp,cor=cor,d=d): w,h=im.size; dr.rectangle((0,0,w,120*S),fill=cor); dr.text((w/2,62*S),tp,font=fonte('Archivo Black',66*S),fill=CLARO,anchor='mm'); dr.text((w/2,330*S),d,font=fonte('Anton',(230 if len(d)<4 else 170)*S),fill=cor,anchor='mm')
            r=mem(('cal',k),lambda:folha(480,540,(252,248,236),4,pg)); cola(Q,r,410+k*550,480+[0,-24,10][k],t,ta,[-4,2,5][k],40+k*4)
            if t>ta+.3: Q.poe(mem('seta',lambda:svg(110,130,'<path d="M55 6 L104 66 H74 V124 H36 V66 H6Z" fill="#1c9a62"/>')),M(590+k*550,250-14*abs(math.sin(t*4+k)),8,mola(t,ta+.3)),70,.7,5)
    elif s['tp']=='B':
        i=s['i']; pg=mem('pgb',lambda:folha(1420,850,(252,247,234),0,g=.03)); cola(Q,pg,960,490,t,a+.12,-1,30)
        Q.poe(T_('AINDA FIRMES DEPOIS DE 6 MESES',66,FUNDO[c][0],CLARO),M(960,142,-1),44,.5)
        for k,(v,cor,x,ta,lb) in enumerate(((46,(20,146,92),640,palavra_t(i,'quarenta'),'PROMETERAM'),(4,(214,44,36),1280,palavra_t(i,'quatro'),'QUERIAM MUDAR, MAS NÃO PROMETERAM'))):
            q=sai(ta-.1,ta+.8,t); n=int(round(v*q)); ti=mem(('tb',k),lambda:folha(300,12,cor,2))
            for j in range(n): Q.poe(ti,M(x+[0,3,-3,2][j%4],800-j*9.6,[0,.6,-.5][j%3]),40+(j%2)*3,.35,raio=3)
            if n: Q.poe(num(f'{v}%',130,cor),M(x,800-n*9.6-84,2*math.sin(t*2+k),mola(t,ta+.5,.4)+.001),60,.8,7)
            Q.poe(T_(lb,48 if k==0 else 44,CLARO,cor),M(x+(0 if k==0 else 40),862,0),46,.4)
def svgt(tx,f,w,h,cor):
    im=Image.new('L',(int(w*S)+30,int(h*1.5*S)),0); ImageDraw.Draw(im).text((15,h*1.05*S),tx,font=f,fill=255,anchor='ls'); a=np.asarray(im); return Rec(np.broadcast_to(np.uint8(cor),(*a.shape,3)).copy(),a)
def escreve(Q,r,x,y,u,z):   # aparece da esquerda para a direita, como tinta
    if u<1: q=Rec(r.c,r.a.copy()); q.a[:,int(q.a.shape[1]*u):]=0; r=q
    Q.poe(r,M(x,y,-1.6),z,0)
TX=[]
for i in range(NL):
    q=RL[i].get('tela')
    if q and i not in DENTRO: TX.append((L[i]['start']+.35,min(bounds[i+1],next((c[0] for c in CART if bounds[i]<c[0]<bounds[i+1]),9e9))-.15,q['pt'],q.get('sub'),i))
def telas(t):
    for a,b,p,s,i in TX:
        if not a-.2<=t<b+.5 or RL[i]['trecho'] in('C5T9','C5T3'): continue
        a=palavra_t(i,'oitenta')-.1 if p=='83%' else palavra_t(i,'votum')-.1 if p=='votum' else a; c=RL[i]['cap']; ac=FUNDO[c][1]
        pl=next((x for x in SH if x['a']<=t<x['b']),None); x=1330 if (pl and pl['tp']=='R' and not pl['o'].get('lado')) else 600
        if p[0].isdigit() and p.endswith('%'): cola(Q,num(p,250,ac),x,640,t,a,-4,90,1.,b,9)
        else: cola(Q,T_(p.upper(),104 if len(p)<18 else 84,ac if sum(ac)>330 else CLARO,ESCU if sum(ac)>330 else ac),x,742,t,a,-3,90,1.,b)
        if s: cola(Q,T_(s.upper(),54 if len(s)<34 else 44,CLARO,ESCU),x+30,838,t,a+.25,-1.5,96,1.,b+.05)
    i=14; a=palavra_t(i,'justo')-.1; b=CART[0][0]-.1
    if a-.2<t<b+.5: cola(Q,T_('POR QUE JUSTO',150,FUNDO[1][1]),760,390,t,a,-4,90,1.,b); cola(Q,T_('NESSA NOITE?',190,CLARO,(190,40,34)),1050,590,t,a+.42,-2,100,1.,b+.05)
def acervo(t):
    global ATUAL
    k=max(j for j,s in enumerate(SH) if s['a']<=t+1e-6); s=SH[k]; ATUAL=k; solto(); c=s['cap']; d=t-s['a']; hit=(9 if s['tp']!='F' else 5)*math.exp(-max(0,d-.16)*9)*math.sin(max(0,d-.16)*52) if d>.16 else 0; px,py,_=pose(k); pr=(t-s['a'])/(s['b']-s['a']); z=1.0+.045*pr
    Q.abre(960+(px-960)*.35+hit+6*math.sin(t*.5),540+hit*.6+5*math.sin(t*.43),z,.5*math.sin(t*.37)+hit*.03); Q.poe(fundo(c),M(960,540),-90,0); Q.poe(raios(c),M(960,500,t*2.2),-90,0,alfa=.55)
    ant=[j for j in range(max(0,k-3),k) if SH[j]['cap']==c and SH[j]['i'] not in DENTRO and SH[j]['i']>s['i']-3]
    for j in ant:
        o=SH[j]
        if o['tp'] in('P','F') and j in IMP: x,y,g=pose(j); im=copia(o,t); Q.poe(im.r,M(x,y,g,im.e),8+3*(j-k+3),.5)
        elif o['tp']=='R' and d<.45: pass
    if s['tp'] in('P','F'):
        im=copia(s,t); x,y,g=pose(k); u=min(1,max(0,(d+.0)/.17)); e=im.e*(1+.02*pr); zz=22+(1-u*u)*520
        if s['tp']=='F': q=bz(min(1,max(0,(d-.55)/.9))); e=im.e*(1-q)+1.045*q*(1+.035*pr); x=x+(960-x)*q; y=y+(540-y)*q; g*=1-q; zz+=30*q
        Q.poe(im.r,M(x,y,g+(1-u)*13*(1 if k%2 else -1),e),zz,.8)
    else: especial(s,t)
    telas(t); pipo(t,c,k)
    g=porta_luz(t); im=Q.fecha(g,np.array((1.02,.95,.84)),np.array((.33,.34,.38)),1.0); return im
INI={c:min(s['a'] for s in SH if s['cap']==c) for c in FUNDO}
def pipo(t,c,k):   # historia: ela anda pela borda com um bilhete; no fim, a palavra
    u=t-INI[c]; s=SH[k]; d=t-s['a']; pu=46*math.sin(min(1,max(0,(d-.12)/.42))*math.pi) if .12<=d<.54 else 0; lado=1 if (k//3)%2 else 0; alvo=[150,1772][lado]; ant=[150,1772][1 if ((k-1)//3)%2 else 0]; q=min(1,d/1.5); x=ant+(alvo-ant)*bz(q); an=alvo!=ant and q<1; y=1066-pu-(9*abs(math.sin(t*12)) if an else 0); g=7*math.sin(t*12) if an else 2.4*math.sin(t*2.5)
    Q.poe(PIPO,M(x,y,g,.92),120,.7); Q.poe(T_(BILH[c],44,CLARO,(190,40,34) if c!=7 else (20,146,92)),M(x+(6 if x<960 else -6),y-172,4*math.sin(t*2.2),.95),128,.6)
# ---------- portas
def porta_im(c,tit):
    def f():
        q=Mesa((.62,.9)); q.abre(960,540,1.); cor=PORTA[c]
        def tab(im,d):
            for x in range(0,960,120): d.line((x*S,0,x*S,1080*S),fill=tuple(int(v*.55) for v in cor),width=int(6*S))
        for x in(480,1440): q.poe(mem(('tab',c),lambda:folha(960,1080,cor,0,tab,g=.06)),M(x,540),0,0)
        for y in(150,900):
            q.poe(folha(1920,64,(222,160,60),0,g=.05),M(960,y),16,.8)
            for x in range(60,1920,120): q.poe(mem('cravo',lambda:relevo(np.asarray((lambda i:(ImageDraw.Draw(i).ellipse((2,2,40*S-2,40*S-2),fill=255),i)[1])(Image.new('L',(int(40*S),int(40*S))))),(255,226,150),9)),M(x,y),22,.8)
        for x in(890,1030): q.poe(mem('arg',lambda:svg(90,130,'<circle cx="45" cy="78" r="34" fill="none" stroke="#ffd66e" stroke-width="14"/><circle cx="45" cy="30" r="22" fill="#ffd66e"/>')),M(x,560),30,.8)
        if tit: q.poe(T_(str(c),150,(255,206,84)),M(960,372,-3),46,.8); q.poe(T_(CAPS[c].upper(),128,CLARO,ESCU),M(960,560,-1.5),52,.85)
        return q.fecha(mem('gp',lambda:(1.06-.5*np.hypot((XG-240)/480,(YG-110)/270)).astype(np.float32)),np.array((1.0,.93,.82)),np.array((.33,.34,.38)))
    return mem(('porta',c,tit),f)
def portas(im,t):
    for f,a,c in CART:
        aberta_depois=c not in(3,6); fim=a+(.42 if aberta_depois else 0)
        if not f<=t<fim: continue
        ab=1-sai(f,f+.38,t)**1.6 if t<f+.4 else sm(a-.03,a+.42,t) if aberta_depois and t>a-.03 else 0.; tr_=t-f-.40; D=porta_im(c,t>f+.62); x=int(960*ab)
        if t<f+.4 and ab>0: x=int(960*ab)
        bal=int(5*math.exp(-max(0,tr_)*8)*math.sin(max(0,tr_)*60)) if tr_>0 else 0
        # folha esquerda ocupa [0,960-x], direita [960+x,1920]
        if x<960:
            im=im.copy(); w=960-x; som_=np.linspace(.45,1,60)[None,:,None]
            r=im[:,960-x:min(960,960-x+60)]; r[:]=(r*som_[:,:r.shape[1]]).astype(np.uint8); r=im[:,max(960,960+x-60):960+x]; r[:]=(r*som_[:,::-1][:,-r.shape[1]:] if r.shape[1] else r).astype(np.uint8)
            im[:,:w]=D[:,960-w:960]; im[:,1920-w:]=D[:,960:960+w]
        if bal: im=np.roll(im,bal,0)
        if x==0 and t<a-.0: cv2.line(im,(960,0),(960,1080),(14,10,16),5)
    return im
# ---------- legenda
LEG=[]
def corta(ws,mx=52):
    tx=' '.join(w[0] for w in ws)
    if len(tx)<=mx: return [ws]
    n=0; best=None
    for k,w in enumerate(ws[:-1]):
        n+=len(w[0])+1; d=abs(n-len(tx)/2)-(14 if w[0][-1] in ',:;' else 0)+(10 if len(w[0])<=3 else 0)
        if best is None or d<best[0]: best=(d,k+1)
    return corta(ws[:best[1]],mx)+corta(ws[best[1]:],mx)
for i in range(NL):
    ws=L[i]['words']; fr=[]; cur=[]
    for w in ws:
        cur.append(w)
        if w[0][-1] in '.?!': fr.append(cur); cur=[]
    if cur: fr.append(cur)
    jun=[]
    for f in fr:
        if jun and len(' '.join(x[0] for x in jun[-1]+f))<=44: jun[-1]=jun[-1]+f
        else: jun.append(f)
    for f in jun:
        for c in corta(f): LEG.append([c[0][1]-.05,c[-1][1]+c[-1][2]+.35,' '.join(x[0] for x in c)])
for a,b in zip(LEG,LEG[1:]): a[1]=min(a[1],b[0])
def leg_im(t):
    f=ImageFont.truetype('/home/claude/pipo-canal/testes/estilo_estampa/fontes/Archivo.ttf',43); f.set_variation_by_axes([720,100]); w=int(f.getlength(t))+56; im=Image.new('RGBA',(w,70),(16,14,30,205)); ImageDraw.Draw(im).text((w/2,36),t,font=f,fill=(255,250,238,255),anchor='mm'); return np.asarray(im)
def legenda(im,t):
    for a,b,x in LEG:
        if a<=t<b:
            s=mem(('leg',x),lambda:leg_im(x)); h,w=s.shape[:2]; X=960-w//2; Y=990; al=s[...,3:]/255.; r=im[Y:Y+h,X:X+w]; r[:]=(r*(1-al)+s[...,:3]*al).astype(np.uint8); break
    return im
CEN={}
def cena(k):
    if k not in CEN: CEN[k]=__import__({'tapa':'tapa_h','jano':'jano_h','palavra':'palavra_h'}[k])
    return CEN[k]
def quadro(t):
    i=max(j for j in range(NL) if bounds[j]<=t+1e-6); k=DENTRO.get(i)
    im=cena(k).quadro(t-bounds[CENAS[k][0]]) if k else acervo(t); im=np.ascontiguousarray(im)
    if not im.flags.writeable: im=im.copy()
    return legenda(portas(im,t),t)
# partes: cada cena propria e cada capitulo de acervo
CORT=sorted({0.,FIMC}|{bounds[a] for a,b in CENAS.values()}|{bounds[b+1] for a,b in CENAS.values()}|{CART[0][1],CART[3][1]}|{CART[2][1]})
PART=[(round(a*FPS),round(b*FPS)) for a,b in zip(CORT,CORT[1:])]
if __name__=='__main__':
    c=sys.argv[1]
    if c=='lista': [print(s['n'],round(s['a'],2),round(s['b']-s['a'],2),s['tp'],s['m'],RL[s['i']]['trecho']) for s in SH]; print('cartoes',[(round(a,2),round(b,2),c) for a,b,c in CART]); print('partes',PART,'total',TOTAL)
    elif c=='folha':
        import time; e=float(sys.argv[3]); n=int(sys.argv[4]); I=[]
        for x in sys.argv[2].split(','):
            for v in VID.values(): v.fim()
            VID.clear(); IMP.clear(); a=time.time(); t=float(x); k=max(j for j,s in enumerate(SH) if s['a']<=t) if t>=SH[0]['a'] else 0
            for j in range(max(0,k-2),k):
                if SH[j]['tp'] in 'PF' and SH[j]['cap']==SH[k]['cap']: copia(SH[j],SH[j]['b']-.02)
            f=quadro(t).copy(); cv2.putText(f,x,(20,60),0,1.8,(255,255,0),4); I.append(cv2.resize(f,None,fx=e,fy=e,interpolation=3)); print(x,round(time.time()-a,2),end=' ',flush=True)
        I+=[I[0]*0]*(-len(I)%n); cv2.imwrite(sys.argv[5] if len(sys.argv)>5 else B+'/folha_longo.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)])[...,::-1],[1,85])
    elif c=='parte':
        p=int(sys.argv[2]); f0,f1=PART[p]; os.makedirs(B+'/lp',exist_ok=True); o=f'{B}/lp/p{p:02d}'
        if os.path.exists(o+'.mkv'): print('ja',p); sys.exit()
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','1','-f','matroska',o+'.tmp'],stdin=subprocess.PIPE)
        for j in range(f0,f1):
            e.stdin.write(quadro(j/FPS).tobytes())
            if (j-f0)%150==0: print(p,j-f0,f1-f0,flush=True)
        e.stdin.close(); assert e.wait()==0; os.replace(o+'.tmp',o+'.mkv'); print('OK',p,flush=True)
