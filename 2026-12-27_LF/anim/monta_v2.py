# upload_v2.mp4 e upload_fb_v2.mp4: troca so os trechos animados; o resto do video e o audio sao copiados sem recodificar. Retomavel.
import os,subprocess,sys,numpy as np,cv2,hashlib
import filme_anim as A
R=A.R; LF=A.LF; W='/tmp/lf/v2'; os.makedirs(W,exist_ok=True); SEG='/tmp/lf/seg'
S=[('p00',0,1756,[(0,863)]),('p03',5739,7924,[(6465,7368)])]
X264='stitchable=1'
def le(p,n):
    b=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for _ in range(n): yield np.frombuffer(b.stdout.read(1920*1080*3),np.uint8).reshape(1080,1920,3)
    b.stdout.close(); b.wait()
def seg(n,f0,f1,anim):
    out=f'{W}/{n}.mkv'
    if os.path.exists(out): return
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out+'.part.mkv'],stdin=subprocess.PIPE); a,b=anim[0]; ant=None; ult=None; velho=None
    for f,im in zip(range(f0,f1),le(f'{SEG}/{n}.mkv',f1-f0)):
        if a<=f<b:
            o=A.pronto_h(f)
            if a>0 and f-a<R.XF: k=(f-a+1)/(R.XF+1); o=o.copy(); o[138:942]=cv2.addWeighted(o[138:942],k,ant[138:942],1-k,0)
            ult=o; velho=im.copy()
        else:
            o=im
            if b<=f<b+R.XF:   # tira o resto do plano antigo que estava na fusao e poe o nosso no lugar
                k=1-(f-b+1)/(R.XF+1); o=im.copy(); d=ult[138:942].astype(np.int16)-velho[138:942].astype(np.int16); o[138:942]=np.clip(im[138:942].astype(np.int16)+(d*k).astype(np.int16),0,255)
            if f<a: ant=im.copy()
        e.stdin.write(o.tobytes())
    e.stdin.close(); assert e.wait()==0; os.replace(out+'.part.mkv',out); print('seg',n,flush=True)
def cod(n):
    if os.path.exists(f'{W}/{n}.ts'): return
    C=['-c:v','libx264','-preset','medium','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-g','150','-r','30','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-b:v','1600k','-maxrate','4200k','-bufsize','8400k','-aq-mode','3','-x264-params',X264]
    for p in(('2',) if os.path.exists(f'{W}/{n}-0.log') and os.path.exists(f'{W}/{n}.p1') else ('1','2')): subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/{n}.mkv']+C+['-pass',p,'-passlogfile',f'{W}/{n}','-an','-f','mpegts',f'{W}/{n}.part'],check=True); open(f'{W}/{n}.p1','w').close()
    os.replace(f'{W}/{n}.part',f'{W}/{n}.ts'); print('cod',n,flush=True)
if __name__=='__main__':
    for s in S: seg(*s)
    for s in S: cod(s[0])
    P=1756,5739,7924
    for q in('','_fb'):   # cola: trecho novo + original intocado; audio copiado
        if not os.path.exists(f'{W}/parte{q}_3.ts'): subprocess.run(['ffmpeg','-v','error','-y','-i',f'{LF}/upload{q}.mp4','-an','-c','copy','-f','segment','-segment_frames',','.join(map(str,P)),'-segment_format','mpegts',f'{W}/parte{q}_%d.ts'],check=True)
        open(f'{W}/l{q}.txt','w').write(''.join(f"file '{W}/{x}.ts'\n" for x in('p00',f'parte{q}_1','p03',f'parte{q}_3')))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/l{q}.txt','-i',f'{LF}/upload{q}.mp4','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',f'{LF}/upload{q}_v2.mp4'],check=True)
