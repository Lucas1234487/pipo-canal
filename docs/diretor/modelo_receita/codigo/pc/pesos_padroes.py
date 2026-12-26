"""pesos de cada padrao, todos juntos, para canal pequeno (o nosso caso)"""
import sys,os,json; os.environ['TETO']='250'; sys.path.insert(0,'/home/claude/pipo-canal/docs/diretor/modelo_receita/codigo/pc')
import padroes as P,numpy as np
arq=sys.argv[1]; s=P.Serie('conteudo' if P.QUAL in('estouro','seguir') else None); s.S=None; ix={f'{n} [{g}]':i for i,(n,g) in enumerate(zip(s.N,s.G))}; D=json.load(open(arq))['guardados']; s.M=[np.logical_and.reduce(s.F[[ix[x] for x in r['receita']]]) for r in D if all(x in ix for x in r['receita'])]; R=[r['receita'] for r in D if all(x in ix for x in r['receita'])]; out=[]
b,e,_=s.ajusta(s.a|s.p); bn,en,_=s.ajusta((s.a|s.p)&s.no)
for r,x,y,z,w in zip(R,b,e,bn,en): out.append(dict(receita=r,todos=[float(x),float(y)],pequeno=[float(z),float(w)])); print(f"{' + '.join(q.split(' [')[0] for q in r):80s} todos {np.exp(x):.2f} (+-{y:.2f}) pequeno {np.exp(z):.2f} (+-{w:.2f})")
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
