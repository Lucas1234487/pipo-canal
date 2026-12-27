# base do longo das vagas em 16:9: tempos da voz, legenda, placas, anuncio, tela do "aceita?" e linha de comando
import os; os.environ['L16']='1'
import sys,json,math,subprocess,unicodedata; F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[F+'/2027-01-03_LF',F+'/2027-01-11_SA',F+'/2027-01-10_SA',F+'/2027-01-08_SA',F+'/2026-12-30_SA',F+'/2027-01-09_SA',F+'/2027-01-06_SA',F+'/2026-12-28_SA']
from comum import *
from gente import *
import igreja as IG,cafe as CF
import base as _PB; _PB.W,_PB.H=W,H      # a Pipo recorta pela tela deitada
B='/tmp/pf'; RL=json.load(open(F+'/2027-01-03_LF/roteiro.json'))['lines']; TL=json.load(open(B+'/work/timing.json'))['lines']; FPS=30
I={r['id']:(l['start'],l['start']+l['dur'],l['words']) for r,l in zip(RL,TL)}; ORD=[r['id'] for r in RL]; TOTAL=TL[-1]['start']+TL[-1]['dur']+.9
ini=lambda i:0. if i==ORD[0] else round((I[i][0]-.12)*FPS)/FPS                       # corte: um pouco antes da fala
seg=lambda i:ini(ORD[ORD.index(i)+1]) if ORD.index(i)+1<len(ORD) else TOTAL
fim=lambda i:I[i][1]
norm=lambda s:''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if ch.isalnum())
def pal(i,s,n=0): L=[w[1] for w in I[i][2] if norm(w[0]).startswith(norm(s))]; return L[min(n,len(L)-1)]
def tag(tx,q=(214,60,66),z=44,qt=(255,255,255)):
    l=letra(tx,mont(900,z),qt); h,w=l.shape[:2]; s,c=S(w+54,h+28); ret(c,8,6,w+38,h+16,12,q,8); a=A(s); a[14:14+h,27:27+w]=poe_l(a[14:14+h,27:27+w],l); return a
def balao(LI,z=46,q=(255,255,255),qt=INK,rabo=1):
    P=[letra(l,mont(900,z),qt) for l in LI]; lh=int(z*1.2); w=max(p.shape[1] for p in P)+70; h=lh*len(P)+54; s,c=S(w+20,h+70); forma(c,[(w*.5+rabo*w*.12,h-8),(w*.5+rabo*w*.32,h-8),(w*.5+rabo*w*.36,h+54)],q,9,.02); ret(c,10,8,w,h,30,q,9); a=A(s)
    for i,p in enumerate(P): hh,ww=p.shape[:2]; y=34+i*lh+(lh-hh)//2; x=10+w//2-ww//2; a[y:y+hh,x:x+ww]=poe_l(a[y:y+hh,x:x+ww],p)
    return a
_fo={}
def fonte(n,z):
    if (n,z) not in _fo: _fo[n,z]=ImageFont.truetype(F+'/2027-01-03_LF/fontes/'+n,z)
    return _fo[n,z]
SLAB='AlfaSlabOne-Regular.ttf'
def _cabe(l,m): h,w=l.shape[:2]; return l if w<=m else cv2.resize(l,(int(m),max(1,int(h*m/w))),interpolation=cv2.INTER_AREA)
def centro(a,l,x,y): l=_cabe(l,2*min(x,a.shape[1]-x)-70); h,w=l.shape[:2]; x0,y0=int(x-w/2),int(y-h/2); a[y0:y0+h,x0:x0+w]=poe_l(a[y0:y0+h,x0:x0+w],l)
def esq(a,l,x,y): l=_cabe(l,a.shape[1]-x-2); h,w=l.shape[:2]; y0=int(y-h/2); a[y0:y0+h,x:x+w]=poe_l(a[y0:y0+h,x:x+w],l)
PAPEL=(250,240,214)
def papel(w,h,q=PAPEL,sem=1):   # recorte de jornal
    s,c=S(w,h); r=np.random.default_rng(sem); P=[(22+r.uniform(-7,7),22+i*(h-44)/9) for i in range(10)]; D=[(w-22+r.uniform(-7,7),22+i*(h-44)/9) for i in range(10)]; forma(c,P[::-1]+D,q,9,.02); return s,c
def cartao(n,cargo,des,q):   # cartao pequeno do mural
    s,c=papel(330,400,PAPEL,n); ret(c,40,44,250,74,8,q,7); c.save(); c.translate(165,250); des(c); c.restore(); a=A(s); centro(a,letra(f'VAGA {n}',fonte(SLAB,46),(255,250,236)),165,80); centro(a,letra(cargo,mont(900,30),INK),165,356); return a
