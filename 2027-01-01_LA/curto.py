# Shorts do longo de 01/01: python3 curto.py tapa|palavra|jano corpo|som|final|tudo
# corpo = quadros da cena + legenda (/tmp/la01/<nome>/corpo.mkv); som = som.py (pt, fb, en); final = cena final da Pipo, marca e exportacao.
# upload.mp4 e upload_fb.mp4 = 720x1280 no limite do kit; upload_hd.mp4 e upload_fb_hd.mp4 = 1080x1920.
import os,sys,json,subprocess,importlib
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); REPO=os.path.dirname(FILA); B='/tmp/la01'; sys.path[:0]=[P0,REPO+'/kit',REPO+'/kit2d']
from roteiro_fonte import CENAS,FIM as FALAS
CFG=dict(tapa=dict(pasta='2027-01-01_K2',fim=36.2,y=1290,fundo=(12,16,44),borda=(227,146,42),texto=(250,240,214),realce=(255,190,70),tema='historia',dest='tapa cara rei chorar melhor fechadas sacerdote marduk coroa primeiro segundo lágrima contente furioso duvida escrita presta contas'),
 palavra=dict(pasta='2027-01-02_K2',fim=31.1,y=1268,fundo=(255,250,238),borda=(58,52,70),texto=(58,52,70),realce=(214,44,36),tema='historia',dest='troque uma palavra parar começar mil 47% 59% evitar mágica nota buraco amanhã'),
 jano=dict(pasta='2027-01-04_K2',fim=33.4,y=1290,fundo=(247,238,214),borda=(20,27,74),texto=(20,27,74),realce=(212,44,24),tema='historia',dest='duas caras jano romano portas começos velho novo igual januário doces boa porta promete'))
NUM=[('quarenta e sete por cento','47%'),('cinquenta e nove','59%')]
sh=lambda *c:subprocess.run([str(x) for x in c],check=True)
def falas(q):
    L=json.load(open(B+'/work/timing.json'))['lines']; a,b=CENAS[q]; t0=L[a]['start']-.12; return [(i,L[i]['start']-t0,L[i]['dur'],[(w,s-t0,d) for w,s,d in L[i]['words']]) for i in range(a,b+1)]
def legendas(q):
    G=[]
    for i,_,_,ws in falas(q):
        o=[];k=0
        while k<len(ws):
            for f,n in NUM:
                m=len(f.split())
                if ' '.join(x[0].lower().strip('.,:') for x in ws[k:k+m])==f: u=ws[k+m-1]; o.append((n+(u[0][-1] if u[0][-1] in '.,:' else ''),ws[k][1],u[1]+u[2]-ws[k][1])); k+=m; break
            else: o.append(ws[k]); k+=1
        g=[]
        for w in o:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>19 or len(g)>=4): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.,:?!': G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.14,' '.join(x[0] for x in g).strip('.,:')] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
def placa(t,c):
    f=ImageFont.truetype(REPO+'/testes/estilo_estampa/fontes/Archivo.ttf',70); f.set_variation_by_axes([900,105]); ps=t.upper().split(); sp=f.getlength(' '); w=int(sum(f.getlength(p) for p in ps)+sp*(len(ps)-1))+56; im=Image.new('RGB',(w,112),c['fundo']); d=ImageDraw.Draw(im); d.rectangle((0,0,w-1,111),outline=c['borda'],width=6); x=28; D=c['dest'].split()
    for p in ps: d.text((x,56),p,font=f,fill=c['realce'] if p.strip('.,:?!').lower() in D else c['texto'],anchor='lm'); x+=f.getlength(p)+sp
    a=np.array(im); return a if w<=800 else cv2.resize(a,(800,int(112*800/w)),interpolation=cv2.INTER_AREA)
CX=500   # um pouco a esquerda: livra a coluna de botoes
def poe_legenda(im,t,L,c,C={}):
    for x,y,s in L:
        if x<=t<y:
            q=C.setdefault(s,placa(s,c)); k=1+.12*np.exp(-(t-x)*14); q=cv2.resize(q,None,fx=k,fy=k) if k>1.01 else q; h,w=q.shape[:2]; yy=c['y']-h//2; xx=max(0,CX-w//2); w=min(w,1080-xx); im[yy:yy+h,xx:xx+w]=q[:,:w]; break
    return im
