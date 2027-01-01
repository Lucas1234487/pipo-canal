"""Rede que le a frase palavra por palavra e na ordem (o que esta escrito na tela e a legenda), treinada em TODOS os videos, com varias respostas na saida (estouro, 3x, razao, envio, salvo...).
A prova e nas mesmas mesas das outras contas. Uso: ALVO=estouro python le_frase.py --processos 10 --tipo conv --epocas 3
  --prova [aberta|ensaio] (com os mesmos --tipo/--sem/--epocas/--d/--drop/--nome): notas nas mesas trancadas para o prova_final.py, sem olhar resultado.
  Na aberta reaproveita as redes _p0.._p3.pt do OOF (mesmo treino: partes 0-3 sem uma); --retreina treina de novo. No ensaio treina sem a parte 3 e da nota nela."""
import os,sys,argparse,time
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--tipo',default='conv'); a.add_argument('--epocas',type=float,default=3); a.add_argument('--partes',default='0,1,2,3'); a.add_argument('--fr',type=float,default=1.); a.add_argument('--d',type=int,default=128); a.add_argument('--sem',type=int,default=0); a.add_argument('--drop',type=float,default=.2); a.add_argument('--nome',default=''); a.add_argument('--prova',nargs='?',const='aberta',choices=['aberta','ensaio'],default=None); a.add_argument('--retreina',action='store_true'); g=a.parse_args(); os.environ['OMP_NUM_THREADS']=str(g.processos)
import estouro_busca as EB
from estouro_dados import *
def garante(p):
    import importlib.util,subprocess
    if importlib.util.find_spec(p) is None: diz('instalando',p); subprocess.run([sys.executable,'-m','pip','install','-q',p],check=True)
TL,LG=40,32   # palavras da tela (ou capa) e da legenda que a rede le
if ALVO in KUAI:
    import seguir_base as SB; ca=SB.k
else: ca=cam
def frases(nproc=1):
    """numeros das palavras, uma linha por video: [tela][legenda]"""
    f=ca('frase_ids.npz')
    if os.path.exists(f): Z=np.load(f); return Z['T'],Z['uq'],Z['V']
    from tokenizers import Tokenizer; import struct
    if ALVO in KUAI: C,S=pickle.load(open(ca('leg.pkl'),'rb')); A,B_=[x or '' for x in S],[SB.AZ.sub(' ',x or '') for x in C]
    else: D,ST,_=pickle.load(open(cam('txt.pkl'),'rb')); R=np.where(np.load(cam('alvo.npz'))['sel'])[0]; A,B_=[ST[i].replace('\xa0',' ') for i in R],[LK.sub(' ',D[i]).replace('\xa0',' ') for i in R]
    t=Tokenizer.from_file(cam('m2v_tok.json')); sem_pad(t); T=np.full((len(A),TL+LG),-1,np.int32)
    for X,p,m in((A,0,TL),(B_,TL,LG)):
        t.enable_truncation(m)
        for k in range(0,len(X),20000):
            for i,e in enumerate(t.encode_batch([x[:400] for x in X[k:k+20000]],add_special_tokens=False)): z=uteis(e)[:m]; T[k+i,p:p+len(z)]=z
    uq,iv=np.unique(T[T>=0],return_inverse=True); T[T>=0]=iv; h=open(cam('m2v.safetensors'),'rb'); n=struct.unpack('<Q',h.read(8))[0]; j=json.loads(h.read(n))['embeddings']; h.close(); V=np.asarray(np.memmap(cam('m2v.safetensors'),np.float32,'r',8+n+j['data_offsets'][0],tuple(j['shape']))[uq]); c=np.bincount(iv,minlength=len(uq)).astype(float); w=np.sqrt(c); m=(V*w[:,None]).sum(0)/w.sum(); Q_=(V-m)*np.sqrt(w/w.sum())[:,None]; l,v=np.linalg.eigh(Q_.T@Q_); v=v[:,::-1]; V=((V-m)@v)/np.sqrt(l[::-1][:32].mean()); np.savez(f,T=T,uq=uq,V=V.astype(np.float16)); diz('frases',T.shape,'palavras diferentes',len(uq)); return T,uq,V.astype(np.float16)
