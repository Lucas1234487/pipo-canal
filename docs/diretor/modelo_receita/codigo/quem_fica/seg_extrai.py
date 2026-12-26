# mede, a cada 0,25 s, o que acontece nos nossos videos que tem curva de retencao do YouTube
import sys,json,os,re,glob; sys.path.insert(0,'/tmp/ml/run'); import numpy as np,av,cv2; av.logging.set_level(av.logging.PANIC); cv2.setNumThreads(1); from olho import clip_im
p_,n_=int(sys.argv[1]),int(sys.argv[2]); B='/home/claude/pipo-canal/fila/'; J=json.load(open('/home/claude/pipo-canal/dados/yt_curvas_2026-12-26.json')); L=[]
pt=lambda t:bool(re.search(r"[ãõçáéíóúâêô]|\b(o|a|que|seu|sua|não|de|do|da|um|uma|por|pra|é)\b",t.lower())) and not re.search(r"\b(the|your|isn't|it's|don't|her|she|these)\b",t.lower())
for k,v in J.items():
    if not isinstance(v,dict) or not v.get('curva') or not v.get('pasta'): continue
    d=B+v['pasta']+'/'; c=[d+f for f in(('upload_pt_yt.mp4','upload_pt.mp4','upload.mp4') if pt(v['titulo']) else ('upload.mp4',)) if os.path.exists(d+f)]
    if c: L.append((k,c[0]))
print(len(L),flush=True)
from faster_whisper import WhisperModel; M=WhisperModel('/tmp/ml/wh/base',device='cpu',compute_type='int8',cpu_threads=1)
for k,f in L[p_::n_]:
    o=f'/tmp/ml/seg/{k}.npz'
    if os.path.exists(o): continue
    c=av.open(f); vs=c.streams.video[0]; vs.thread_type='AUTO'; vs.codec_context.thread_count=1; ant=None; mov=[];T=[];G=[];TG=[];lum=[]; prox=0.
    for fr in c.decode(vs):
        t=fr.time; g=fr.reformat(width=90,height=160,format='gray').to_ndarray().astype(np.int16)
        mov.append(0. if ant is None else float(np.abs(g-ant).mean())); lum.append(float(g.mean())); ant=g; T.append(t)
        if t>=prox: G.append(fr.reformat(width=224,height=224,format='rgb24').to_ndarray()); TG.append(t); prox+=.5
    E=np.concatenate([clip_im(G[i:i+8]) for i in range(0,len(G),8)]); c.close()
    c=av.open(f); rs=av.AudioResampler(format='s16',layout='mono',rate=16000); X=[g.to_ndarray().ravel() for fr in c.decode(c.streams.audio[0]) for g in rs.resample(fr)]; a=np.concatenate(X).astype(np.float32)/32768; h=1600; n=len(a)//h; q=a[:n*h].reshape(n,h); db=20*np.log10(np.sqrt((q**2).mean(1))+1e-5); S=np.abs(np.fft.rfft(q*np.hanning(h),axis=1)); S=np.log1p(S*20); fl=np.r_[0,np.maximum(0,S[1:]-S[:-1]).mean(1)]
    s,i=M.transcribe(a,beam_size=1,temperature=0.,condition_on_previous_text=False,word_timestamps=True,language='pt' if 'pt' in os.path.basename(f) or pt(J[k]['titulo']) else 'en'); W=[(w.word.strip(),float(w.start),float(w.end)) for z in s for w in (z.words or [])]
    np.savez(o,mov=np.array(mov),t=np.array(T),lum=np.array(lum),E=E.astype(np.float16),te=np.array(TG),db=db,fl=fl,w=json.dumps(W,ensure_ascii=False),f=f,dur=float(T[-1])); print(k,f.split('/')[-2],round(T[-1],1),len(W),J[k]['duracao_s'],flush=True)
