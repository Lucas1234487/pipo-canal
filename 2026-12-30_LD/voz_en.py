# voz em ingles: uma fala por janela, ate 1,3x
import sys,os,json,asyncio,subprocess,time,wave,numpy as np
sys.path.insert(0,'/home/claude/pipo-canal/kit'); import tts
B='/tmp/ld30'; R=json.load(open('/home/claude/pipo-canal/fila/2026-12-30_LD/roteiro_en.json')); L=json.load(open(B+'/work/timing.json'))['lines']; O=B+'/en'; os.makedirs(O,exist_ok=True); SR=48000
import hashlib
def gera(i,t,jan):
    k=hashlib.md5(t.encode()).hexdigest()[:12]
    if not os.path.exists(f'{O}/l{k}.mp3'):
        for n in range(8):
            try: asyncio.run(tts._edge_um(O,k,t,R['voice'],'+16%',R['pitch'])); break
            except Exception as e: print('espera',type(e).__name__); time.sleep(5*(n+1))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{O}/l{k}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32); q=np.where(np.abs(x)>.008)[0]; x=x[max(0,q[0]-900):q[-1]+2500]; f=len(x)/SR/jan
    if f>1: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={min(1.3,f*1.01)}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32)
    w=wave.open(f'{O}/{i}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close(); return f
F=[]
for i,(l,t) in enumerate(zip(L,R['lines'])):
    j=(L[i+1]['start'] if i+1<len(L) else l['start']+l['dur']+3)-l['start']-.12; F.append((round(gera(i,t,j),2),i))
gera('curto','Like and follow PipoPop for more stories like this.',2.8); gera('curto_fb','Follow PipoPop for more stories like this.',2.8)
print('estoura 1,3:',[f for f in F if f[0]>1.3],'acelera:',[f for f in F if f[0]>1.05])
