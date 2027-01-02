"""Comite: um video so passa quando pelo menos X modelos aprovam. Compara com a mistura de hoje aprovando a MESMA quantidade de videos.
Dois comites: 'os 7' do plano da prova final e 'um por assunto' (o melhor modelo de cada grupo de caracteristicas, que olha so aquilo).
Dois jeitos de um modelo aprovar: o video ficou em 1o entre os 6 da mesa, ou ficou entre os 2 primeiros.
REGRA DE ESCOLHA, escrita antes de olhar a parte 4: tudo e medido nas partes 0-3. Entre as opcoes que aprovam pelo menos 1 video a cada 10 mesas,
vale a de maior ganho de acerto sobre a mistura de hoje. So vai para a parte 4 se esse ganho passar de 2 vezes o erro; senao a resposta e que o voto
nao ganha da mistura e a parte 4 nao e olhada de novo. A parte 4 ja foi aberta uma vez pela prova final,
entao isso e uma conferencia (segunda olhada), nao uma prova nova.
Nao muda nada do que ja existe: grava so em ~/pipo_ml/estouro/comite_estouro_v2. Uso: python comite.py"""
import os,sys,json,warnings; warnings.filterwarnings('ignore')
import numpy as np
import estouro_busca as EB
from estouro_dados import *

AQUI=os.path.dirname(os.path.abspath(__file__)); PLANO=os.path.join(AQUI,'..','..','resultados',f'prova_plano_{ALVO}.json')
JEITOS=((1,'1o lugar'),(2,'2 primeiros'))
SAI=cam(f'comite_{ALVO}_{VER}'); LINHAS=[]
def fala(*a): t=' '.join(str(x) for x in a); LINHAS.append(t); print(t,flush=True)
def arq(nome,grupo): return f'{nome}__{grupo}'.replace(' ','_').replace('/','_')
def z(o):   # nota contra a media da mesa, na mesma escala para todas as contas
    M=np.asarray(o,np.float64).reshape(-1,Q); M=M-M.mean(1,keepdims=True); s=M.std(); return M/(s if s>0 else 1.)
def desempata(M,semente):   # notas iguais nao podem favorecer a posicao 0, que e sempre o video certo
    return M+1e-9*np.random.default_rng(semente).random(M.shape)
def aprova(M,k): return np.argsort(np.argsort(-M,1,kind='stable'),1,kind='stable')<k
def mesmos_n(S,n):   # a mistura aprovando os n videos de maior nota
    m=np.zeros(S.size,bool); m[np.argsort(-S.ravel(),kind='stable')[:n]]=True; return m.reshape(S.shape)
def acerto(m): return float(m[:,0].sum()/m.sum()) if m.sum() else float('nan')
def erro_dif(a,b,canal,n=400):   # incerteza da diferenca, sorteando canais
    u,i=np.unique(canal,return_inverse=True); s=lambda v:np.bincount(i,v,minlength=len(u))
    A,B_,C,D_=s(a[:,0].astype(float)),s(a.sum(1).astype(float)),s(b[:,0].astype(float)),s(b.sum(1).astype(float)); W=np.random.default_rng(0).multinomial(len(u),np.ones(len(u))/len(u),n)
    d=W@A/np.maximum(W@B_,1)-W@C/np.maximum(W@D_,1); return float(d.std())
def tabela(notas,S,canal):
    """uma linha por (jeito, X): quantos passam e que parte dos aprovados estoura, no comite e na mistura de hoje com o mesmo numero"""
    o=[]
    for k,_ in JEITOS:
        V=sum(aprova(M,k).astype(int) for M in notas)
        for x in range(1,len(notas)+1):
            a=V>=x; n=int(a.sum())
            if not n: continue
            b=mesmos_n(S,n); o.append(dict(jeito=k,x=x,n=n,votos=acerto(a),media=acerto(b),dif=acerto(a)-acerto(b),erro=erro_dif(a,b,canal)))
    return o
