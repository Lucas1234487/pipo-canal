"""A prova final, nos canais trancados (parte 4). Abre UMA vez. Antes de abrir, a mistura e os padroes ja estao escritos em prova_plano_<ALVO>.json e no repositorio.
  python prova_final.py --plano            escolhe a mistura enxuta so com as partes 0 a 3 e escreve o plano
  python prova_final.py --ensaio           faz de conta que a parte 3 e a trancada (para testar o programa)
  python prova_final.py --abrir            abre a parte 4, uma vez so"""
import os,sys,json,argparse,warnings; warnings.filterwarnings('ignore')
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--plano',action='store_true'); a.add_argument('--ensaio',action='store_true'); a.add_argument('--abrir',action='store_true'); g=a.parse_args()
import estouro_busca as EB
from estouro_dados import *
AQUI=os.path.dirname(os.path.abspath(__file__)); PLANO=os.path.join(AQUI,'..','..','resultados',f'prova_plano_{ALVO}.json'); ABERTA=cam(f'prova_aberta_{ALVO}.json')
SERVEM=['CatBoost que escolhe','LightGBM','LightGBM que ordena (xendcg)','LDA','regressao logistica (escolha entre 6)','logistica com curvas','nucleo por ondas aleatorias','XGBoost que ordena']; arq=lambda m:f'{m}__tudo'.replace(' ','_').replace('/','_')
def z6(o): M=np.asarray(o,np.float64).reshape(-1,Q); M=M-M.mean(1,keepdims=True); return M
def plano():
    d=EB.dados(); N=[(m,arq(m)) for m in SERVEM]+[(x,x) for x in('grande_razao','grande_tres','grande_estouro','grande_taxa','grande_dobro','le_media_0_juntas','le_conv_0_juntas','le_atencao_0_juntas')]; L=[(n,z6(np.load(os.path.join(EB.OOF,f+'.npy')))) for n,f in N if os.path.exists(os.path.join(EB.OOF,f+'.npy'))]; no=[n for n,_ in L]; Z=np.stack([m/m.std() for _,m in L]); w=lambda S:((S[...,:1]>S[...,1:])+.5*(S[...,:1]==S[...,1:])).mean(-1)
    def escolhe(q,passos=24):
        z=Z[:,q]; e=list(np.argsort(-w(z).mean(1))[:3]); s=z[e].sum(0)
        for _ in range(passos):
            v=w(s[None]+z).mean(1); j=int(v.argmax())
            if v[j]<=w(s[None]).mean()+1e-5: break
            e.append(j); s=s+z[j]
        return e
    o=np.zeros((d.ng,Q))
    for k in range(4): e=escolhe(d.fd!=k); o[d.fd==k]=Z[e][:,d.fd==k].sum(0)
    e=escolhe(np.ones(d.ng,bool)); c=collections.Counter(no[j] for j in e); P=dict(alvo=ALVO,contas=dict(c),desvio={no[j]:float(L[j][1].std()) for j in set(e)},esperado=dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),erro=erro(o,d.canal)),sozinhas={n:round(par(m.ravel()),4) for n,m in L}); json.dump(P,open(PLANO,'w',encoding='utf-8'),ensure_ascii=False,indent=1); diz('plano',P); return P
def confere(P,ensaio):
    """antes de abrir: toda parte do plano tem de ser uma conta que treina aqui ou ter a saida de prova pronta; se faltar, para (nao soma uma mistura menor que a planejada)"""
    ms=EB.modelos(); falta=[n for n in P['contas'] if n not in ms and not os.path.exists(os.path.join(EB.OOF,f'prova_{"ensaio" if ensaio else "aberta"}_{n}.npy'))]
    if falta: raise SystemExit(f'PARADO antes de abrir: falta a saida de prova de {falta} em {EB.OOF} (rodar o programa de cada uma com --prova {"ensaio" if ensaio else "aberta"})')
def roda(P,ensaio,nproc):
    confere(P,ensaio); d=EB.dados(); T=d if ensaio else Dados(prova=True); treino=[0,1,2] if ensaio else [0,1,2,3]; ql=T.linhas(T.fd==3) if ensaio else np.arange(len(T.y)); ng=len(ql)//Q; ms=EB.modelos(); S=np.zeros((ng,Q)); cada={}
    for n in P['contas']:   # confere o tamanho de todas antes de somar ou mostrar qualquer acerto
        f=os.path.join(EB.OOF,f'prova_{"ensaio" if ensaio else "aberta"}_{n}.npy')
        if n not in ms and np.load(f,mmap_mode='r').size!=ng*Q: raise SystemExit(f'PARADO antes de mostrar acerto: {f} tem {np.load(f,mmap_mode="r").size} notas e a prova tem {ng*Q} (gerada com outros dados?)')
    class J:pass
    for n,peso in P['contas'].items():
        o=np.zeros((ng,Q))
        if n in ms:
            for k in treino:   # as mesmas contas da busca: cada uma treinada sem uma das partes; a nota e a media delas
                tr=d.linhas(np.isin(d.fd,treino)&(d.fd!=k)); x=J(); x.X=np.concatenate([d.X[tr],T.X[ql]]); x.C=np.concatenate([d.C[tr],T.C[ql]]); x.y=np.concatenate([d.y[tr],np.zeros(len(ql),np.float32)]); a_=np.arange(len(tr)); b_=np.arange(len(tr),len(x.X)); m=z6(ms[n](x,a_,b_,np.arange(d.F))); o+=m/m.std()
        else:
            f=os.path.join(EB.OOF,f'prova_{"ensaio" if ensaio else "aberta"}_{n}.npy')
            if not os.path.exists(f): raise SystemExit(f'PARADO: falta {f} (rodar o programa dela com --prova)')
            v=np.load(f)
            if v.size!=ng*Q: raise SystemExit(f'PARADO: {f} tem {v.size} notas e a prova tem {ng*Q}')
            m=z6(v); o=m/m.std()
        o/=o.std(); S+=peso*o; cada[n]=par(o.ravel()); diz(n,'peso',peso,'acerto',round(cada[n],4))
    no=T.nossa[T.fd==3] if ensaio else T.nossa; ca=T.canal[T.fd==3] if ensaio else T.canal; s=S.ravel(); t=np.sort(S,1); c=(t[:,-1]-t[:,-2])>np.quantile(t[:,-1]-t[:,-2],.75); R=dict(mesas=ng,canais=int(len(set(ca.tolist()))),acerto=par(s),erro=erro(s,ca),topo=topo(s),nossa=par(s,no),topo_com_certeza=float((S.argmax(1)==0)[c].mean()),cada=cada,esperado=P['esperado']); diz(R); return R
if __name__=='__main__':
    if g.plano: plano()
    elif g.ensaio: EB.grava('prova_ensaio',roda(json.load(open(PLANO,encoding='utf-8')),True,g.processos))
    elif g.abrir:
        if os.path.exists(ABERTA): diz('ja foi aberta:',open(ABERTA).read()[:600]); raise SystemExit(0)
        P=json.load(open(PLANO,encoding='utf-8')); R=roda(P,False,g.processos); json.dump(R,open(ABERTA,'w'),ensure_ascii=False,indent=1); EB.grava('prova_final',R)
