import numpy as np,onnxruntime as ort,sys
from tokenizers import Tokenizer
def modelo():
    o=ort.SessionOptions(); o.intra_op_num_threads=2
    return ort.InferenceSession('/tmp/ml/emb/model_quint8_avx2.onnx',o),Tokenizer.from_file('/tmp/ml/emb/tokenizer.json')
def embute(T,m=None,bs=64,n=48):
    s,k=m or modelo(); k.enable_truncation(n); T=[t if str(t).strip() else '-' for t in map(str,T)]; o=np.argsort([len(t) for t in T]); out=np.zeros((len(T),384),np.float32); nomes={i.name for i in s.get_inputs()}
    for a in range(0,len(o),bs):
        ix=o[a:a+bs]; e=k.encode_batch([T[i] for i in ix]); L=max(sum(x.attention_mask) for x in e)
        I=np.ones((len(ix),L),np.int64); A=np.zeros((len(ix),L),np.int64)
        for j,x in enumerate(e): q=sum(x.attention_mask); I[j,:q]=x.ids[:q]; A[j,:q]=1
        d={'input_ids':I,'attention_mask':A}
        if 'token_type_ids' in nomes: d['token_type_ids']=np.zeros_like(I)
        h=s.run(None,d)[0]; v=(h*A[...,None]).sum(1)/A.sum(1)[:,None]; out[ix]=v/np.linalg.norm(v,axis=1,keepdims=True)
    return out
if __name__=='__main__':
    import pandas as pd,time; t=time.time(); d=pd.read_pickle('/tmp/ml/base.pkl')
    x=embute(d.title.str.replace(r'#\S+','',regex=True).tolist()); np.save('/tmp/ml/emb_titulo.npy',x.astype(np.float16)); print('ok',x.shape,time.time()-t)
