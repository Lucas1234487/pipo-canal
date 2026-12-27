# Reprise: video antigo com comeco novo (frase nova no topo, que cobre a antiga, e entrada com zoom), em 1080x1920.
# python3 kit2d/reprise.py lista.json [pasta ...]     lista: [{pasta, de, faixa, seg (3.4), titulo, pergunta, tags, curto, horarios{instagram,facebook,tiktok}, por_que}]
import os,sys,json,subprocess
import numpy as np,cv2
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ)
import corte_vertical as V
W,H,SR=V.W,V.H,V.SR
class Cx: e=dict(cx=(255,255,255),tx=(16,16,20),re=(16,16,20),bo=(255,255,255)); c={}; cartao=V.Corte.cartao; cola=V.Corte.cola
def lufs(p): return float(subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True).stderr.decode().rsplit('I:',1)[1].split('LUFS')[0])
def faz(q):
    o=V.FILA+'/'+q['pasta']; os.makedirs(o,exist_ok=True); f=V.FILA+'/'+q['de']; v=cv2.VideoCapture(f); fps=v.get(5); n=int(v.get(7)); D=q.get('seg',3.4); k=Cx(); fx=k.cartao(q['faixa'],70,900,True); hd=o+'/upload_hd.mp4'; g=-14-lufs(f)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',f'{fps:.6f}','-i','-','-i',f,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',hd],stdin=subprocess.PIPE); quadros=[]
    for i in range(n):
        ok,im=v.read()
        if not ok: break
        t=i/fps; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.2),-.35,0); z=1+.14*np.exp(-t*6)
        if z>1.002: im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H*.46*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        if t<D+.3: u=max(0,(t-D)/.3); k.cola(im,fx,W/2,q.get('y',300)-620*u*u,1+.12*np.exp(-t*9))
        if i in(0,int(fps),int(D*fps),n//2): quadros.append(cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA))
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; dur=n/fps; br=int((3.46e6*8/dur-88e3)/1000)
    subprocess.run(['ffmpeg','-v','error','-y','-i',hd,'-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','veryfast','-b:v',f'{br}k','-maxrate',f'{br*3}k','-bufsize',f'{br*6}k','-c:a','aac','-b:a','80k','-movflags','+faststart',o+'/upload.mp4'],check=True)
    tg=' '.join(q['tags']); json.dump(dict(pilar='RP',formato='reprise',origem=q['de'].split('/')[0],lang_audio='pt',formato_tela='9:16',titulo=q['titulo'],faixa_topo=q['faixa'],descricao=f"{q['curto']}\n\n{tg}",comentario_fixado=q['pergunta'],hashtags=q['tags'],horarios=q['horarios'],duracao_s=round(dur,1),por_que=q['por_que'],redes='só as que estão em horarios; nunca no YouTube (lá a repetição fez 13 views)',instagram=dict(legenda=f"{q['curto']} {q['pergunta']}\n\n{tg}",comentario_fixado=q['pergunta']),facebook=dict(legenda=f"{q['curto']} {q['pergunta']}\n\n{tg}",comentario_fixado=q['pergunta']),status='pronto; ok do Lucas em 27/12 10h16 e 10h20 para agendar'),open(o+'/meta.json','w'),ensure_ascii=False,indent=1)
    print(q['pasta'],round(dur,1),'s ganho',round(g,1),'LUFS final',lufs(hd),flush=True); return np.hstack(quadros)
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); R=[faz(q) for q in L if len(sys.argv)<3 or q['pasta'] in sys.argv[2:]]; w=max(r.shape[1] for r in R); R=[np.pad(r,((0,0),(0,w-r.shape[1]),(0,0))) for r in R]
    if len(R)%2: R.append(R[0]*0)
    cv2.imwrite('/tmp/ct/reprises.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),[1,86])
