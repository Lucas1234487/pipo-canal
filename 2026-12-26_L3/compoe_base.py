# pecas comuns da composicao (cartao, colagem, leitura da placa)
import cv2,json,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
O='/tmp/l3/r'; W,H=1920,1080
F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf',s)
ease=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def cartao(t,sub):
    f,g=F('Bold',64),F('Medium',32); d=ImageDraw.Draw(Image.new('L',(1,1))); w=int(max(d.textlength(t,f),d.textlength(sub,g)))+84; h=168 if sub else 122; im=Image.new('RGBA',(w+30,h+30),(0,0,0,0)); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rectangle((14,16,w+14,h+16),fill=120); s=Image.fromarray(cv2.GaussianBlur(np.array(s),(0,0),7)); im.putalpha(s)
    d=ImageDraw.Draw(im); d.rectangle((6,6,w+6,h+6),fill=(247,239,221,255)); d.rectangle((6,6,18,h+6),fill=(226,88,28,255)); d.text((48,16),t,font=f,fill=(28,38,52)); sub and d.text((50,108),sub,font=g,fill=(92,84,76)); return np.array(im)
def cola(q,c,x,y,a):
    h,w=c.shape[:2]; x,y=int(x),int(y); x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=0: return
    s=c[y0-y:y1-y,x0-x:x1-x]; m=(s[...,3:].astype(np.uint16)*int(a*256))>>8; r=q[y0:y1,x0:x1]; r[:]=((s[...,:3].astype(np.uint16)*m+r.astype(np.uint16)*(255-m))//255).astype(np.uint8)
def base(q):
    i=json.load(open(f'{O}/{q}/info.json')); b=cv2.imread(f'{O}/{q}/base.png')[...,::-1].copy(); return i,b
