# renderiza um plano, ou uma fatia dele, e retoma de onde parou.
# python3 render_plano.py <plano> [fatia/total]     SAIDA=pasta  NUCLEOS=n  -> SAIDA/<plano>/{info.json,base.png,fNNN.png}
import sys,os,json,time
from cenas3 import *
import planos
def main():
    nome=sys.argv[1]; k,n=map(int,(sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')); fab,par,esc=planos.PLANOS[nome]; S,pose,cx,dur=fab(**par); W0,H0=S.render.resolution_x,S.render.resolution_y; W,H=round(W0*esc),round(H0*esc); S.render.resolution_x,S.render.resolution_y=W,H
    cx=[int(cx[0]*esc),int(cx[1]*esc),min(W,int(cx[2]*esc)+1),min(H,int(cx[3]*esc)+1)]; D=f'{O}/{nome}'; os.makedirs(D,exist_ok=True); ult=None; mapa=[]
    for f in range(int(dur*12)+1):
        pose(f/12); bpy.context.view_layer.update(); e=hash(tuple(round(v,4) for o in S.objects if o.type=='MESH' and not o.hide_render for r in o.matrix_world for v in r)); mapa.append(mapa[-1] if e==ult else f); ult=e
    json.dump(dict(regiao=cx,res=(W,H),esc=esc,fps=12,mapa=mapa),open(f'{D}/info.json','w')); un=sorted(set(mapa)); fila=[u for i,u in enumerate(un) if i%n==k]; ts=[]
    def faz(arq,reg,am):
        if os.path.exists(arq): return
        t=arq.replace('.png','_tmp.png'); d=render(S,t,reg,am); os.replace(t,arq); return d
    if k==0: pose(0); faz(f'{D}/base.png',None,8)
    for u in fila:
        pose(u/12); d=faz(f'{D}/f{u:03d}.png',cx,5); d and ts.append(d)
    print('PLANO',nome,f'{k}/{n}','res',W,H,'regiao',cx,'unicos',len(un),'feitos',len(ts),'s/quadro',round(sum(ts)/max(1,len(ts)),2),flush=True)
main()
