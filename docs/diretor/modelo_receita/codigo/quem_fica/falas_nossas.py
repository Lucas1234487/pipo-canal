import sys,json,glob,os,re; sys.argv=['x','0','0','4000']; s=open('/tmp/ml/run/falas.py').read(); a=s.index("L=[v for v in V if v in O"); b=s.index("from faster_whisper"); s2=s[:a]+s[b:s.index("ex=ThreadPoolExecutor(")]; exec(s2.replace("M.transcribe(a,","M.transcribe(a,language='pt',"))
R={}
for p in sorted(glob.glob('/home/claude/pipo-canal/fila/20*/')):
    f=next((p+x for x in('upload.mp4','upload_hd.mp4','video.mp4') if os.path.exists(p+x)),None)
    if not f: continue
    try: c=av.open(f); rs=av.AudioResampler(format='s16',layout='mono',rate=16000); X=[]; n=0
    except Exception: continue
    for fr in c.decode(c.streams.audio[0]):
        for g in rs.resample(fr): q=g.to_ndarray().ravel(); X.append(q); n+=len(q)
        if n>=96000: break
    R[p.split('/')[-2]]=ouve(np.concatenate(X)[:96000].astype(np.float32)/32768)
json.dump(R,open('/tmp/ml/falas/nossas.json','w'),ensure_ascii=False); print(len(R)); [print(k,'|',v['t'][:100],'|',len([1 for w in v.get('w',[]) if w[0]<3])) for k,v in list(R.items())[-14:]]