def mostra(T,ng):
    for k,nome in JEITOS:
        fala(f'  aprovar = {nome}'); fala('    X  passam por 100 mesas  acerto dos aprovados  mistura de hoje  diferenca (erro)')
        for r in (r for r in T if r['jeito']==k): fala(f"   {r['x']:>2}  {100*r['n']/ng:>20.1f}  {100*r['votos']:>19.1f}%  {100*r['media']:>14.1f}%  {100*r['dif']:>+7.1f} ({100*r['erro']:.1f})")
def juntos(notas):
    """os modelos erram nos mesmos videos?"""
    C=np.array([aprova(M,1)[:,0] for M in notas]); E=~C; n=len(C)
    cond=np.mean([E[j][E[i]].mean() for i in range(n) for j in range(n) if i!=j and E[i].any()]); solto=np.mean(E.mean(1))
    fala(f'  quando um modelo erra o 1o lugar, outro tambem erra em {100*cond:.0f}% das vezes (se errassem cada um por si: {100*solto:.0f}%)')
    fala(f'  todos erram juntos em {100*E.all(0).mean():.1f}% das mesas (cada um por si: {100*np.prod(E.mean(1)):.1f}%); pelo menos um acerta em {100*C.any(0).mean():.0f}%')
def por_votos(notas,S):
    for k,nome in JEITOS:
        V=sum(aprova(M,k).astype(float) for M in notas); fala(f'  ordem so pelo numero de votos ({nome}): entre dois videos acerta {100*par(V.ravel()):.1f}% (mistura de hoje {100*par(S.ravel()):.1f}%)')
