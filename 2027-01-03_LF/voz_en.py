# fala em ingles, uma por linha, com cache. python3 voz_en.py -> /tmp/pf/en/l{i}.mp3
import sys,os,json,asyncio,time
sys.path.insert(0,'/home/claude/pipo-canal/kit'); import tts
P0=os.path.dirname(os.path.abspath(__file__)); LE=json.load(open(P0+'/roteiro_en.json')); O='/tmp/pf/en'; os.makedirs(O,exist_ok=True)
for i,t in enumerate(LE['lines']):
    k=f'{O}/l{i}.mp3'
    if os.path.exists(k): continue
    for n in range(25):
        try: asyncio.run(tts._edge_um(O,'tmp',t,LE['voice'],LE['rate'],LE['pitch'])); break
        except Exception as e: print('espera',type(e).__name__,flush=True); time.sleep(min(30,3*(n+1)))
    os.replace(O+"/ltmp.mp3",k); time.sleep(1.2)
print('ok',len(LE['lines']))