def enc(p): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
def corpo(q):
    c=CFG[q]; W=f'{B}/{q}'; os.makedirs(W,exist_ok=True); M=importlib.import_module(q); L=legendas(q); N=round(c['fim']*30); e=enc(W+'/corpo_p.mkv')
    for j in range(N):
        im=np.ascontiguousarray(M.quadro(j/30)).copy(); e.stdin.write(poe_legenda(im,j/30,L,c).tobytes())
        if j%90==0: print(j,N,flush=True)
    e.stdin.close(); assert e.wait()==0; os.replace(W+'/corpo_p.mkv',W+'/corpo.mkv')
def final(q):
    import cena_final_v2 as F
    c=CFG[q]; W=f'{B}/{q}'; O=f"{FILA}/{c['pasta']}"; os.makedirs(O,exist_ok=True); D=round(c['fim']*30)/30; dur=D+3; MARCA=REPO+'/assets/marca/marca_animada_eco.webm'; col=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart']
    for fb in(0,1):
        s='_fb' if fb else ''; fr=F.monta2(dict(tema=c['tema'],estilo='charmosa',produto=None,tela='Siga o PipoPop' if fb else 'Curta e siga',fala=FALAS[fb]),3.0); e=enc(f'{W}/final{s}.mkv'); [e.stdin.write(cv2.resize(x,(1080,1920),interpolation=cv2.INTER_CUBIC).tobytes()) for x in fr[:90]]; e.stdin.close(); assert e.wait()==0
        open(W+f'/l{s}.txt','w').write(f"file '{W}/corpo.mkv'\nfile '{W}/final{s}.mkv'\n")
        sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+f'/l{s}.txt','-c:v','libvpx-vp9','-i',MARCA,'-i',f'{W}/som_{"fb" if fb else "pt"}.wav','-filter_complex','[1]scale=190:-1[m];[0][m]overlay=W-w-24:4:eof_action=pass[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-b:v','5200k','-maxrate','10000k','-bufsize','16000k','-c:a','aac','-b:a','160k','-t',dur,*col,f'{O}/upload{s}_hd.mp4')
        br=int((3.46e6*8/dur-88e3)/1000)
        for ps in('1','2'): sh('ffmpeg','-v','error','-y','-i',f'{O}/upload{s}_hd.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','medium','-b:v',f'{br}k','-maxrate',f'{br*3}k','-bufsize',f'{br*6}k','-pass',ps,'-passlogfile',W+'/2p',*(['-an','-f','null','/dev/null'] if ps=='1' else ['-c:a','aac','-b:a','80k','-t',dur,*col,f'{O}/upload{s}.mp4']))
        if not fb: sh('ffmpeg','-v','error','-y','-i',W+'/final.mkv','-vf','scale=720:1280','-c:v','libx264','-crf','23',O+'/cena_final.mp4')
    sh('ffmpeg','-v','error','-y','-i',W+'/som_en.wav','-b:a','160k',O+'/faixa_en.mp3')
    json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(O+'/som_pipo.json','w')); json.dump(dict(em=0.0,lado_px=127,x=577,y=3,asset='assets/marca/marca_animada_eco.webm',bytes=os.path.getsize(O+'/upload.mp4')),open(O+'/marca_eco.json','w')); print('OK',O,dur,[os.path.getsize(f'{O}/{x}')//1000 for x in('upload.mp4','upload_fb.mp4','upload_hd.mp4','upload_fb_hd.mp4')])
def audio(q):   # troca so o som dos arquivos ja prontos
    c=CFG[q]; W=f'{B}/{q}'; O=f"{FILA}/{c['pasta']}"
    for s,a in(('','pt'),('_fb','fb')):
        for h,br in(('_hd','160k'),('','80k')):
            f=f'{O}/upload{s}{h}.mp4'; sh('ffmpeg','-v','error','-y','-i',f,'-i',f'{W}/som_{a}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a',br,'-shortest','-movflags','+faststart',W+'/t.mp4'); import shutil; shutil.move(W+'/t.mp4',f)
    sh('ffmpeg','-v','error','-y','-i',W+'/som_en.wav','-b:a','160k',O+'/faixa_en.mp3')
if __name__=='__main__':
    q,o=sys.argv[1:3]
    if o in('corpo','tudo'): corpo(q)
    if o in('som','tudo'): sh('python3',P0+'/som.py',q)
    if o in('final','tudo'): final(q)
    if o=='audio': audio(q)
