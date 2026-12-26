import numpy as np
Z=np.load('chave.npz'); au,ct,du,ids,o=Z['au'],Z['ct'],Z['du'],Z['ids'],Z['o']; N=len(au)
P=np.load('play_count.npy'); L=np.load('like_count.npy'); C=np.load('comment_count.npy'); S=np.load('share_count.npy'); K=np.load('collect_count.npy')
def ate(M,d): return M[:,:d+1].max(1).astype(float)          # contador acumulado: maior valor visto ate o dia d
obs=(P[:,10:15]>=0).any(1)                                     # tem leitura entre o dia 10 e o 14
fin=np.where(obs,ate(P,14),np.nan); fin[fin<0]=np.nan
ini=np.r_[0,np.where(np.diff(au))[0]+1,N]                      # comeco de cada canal
def base_ant(x,n=20,mi=10):                                    # mediana dos n anteriores do mesmo canal
    r=np.full(N,np.nan)
    for a,b in zip(ini[:-1],ini[1:]):
        y=x[a:b]
        for i in range(mi,b-a):
            q=y[max(0,i-n):i]; q=q[~np.isnan(q)]
            if len(q)>=mi: r[a+i]=np.median(q)
    return r
def base_dep(x,n=20,mi=10):
    r=np.full(N,np.nan)
    for a,b in zip(ini[:-1],ini[1:]):
        y=x[a:b]
        for i in range(0,b-a-mi):
            q=y[i+1:i+1+n]; q=q[~np.isnan(q)]
            if len(q)>=mi: r[a+i]=np.median(q)
    return r
