import numpy as np,glob
F=['/mnt/user-data/uploads/485999b5-snap_pc_1.npz','/mnt/user-data/uploads/9599551d-snap_pc_2.npz','/mnt/user-data/uploads/d67d5b6e-snap_pc_3.npz']; Z=[np.load(f,allow_pickle=False) for f in F]; [print(f.split('-')[-1],{k:z[k].shape for k in z.files},str(z['base'][0])) for f,z in zip(F,Z)]
J={k:np.concatenate([z[k] for z in Z]) for k in('v','y','s','c','f','w','t')}; a=np.load('/tmp/ml/snap/pc1.npz',allow_pickle=False)['v']; v0=np.load('/tmp/ml/v0.npy'); b=lambda x:np.array([str(q).split('/')[-1] for q in x])
print('videos',len(J['v']),'unicos',len(np.unique(J['v'])),'| dos 1.829 antigos, estao aqui',int(np.isin(a,J['v']).sum()),'| novos',int((~np.isin(J['v'],a)).sum()),'| repetidos da minha base',int(np.isin(b(J['v']),b(v0)).sum()),'| respostas',np.bincount(J['y'].astype(int)).tolist(),'| divisao',dict(zip(*np.unique(J['s'],return_counts=True))))
nan=lambda x:~np.isfinite(x.astype(np.float32)).all(tuple(range(1,x.ndim))); print('com valor faltando: imagem',nan(J['c']).sum(),'numeros',nan(J['f']).sum(),'som e movimento',nan(J['w']).sum(),'| com texto lido',int(sum(bool(str(q)) for q in J['t'])))
np.savez('/tmp/ml/snap/pc_all.npz',**J)
