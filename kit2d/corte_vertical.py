# Corte vertical (9:16) de um longo 16:9 ja pronto. O quadro do longo vira o centro da tela e o fundo da cena continua para cima e para baixo.
# python3 kit2d/corte_vertical.py fila/AAAA-MM-DD_K? folha|corpo|final|tudo      le corte_cfg.json da pasta
# corte_cfg.json: longo, fonte ("segs:/pasta" do 2026-12-26_L3 ou "upload"), falas [["C1T3","que"],"C1T4",...] (a palavra e onde a fala comeca), ate ["C2T14","sorteio."] opcional,
#   faixa (frase do topo), num [["cinquenta milhões","50 milhões"]], planos [[t_do_longo, zoom, x_esquerdo, y_centro],...] (vale ate o proximo; zoom 1.78 = tela cheia),
#   corta [topo,base] (fracao do quadro usada), estilo (papel|escuro|ouro), tema (cena final), realce "palavras em destaque"
import os,sys,json,re,subprocess,glob
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(AQ); FILA=REPO+'/fila'; sys.path[:0]=[AQ,REPO+'/kit']; W,H,FPS,SR=1080,1920,30,48000; TMP='/tmp/ct'; os.makedirs(TMP,exist_ok=True); cv2.setNumThreads(1)
EST=dict(papel=dict(cx=(247,239,221),tx=(28,38,52),re=(214,78,24),bo=(226,88,28)),escuro=dict(cx=(14,13,12),tx=(244,236,220),re=(255,190,84),bo=(200,150,70)),ouro=dict(cx=(20,14,8),tx=(255,246,224),re=(255,196,60),bo=(214,160,50)))
FT=REPO+'/testes/estilo_estampa/fontes/Archivo.ttf'
def fonte(z,p=900,l=100): f=ImageFont.truetype(FT,z); f.set_variation_by_axes([p,l]); return f
class Corte:
    def __init__(s,pasta):
        s.o=os.path.abspath(pasta); s.nome=os.path.basename(s.o); s.c=c=json.load(open(s.o+'/corte_cfg.json')); s.L=FILA+'/'+c['longo']; s.R=json.load(open(s.L+'/roteiro.json'))['lines']; s.T=json.load(open(s.L+'/timing.json'))['lines']; s.e=EST[c.get('estilo','papel')]
        for l in s.T:      # a voz as vezes marca varias palavras juntas: separa, com o tempo dividido pelo tamanho
            n=[]
            for w,t,d in l['words']:
                q=w.split(); tot=sum(len(x)+1 for x in q); u=t
                for x in q: k=d*(len(x)+1)/tot; n.append([x,u,k]); u+=k
            l['words']=n
        ix={r.get('trecho'):i for i,r in enumerate(s.R)}; lim=lambda w:re.sub(r'[^\wçãõáéíóúâêôà]','',w.lower()); s.falas=[]
        for f in c['falas']:
            q=f if isinstance(f,list) else [f]; i=ix[q[0]]; ws=s.T[i]['words']; a=0; b=len(ws)
            if len(q)>1 and q[1]: a=next(k for k,w in enumerate(ws) if lim(w[0])==lim(q[1]))
            if len(q)>2: w2,_,nz=q[2].partition('#'); b=1+[k for k,w in enumerate(ws) if k>=a and lim(w[0])==lim(w2)][int(nz or 1)-1]      # 'palavra#2' = segunda vez que aparece
            s.falas.append((i,ws[a:b]))
        # pedacos continuos do longo: [t0,t1) e onde caem no corte
        P=[]
        for n,(i,ws) in enumerate(s.falas):
            t0=ws[0][1]; t1=ws[-1][1]+ws[-1][2]; lig=n and s.falas[n-1][0]==i-1 and ws[0][0]==s.T[i]['words'][0][0] and s.falas[n-1][1][-1][0]==s.T[i-1]['words'][-1][0]
            if lig and not c.get('pausa_max'): P[-1][1]=t1
            elif lig and t0-P[-1][1]<=c['pausa_max']: P[-1][1]=t1
            else: P.append([t0,t1])
        s.P=[]; o=0.
        for k,(a,b) in enumerate(P): a-=.10; b+=c.get('respiro',.30) if k<len(P)-1 else c.get('fim',.55); a,b=round(a*FPS)/FPS,round(b*FPS)/FPS; s.P.append((a,b,o)); o+=b-a
        s.D=round(o*FPS)/FPS; s.N=round(s.D*FPS); s.PL=c['planos']
    def tl(s,t):
        ab=s.c.get('abre')      # abre [segundos, tempo_do_longo(, zoom, x, y)]: a imagem comeca por outra cena (a mais forte) e a voz segue normal
        if ab and t<ab[0]: return ab[1]+t
        return min(s.tl_(t),s.c.get('trava',9e9))      # trava: ultimo tempo do longo que a imagem mostra (nao vaza a cena seguinte)
    def tl_(s,t): a,b,o=next((p for p in reversed(s.P) if t>=p[2]-1e-6),s.P[0]); return max(s.c.get('imagem_desde',0) if a==s.P[0][0] else 0,min(a+t-o,b-1/FPS))      # tempo do corte -> tempo do longo (imagem_desde: pula o escuro do comeco, so na imagem)
    def tc(s,tl): return next((o+tl-a for a,b,o in s.P if a-.2<=tl<=b+.01),None)                                 # tempo do longo -> tempo do corte
    def quadros(s,ts):      # quadros do longo nos tempos ts (crescentes dentro de cada pedaco)
        f=s.c['fonte']
        if f.startswith('segs:'):
            sys.path.insert(0,s.L); import filme as F; ab=[(x['a'],x['b']) for x in F.SH]; q0=lambda t:int(np.ceil(t*FPS-1e-6)); v=None; at=-1; pos=-1; im=None
            for t in ts:
                m=int(round(t*FPS)); i=max(k for k,(a,b) in enumerate(ab) if q0(a)<=m); j=m-q0(ab[i][0])
                if i!=at: v=cv2.VideoCapture(f"{f[5:]}/s{i:03d}.mp4"); at=i; pos=-1
                if j<pos or j-pos>40: v.set(1,j); pos=j-1
                while pos<j:
                    ok,x=v.read()
                    if not ok: break
                    im=x; pos+=1
                yield im
        else:      # 'upload' (o longo pronto) ou 'arq:/caminho.mkv' (trecho sem legenda, que comeca no segundo arq_ini do longo)
            v=cv2.VideoCapture(f[4:] if f.startswith('arq:') else s.L+'/upload.mp4'); pos=-1; im=None; ai=s.c.get('arq_ini',0) if f.startswith('arq:') else 0
            for t in ts:
                j=max(0,int(round((t-ai)*FPS)))
                if j<pos or j-pos>60: v.set(1,j); pos=j-1
                while pos<j:
                    ok,x=v.read()
                    if not ok: break
                    im=x; pos+=1
                yield im
    def plano(s,t):
        k=max([i for i,p in enumerate(s.PL) if p[0]<=t+1e-6] or [0]); p=s.PL[k]; z,x,y=p[1:4]
        if len(p)>4:      # zoom/x final: anda devagar ate o proximo plano
            f=s.PL[k+1][0] if k+1<len(s.PL) else s.P[-1][1]; u=min(1,max(0,(t-p[0])/max(.1,f-p[0]))); z+=(p[4]-z)*u; x+=(p[5]-x)*u
        return z,x,y
    def vertical(s,im,t,tcut):
        ab=s.c.get('abre') or [0]; z,x0,yc=q0=ab[2:5] if tcut<ab[0] and len(ab)>2 else s.plano(t); a,b=s.c.get('corta',[0,1]); h0,w0=im.shape[:2]; im=im[int(a*h0):int(b*h0)]; h0=im.shape[0]; z=max(z,H/h0) if z>=1.7 else z
        z*=1+.10*np.exp(-tcut*7); vw=W/z; cxm=min(max(x0+W/q0[0]/2,vw/2),w0-vw/2); xa=cxm-vw/2; ph=int(round(h0*z)); p=cv2.warpAffine(im,np.float32([[z,0,-xa*z],[0,z,0]]),(W,ph),flags=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        if z<1: p=cv2.resize(im[:,int(xa):int(xa)+int(vw)],(W,ph),interpolation=cv2.INTER_AREA)
        if ph>=H: y=int((ph-H)*min(1,max(0,yc/H))) if yc<H else (ph-H)//2; return p[y:y+H].copy()
        y=max(0,min(H-ph,int(yc-ph/2))); out=np.empty((H,W,3),np.uint8); esc=s.c.get('escurece',.62)
        def faixa(b,n):      # cor do chao = mediana da borda (ignora objeto que encosta nela), com um resto da luz do lugar
            md=np.median(b.reshape(-1,3),axis=0); l=cv2.blur(cv2.resize(b,(W//8,1),interpolation=cv2.INTER_AREA),(121,1),borderType=cv2.BORDER_REFLECT); l=cv2.resize(l.reshape(1,-1,3),(W,1),interpolation=cv2.INTER_LINEAR).astype(np.float32)[0]
            l=md*.72+l*.28; return l[None]*np.linspace(1,esc,n)[:,None,None]
        m=130; g=np.linspace(0,1,m)[:,None,None]; out[y:y+ph]=p
        if y>0: f=faixa(p[:24],y); out[:y]=f[::-1]; out[y:y+m]=(p[:m]*g+f[0][None]*(1-g)).astype(np.uint8)
        if y+ph<H: f=faixa(p[-24:],H-y-ph); out[y+ph:]=f; out[y+ph-m:y+ph]=(p[-m:]*g[::-1]+f[0][None]*(1-g[::-1])).astype(np.uint8)
        return out
    def legendas(s):
        G=[]; NUM=[(a.lower().split(),b) for a,b in s.c.get('num',[])]; lim=lambda w:w.lower().strip('.,:?!')
        for i,ws in s.falas:
            o=[]; k=0
            while k<len(ws):
                for f,n in NUM:
                    if [lim(x[0]) for x in ws[k:k+len(f)]]==[lim(x) for x in f]:
                        u=ws[k+len(f)-1]; pt=u[0][-1] if u[0][-1] in '.,:?!' else ''; o.append((n+pt,ws[k][1],u[1]+u[2]-ws[k][1])); k+=len(f); break
                else: o.append(ws[k]); k+=1
            g=[]
            for w in o:
                if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>17 or len(g)>=4): G.append(g); g=[]
                g.append(w)
                if w[0][-1] in '.,:?!': G.append(g); g=[]
            if g: G.append(g)
        L=[]
        for g in G:
            a,b=s.tc(g[0][1]),s.tc(g[-1][1]+g[-1][2])
            if a is None: continue
            L.append([a-.04,(b or a+.5)+.16,(lambda z:z if z.endswith('.C.') else z.rstrip('.,:'))(' '.join(x[0] for x in g))])
        for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0]) if y[0]-x[1]>.0 or 1 else x[1]
        return L
    def cartao(s,tx,z,larg,marca=False,cor=None):      # caixa com texto, quebra de linha automatica
        f=fonte(z,900,96 if marca else 100); sp=f.getlength(' '); ln=[[]]
        for w in tx.split():
            if ln[-1] and f.getlength(' '.join(ln[-1]+[w]))>larg: ln.append([])
            ln[-1].append(w)
        if len(ln)==2 and marca:     # equilibra as duas linhas
            ws=tx.split(); k=min(range(1,len(ws)),key=lambda k:abs(f.getlength(' '.join(ws[:k]))-f.getlength(' '.join(ws[k:])))+(1e6 if max(f.getlength(' '.join(ws[:k])),f.getlength(' '.join(ws[k:])))>larg else 0)); ln=[ws[:k],ws[k:]]
        lh=int(z*1.14); w=int(max(f.getlength(' '.join(l)) for l in ln))+64; h=lh*len(ln)+38; im=Image.new('RGBA',(w+20,h+20),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,12,w+12,h+16),16,fill=(0,0,0,70)); d.rounded_rectangle((4,4,w+4,h+4),16,fill=s.e['cx']+(255,),outline=s.e['bo'] if not marca else s.e['cx'],width=5)
        RE=set(s.c.get('realce','').lower().split())
        for i,l in enumerate(ln):
            x=4+(w-f.getlength(' '.join(l)))/2
            for p in l: d.text((x,4+19+lh*i+lh/2),p,font=f,fill=s.e['re'] if p.lower().strip('.,:?!') in RE else s.e['tx'],anchor='lm'); x+=f.getlength(p)+sp
        return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
    def cola(s,im,q,cx,cy,k=1.):
        if k!=1: q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
        h,w=q.shape[:2]; x=int(cx-w/2); y=int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
        if x1<=x0 or y1<=y0: return im
        r=q[y0-y:y1-y,x0-x:x1-x]; a=r[...,3:].astype(np.uint16); b=im[y0:y1,x0:x1]; b[:]=((r[...,:3].astype(np.uint16)*a+b.astype(np.uint16)*(255-a))//255).astype(np.uint8); return im
    def pinta(s,im,t):
        if not hasattr(s,'LG'): s.LG=s.legendas(); s.FX=s.cartao(s.c['faixa'],s.c.get('z_faixa',66),880,True); s.CQ={}
        s.cola(im,s.FX,W/2,s.c.get('y_faixa',330),1+.10*np.exp(-t*9))
        for a,b,x in s.LG:
            if a<=t<b: q=s.CQ.setdefault(x,s.cartao(x.upper(),74,900)); s.cola(im,q,s.c.get('x_leg',520),s.c.get('y_leg',1370),1+.12*np.exp(-(t-a)*14)); break
        return im
    def quadro(s,ts):
        for t,im in zip(ts,s.quadros([s.tl(t) for t in ts])): yield s.pinta(s.vertical(im,s.tl(t),t),t)
    def folha(s,n=15):
        ts=[.05]+[s.D*(i+.5)/(n-1) for i in range(n-1)]; L=[]
        for t,im in zip(ts,s.quadro(ts)): im=cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.1f} | {s.tl(t):.1f}',(6,378),0,.4,(255,255,255),1,cv2.LINE_AA); L.append(im)
        cv2.imwrite(f'{TMP}/{s.nome}_folha.jpg',np.vstack([np.hstack(L[i:i+n//2+n%2]) if len(L[i:i+n//2+n%2])==n//2+n%2 else np.hstack(L[i:]+[L[0]*0]*(n//2+n%2-len(L[i:]))) for i in range(0,n,n//2+n%2)]),[1,88]); print('dur',s.D+3,'pedacos',[(round(a,1),round(b,1)) for a,b,_ in s.P])
    def corpo(s):
        W_=f'{TMP}/{s.nome}'; os.makedirs(W_,exist_ok=True); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',W_+'/corpo_p.mkv'],stdin=subprocess.PIPE)
        for im in s.quadro([i/FPS for i in range(s.N)]): p.stdin.write(im.tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(W_+'/corpo_p.mkv',W_+'/corpo.mkv'); print('corpo',s.nome,s.N,flush=True)
    def som(s):
        W_=f'{TMP}/{s.nome}'; ler=lambda p,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
        lufs=lambda x:float(subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode().rsplit('I:',1)[1].split('LUFS')[0]); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav')
        mix=s.c.get('mix',{}); src=dict(pt=mix.get('pt',s.L+'/upload.mp4'),en=mix.get('en',s.L+'/faixa_en.mp3')); src['fb']=src['pt']
        for nome in('pt','fb','en'):
            n=int(round(s.D*SR)); X=np.zeros((n+3*SR,2)); m=int(.06*SR)
            for a,b,o in s.P:
                y=ler(src[nome],'-ss',f'{max(0,a-.06):.4f}','-t',f'{b-a+.12:.4f}'); f=np.ones(len(y)); f[:m]=np.linspace(0,1,m); f[-m:]=np.linspace(1,0,m); i=int(round((o-.06)*SR)); k=max(0,-i); e=min(len(X),i+len(y)); X[max(0,i):e]+=(y*f[:,None])[k:k+e-max(0,i)]
            g=-14.-lufs(X[:n]); X*=10**(g/20); z=int(.35*SR); X[n-z:n]*=np.linspace(1,.35,z)[:,None]; X[n:]=0; X[:len(TT)]+=TT*.42; fi=ler(REPO+f'/assets/som/fim_corte_{nome}.flac'); X[n:n+len(fi)]+=fi[:3*SR]
            y=X
            for _ in range(3):
                y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-lufs(y):.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:len(X)].astype(np.float64)
                if abs(lufs(y)+14)<.2: break
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',f'{W_}/som_{nome}.wav'],input=y.astype(np.float32).tobytes(),check=True); print(nome,'LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),flush=True)
    def final(s):
        import cena_final_v2 as F
        W_=f'{TMP}/{s.nome}'; sh=lambda *c:subprocess.run([str(x) for x in c],check=True); dur=s.D+3; tema=s.c.get('tema','historia'); MARCA=REPO+'/assets/marca/marca_animada_eco.webm'; COR=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
        FIM=("Curta e siga o PipoPop pra mais histórias assim.","Siga o PipoPop pra mais histórias assim.")
        for fb in(0,1):
            u='_fb' if fb else ''; fk=f'{TMP}/fim_{tema}{u}.mkv'
            if not os.path.exists(fk):
                fr=F.monta2(dict(tema=tema,estilo='charmosa',produto=None,tela='Siga o PipoPop' if fb else 'Curta e siga',fala=FIM[fb]),3.0); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',fk],stdin=subprocess.PIPE); [p.stdin.write(cv2.resize(x,(W,H),interpolation=cv2.INTER_LINEAR).tobytes()) for x in fr]; p.stdin.close(); p.wait()
            open(f'{W_}/l{u}.txt','w').write(f"file '{W_}/corpo.mkv'\nfile '{fk}'\n")
            sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W_}/l{u}.txt','-c:v','libvpx-vp9','-i',MARCA,'-i',f"{W_}/som_{'fb' if fb else 'pt'}.wav",'-filter_complex','[1]scale=190:-1[m];[0][m]overlay=W-w-24:4:eof_action=pass[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','9M','-bufsize','18M',*COR,'-c:a','aac','-b:a','160k','-t',f'{dur:.3f}','-movflags','+faststart',f'{s.o}/upload{u}_hd.mp4')
            br=int((3.46e6*8/dur-88e3)/1000)
            for ps in('1','2'): sh('ffmpeg','-v','error','-y','-i',f'{s.o}/upload{u}_hd.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','veryfast','-b:v',f'{br}k','-maxrate',f'{br*3}k','-bufsize',f'{br*6}k','-pass',ps,'-passlogfile',f'{W_}/2p{u}',*COR,*(['-an','-f','null','/dev/null'] if ps=='1' else ['-c:a','aac','-b:a','80k','-movflags','+faststart',f'{s.o}/upload{u}.mp4']))
            if not fb: sh('ffmpeg','-v','error','-y','-i',fk,'-vf','scale=720:1280','-c:v','libx264','-crf','23',s.o+'/cena_final.mp4')
        sh('ffmpeg','-v','error','-y','-i',W_+'/som_en.wav','-b:a','160k',s.o+'/faixa_en.mp3')
        json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(s.o+'/som_pipo.json','w')); json.dump(dict(em=0.0,lado_px=127,x=577,y=3,asset='assets/marca/marca_animada_eco.webm',bytes=os.path.getsize(s.o+'/upload.mp4')),open(s.o+'/marca_eco.json','w')); print('OK',s.nome,round(dur,2),{os.path.basename(f):os.path.getsize(f)//1000 for f in sorted(glob.glob(s.o+'/upload*.mp4'))},flush=True)
if __name__=='__main__':
    c=Corte(sys.argv[1]); o=sys.argv[2]
    if o=='folha': c.folha()
    if o in('corpo','tudo'): c.corpo()
    if o in('som','tudo'): c.som()
    if o in('final','tudo'): c.final()
