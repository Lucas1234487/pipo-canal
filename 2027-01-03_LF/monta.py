# render em pedacos alinhados aos cortes (2 de cada vez). python3 monta.py [FB] -> /tmp/pf/lp/pNN.mkv; apagar um pedaco refaz so ele
import os,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
P0=os.path.dirname(os.path.abspath(__file__)); FB='FB' in sys.argv; env=dict(os.environ,**({'FB':'1'} if FB else {})); O='/tmp/pf/lp'; os.makedirs(O,exist_ok=True)
c=subprocess.run([sys.executable,'-c','import cap8 as K,json; print(json.dumps([[round(K.ini(i)*30) for i in K.ORD],round(K.FIMV*30),round(K.C8["i7"]*30)]))'],cwd=P0,env=env,capture_output=True,text=True,check=True); S,N,I7=json.loads(c.stdout.strip().split('\n')[-1])
B=[0]
for s in S[1:]:
    if s-B[-1]>=480 or s==I7: B.append(s)
B.append(N); J=[(k,a,b) for k,(a,b) in enumerate(zip(B,B[1:]))]; nome=lambda k,a:f'{O}/p{k:02d}.mkv' if not(FB and a>=I7) else f'{O}/p{k:02d}_fb.mkv'
if FB: J=[j for j in J if j[1]>=I7]
json.dump([[nome(k,a),a,b] for k,a,b in J],open(O+('/lista_fb.json' if FB else '/lista.json'),'w'))
def r(j):
    k,a,b=j; o=nome(k,a)
    if os.path.exists(o): return
    subprocess.run([sys.executable,'cap8.py','corpo',o+'.tmp.mkv',str(a),str(b)],cwd=P0,env=env,check=True,stdout=subprocess.DEVNULL); os.replace(o+'.tmp.mkv',o); print(k,a,b,flush=True)
if 'lista' not in sys.argv:
    with ThreadPoolExecutor(2) as e: list(e.map(r,J))
print('PRONTO',len(J),N,flush=True)