def anuncio(n,cargo,q):   # folha grande, sem as linhas (elas entram com a fala)
    s,c=papel(1060,860,PAPEL,n+20); ret(c,48,46,964,118,10,q,10); risco(c,[(60,372),(1000,372)],8); risco(c,[(60,390),(1000,390)],3); a=A(s); centro(a,letra('PRECISA-SE',fonte(SLAB,84),(255,250,236)),530,105); z=104 if len(cargo)<13 else 84 if len(cargo)<18 else 66; centro(a,letra(cargo,fonte(SLAB,z),INK),530,272); return a
def linha_an(rot,val,q): a=np.zeros((130,960,4),np.uint8); esq(a,letra(rot,mont(900,36),q),0,28); v=letra(val,mont(900,56),INK); v=v if v.shape[1]<950 else cv2.resize(v,(950,int(v.shape[0]*950/v.shape[1])),interpolation=cv2.INTER_AREA); esq(a,v,0,84); return a
def bolha(n,q,r=92): s,c=S(2*r+24,2*r+24); elip(c,r+12,r+12,r,r,q,11); a=A(s); centro(a,letra(str(n),fonte(SLAB,int(r*1.25)),(255,250,236)),r+12,r+4); return a
CORES={1:(52,92,150),2:(150,52,62),3:(226,120,44),4:(110,70,52),5:(60,130,84),6:(120,58,130),7:(196,150,40)}
FUNDO={k:luzes(960,540,mc(q,(255,255,255),.55),q) for k,q in CORES.items()}
CARGO={1:'DESPERTADOR',2:'CUTUCADOR DE IGREJA',3:'MÚSICO DE DENTISTA',4:'FAREJADOR DE CAFÉ',5:'EREMITA DE JARDIM',6:'BANHEIRO DO REI',7:'PULO, ASSOBIO E PUM'}
AN={k:anuncio(k,CARGO[k],CORES[k]) for k in CARGO}; BO={k:bolha(k,CORES[k]) for k in CORES}
def folha_vaga(n,t,t0,LIN,pip=None,extra=None):   # o anuncio entra girando; as linhas pulam na hora da fala. LIN=[(rotulo,valor,instante)]
    k=n*10
    im=FUNDO[n].copy(); e=min(1.05,mola(t,t0,9,8)); g=-2.2-(1-min(1,e))*26; a=AN[n]
    b=a.copy() if any(t>x[2] for x in LIN) else a
    for j,(ro,va,q0) in enumerate(LIN):
        if t>q0: l=_linha(ro,va,CORES[n]); u=min(1.,mola(t,q0,16,9)); y=412+j*138; x=int(74+26*(1-u)); h,w=l.shape[:2]; w=min(w,b.shape[1]-x); b[y:y+h,x:x+w]=poe_l(b[y:y+h,x:x+w],np.ascontiguousarray(l[:,:w]))
    im=cola(im,b,720,548,.99*max(.05,e),g); im=cola(im,BO[n],1218,170,.95*mola(t,t0+.22,13,7),8)
    if extra: im=extra(im,t)
    return com_pipo(im,**pip) if pip else im
_li={}
def _linha(r,v,q):
    if (r,v) not in _li: _li[r,v]=linha_an(r,v,q)
    return _li[r,v]
def _bot(tx,q): l=letra(tx,mont(900,60),(255,255,255)); h,w=l.shape[:2]; s,c=S(w+100,h+60); ret(c,14,20,w+72,h+26,30,mc(q,INK,.35),0); ret(c,14,10,w+72,h+26,30,q,10); a=A(s); a[22:22+h,50:50+w]=poe_l(a[22:22+h,50:50+w],l); return a
SIM,NAO=_bot('TÔ DENTRO',(40,150,90)),_bot('NEM PENSAR',(214,60,66)); ACE=letra('ACEITA?',fonte(SLAB,210),(255,250,236),18)
def aceita(n,t,t0,tx=None):   # tela da pergunta
    im=FUNDO[n].copy(); k=mola(t,t0,12,7); im=cola(im,BO[n],960,196,1.05*mola(t,t0-.05,12,8),-6+3*math.sin(t*3)); im=cola(im,ACE,960,468,k*(1+.02*math.sin(t*9)),-2); im=cola(im,SIM,610,762,mola(t,t0+.16,13,8)*(1+.05*max(0,math.sin(t*8))),-3); im=cola(im,NAO,1310,762,mola(t,t0+.26,13,8)*(1+.05*max(0,-math.sin(t*8))),3)
    return com_pipo(im,x=960,y=1000,esc=.46,t=t,boca='reta',olhar='esq' if math.sin(t*4)>0 else 'camera',pula=0)
