# renderiza as poses que o filme usa de um plano, ou uma fatia delas, e retoma de onde parou.
# python3 render_plano.py <plano> [fatia/total]     SAIDA=pasta  NUCLEOS=n  -> SAIDA/<plano>/{info.json,base.png,fNNNN.png}
import sys,os,json,time
import cenas4 as C, filme
from papel import render
import bpy
def monta(nome): f,p=filme.PLANOS[nome]; return getattr(C,f)(**p)
def estado(S): return hash(tuple(round(v,4) for o in S.objects if o.type in('MESH','LIGHT') and not o.hide_render for r in o.matrix_world for v in r))
def main():
    nome=sys.argv[1]; k,n=map(int,(sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')); S,pose,cx,_=monta(nome); W0,H0=S.render.resolution_x,S.render.resolution_y; esc=filme.escala(nome); W,H=round(W0*esc),round(H0*esc); S.render.resolution_x,S.render.resolution_y=W,H
    cx=[int(cx[0]*esc),int(cx[1]*esc),min(W,int(cx[2]*esc)+1),min(H,int(cx[3]*esc)+1)]; D=f'{C.O}/{nome}'; os.makedirs(D,exist_ok=True); us=filme.usados(nome); mapa={}; visto={}
    for u in us: pose(u/60); bpy.context.view_layer.update(); mapa[u]=visto.setdefault(estado(S),u)
    json.dump(dict(regiao=cx,res=(W,H),nat=(W0,H0),mapa=mapa),open(f'{D}/info.json','w')); un=sorted(visto.values()); fila=[u for i,u in enumerate(un) if i%n==k]; ts=[]; c=S.cycles; c.denoising_quality='BALANCED'
    def faz(arq,reg,am):
        if os.path.exists(arq): return
        t=arq.replace('.png','_tmp.png'); d=render(S,t,reg,am); os.replace(t,arq); return d
    if k==0: pose(us[0]/60); faz(f'{D}/base.png',None,8)
    for u in fila:
        pose(u/60); d=faz(f'{D}/f{u:04d}.png',cx,6); d and ts.append(d)
    print('PLANO',nome,f'{k}/{n}','res',W,H,'regiao',cx,'unicos',len(un),'de',len(us),'feitos',len(ts),'s/quadro',round(sum(ts)/max(1,len(ts)),2),flush=True)
if __name__=='__main__': main()
