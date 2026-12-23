# trechos.mp4: 4 trechos de partes diferentes. python3 monta_trechos.py audio|video
import sys,json,os,wave,subprocess,re,numpy as np
from scipy.ndimage import uniform_filter1d as media
import trilha as TR
SR=48000; D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+'/timing.json'))['lines']; GAP=.25
s=lambda i:T[i]['start']; f=lambda i:T[i]['start']+T[i]['dur']; pal=lambda i,p:[w[1] for w in T[i]['words'] if w[0].lower().strip('.,')==p]
i0=next(l['i'] for l in T if l['text']=='Nove.'); lc=next(l['i'] for l in T if l['text'].startswith('Um matemático')); pf=next(l['i'] for l in T if l['text'].startswith('Pense numa festa')); vp=next(l['i'] for l in T if l['text'].startswith('Volte pra pilha'))
SEG=[('A noite das Filipinas',s(i0)-.55,f(i0+10)+1.0,range(i0,i0+11)),('O jantar de Voltaire',s(lc)-.15,f(lc+5)+.90,range(lc,lc+6)),('A festa de aniversário',s(pf)-.15,f(pf+4)+.9,range(pf,pf+5)),('O fim',s(vp+1)-.25,f(vp+4)+2.15,range(vp+1,vp+5))]
ORDEM=[0,2,1,3]   # na ordem do video inteiro
OFF=[0]*4; t=0
for k in ORDEM: OFF[k]=t; t+=SEG[k][2]-SEG[k][1]+GAP
TOTAL=t-GAP
def temas():
    a=SEG[0][1]; r=[TR.filipinas(SEG[0][2]-a,dict(bolas=[s(i0+k)-a for k in range(6)],olhe=s(i0+6)-a,tabuada=s(i0+7)-a+.02,chance=s(i0+8)-a,um=pal(i0+8,'um')[-1]-a,foram=s(i0+9)-a,foram_fim=f(i0+9)-a,q433=s(i0+10)-a))]
    a=SEG[1][1]; r.append(TR.voltaire(SEG[1][2]-a,dict(jantar=s(lc+1)-a,nome=s(lc+2)-a,simples=s(lc+3)-a+.2,picar=pal(lc+3,'picar')[0]-a,rep=[v-.05-a for v in pal(lc+3,'repetir')],grupo=s(lc+4)-a,denovo=s(lc+5)-a,pipo=f(lc+5)+.12-a)))
    a=SEG[2][1]; r.append(TR.aniversario(SEG[2][2]-a,dict(perg=s(pf+1)-a,perg_fim=f(pf+1)-a,metade=s(pf+2)-a,fios=287.2+11-a+0,um=s(pf+4)-a)))
    a=SEG[3][1]; r.append(TR.fim(SEG[3][2]-a,dict(puxa=pal(vp+1,'puxa')[0]-a,naoe=s(vp+2)-a,mesa=s(vp+3)-a,perg=s(vp+4)-a,perg_fim=f(vp+4)-a)))
    return r
