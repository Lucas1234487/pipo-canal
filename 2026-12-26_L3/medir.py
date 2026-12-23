# tempo real por cena em 2 nucleos: 2 quadros da regiao animada em qualidade final + a placa parada (1 por cenario). NUCLEOS=2 python3 medir.py s5a ...
import sys,json,time,os
from cenas2 import *
A='/tmp/l3/medidas.json'
for k in sys.argv[1:]:
    M=json.load(open(A)) if os.path.exists(A) else {}
    f,p,falas=V[k]; t0=time.time(); S,pose,cx,dur=f(**p); mont=time.time()-t0; S.cycles.samples=5; q=[]; un=0; ult=None
    for i in range(int(dur*12)+1):
        pose(i/12); bpy.context.view_layer.update(); e=hash(tuple(round(v,4) for o in S.objects if o.type=='MESH' and not o.hide_render for r in o.matrix_world for v in r)); un+=e!=ult; ult=e
    for u in(.55,.7): pose(dur*u); q.append(render(S,f'{O}/med.png',cx))
    b=None
    pose(dur)
    if not any(m['cenario']==f.__name__ and m.get('placa') for m in M.values()): b=render(S,f'{O}/{k}_final.png',am=8)
    else: S.render.resolution_percentage=50; render(S,f'{O}/{k}_final.png',am=5)
    M[k]=dict(cenario=f.__name__,quadro_s=round(q[1],2),primeiro_s=round(q[0],2),unicos=un,anim_s=dur,placa=b and round(b,1),montagem=round(mont,1),Mpx=round((cx[2]-cx[0])*(cx[3]-cx[1])/1e6,2)); print(k,M[k],flush=True); json.dump(M,open(A,'w'),indent=1)
