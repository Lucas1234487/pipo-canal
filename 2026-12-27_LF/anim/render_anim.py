# python3 render_anim.py <plano> <h|v> [fatia/total] [passo]   SAIDA=pasta NUCLEOS=n ESC=1 AM=48 -> SAIDA/<plano>_<fmt>/fNNNNN.png (quadro do filme); retoma de onde parou
import sys,os,time
import bpy,cenas2 as cenas,palco
P,fmt=sys.argv[1:3]; k,n=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/')); passo=int(sys.argv[4]) if len(sys.argv)>4 else 1
f0,f1=cenas.PLANOS[P]; D=f"{os.environ.get('SAIDA','/tmp/lf/anim')}/{P}_{fmt}"; os.makedirs(D,exist_ok=True)
so=[int(x) for x in os.environ.get('SO','').split(',') if x]; fs=so[k::n] or list(range(f0,f1,passo))[k::n]; fs=[f for f in fs if not os.path.exists(f'{D}/f{f:05d}.png')]
S=palco.nova(fmt,int(os.environ.get('AM',48)),float(os.environ.get('ESC',1))); pose=getattr(cenas,P)(S); t0=time.time()
for f in fs:
    pose(f/30); S.cycles.seed=f; t=f'{D}/_t{f}.png'; S.render.filepath=t; bpy.ops.render.render(write_still=True); os.replace(t,f'{D}/f{f:05d}.png')
print('PLANO',P,fmt,f'{k}/{n}','quadros',len(fs),'s/quadro',round((time.time()-t0)/max(1,len(fs)),1),flush=True)
