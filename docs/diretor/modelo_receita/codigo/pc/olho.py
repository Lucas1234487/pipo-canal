# o que o video mostra e toca nos primeiros 5 segundos (serve para a base publica e para os nossos)
import av,io,os,numpy as np,cv2,onnxruntime as ort
cv2.setNumThreads(1); av.logging.set_level(av.logging.PANIC); _o=None
def texto(im):   # o que esta escrito na tela: [texto, confianca, x0, y0, x1, y1]
    global _o
    if _o is None:
        from rapidocr_onnxruntime import RapidOCR; _o=RapidOCR(intra_op_num_threads=1,inter_op_num_threads=1)
    h,w=im.shape[:2]; r,_=_o(cv2.cvtColor(im,cv2.COLOR_RGB2BGR)); return [(x[1],round(float(x[2]),2),*(np.array(x[0]).min(0)/[w,h]).round(3).tolist(),*(np.array(x[0]).max(0)/[w,h]).round(3).tolist()) for x in (r or []) if float(x[2])>.6]
TF=[0.,.5,1.,2.,3.,4.5]; _s=None
def sess():
    global _s
    if _s is None:
        o=ort.SessionOptions(); o.intra_op_num_threads=1; _s=ort.InferenceSession(os.path.join(os.environ['PIPO_ML'],'vision_model_quantized.onnx'),o)
    return _s
MU=np.array([.48145466,.4578275,.40821073],np.float32); SD=np.array([.26862954,.26130258,.27577711],np.float32)
def clip_im(L): x=np.stack([((cv2.resize(f,(224,224),interpolation=cv2.INTER_AREA).astype(np.float32)/255-MU)/SD).transpose(2,0,1) for f in L]); r=sess().run(None,{'pixel_values':x}); e=r[0]; return e/np.linalg.norm(e,axis=1,keepdims=True)
def voz_(F,fr,p): return F[:,(fr>300)&(fr<3400)].sum(1)/p
def abre(b):
    c=av.open(io.BytesIO(b) if isinstance(b,(bytes,bytearray)) else b); v=c.streams.video[0]; v.thread_type='AUTO'; v.codec_context.thread_count=1; dur=float(c.duration/1e6) if c.duration else float((v.duration or 0)*v.time_base); return c,v,dur
