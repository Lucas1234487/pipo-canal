# render em pedacos (2 de cada vez), junta, poe marca e som. python3 monta.py -> SA (frase do padrao) e SB (titulo curto)
import subprocess,sys,os,json
from concurrent.futures import ThreadPoolExecutor
P0=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(P0); REPO=os.path.dirname(FILA); B='/tmp/r11'; D=50.55; sh=lambda *c:subprocess.run([str(x) for x in c],check=True,cwd=P0)
J=[('A',0,161),('B',0,161),('-',161,360),('-',360,560),('-',560,760),('-',760,970),('-',970,1180),('-',1180,1370),('-',1370,1517)]; nome=lambda v,a,b:f'{B}/p_{v if v!="-" else "c"}_{a}.mkv'
if '--so-junta' not in sys.argv:
    with ThreadPoolExecutor(2) as e: list(e.map(lambda j:sh('python3','filme.py','corpo',nome(*j),*j),[j for j in J if not os.path.exists(nome(*j))]))
MARCA=REPO+'/assets/marca/marca_animada_eco.webm'; col=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart']
for v in 'AB':
    O=f'{FILA}/2027-01-11_S{v}'; os.makedirs(O,exist_ok=True); open(f'{B}/l{v}.txt','w').write(''.join(f"file '{nome(*j)}'\n" for j in J if j[0] in(v,'-')))
    sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{B}/l{v}.txt','-c:v','libvpx-vp9','-i',MARCA,'-i',B+'/som.wav','-filter_complex','[1]scale=170:-1[m];[0][m]overlay=W-w-20:2:eof_action=pass[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-b:v','3600k','-maxrate','9000k','-bufsize','14000k','-c:a','aac','-b:a','192k','-t',D,*col,O+'/upload_hd.mp4')
    br=int((3.40e6*8/D-136e3)/1000)
    for p in '12': sh('ffmpeg','-v','error','-y','-i',O+'/upload_hd.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','medium','-b:v',f'{br}k','-maxrate',f'{br*3}k','-bufsize',f'{br*6}k','-pass',p,'-passlogfile',f'{B}/2p{v}',*(['-an','-f','null','/dev/null'] if p=='1' else ['-af','alimiter=limit=0.62:level=0:attack=1:release=50','-c:a','aac','-b:a','160k','-t',D,*col,O+'/upload.mp4']))
    print(v,os.path.getsize(O+'/upload_hd.mp4')//1000,'kB',os.path.getsize(O+'/upload.mp4')//1000,'kB')
