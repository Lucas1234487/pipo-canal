import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import subprocess
def font(name,s):
    p=subprocess.run(['fc-match','-f','%{file}',name],capture_output=True,text=True).stdout
    return ImageFont.truetype(p,s)
def pipo():
    p=cv2.imread('/home/claude/pipo-canal/assets/marca/avatar_pipo.png')
    h=cv2.cvtColor(p,cv2.COLOR_BGR2HSV)
    bg=((h[...,0]>120)&(h[...,0]<178)&(h[...,2]>70)&(h[...,1]>45)).astype('uint8')
    n,l,s,_=cv2.connectedComponentsWithStats(bg)
    m=np.full(bg.shape,255,'uint8')
    for i in [1]+[j for j in range(2,n) if s[j][4]>400 and s[j][1]>300]: m[l==i]=0
    m=cv2.erode(m,np.ones((3,3),'uint8'))
    n,l,s,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(s[1:,4]); m=np.where(l==k,255,0).astype('uint8')
    m=cv2.GaussianBlur(m,(0,0),1)
    im=Image.fromarray(np.dstack([p[...,::-1],m]),'RGBA'); return im.crop(im.getbbox())
def shadow(base,al,off,blur,op):
    s=Image.new('L',base.size,0); s.paste(al,off); s=s.resize((s.width//4,s.height//4)).filter(ImageFilter.GaussianBlur(blur/4)).resize(base.size)
    base.paste((12,8,20),(0,0),s.point(lambda v:int(v*op)))
def sticker(base,im,xy,border=10,off=(10,16),blur=18,op=.55,paper=(250,245,232)):
    """cola um recorte com borda de tesoura e sombra"""
    pad=border+4; w=Image.new('RGBA',(im.width+2*pad,im.height+2*pad)); w.paste(im,(pad,pad)); a=w.getchannel('A')
    if border:
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*border+1,)*2)
        e=cv2.dilate(np.array(a),k); e=np.where(cv2.GaussianBlur(e,(0,0),border*.5)>127,255,0).astype('uint8'); e=Image.fromarray(cv2.GaussianBlur(e,(0,0),1.2))
    else: e=a
    x,y=xy[0]-pad,xy[1]-pad
    shadow(base,e,(x+off[0],y+off[1]),blur,op)
    base.paste(paper,(x,y),e); base.paste(w.convert('RGB'),(x,y),a)
