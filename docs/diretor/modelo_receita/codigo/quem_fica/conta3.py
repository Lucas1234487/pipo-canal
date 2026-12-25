import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/ml/run/conta2.py').read())
IT['MAOS, algo prestes (forte)']=IT.pop('cenario vazio forte'); IT['cenario sem ninguem (forte)']=(gs[:,6]>np.percentile(gs[:,6],80),gb[:,6]>np.percentile(gs[:,6],80),gn[:,6]>np.percentile(gs[:,6],80))
sh=lambda j,q:(gs[:,j]>np.percentile(gs[:,j],q),gb[:,j]>np.percentile(gs[:,j],q),gn[:,j]>np.percentile(gs[:,j],q)); IT['conflito forte']=sh(0,85); IT['meme forte']=sh(2,85); IT['MAOS, algo prestes (forte)']=sh(5,80)
nm=list(IT); A=np.column_stack([IT[k][0] for k in nm]).astype(float); P=np.column_stack([IT[k][1] for k in nm]).astype(float); T2=np.vstack([A,P]); Y2=np.r_[y,yb]; r=np.random.default_rng(11)
print('prova honesta: escolhe em metade das duas bases, testa na outra metade'); L=[]; cont={}
for k in range(8):
    h=r.random(len(Y2))<.5; s_=escolhe(T2[h],Y2[h],14); S=(T2[~h][:,[a for a,_ in s_]]*np.array([b for _,b in s_])).sum(1); y_=Y2[~h]; L.append((au(y_[y_!=1],S[y_!=1]),len(s_))); 
    for a,b in s_: cont[f'{b:+d} {nm[a]}']=cont.get(f'{b:+d} {nm[a]}',0)+1
print('  acerto medio %.3f, itens %.1f'%tuple(np.mean(L,0)),'| quantas vezes cada item foi escolhido em 8: '+' | '.join(f'{k} {v}' for k,v in sorted(cont.items(),key=lambda t:-t[1])[:22]))
OITO=['som forte que depois baixa','cara de meme com legenda','F situacao, fala, tentando ou todo mundo','MAOS, algo prestes (forte)','CONFLITO na cena','cara ironica','movimento em rajada','frase + fala logo']; a_,p_=A[:,[nm.index(k) for k in OITO]].sum(1),P[:,[nm.index(k) for k in OITO]].sum(1); print(f'OITO ITENS, 1 ponto cada: base {au(y[e],a_[e]):.3f} | PC {au(yb[eu],p_[eu]):.3f}'); print('  '+' | '.join(f'{k}: base {(y[(a_>=a)&(a_<=b)]==2).mean()*100:.0f}/{(y[(a_>=a)&(a_<=b)]==0).mean()*100:.0f} PC {(yb[(p_>=a)&(p_<=b)]==2).mean()*100:.0f}/{(yb[(p_>=a)&(p_<=b)]==0).mean()*100:.0f} (n {((a_>=a)&(a_<=b)).sum()}/{((p_>=a)&(p_<=b)).sum()})' for k,a,b in(('0',0,0),('1',1,1),('2',2,2),('3',3,3),('4',4,4),('5',5,5),('6 ou mais',6,8))))
print('o que cada um soma sobre os outros sete (pontos), base|PC: '+' | '.join(f'{k} {np.linalg.lstsq(np.column_stack([np.ones(len(y)),A[:,[nm.index(q) for q in OITO]]]),y-1.,rcond=None)[0][1+i]*100:+.0f}|{np.linalg.lstsq(np.column_stack([np.ones(len(yb)),P[:,[nm.index(q) for q in OITO]]]),yb-1.,rcond=None)[0][1+i]*100:+.0f}' for i,k in enumerate(OITO)))
# ver exemplos de cara ironica, fala entre aspas e arranque
qi=lambda k:np.where(k&(y==2))[0]; r=np.random.default_rng(4); j=TO.index('ironic and sarcastic'); D_=dict(ironica=qi((im0[:,j]>np.percentile(im0[:,j],93))),aspas=qi(M0['FALA de alguem entre aspas']&F0),arranque=qi(IT['arranque depois de 1,5 s'][0]&(L0[0][:,0]=='A')),pausa=qi(IT['pausa parada no meio (som baixo e imagem parada)'][0]&(L0[0][:,0]=='A'))); print({k:len(q) for k,q in D_.items()})
import json; V=json.load(open('/tmp/ml/snap/oids.json')); print(type(V),len(V))
import sys; sys.argv=['x','/tmp/ml/snap/pc1.npz']; ids=np.load('/tmp/ml/ids0.npy') if __import__('os').path.exists('/tmp/ml/ids0.npy') else None; json.dump({k:[int(a) for a in r.permutation(q)[:12]] for k,q in D_.items()},open('/tmp/ml/ver_idx.json','w'))
