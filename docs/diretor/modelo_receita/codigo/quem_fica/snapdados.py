import numpy as np,glob,sys; sys.path.insert(0,'/tmp/ml/run')
NB=['luz0','luz','contraste0','contraste','satur0','satur','cor0','cor','quente','detalhe0','detalhe','centro0','centro','detalhe_varia','mov_0_05','mov_05_1','mov_1_2','mov_2_3','mov_3_5','mov_max','mov_med','cortes','t_1o_corte','cortes_ate_1.5s','luz_varia','topo0','base0','muda_em_1s']; NS=['db_s1','db_s2','db_s3','db_s4','db_s5','db_varia','som_comeca','centroide','voz','grave','ataque','ataque_max','ritmo_fala','silencio','db_0.2s','tem_som']
NOMES=NB+NS+['duracao','formato','lido']
GR={'movimento':['mov_0_05','mov_05_1','mov_1_2','mov_2_3','mov_3_5','mov_max','mov_med'],'cortes':['cortes','t_1o_corte','cortes_ate_1.5s','muda_em_1s','luz_varia'],'cor_e_luz':['luz0','luz','satur0','satur','cor0','cor','quente'],'composicao':['contraste0','contraste','detalhe0','detalhe','centro0','centro','detalhe_varia','topo0','base0'],'som':['db_s1','db_s2','db_s3','db_s4','db_s5','db_varia','som_comeca','db_0.2s','grave','ataque','ataque_max','tem_som','centroide'],'voz':['voz','ritmo_fala','silencio'],'duracao':['duracao','formato']}
def carrega():
    Z=[np.load(f) for f in sorted(glob.glob('/tmp/ml/snap/g/*.npz'))]; v=np.concatenate([z['v'] for z in Z]); _,i=np.unique(v,return_index=True); J=lambda k:np.concatenate([z[k] for z in Z])[i]
    v=v[i]; y=J('y').astype(int); s=J('s'); c=J('c').astype(np.float32); f=J('f'); w=J('w').astype(np.float32)   # EQUIL: treino com as 3 respostas por igual
    r=np.random.default_rng(3); tr=np.where(s!='test')[0]; n=min(np.bincount(y[tr],minlength=3)); m=int(n*1.15); k=np.sort(np.concatenate([r.permutation(tr[y[tr]==q])[:m] for q in range(3)]+[np.where(s=='test')[0]])); return v[k],y[k],s[k],c[k],f[k],w[k]
def nossos():
    z=np.load('/tmp/ml/nossos_olho.npz'); return [tuple(k) for k in z['k']],z['c'].astype(np.float32),z['f'],z['w'].astype(np.float32)