def nota_parte4(nome,grupo,d,T):
    """as mesmas contas do prova_final.py: 4 treinos nas partes 0-3, cada um sem uma parte; a nota e a media deles. Guarda para nao treinar de novo"""
    f=os.path.join(SAI,'p4_'+arq(nome,grupo)+'.npy')
    if os.path.exists(f):
        o=np.load(f)
        if o.size==len(T.y): return o
    diz('treinando',nome,'|',grupo); i=np.arange(d.F) if grupo=='tudo' else np.where(d.gr==grupo)[0]; o=np.zeros((len(T.y)//Q,Q))
    class J: pass
    for k in range(4):
        tr=d.linhas(d.fd!=k); x=J(); x.X=np.concatenate([d.X[tr],T.X]); x.C=np.concatenate([d.C[tr],T.C]); x.y=np.concatenate([d.y[tr],np.zeros(len(T.y),np.float32)])
        m=np.asarray(EB.modelos()[nome](x,np.arange(len(tr)),np.arange(len(tr),len(x.X)),i),float).reshape(-1,Q); m=m-m.mean(1,keepdims=True); o+=m/(m.std() or 1.)
    o=o.ravel(); np.save(f,o); return o
def main():
    os.makedirs(SAI,exist_ok=True); P=json.load(open(PLANO,encoding='utf-8')); d=EB.dados(); ms=EB.modelos(); le=lambda f:np.load(os.path.join(EB.OOF,f+'.npy'))
    # membros: (rotulo, arquivo das partes 0-3, conta, grupo). conta None = rede ou arvore grande, que ja tem a saida de prova gravada
    sete=[(n,arq(n,'tudo'),n,'tudo') if n in ms else (n,n,None,None) for n in P['contas']]
    falta=[f for _,f,_,_ in sete if not os.path.exists(os.path.join(EB.OOF,f+'.npy'))]
    if falta: raise SystemExit(f'PARADO: falta em {EB.OOF}: {falta}')
    areas=[]
    for g in d.grupos:
        c=[(par(le(arq(n,g))),n) for n in ms if os.path.exists(os.path.join(EB.OOF,arq(n,g)+'.npy')) and le(arq(n,g)).size==len(d.y)]
        if c: _,n=max(c); areas.append((f'{g} ({n})',arq(n,g),n,g))
    comites={'os 7':sete}
    if len(areas)>=3: comites['um por assunto']=areas
    else: fala('sem as saidas por grupo no PC: so o comite dos 7')
    Z={c:[desempata(z(le(f)),100+i) for i,(_,f,_,_) in enumerate(m)] for c,m in comites.items()}
    S=desempata(sum(P['contas'][n]*z(le(f)) for n,f,_,_ in sete),7)
    fala(f'=== PARTES 0-3: {d.ng} mesas de 6 videos (1 estourou). No chute, o aprovado estoura em 16,7% ===')
    fala(f'mistura de hoje: entre dois videos {100*par(S.ravel()):.1f}%, melhor entre 6 {100*topo(S.ravel()):.1f}%')
    T03={}
    for c,m in comites.items():
        fala(''); fala(f'--- comite "{c}" ({len(m)} modelos) ---'); fala('  sozinhos (entre dois videos): '+'; '.join(f'{r} {100*par(M.ravel()):.1f}%' for (r,*_),M in zip(m,Z[c])))
        juntos(Z[c]); por_votos(Z[c],S); T03[c]=tabela(Z[c],S,d.canal); mostra(T03[c],d.ng)
    fe=os.path.join(SAI,'escolha.json')
    if os.path.exists(fe): E=json.load(open(fe,encoding='utf-8'))
    else:
        cand=[dict(r,comite=c) for c,t in T03.items() for r in t if r['n']>=d.ng/10]
        E=max(cand,key=lambda r:(r['dif'],r['n'])); json.dump(E,open(fe,'w',encoding='utf-8'),ensure_ascii=False)
    nome_j=dict(JEITOS)[E['jeito']]
    fala(''); fala(f"ESCOLHIDA nas partes 0-3: comite \"{E['comite']}\", aprovar = {nome_j}, X = {E['x']} (ganho de {100*E['dif']:+.1f} ponto, erro {100*E['erro']:.1f})")
    def grava(p4):
        json.dump(dict(escolha=E,partes_0a3=T03,parte4=p4),open(os.path.join(SAI,'comite.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
        open(os.path.join(SAI,'comite.txt'),'w',encoding='utf-8').write('\n'.join(LINHAS)+'\n'); diz('gravado em',os.path.join(SAI,'comite.txt'))
    if not E['dif']>2*E['erro']:
        fala('RESULTADO: nenhuma opcao de voto ganha da mistura de hoje aprovando a mesma quantidade. A parte 4 nao foi olhada de novo.'); grava(None); return
    # parte 4: so a opcao escolhida
    T=Dados(prova=True); ng4=len(T.y)//Q
    def saida4(conta,f,n,g):
        if n is None:
            v=np.load(os.path.join(EB.OOF,f'prova_aberta_{f}.npy'))
            if v.size!=len(T.y): raise SystemExit(f'PARADO: prova_aberta_{f} tem {v.size} notas e a prova tem {len(T.y)}')
            return v
        return nota_parte4(n,g,d,T)
    S4=desempata(sum(P['contas'][m[0]]*z(saida4(*m)) for m in sete),7); a4=par(S4.ravel())
    fa=cam(f'prova_aberta_{ALVO}.json')
    if os.path.exists(fa):
        antes=json.load(open(fa,encoding='utf-8'))['acerto']
        if abs(a4-antes)>.003: raise SystemExit(f'PARADO: a mistura de hoje refeita deu {a4:.4f} na parte 4 e a prova final deu {antes:.4f}. Mande esta linha.')
    m=comites[E['comite']]; Z4=[desempata(z(saida4(*x)),100+i) for i,x in enumerate(m)]
    V=sum(aprova(M,E['jeito']).astype(int) for M in Z4); a=V>=E['x']; n=int(a.sum()); b=mesmos_n(S4,n)
    fala(''); fala(f'=== PARTE 4 (conferencia): {ng4} mesas de canais fora do treino ===')
    fala(f'mistura de hoje refeita: {100*a4:.1f}% entre dois videos (confere com a prova final)')
    fala(f'passam {100*n/ng4:.1f} videos a cada 100 mesas. Estouram {100*acerto(a):.1f}% dos aprovados pelo comite e {100*acerto(b):.1f}% dos aprovados pela mistura de hoje')
    fala(f'diferenca {100*(acerto(a)-acerto(b)):+.1f} ponto (erro {100*erro_dif(a,b,T.canal):.1f}). So vale como ganho se passar de 2 vezes o erro.')
    grava(dict(mesas=ng4,aprovados=n,comite=acerto(a),mistura=acerto(b),erro=erro_dif(a,b,T.canal),mistura_entre_dois=a4))
if __name__=='__main__': main()