def le(b,fim=5.05):
    c,v,dur=abre(b); G=[];K=[];P=0;ult=-1; t=0.; t0=None
    try:
        for f in c.decode(v):
            t=float(f.pts*v.time_base) if f.pts is not None else t+1/30
            if t0 is None: t0=t
            t-=t0
            if t>fim: break
            quer=P<len(TF) and t>=TF[P]-.02; tick=int(t*8+1e-6)
            if quer or tick>ult:
                im=f.to_ndarray(format='rgb24'); h,w=im.shape[:2]
                if tick>ult: s=cv2.resize(im,(90,160),interpolation=cv2.INTER_AREA); G.append((t,s)); ult=tick
                while P<len(TF) and t>=TF[P]-.02: K.append(im if max(h,w)<700 else cv2.resize(im,(w*640//max(h,w),h*640//max(h,w)),interpolation=cv2.INTER_AREA)); P+=1
    except Exception: pass
    asp=v.width/max(1,v.height); c.close(); return G,K,dur,asp,(G[-1][0] if G else 0)
def som(b,fim=5.,serie=None):
    try:
        c=av.open(io.BytesIO(b) if isinstance(b,(bytes,bytearray)) else b); a=c.streams.audio[0]; R=av.AudioResampler('flt','mono',16000); X=[]; n=0
        try:
            for f in c.decode(a):
                for r in R.resample(f): X.append(r.to_ndarray()[0]); n+=X[-1].size
                if n>16000*fim: break
        except Exception: pass
        c.close(); x=np.concatenate(X)[:int(16000*fim)] if X else np.zeros(16000)
    except Exception: return np.r_[np.full(15,np.nan),0.]
    if len(x)<16000: x=np.pad(x,(0,16000-len(x)))
    q=x[:len(x)//400*400].reshape(-1,400); db=20*np.log10(np.sqrt((q**2).mean(1))+1e-5); seg=[db[i*40:(i+1)*40].mean() if len(db)>i*40 else np.nan for i in range(5)]
    F=np.abs(np.fft.rfft(q*np.hanning(400),axis=1))**2; fr=np.fft.rfftfreq(400,1/16000); p=F.sum(1)+1e-9; cen=(F*fr).sum(1)/p; voz=F[:,(fr>300)&(fr<3400)].sum(1)/p; gra=F[:,fr<200].sum(1)/p; fl=np.maximum(np.diff(db),0)
    if serie is not None:
        for i in range(40):
            j=slice(i*5,i*5+5)
            if len(db)>i*5: serie[i]=(db[j].mean(),voz_(F,fr,p)[j].mean(),np.log10(cen[j].mean()+1),np.r_[0,fl][j].max())
    env=np.exp((db-db.max())/8.7); m=np.abs(np.fft.rfft(env-env.mean())); mf=np.fft.rfftfreq(len(env),.025); mod=m[(mf>2)&(mf<8)].sum()/(m[1:].sum()+1e-9)
    ini=np.argmax(db>db.max()-25)*.025; return np.r_[seg,db.std(),ini,cen.mean(),voz.mean(),gra.mean(),fl.mean(),np.sort(fl)[-5:].mean(),mod,(db<-50).mean(),db[:8].mean(),1.]
def baixo(G):
    T=np.array([g[0] for g in G]); A=np.stack([g[1] for g in G]).astype(np.float32); Y=A@np.array([.299,.587,.114],np.float32); mx,mn=A.max(3),A.min(3); sat=((mx-mn)/(mx+1)).mean((1,2)); D=np.abs(np.diff(Y,axis=0)).mean((1,2)) if len(Y)>1 else np.zeros(1); td=T[1:] if len(Y)>1 else np.zeros(1); cor=D>28
    gx=np.abs(np.diff(Y,axis=2)).mean((1,2)); gy=np.abs(np.diff(Y,axis=1)).mean((1,2)); rg=A[...,0]-A[...,1]; yb=.5*(A[...,0]+A[...,1])-A[...,2]; cf=np.sqrt(rg.var((1,2))+yb.var((1,2)))+.3*np.sqrt(rg.mean((1,2))**2+yb.mean((1,2))**2)
    seg=lambda x,t,a,b:float(x[(t>=a)&(t<b)].mean()) if ((t>=a)&(t<b)).any() else np.nan
    ce=Y[:,40:120,20:70].std((1,2)); lum=Y.mean((1,2)); con=Y.std((1,2)); quente=(A[...,0]-A[...,2]).mean((1,2))
    f=[lum[0],lum.mean(),con[0],con.mean(),sat[0],sat.mean(),cf[0],cf.mean(),quente.mean(),gx[0]+gy[0],(gx+gy).mean(),ce[0],ce.mean(),(gx+gy)[:]. std(),*(seg(D,td,a,b) for a,b in((0,.5),(.5,1),(1,2),(2,3),(3,5.1))),D.max(),np.median(D),int(cor.sum()),float(td[cor][0]) if cor.any() else 6.,int((cor&(td<1.5)).sum()),lum.std(),Y[0,:40].std(),Y[0,120:].std(),float(np.abs(Y[0]-Y[min(len(Y)-1,8)]).mean())]
    return np.array(f,np.float32)
NB=['luz0','luz','contraste0','contraste','satur0','satur','cor0','cor','quente','detalhe0','detalhe','centro0','centro','detalhe_varia','mov_0_05','mov_05_1','mov_1_2','mov_2_3','mov_3_5','mov_max','mov_med','cortes','t_1o_corte','cortes_ate_1.5s','luz_varia','topo0','base0','muda_em_1s']; NS=['db_s1','db_s2','db_s3','db_s4','db_s5','db_varia','som_comeca','centroide','voz','grave','ataque','ataque_max','ritmo_fala','silencio','db_0.2s','tem_som']
def curvas(G):   # 8 pontos por segundo: luz, contraste, cor, detalhe, movimento
    T=np.array([g[0] for g in G]); A=np.stack([g[1] for g in G]).astype(np.float32); Y=A@np.array([.299,.587,.114],np.float32); mx,mn=A.max(3),A.min(3)
    C=np.stack([Y.mean((1,2)),Y.std((1,2)),((mx-mn)/(mx+1)).mean((1,2)),np.abs(np.diff(Y,axis=2)).mean((1,2)),np.r_[0,np.abs(np.diff(Y,axis=0)).mean((1,2))]],1); g=np.arange(40)/8
    return np.stack([np.interp(g,T,C[:,j]) for j in range(5)],1)
def tudo(b):
    import json; G,K,dur,asp,ate=le(b)
    if not K or ate<2.4: return None
    T=json.dumps([texto(K[min(1,len(K)-1)]),texto(K[min(4,len(K)-1)])],ensure_ascii=False)
    while len(K)<len(TF): K.append(K[-1])
    au=np.full((40,4),np.nan,np.float32); s=som(b,serie=au); return clip_im(K).astype(np.float16),np.r_[baixo(G),s,dur,asp,ate].astype(np.float32),np.hstack([curvas(G),au]).astype(np.float16),T
