# receitas novas: trincas e quadras achadas na base 0, provadas no PC, com os itens corrigidos
import io,contextlib,itertools,pickle
with contextlib.redirect_stdout(io.StringIO()):
    s=open('/tmp/ml/run/conta2.py').read().split('nm=list(IT); A=')[0]; exec(s)
sh=lambda j,q:(gs[:,j]>np.percentile(gs[:,j],q),gb[:,j]>np.percentile(gs[:,j],q),gn[:,j]>np.percentile(gs[:,j],q)); IT.pop('cenario vazio forte'); IT['conflito forte']=sh(0,80); IT['meme forte']=sh(2,80); IT['maos prestes (forte)']=sh(5,80); IT['comparacao lado a lado']=sh(4,80); IT['emocao no rosto (forte)']=sh(1,80); IT['escola (forte)']=sh(3,80); IT['fundo liso']=sh(7,80); IT['imagem antiga']=sh(8,80)
for k in list(IT): 
    if k in('tem frase na tela','frase de 6+ palavras','F 5+ palavras','volta_alto_no_fim','F situacao, fala, tentando ou todo mundo','F situacao ou fala','F fala (aspas ou nome:)','nenhuma troca de cena em 5 s','mudo_no_1o','cenario vazio','F amor, saudade, beleza','F longa sem situacao, sem voce, sem fala (9+)','cara de ostentacao','cara fofa','mexe_forte_no_1o','sem fala nenhuma'): IT.pop(k)
nm=list(IT); A=np.column_stack([IT[k][0] for k in nm]); P=np.column_stack([IT[k][1] for k in nm]); print(len(nm),'itens'); R=[]
h0=np.random.default_rng(2).random(len(y))<.5
for q in(2,3):
    for co in itertools.combinations(range(len(nm)),q):
        a=A[:,co[0]]
        for j in co[1:]: a=a&A[:,j]
        n1=a.sum()
        if n1<(45 if q==2 else 32): continue
        s1,s2=sal(y,a&h0),sal(y,a&~h0)
        if min(s1,s2)<(34 if q==2 else 42): continue
        b=P[:,co[0]]
        for j in co[1:]: b=b&P[:,j]
        if b.sum()<(20 if q==2 else 14): continue
        R.append((min(sal(y,a),sal(yb,b)),q,sal(y,a),sal(yb,b),n1,b.sum(),(y[a]==2).mean()*100,(yb[b]==2).mean()*100,(y[a]==0).mean()*100,(yb[b]==0).mean()*100,co))
print(len(R),'combinacoes passaram na base (nas duas metades). No PC, saldo medio delas',round(np.mean([r[3] for r in R])),'e quantas continuam acima de +30:',round(np.mean([r[3]>30 for r in R])*100),'%')
R.sort(key=lambda t:-(t[2]*t[4]+t[3]*t[5])/(t[4]+t[5]+40)); usa=[]; print('as melhores, sem repetir a mesma ideia: segura/solta base | PC (n)')
for r in R:
    g=set(r[-1])
    if any(len(g&u)>=2 for u in usa): continue
    usa.append(g); print(f'  {" + ".join(nm[j] for j in r[-1]):110s} {r[6]:.0f}/{r[8]:.0f} | {r[7]:.0f}/{r[9]:.0f} ({r[4]}/{r[5]})')
    if len(usa)>=22: break