def cam(cx=960,cy=540,z=1.,rot=0.,dx=0,dy=0): M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[0,2]+=dx; M[1,2]+=dy; return M      # (cx,cy) fica no lugar
def move(im,sh=(0,0),z=1.,cx=960,cy=540,rot=0.): return im if z==1 and not rot and abs(sh[0])+abs(sh[1])<.3 else cv2.warpAffine(im,cam(cx,cy,z,rot,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def leva(im,x,y,z): M=np.float64([[z,0,960-x*z],[0,z,540-y*z]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)      # poe (x,y) no centro da tela, com zoom z
def cena(im,*L,mapa=None,rim=None,M=None):      # L=[(desenho,x,y,escala[,angulo])]; escala negativa espelha
    s,c=S()
    for q in L:
        f,x,y,e=q[:4]
        if abs(e)<.002: continue
        c.save(); c.translate(x,y); (c.rotate(q[4]) if len(q)>4 else None); c.scale(e,abs(e)); f(c); c.restore()
    l=A(s); l=ilumina(l,mapa,rim,(8,-2),8) if mapa is not None else l; return poe(im,l,M)
def solto(im,f): s,c=S(); f(c); return poe(im,A(s))
_g=lambda a,b:np.broadcast_to((np.array(a)+(np.array(b)-np.array(a))*np.linspace(0,1,W)[:,None])[None],(H,W,3)).astype(np.uint8).copy()
MD,ME,MN=_g((255,250,250),(222,206,214)),_g((222,206,214),(255,250,250)),_g((206,176,176),(206,176,176))      # luz da esquerda, da direita, noite (BGR)
def vinheta(f=.42,cy=520): v=np.clip(1.10-((np.arange(W)[None]-960)**2/1900**2+(np.arange(H)[:,None]-cy)**2/1250**2),f,1); return cv2.merge([(v*255).astype(np.uint8)]*3)
VI=vinheta()
def fecha(im): return cv2.multiply(im,VI,scale=1/255.)
def pp(im,t,x,y,e=.4,boca='reta',olhar='esq',p=0.): return com_pipo(im,x=int(x),y=int(y),esc=e,t=t,boca=boca,olhar=olhar,pula=p)
def corta(im,t,t0,sh=(0,0),z=1.0,f=.45,cx=960,cy=540): return move(clarao(im,t,t0,.1,f),sh,z,cx,cy)
def lin(a,b,t): return min(1,max(0,(t-a)/(b-a)))
# legenda: uma linha embaixo
def _grupos():
    G=[]
    for r,l in zip(RL,TL):
        g=[]
        for w in l['words']:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>34 or len(g)>=7): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.:?!' or w[0].endswith('...'): G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.05,g[-1][1]+g[-1][2]+.30,g] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
LEG=_grupos(); _pl={}; FL=mont(900,54)
def leg_img(k,j):   # j = palavra falada agora (amarela)
    if (k,j) not in _pl:
        if len(_pl)>60: _pl.clear()
        D=[letra(w[0],FL,(255,214,74) if i==j else (255,255,255),8) for i,w in enumerate(LEG[k][2])]; e=-8; W_=sum(d.shape[1] for d in D)+e*(len(D)-1); a=np.zeros((D[0].shape[0],W_,4),np.uint8); x=0
        for d in D: a[:,x:x+d.shape[1]]=poe_l(a[:,x:x+d.shape[1]],d); x+=d.shape[1]+e
        _pl[k,j]=a
    return _pl[k,j]
def legenda(im,t):
    for k,(a,b,g) in enumerate(LEG):
        if a<=t<b and g[0][0]=='Aceita?': return im      # a tela ja traz a pergunta
        if a<=t<b: j=max([i for i,w in enumerate(g) if w[1]-.03<=t],default=0); l=leg_img(k,j); return cola(im,l,960,1012,min(1.,1700/l.shape[1]))
        if a>t: break
    return im
def linha(quadro):   # python3 longo.py folha saida.jpg t t t | corpo saida.mkv q0 q1
    m,o=sys.argv[1:3]
    if m=='folha':
        import time; ts=[float(x) for x in sys.argv[3:]]; t0=time.time(); FQ=[cv2.resize(quadro(t),(640,360),interpolation=cv2.INTER_AREA) for t in ts]; print(round((time.time()-t0)/len(ts),3),'s/quadro'); n=3; FQ+=[FQ[0]*0]*(-len(FQ)%n); cv2.imwrite(o,np.vstack([np.hstack(FQ[i:i+n]) for i in range(0,len(FQ),n)]),[1,82])
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(quadro(i/30).tobytes())
        p.stdin.close(); assert p.wait()==0; print('OK',o)