def respostas():
    """o que a rede tenta acertar (1a coluna = a principal), peso de cada linha, parte e linhas das mesas"""
    if ALVO in KUAI:
        B=SB.Kuai(); Y,W,no=[],[],[]
        for n in (ALVO,*[x for x in KUAI if x!=ALVO]): x,_,r=B.taxa(SB.ALVOS[n]); mu=B.pl*r; Y.append(np.clip(np.log((x+r*1000)/(B.pl+1000)/r),-2.5,3)); W.append(np.where(mu>=1,mu/(mu+5),0)); no.append(n)
        x,_,r=B.taxa(SB.ALVOS[ALVO]); mu=B.pl*r; bi=((x>=2*mu)&(x>=10)&((x-mu)/np.sqrt(mu+1)>=3))[:,None]; Z=np.load(SB.monta(ALVO)); tab=np.column_stack([np.log(np.clip(B.F[:,0],1,900)),B.F[:,0]<=0]); return np.column_stack(Y),np.column_stack(W),no,bi.astype(np.float32),B.fold[B.can],Z['L'],tab,mu>=3
    A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; B=Base(); r=np.log(np.maximum(A['fin'][R],1)/np.maximum(A['b'][R],1)); Y,no=[np.clip(r,-3,5)],['razao']; F=np.maximum(np.asarray(B.P[R,14]),0).astype(float); e=np.load(cam('estado_tudo.npy'),mmap_mode='r'); ix=N_EST2.index
    for n,M,k_ in(('envio',B.S,'envio/view'),('salvo',B.K,'salvo/view'),('comentario',B.C,'comentario/view'),('curtida',B.L,'curtida/view')): y=np.log((np.maximum(np.asarray(M[R,14]),0)+.5)/(F+100))-np.asarray(e[:,ix(k_)],np.float64); Y.append(np.clip(y,*np.nanpercentile(y,[.5,99.5]))); no.append(n)
    Y=np.column_stack(Y); W=np.isfinite(Y).astype(np.float32); du=np.asarray(B.du[R],np.float64); M=np.load(cam('mus.npz')); L,_=amostra(); return np.nan_to_num(Y),W,no,np.column_stack([A['y'][R],r>=L3]).astype(np.float32),A['fold'][R],L,np.column_stack([np.log(np.clip(np.nan_to_num(du),1,900)),np.nan_to_num(du)<=0,M['en'][R]]),np.ones(len(R),bool)
def monta(V,ntab,nsai,d,tipo,drop,usa):
    import torch,torch.nn as nn,torch.nn.functional as F
    class Rede(nn.Module):
        def __init__(s):
            super().__init__(); s.fixo=nn.Embedding.from_pretrained(torch.cat([torch.zeros(1,d),torch.tensor(np.asarray(V[:,:d],np.float32))]),freeze=True); s.extra=nn.Embedding(len(V)+1,d,padding_idx=0); nn.init.zeros_(s.extra.weight); s.register_buffer('usa',torch.tensor(np.r_[False,usa],dtype=torch.float32)); s.lado=nn.Embedding(2,d); s.lugar=nn.Parameter(torch.zeros(TL+LG,d)); s.dr=nn.Dropout(drop)
            if tipo=='conv': s.c1=nn.Conv1d(d,d,3,padding=1); s.c2=nn.Conv1d(d,d,3,padding=2,dilation=2); s.n1=nn.LayerNorm(d); s.n2=nn.LayerNorm(d)
            if tipo=='atencao': s.tr=nn.TransformerEncoder(nn.TransformerEncoderLayer(d,4,2*d,drop,'gelu',batch_first=True,norm_first=True),2,enable_nested_tensor=False)
            s.ol=nn.Linear(d,2); s.ln=nn.LayerNorm(4*d); s.l1=nn.Linear(4*d+ntab,192); s.l2=nn.Linear(192,nsai)
        def forward(s,T,M,S,P,X):
            e=s.extra(T)*s.usa[T][...,None]
            if s.training: e=e*(torch.rand(len(T),1,1)>.3)      # as vezes sem o ajuste por palavra: obriga a usar o sentido, que vale em qualquer lingua
            h=s.dr(s.fixo(T)+e+s.lado(S)+s.lugar[P])*M[...,None]
            if tipo=='conv': h=h+s.dr(F.gelu(s.c1(s.n1(h).transpose(1,2)))).transpose(1,2)*M[...,None]; h=h+s.dr(F.gelu(s.c2(s.n2(h).transpose(1,2)))).transpose(1,2)*M[...,None]
            if tipo=='atencao': vaz=M.sum(1)==0; K=M.clone(); K[vaz,0]=1; h=s.tr(h,src_key_padding_mask=K==0)*M[...,None]
            o=s.ol(h); r=[]
            for q in(0,1): m=M*(S==q); w=torch.softmax(o[...,q].masked_fill(m==0,-1e4),1)*m; r+=[(w[...,None]*h).sum(1),(h*m[...,None]).sum(1)/(m.sum(1,keepdim=True)+1).sqrt()]
            return s.l2(s.dr(F.gelu(s.l1(torch.cat([s.ln(torch.cat(r,1)),X],1)))))
    return Rede()
