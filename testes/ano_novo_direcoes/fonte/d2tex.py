from com import *
rng=np.random.default_rng(5)
FR='/home/claude/pipo-canal/kit/Fredoka-700.ttf'
F=lambda s:ImageFont.truetype(FR,s)
def papel(w,h,c):
    n=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(h//2,w//2)).astype('float32'),(0,0),1),(w,h))
    fib=cv2.GaussianBlur((rng.random((h,w))>.9985).astype('float32'),(0,0),sigmaX=5,sigmaY=.7)
    a=np.array(c,'float32')*(1+.018*n[...,None])-fib[...,None]*160
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def rasga(im,topo,fundo):
    w,h=im.size;al=np.full((h,w),255,'uint8')
    def borda(a):
        z=sum(np.interp(np.arange(w),np.linspace(0,w,k),rng.normal(0,s,k)) for k,s in ((14,9),(60,6),(260,3)));return z+a
    if topo:
        e=borda(34);yy=np.arange(h)[:,None];al[yy[:,0][:,None]*np.ones((1,w))<e[None]]=0
        A=np.asarray(im).copy();b=(yy>=e[None])&(yy<e[None]+16+6*np.sin(np.arange(w)/37.)[None]);A[b]=(255,253,246);im=Image.fromarray(A)
    r=im.convert('RGBA');r.putalpha(Image.fromarray(al));return r
W,H=1500,900
def folha(cor,verbo2,pct,frac,apaga):
    im=papel(W,H,(252,247,234));d=ImageDraw.Draw(im)
    d.text((90,66),'Em 2027 eu vou',font=F(104),fill=(58,52,70))
    d.text((90,440),verbo2,font=F(132),fill=(58,52,70))
    d.rounded_rectangle([90,640,1410,740],50,fill=(226,218,200));d.rounded_rectangle([90,640,90+int(1320*frac),740],50,fill=cor);d.text((92,756),'disseram que cumpriram a meta',font=F(66),fill=(110,100,116))
    return im
f1=folha((28,150,98),'a comer bem','58,9%',.589,0);rasga(f1,0,0).save('t_sim.png')
f2=folha((222,62,48),'de comer mal','47,1%',.471,1);rasga(f2,1,0).save('t_nao.png')
# bloco: 1 de janeiro
im=papel(1500,886,(252,247,234));d=ImageDraw.Draw(im)
d.rectangle([0,0,1500,210],fill=(214,44,36));d.text((750,108),'JANEIRO 2027',font=F(160),fill=(255,248,232),anchor='mm')
[d.text((92,226+k*166),s,font=F(180),fill=(58,52,70)) for k,s in enumerate(('TROQUE','UMA','PALAVRA'))];d.text((94,768),'sexta-feira, Confraternização Universal',font=F(50),fill=(150,60,50))
im.save('t_bloco.png')
papel(1200,1200,(246,190,92)).save('t_parede.png')
p=papel(1024,1024,(255,255,255));p.save('t_papel.png')
# Pipo de papel
pp=pipo();a=np.array(pp.getchannel('A'));pad=34;c=Image.new('RGBA',(pp.width+2*pad,pp.height+2*pad),(255,253,246,0));k=cv2.getStructuringElement(2,(2*pad-14,)*2)
m=cv2.dilate(np.pad(a,pad),k);m=np.where(cv2.GaussianBlur(m,(0,0),7)>127,255,0).astype('uint8');c.putalpha(Image.fromarray(cv2.GaussianBlur(m,(0,0),1)));c2=c.copy();c2.paste(pp,(pad,pad),pp);c2.putalpha(c.getchannel('A'));c2.save('t_pipo.png');print(c2.size)