def le(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
def audio():
    n=int(TOTAL*SR)+1; V=np.zeros(n); M=np.zeros((n,2)); R=json.load(open(D+'/roteiro.json'))['lines']
    for k,((nome,a,b,ls),W) in enumerate(zip(SEG,temas())):
        m,x=W.fecha(); m*=10**(((-24,-25,-25,-26)[k]-20*np.log10(np.sqrt((m**2).mean())))/20); o=int(OFF[k]*SR); e=min(n,o+len(m)); m=m[:e-o]; x=x[:e-o]; fd=np.clip((len(m)-np.arange(len(m)))/(SR*(.012 if k in(1,) else .35)),0,1)[:,None]
        v=np.zeros(e-o)
        for i in ls:
            y=le(f'/tmp/l3/work/aud/l{i}.wav'); y=TR.filt(y,75,'high'); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.115*10**(int(R[i]['volume'][:-1])/60); q=int((s(i)-a)*SR); v[q:q+len(y)]+=y[:len(v)-q]
        act=media(np.clip(media(np.abs(v),SR//6)/.015,0,1),int(.22*SR)); V[o:e]+=v; M[o:e]+=(m*(1-.48*act)[:,None]*1.0+x*(1-.30*act)[:,None])*fd
        fa=act>.7; print('voz acima do fundo, falando: %.1f dB'%(10*np.log10((v[fa]**2).mean()/(((m+x)[fa]*.55)**2).mean()))); print(nome,'dur',round(b-a,1),'musica s/ voz',round(20*np.log10(np.sqrt((m**2).mean())+1e-9),1),flush=True)
    tp=subprocess.run(['ffmpeg','-v','error','-i','/home/claude/pipo-canal/assets/som/pipo_tum_pim.wav','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; tp=np.frombuffer(tp,np.float32).astype(float); tp=tp/np.abs(tp).max()*.30; q=int((OFF[1]+f(lc+5)+.12-SEG[1][1])*SR); L=min(len(tp),int(.80*SR)); y=tp[:L]*np.minimum(1,(L-np.arange(L))/(SR*.06)); M[q:q+L]+=y[:,None]
    V=np.tanh(V*1.4)/1.4; sala=TR.filt(TR.rng.normal(0,1,(n,2)),700); M+=sala/sala.std()*10**(-60/20); X=V[:,None]+M; g=10**((-14-lufs(X)[0])/20); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={g},alimiter=limit=0.72:attack=2:release=90:level=0','-c:a','pcm_s16le','/tmp/l3/trechos.wav'],input=X.astype(np.float32).tobytes(),check=True)
    Z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/l3/trechos.wav','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); print('final LUFS, pico',lufs(Z),'voz',lufs(np.dstack([V,V])[0]*g)[0],'fundo',lufs(M*g)[0],'total',TOTAL); np.save('/tmp/l3/fundo.npy',(M*g).astype(np.float32))
    e=lambda a,b:round(20*np.log10(np.sqrt((Z[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
    o=OFF; print('silencios dB: antes de 433',e(o[0]+f(i0+9)-SEG[0][1]+.25,o[0]+s(i0+10)-SEG[0][1]-.05),'| golpe 433',e(o[0]+s(i0+10)-SEG[0][1],o[0]+s(i0+10)-SEG[0][1]+1.5),'| antes de metade',e(o[2]+f(pf+1)-SEG[2][1]+.45,o[2]+s(pf+2)-SEG[2][1]-.06),'| ultima pergunta',e(o[3]+s(vp+4)-SEG[3][1]-.15,o[3]+s(vp+4)-SEG[3][1]-.02))
def video():
    import cv2; from PIL import Image,ImageDraw,ImageFont; import compoe_base as B
    cv2.setNumThreads(1); W,H,FPS=1920,1080,30; q=s(i0+10); a1,a2,a3=SEG[1][1],SEG[2][1],SEG[3][1]; pf0=287.2; m0=pal(lc+3,'picar')[0]-1.3
    # plano, inicio, fim (tempo do video inteiro), zero da animacao, camera de -> para (cx,cy,largura), foco vertical (centro, meia faixa), vela
    P=[('bolas',SEG[0][1],s(i0+6)-.15,s(i0)-.55,(640,600,1150),(960,560,1720),(.55,.30),0),('tabuada',s(i0+6)-.15,s(i0+8)-.12,s(i0+7)-1.78,(1000,520,1900),(1230,430,1350),(.45,.32),0),
       ('sozinho',s(i0+8)-.12,q,pal(i0+8,'um')[-1]-4.15,(960,560,1880),(1090,640,820),(.5,.30),0),('multidao',q,999,q,(960,530,1500),(960,540,1920),(.5,.40),0),
       ('jantar',a1,s(lc+1)-.12,a1,(1000,520,1900),(1010,500,1600),(.45,.30),1),('segredo',s(lc+1)-.12,s(lc+2)-.05,s(lc+1)-.12,(960,540,1900),(1010,540,1480),(.5,.34),1),('segredo',s(lc+2)-.05,s(lc+3)-.12,s(lc+1)-.12,(640,520,1010),(650,515,940),(.5,.34),1),
       ('montanha',s(lc+3)-.12,s(lc+4)-.1,m0,(1130,640,1050),(980,560,1800),(.52,.34),1),('montanha',s(lc+4)-.1,s(lc+5)-.05,m0,(880,600,1250),(960,590,1420),(.52,.34),1),('montanha',s(lc+5)-.05,f(lc+5)+.12,m0,(1150,650,1000),(1150,650,930),(.52,.34),1),('PIPO',f(lc+5)+.12,999,0,(0,0,1),(0,0,1),None,0),
       ('festa',a2,s(pf+1)-.1,pf0,(960,540,1900),(960,520,1640),(.5,.36),0),('festa',s(pf+1)-.1,s(pf+2)-.04,pf0,(960,500,1100),(960,480,960),(.5,.34),0),('festa',s(pf+2)-.04,s(pf+3)-.1,pf0,(1180,470,1420),(1180,470,1380),(.48,.36),0),('festa',s(pf+3)-.1,s(pf+4)-.12,pf0,(960,560,1500),(960,540,1910),(.52,.40),0),('festa',s(pf+4)-.12,999,pf0,(1180,480,1300),(1190,480,1180),(.48,.32),0),
       ('crepusculo',a3,pal(vp+1,'alguém')[0]-.55,0,(860,960,1560),(860,560,1800),(.5,.38),0),('folha',pal(vp+1,'alguém')[0]-.55,s(vp+3)-.4,pal(vp+1,'puxa')[0]-3.05,(900,540,1840),(760,520,1250),(.48,.34),0),('familia',s(vp+3)-.4,s(vp+4)-.25,s(vp+4)-.4-5.3,(960,560,1880),(940,560,1420),(.5,.32),2),('final',s(vp+4)-.25,999,0,(960,540,1700),(1010,560,1180),(.52,.34),2)]
    SEGIDX=lambda n:0 if n in('bolas','tabuada','sozinho','multidao') else 1 if n in('jantar','segredo','montanha','PIPO') else 2 if n=='festa' else 3
    P=[(n,a,min(b,SEG[SEGIDX(n)][2]),*r,SEGIDX(n)) for n,a,b,*r in P]
    CD=[(0,'9 18 27 36 45 54','a tabuada do nove',s(i0+7)+1.5,s(i0+8)-.15),(0,'1 em 28.989.675','a chance de cada aposta',s(i0+8)+1.6,s(i0+8)+3.6),(0,'433','ganhadores no mesmo sorteio',q+.05,999),
        (1,'La Condamine','matemático. Paris, 1729',s(lc)+1.35,s(lc+1)-.15),(1,'Voltaire','escritor e filósofo',s(lc+2)+.05,s(lc+3)-.15),(2,'23 pessoas','e um bolo',s(pf)+1.9,s(pf+1)-.15),(2,'50,7%','a chance de duas fazerem anos no mesmo dia',s(pf+2)+.1,s(pf+3)-.15),(2,'253 pares','em 23 pessoas',pal(pf+3,'duzentos')[0],s(pf+4)-.15),
        (3,'1º de janeiro, 11h','sorteio da Mega da Virada',s(vp+1)+.5,pal(vp+1,'alguém')[0]-.6),(3,'O que você faria, se fosse?','',s(vp+4)+.1,999)]
    CD=[(k,B.cartao(a,b),x,min(y,SEG[k][2])) for k,a,b,x,y in CD]
    def etiqueta(k):
        ft=B.F('Medium',30); x=SEG[k][1]; tx=f'trecho {ORDEM.index(k)+1} de 4   ·   entra aos {int(x//60)}:{int(x%60):02d}'; w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(tx,ft))+44; im=Image.new('RGBA',(w,56),(12,16,22,170)); ImageDraw.Draw(im).text((22,6),tx,font=ft,fill=(247,239,221)); return np.array(im)
    ET=[etiqueta(k) for k in range(4)]; yy,xx=np.mgrid[0:H,0:W]; vin=np.clip(255*(1-.34*(((xx/W-.5)*1.45)**2+((yy/H-.5)*1.5)**2)),0,255).astype(np.uint8); vin=np.dstack([vin]*3); fx={}
    pp=np.array(Image.open('/home/claude/pipo-canal/assets/marca/avatar_pipo_pipoca.png').convert('RGB')); fundo=tuple(int(v) for v in pp[3,3]); bo=np.clip(np.minimum(np.arange(1080),np.arange(1080)[::-1])/300,0,1); bo=(bo*bo*(3-2*bo))[None,:,None]; lu=np.abs(pp.astype(int)-pp[540,20].astype(int)).sum(2); pp=(pp*bo+np.array(fundo)*(1-bo)).astype(np.uint8)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/l3/trechos.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','20','-maxrate','4M','-bufsize','8M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',D+'/trechos.mp4'],stdin=subprocess.PIPE)
    at=None; uf=None; uf2=None; preto=np.zeros((H,W,3),np.uint8); rg=np.random.default_rng(4); vela=1.
    for n in range(int(TOTAL*FPS)):
        t=n/FPS; k=max((i for i in range(4) if OFF[i]<=t+1e-6),key=lambda i:OFF[i]); g=t-OFF[k]+SEG[k][1]; pl=[p for p in P if p[-1]==k and p[1]<=g<p[2]]
        if not pl: ff.stdin.write(preto.tobytes()); continue
        nm,a,b,z0,c0,c1,fo,vl,_=pl[0]
        if nm=='PIPO':
            u=min(1,(g-a)/.13); e=.90+.10*u+.035*np.sin(min(1,max(0,(g-a-.13)/.2))*np.pi); im=np.empty((H,W,3),np.uint8); im[:]=fundo; L=int(1080*e); r=cv2.resize(pp,(L,L),interpolation=cv2.INTER_AREA); y0=(L-H)//2 if L>H else 0; Y=(H-L)//2 if L<H else 0; r=r[y0:y0+min(L,H)]; X=(W-L)//2; im[Y:Y+r.shape[0],X:X+L]=r; ff.stdin.write(im.tobytes()); continue
        if nm!=at: inf,bs=B.base(nm); at=nm; uf=uf2=None
        j=inf['mapa'][min(len(inf['mapa'])-1,max(0,int((g-z0)*inf['fps']+1e-6)))]
        if j!=uf: r=inf['regiao']; q_=cv2.imread(f'{B.O}/{nm}/f{j:03d}.png')[...,::-1]; bs[r[1]:r[1]+q_.shape[0],r[0]:r[0]+q_.shape[1]]=q_; uf=j
        if vl==1 and j!=uf2: f_=bs.astype(np.int16); q2=(f_[...,0]>225)&(f_[...,1]>205)&(f_[...,2]<190)&(f_[...,0]-f_[...,2]>70); bs[...,1][q2]=(f_[...,1][q2]*.74).astype(np.uint8); bs[...,2][q2]=(f_[...,2][q2]*.5).astype(np.uint8); uf2=j   # chama mais laranja
        u=(g-a)/(b-a); u=B.ease(u) if nm not in('sozinho','final','multidao') else 1-(1-u)**2.2 if nm=='multidao' else u; cx,cy,w=[m+(o-m)*u for m,o in zip(c0,c1)]; IW,IH=inf['res']; w=min(w,IW); h=w*9/16; cx=min(max(cx,w/2),IW-w/2); cy=min(max(cy,h/2),IH-h/2); z=W/w
        im=cv2.warpAffine(bs,np.float32([[z,0,-(cx-w/2)*z],[0,z,-(cy-h/2)*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if fo not in fx: d_=np.clip((np.abs(np.linspace(0,1,H)-fo[0])-fo[1])/.22,0,1); fx[fo]=(255*d_).astype(np.uint8)   # miniatura: so a faixa do meio em foco
        pq=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); br=cv2.resize(cv2.GaussianBlur(pq,(0,0),2.4),(W,H),interpolation=cv2.INTER_LINEAR); m=fx[fo]
        for y0,y1 in((0,int(H*max(0,fo[0]-fo[1]))+1),(int(H*min(1,fo[0]+fo[1])),H)):
            if y1>y0: mm=m[y0:y1,None,None].astype(np.uint16); im[y0:y1]=((br[y0:y1].astype(np.uint16)*mm+im[y0:y1].astype(np.uint16)*(255-mm))//255).astype(np.uint8)
        if vl==1: vela+=.25*(1+rg.normal(0,.05)-vela); im=cv2.multiply(im,vin,scale=vela/255)
        else: im=cv2.multiply(im,vin,scale=1.06/255)
        if k==3 and SEG[3][2]-g<.9: im=cv2.convertScaleAbs(im,alpha=max(0,(SEG[3][2]-g-.1)/.8))
        for kk,c,x,y in CD:
            if kk==k and x<=g<y: v=B.ease((g-x)/.3)*B.ease((y-g)/.2); B.cola(im,c,96-30*(1-v),H-c.shape[0]-84,v)
        if g-SEG[k][1]<2.8: v=B.ease((g-SEG[k][1])/.3)*B.ease((SEG[k][1]+2.8-g)/.4); B.cola(im,ET[k],96,64,v)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
if __name__=='__main__': (audio if sys.argv[1]=='audio' else video)()
