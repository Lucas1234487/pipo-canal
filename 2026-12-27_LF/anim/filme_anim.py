# Monta os trechos animados sobre o filme: cor do curta, brilho, grao, textos e legenda.
# python3 filme_anim.py piloto        -> piloto_animacao.mp4 e piloto_vertical.mp4 (quadros em $ANIM/<plano>_<h|v>/)
import os,sys,subprocess
AQ=os.path.dirname(os.path.abspath(__file__)); LF=os.path.dirname(AQ); sys.path.insert(0,LF); _a=sys.argv; sys.argv=['x']
import numpy as np,cv2,render as R; sys.argv=_a
from PIL import Image,ImageDraw,ImageFont,ImageFilter
AN=os.environ.get('ANIM','/tmp/lf/anim'); FIL=LF+'/upload.mp4'; VOZ='/tmp/lf/final_pt.wav'; FPS=30
PL=dict(mesa4=(0,184),cidade=(184,279),vela=(279,349),mesa15=(349,477),parede=(477,646),dia7=(646,740),dia10=(740,797),vazio=(797,863),janela=(6465,6644),gnomon=(6644,6882),laje=(6882,7031),voo=(7031,7165),porta=(7165,7368))
de=lambda f:next(p for p,(a,b) in PL.items() if a<=f<b)
SECO={'mesa4','vela','mesa15','dia7','dia10','voo','porta'}   # entram em corte seco; as outras em fusao
LT=R.lut(1.06); LP=dict(vazio=R.lut(1.45),mesa15=R.lut(.80));   # cena escura ganha luz
HV=1920; yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32); VV=np.dstack([((1-.40*np.clip((xx/1080-.5)**2*1.3+(yy/1920-.5)**2*1.7,0,1))*255).astype(np.uint8)]*3); VH=np.dstack([(R.VIG*255).astype(np.uint8)]*3)
def cru(f,fmt):
    p=de(f); a=cv2.imread(f'{AN}/{p}_{fmt}/f{f:05d}.png'); W,H=(1920,804) if fmt=='h' else (1080,1920)
    if a is None: raise SystemExit(f'falta quadro {p} {fmt} {f}')
    a=a[:,:,::-1].copy(); return a if a.shape[1]==W else cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4)
def brilho(a):   # halo quente em volta da chama, feito em 1/4
    H,W=a.shape[:2]; q=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(150,150,150,0)); g=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),7),.55,cv2.GaussianBlur(q,(0,0),34),.95,0); g=cv2.multiply(g,(1.0,.72,.42,0),scale=1.15); return cv2.add(a,cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR))
def quadro(f,fmt):
    p=de(f); f0=PL[p][0]; lz=lambda g:cru(g,fmt) if de(g)=='gnomon' else brilho(cru(g,fmt)); a=lz(f)   # sol aberto nao leva halo de vela
    if p not in SECO and f-f0<R.XF and f0 not in(0,6465): b=lz(f0-1); a=cv2.addWeighted(a,(f-f0+1)/(R.XF+1),b,1-(f-f0+1)/(R.XF+1),0)
    a=R.trata(a,LP.get(p,LT),.92,VH if fmt=='h' else VV); return a
