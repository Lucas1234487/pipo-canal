# junta os planos do piloto: placa parada + regiao animada (em 2) + camera 2D a 30 q/s + textos + audio. python3 compoe.py -> piloto.mp4
import cv2,json,os,subprocess,numpy as np,time
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); D=os.path.dirname(os.path.abspath(__file__)); O='/tmp/l3/r'; T=json.load(open('/tmp/l3/work/timing.json'))['lines']; FPS=30; FIM=26.3; W,H=1920,1080
F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf',s)
ease=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def curva(ps): return lambda t:float(np.interp(t,[p[0] for p in ps],[p[1] for p in ps]))
# plano, inicio, fim, tempo da animacao, camera (cx,cy,largura) de -> para
PL=[('s1',0,3.93,lambda t:t+.45,(864,470,1728),(850,455,1330)),
    ('s2',3.93,12.55,curva([(3.93,.35),(8.45,3.2),(11.9,5.25)]),(690,1130,1330),(960,700,1920)),
    ('s3',12.55,17.3,lambda t:t-14.9+1.6,(960,540,1900),(800,520,1500)),
    ('s4',17.3,99,lambda t:t-17.3,(1130,600,1772),(1080,590,1500))]
def cartao(t,sub):
    f,g=F('Bold',74),F('Medium',36); d=ImageDraw.Draw(Image.new('L',(1,1))); w=int(max(d.textlength(t,f),d.textlength(sub,g)))+84; h=196; im=Image.new('RGBA',(w+30,h+30),(0,0,0,0)); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rectangle((14,16,w+14,h+16),fill=120); s=Image.fromarray(cv2.GaussianBlur(np.array(s),(0,0),7)); im.putalpha(s)
    d=ImageDraw.Draw(im); d.rectangle((6,6,w+6,h+6),fill=(247,239,221,255)); d.rectangle((6,6,20,h+6),fill=(226,88,28,255)); d.text((50,18),t,font=f,fill=(28,38,52)); d.text((52,124),sub,font=g,fill=(92,84,76)); return np.array(im)
def cola(q,c,x,y,a):
    h,w=c.shape[:2]; x,y=int(x),int(y); x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=0: return
    s=c[y0-y:y1-y,x0-x:x1-x]; m=(s[...,3:].astype(np.uint16)*int(a*256))>>8; r=q[y0:y1,x0:x1]; r[:]=((s[...,:3].astype(np.uint16)*m+r.astype(np.uint16)*(255-m))//255).astype(np.uint8)
C=[(cartao('50.063.860','combinações possíveis'),.35,3.75,None),(cartao('Pico da Neblina','2.995 m'),8.1,12.4,(1008,456)),(cartao('5 km de papel','folha comum de 0,1 mm'),13.0,17.15,None)]
def base(q):
    i=json.load(open(f'{O}/{q}/info.json')); b=cv2.imread(f'{O}/{q}/base.png')[...,::-1].copy(); return i,b
def main():
    yy,xx=np.mgrid[0:H,0:W]; vin=np.clip(255*(1-.20*(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.5)**2)),0,255).astype(np.uint8); vin=np.dstack([vin]*3)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/l3/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,noise=alls=2:allf=t','-c:v','libx264','-preset','medium','-crf','21','-maxrate','4M','-bufsize','8M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(FIM),f'{D}/piloto.mp4'],stdin=subprocess.PIPE)
    at=None; t0=time.time()
    for n in range(int(FIM*FPS)):
        t=n/FPS; q,a,b,an,c0,c1=next(x for x in PL if x[1]<=t<x[2]); b=min(b,FIM)
        if q!=at: inf,bs=base(q); at=q; uf=None
        k=min(len(inf['mapa'])-1,max(0,int(an(t)*inf['fps']))); k=inf['mapa'][k]
        if k!=uf: r=inf['regiao']; g=cv2.imread(f'{O}/{q}/f{k:03d}.png')[...,::-1]; bs[r[1]:r[1]+g.shape[0],r[0]:r[0]+g.shape[1]]=g; uf=k
        u=ease((t-a)/(b-a)) if q!='s2' else ease((t-a-.2)/(b-a-1.6)); cx,cy,w=[m+(o-m)*u for m,o in zip(c0,c1)]; h=w*9/16; IW,IH=inf['res']; cx=min(max(cx,w/2),IW-w/2); cy=min(max(cy,h/2),IH-h/2); z=W/w
        im=cv2.warpAffine(bs,np.float32([[z,0,-(cx-w/2)*z],[0,z,-(cy-h/2)*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); im=cv2.multiply(im,vin,scale=1/255)
        for c,e,s,anc in C:
            if e<=t<s:
                v=ease((t-e)/.35)*ease((s-t)/.25); hh,ww=c.shape[:2]
                if anc: X,Y=(anc[0]-cx+w/2)*z,(anc[1]-cy+h/2)*z; cyy=max(70,Y-100-hh/2); cv2.line(im,(int(X+8),int(Y-8)),(int(X+8+82*v),int(Y-8+(cyy+hh/2-Y+8)*v)),(247,239,221),4,cv2.LINE_AA); cola(im,c,X+84,cyy+24*(1-v),v)   # nunca sai do quadro
                else: cola(im,c,96-40*(1-v),H-hh-92,v)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('composicao s/quadro',(time.time()-t0)/n)
main()