def corre(g):
    garante('torch'); import torch; torch.set_num_threads(g.processos); T,uq,V=frases(g.processos); 
    if ALVO not in KUAI: g_memo_tudo(g.processos)
    Y,W,no,Bi,fd,L,tab,bom=respostas(); d=Dados(['dur']) ; mu,sd=(Y*W).sum(0)/W.sum(0),1.; Y=Y-mu; sd=np.sqrt((Y**2*W).sum(0)/W.sum(0)); Y=(Y/sd).astype(np.float32); W=W.astype(np.float32); nt,nl=(T[:,:TL]>=0).sum(1),(T[:,TL:]>=0).sum(1); tab=np.column_stack([tab,np.log1p(nt),np.log1p(nl),nt==0,nl==0]); tab=((tab-tab.mean(0))/(tab.std(0)+1e-6)).astype(np.float32); c=np.bincount(T[T>=0],minlength=len(uq)); usa=c>=25; diz('linhas',len(T),'palavras com ajuste proprio',int(usa.sum()),'respostas',no); nr=Y.shape[1]; pesoR=np.r_[1.,np.full(nr-1,.25)].astype(np.float32); mt=L[d.k].ravel(); suf=g.nome or f'le_{g.tipo}_{g.sem}'; O={n:np.zeros(len(d.y),np.float32) for n in ('principal','raro','juntas')}; feito=[]
    cheio=nt+nl; 
    def lote(i): 
        t=T[i]; m=t>=0; n=m.sum(1); mx=max(1,int(n.max())); o=np.argsort(~m,1,kind='stable')[:,:mx]; t2=np.take_along_axis(t,o,1); m2=np.arange(mx)[None]<n[:,None]; return torch.from_numpy(np.where(m2,t2+1,0).astype(np.int64)),torch.from_numpy(m2.astype(np.float32)),torch.from_numpy((o>=TL).astype(np.int64)),torch.from_numpy(o.astype(np.int64)),torch.from_numpy(tab[i])
    def treina(k,tr):
        torch.manual_seed(g.sem*10+k); r=np.random.default_rng(g.sem*10+k)
        if g.fr<1: tr=r.choice(tr,int(len(tr)*g.fr),replace=False)
        rede=monta(V,tab.shape[1],nr+Bi.shape[1],g.d,g.tipo,g.drop,usa); ex=[p for n,p in rede.named_parameters() if n.startswith('extra')]; ou=[p for n,p in rede.named_parameters() if not n.startswith(('extra','fixo'))]; op=torch.optim.AdamW([dict(params=ou,lr=2e-3,weight_decay=.02),dict(params=ex,lr=2e-3,weight_decay=.3)]); bs=512; N=int(g.epocas*len(tr)//bs); st=0; t0=time.time(); so=0.; pos=torch.tensor(np.sqrt((1-Bi[tr].mean(0))/Bi[tr].mean(0)).astype(np.float32)); PR=torch.tensor(pesoR); rede.train()
        while st<N:
            q=r.permutation(tr); q=q[:len(q)//(bs*40)*(bs*40)].reshape(-1,bs*40) if len(q)>=bs*40 else q[None]
            for bl in q:   # lotes com frases de tamanho parecido: menos espaco vazio
                bl=bl[np.argsort(cheio[bl]+r.random(len(bl)))]; J=[bl[a:a+bs] for a in range(0,len(bl)//bs*bs,bs)]; r.shuffle(J)
                for i in J:
                    lr=min(1,st/200)*(.5*(1+np.cos(np.pi*st/N))+.02); op.param_groups[0]['lr']=2e-3*lr; op.param_groups[1]['lr']=2e-3*lr; y,w,b=torch.from_numpy(Y[i]),torch.from_numpy(W[i]),torch.from_numpy(Bi[i]); o=rede(*lote(i)); e=torch.nn.functional.smooth_l1_loss(o[:,:nr],y,reduction='none',beta=1.); pe=(e*w*PR).sum()/len(i)+.5*torch.nn.functional.binary_cross_entropy_with_logits(o[:,nr:],b,pos_weight=pos,reduction='none').mean(0).sum(); op.zero_grad(); pe.backward(); torch.nn.utils.clip_grad_norm_(ou,1.); op.step(); so=.98*so+.02*float(pe); st+=1
                    if st%200==0: diz(f'parte {k} passo {st}/{N} perda {so/(1-.98**st):.4f} {st*bs/(time.time()-t0):.0f} videos por segundo')
                    if st>=N: break
                if st>=N: break
        rede.eval(); return rede
    def preve(rede,q):
        P=[]
        with torch.no_grad():
            for a in range(0,len(q),2048): P.append(rede(*lote(q[a:a+2048])).numpy())
        return np.concatenate(P)
    if g.prova: return prova(g,treina,preve,monta_=lambda:monta(V,tab.shape[1],nr+Bi.shape[1],g.d,g.tipo,g.drop,usa),fd=fd,bom=bom,L=L,d=d,nr=nr,suf=suf)
    for k in [int(x) for x in g.partes.split(',')]:
        t0=time.time(); rede=treina(k,np.where((fd!=k)&(fd<4)&bom)[0]); lin=d.linhas(d.fd==k); q=mt[lin]
        P=preve(rede,q); z=lambda v:(v-v.mean())/(v.std()+1e-9); O['principal'][lin]=z(P[:,0]); O['raro'][lin]=z(z(P[:,nr:]).sum(1) if P[:,nr:].ndim>1 else P[:,nr]); O['juntas'][lin]=O['principal'][lin]+O['raro'][lin]; feito.append(k); diz('parte',k,{n:round(par(o[lin]),4) for n,o in O.items()},[(n,round(par(P[:,j]),4)) for j,n in enumerate(no)],round(time.time()-t0),'s'); torch.save({n:v for n,v in rede.state_dict().items() if n!='fixo.weight'},ca(f'{suf}_p{k}.pt'))
    if len(feito)==4:
        [np.save(os.path.join(EB.OOF,f'{suf}_{n}.npy'),o) for n,o in O.items()]; R=dict(tipo=g.tipo,epocas=g.epocas,resultado={n:dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)]) for n,o in O.items()}); EB.grava(suf,R); diz('FIM',{n:round(v['acerto'],4) for n,v in R['resultado'].items()})
def mesas_trancadas():
    """as mesas da parte 4, na mesma ordem do Dados(prova=True) que o prova_final.py usa"""
    if ALVO in KUAI: return np.where(np.load(SB.monta(ALVO))['fold']==4)[0]
    A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; L,_=amostra(); return np.where(A['fold'][R[L[:,0]]]==4)[0]
def prova(g,treina,preve,monta_,fd,bom,L,d,nr,suf):
    """mesmas contas do OOF, nota = media das redes (como no prova_final.py). Na parte 4 nao calcula acerto, so grava."""
    import torch; ens=g.prova=='ensaio'; treino=[0,1,2] if ens else [0,1,2,3]
    q=L[d.k].ravel()[d.linhas(d.fd==3)] if ens else L[mesas_trancadas()].ravel(); z=lambda v:(v-v.mean())/(v.std()+1e-9); O={n:np.zeros(len(q)) for n in('principal','raro','juntas')}
    usa_pt=not ens and not g.retreina and g.fr>=1 and all(os.path.exists(ca(f'{suf}_p{k}.pt')) for k in treino)
    diz('prova',g.prova,'mesas',len(q)//Q,'redes do OOF reaproveitadas' if usa_pt else 'treinando as redes')
    for k in treino:
        if usa_pt:
            rede=monta_(); r_=rede.load_state_dict(torch.load(ca(f'{suf}_p{k}.pt')),strict=False); rede.eval()
            if list(r_.missing_keys)!=['fixo.weight'] or r_.unexpected_keys: raise SystemExit(f'rede {suf}_p{k}.pt nao bate com estes parametros: {r_}')
        else: rede=treina(k,np.where((fd!=k)&np.isin(fd,treino)&bom)[0])
        P=preve(rede,q); a_=z(P[:,0]); b_=z(z(P[:,nr:]).sum(1) if P[:,nr:].ndim>1 else P[:,nr]); O['principal']+=a_; O['raro']+=b_; O['juntas']+=a_+b_
    for n,o in O.items():
        o=(o/len(treino)).astype(np.float32); f=os.path.join(EB.OOF,f'prova_{g.prova}_{suf}_{n}.npy'); np.save(f,o); diz('gravado',f,o.shape)
        if ens: diz(n,'ensaio na parte 3',round(par(o),4))
if __name__=='__main__': corre(g)