def grao_v(a,f):
    p,n=R.GR[(f//2)%8]; p=np.vstack([p[:,:1080]]*3)[:1920]; n=np.vstack([n[:,:1080]]*3)[:1920]; return cv2.subtract(cv2.add(a,cv2.merge([p]*3)),cv2.merge([n]*3))
SUB445=(237.9,238.80)
def sub_im(W,H,y,s): return R.camada(lambda d:d.text((W/2,y),'o ano mais longo da história',font=R.corm(s,500,True),fill=R.COR+(235,),anchor='ms'),W,H,.8)
FX=(.68*np.exp(-((np.arange(1920)-1535)/95.)**4)).astype(np.float32)[:,None,None]   # faixa escura suave atras da legenda, forca por plano em FF
FF=dict(parede=1,gnomon=.8,porta=.75,voo=.75,vela=.7,dia7=.7,dia10=.7,janela=.6); YV=dict(vazio=620,parede=1500,janela=1500)   # nas cenas da parede a legenda mora no vazio do meio
LV=dict(mesa4=(440,600),mesa15=(440,600))   # centro e largura: a vela fica a direita
def leg_v(t,y=1450,cx=540,mx=800):
    f=ImageFont.truetype(R.FD+'Lato-Regular.ttf',56); ls=[]; cur=''
    for w in t.split():
        if f.getlength((cur+' '+w).strip())>mx: ls.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    ls.append(cur); return R.camada(lambda d:[d.text((cx,y+k*72),l,font=f,fill=R.COR+(255,),anchor='mm') for k,l in enumerate(ls)],1080,1920,.95)
def pronto_h(f):
    t=f/FPS; a=R.grao(quadro(f,'h'),f)
    if 237.6<=t<PL['voo'][1]/30: R.cola(a,R.mem('sub',lambda:sub_im(1920,804,748,50)),min(1,(t-237.6)/.4))
    return R.quadro(a,t)
def pronto_v(f):
    t=f/FPS; a=grao_v(quadro(f,'v'),f)
    if 237.6<=t<PL['voo'][1]/30: R.cola(a,R.mem('subv',lambda:sub_im(1080,1920,1290,58)),min(1,(t-237.6)/.4))
    for x,y,s in R.LEG:
        if x<=t<y and de(f) in FF: y0=YV.get(de(f),1450)-170; b=FX[1330:1740]*FF[de(f)]; a[y0:y0+410]=(a[y0:y0+410]*(1-b*min(1,(t-x)/.2,(y-t)/.2))).astype(np.uint8)
        if x<=t<y: R.cola(a,R.mem('v'+de(f)+s,lambda:leg_v(s,YV.get(de(f),1450),*LV.get(de(f),(540,800)))),min(1,(t-x)/.12+.2)); break
    return a
def real(f0,n):   # quadros do filme pronto
    b=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{f0/FPS:.4f}','-i',FIL,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for _ in range(n): yield np.frombuffer(b.stdout.read(1920*1080*3),np.uint8).reshape(1080,1920,3)
def grava(saida,fmt,trechos,crf=18):   # trechos: (f0,f1,'anim'|'real')
    W,H=(1920,1080) if fmt=='h' else (1080,1920); fc=''; k=0; ent=[]
    for i,(a,b,_) in enumerate(trechos): fc+=f'[1:a]atrim={a/30:.4f}:{b/30:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={(b-a)/30-.06:.3f}:d=0.06[a{i}];'
    fc+=''.join(f'[a{i}]' for i in range(len(trechos)))+f'concat=n={len(trechos)}:v=0:a=1[a]'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',VOZ,'-filter_complex',fc,'-map','0:v','-map','[a]','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-b:v','7M','-maxrate','12M','-bufsize','14M','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart',saida],stdin=subprocess.PIPE); ult=None
    for a,b,q in trechos:
        if q=='anim':
            for f in range(a,b): im=(pronto_h if fmt=='h' else pronto_v)(f); e.stdin.write(im.tobytes()); ult=im
        else:
            for j,im in enumerate(real(a,b-a)):
                if j<R.XF and ult is not None: im=im.copy(); k=(j+1)/(R.XF+1); im[138:942]=cv2.addWeighted(im[138:942],k,ult[138:942],1-k,0)   # mesma fusao do curta
                e.stdin.write(im.tobytes())
            ult=None
    e.stdin.close(); assert e.wait()==0; print('OK',saida)
if __name__=='__main__':
    if sys.argv[1]=='piloto':
        q=sys.argv[2:] or ['h','v']
        if 'h' in q: grava(LF+'/piloto_animacao.mp4','h',[(0,184,'anim'),(740,863,'anim'),(863,930,'real'),(7031,7368,'anim'),(7368,7440,'real')])
        if 'v' in q: grava(LF+'/piloto_vertical.mp4','v',[(0,184,'anim'),(740,863,'anim')])
    if sys.argv[1]=='ver':   # ver h 10,20,... -> /tmp/lf/ver_*.jpg
        for f in map(int,sys.argv[3].split(',')): cv2.imwrite(f'/tmp/lf/ver/{f:05d}_{sys.argv[2]}.jpg',(pronto_h if sys.argv[2]=='h' else pronto_v)(f)[:,:,::-1],[1,90])
