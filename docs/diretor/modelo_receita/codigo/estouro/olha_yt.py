# (1) a nota "quem fica" (so o 1o quadro, treinada no Snapchat) separa estouro de normal no MESMO canal do YouTube? (2) que imagem aparece mais no 1o quadro do estouro
import json,os,sys,numpy as np,cv2,pickle,time; os.environ['PIPO_ML']='/tmp/ml/clip'; sys.path.insert(0,'/tmp/ml/run5'); import warnings; warnings.filterwarnings('ignore')
import onnxruntime as ort; so=ort.SessionOptions(); so.intra_op_num_threads=2; S=ort.InferenceSession('/tmp/ml/clip/vision_model_quantized.onnx',so); MU=np.array([.48145466,.4578275,.40821073],np.float32); SD=np.array([.26862954,.26130258,.27577711],np.float32)
J=json.load(open('trios_yt.json')); vid=J['vid']; ok={}; L=[i for i in vid if os.path.exists(f'q0/{vid[i]}.jpg')]; E={}; t0=time.time()
for k in range(0,len(L),16):
    ims=[];ii=[]
    for i in L[k:k+16]:
        a=cv2.imread(f'q0/{vid[i]}.jpg')
        if a is None or a.shape[0]<a.shape[1]*1.2: continue
        ims.append(((cv2.resize(cv2.cvtColor(a,4),(224,224),interpolation=cv2.INTER_AREA).astype(np.float32)/255-MU)/SD).transpose(2,0,1)); ii.append(i)
    if ims:
        e=S.run(None,{'pixel_values':np.stack(ims)})[0]; e/=np.linalg.norm(e,axis=1,keepdims=True)
        for i,x in zip(ii,e): E[int(i)]=x
print('lidos',len(E),round(time.time()-t0),'s'); pickle.dump(E,open('emb_yt.pkl','wb'))
