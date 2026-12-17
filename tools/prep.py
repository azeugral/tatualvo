"""Recortes do portfolio. (saida, origem, rotacao, centro x, centro y, largura) em fracao da foto ja girada."""
import glob,os,sys,cv2,numpy as np
from PIL import Image,ImageOps
B=os.path.dirname(os.path.abspath(__file__));I=B+'/../../_ref/ig/';O=B+'/../assets/obras/';os.makedirs(O,exist_ok=True);G=B+'/../assets/img/'
def ab(p): return ImageOps.exif_transpose(Image.open(glob.glob(I+p)[0])).convert('RGB')
def rec(im,ang,cx,cy,l,r=5/4):
    if ang in(90,180,270): im=im.rotate(ang,expand=True)
    elif ang:
        h,w=im.height,im.width;M=cv2.getRotationMatrix2D((w/2,h/2),ang,1)
        im=Image.fromarray(cv2.warpAffine(np.array(im),M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
    w,h=im.size;L=l*w;A=L*r;x=min(max(cx*w-L/2,0),w-L);y=min(max(cy*h-A/2,0),h-A)
    return im.crop((round(x),round(y),round(x+L),round(y+A)))
P=[('iansa','003*_1.jpg',0,.50,.50,.90),('flor','007*_1.jpg',23,.515,.488,.75),('texugo','014*_1.jpg',-9,.56,.60,.86),
('rosas','quadros/dama-rosas.png',-17,.515,.50,.86),('rainha','007*_2.jpg',22,.50,.468,.70),('cachimbo','005*_1.jpg',0,.47,.58,.78),
('lanterna','quadros/lanterna.png',-14,.53,.47,.80),('manopla','007*_5.jpg',0,.5,.5,1),('reptil','018*_5.jpg',0,.55,.5,.9),('santa','007*_3.jpg',20,.5,.47,.68)]
for n,f,a,x,y,l in P:
    c=rec(ab(f),a,x,y,l)
    c.resize((1280,1600),Image.LANCZOS).save(O+n+'.webp',quality=84);c.resize((760,950),Image.LANCZOS).save(O+n+'-p.webp',quality=82);print(n,c.size)
# braco em panoramica: os dois slides do carrossel emendam
a,b=ab('004*_2.jpg'),ab('004*_3.jpg');W=Image.new('RGB',(a.width*2,a.height));W.paste(a,(0,0));W.paste(b,(a.width,0))
W=W.crop((300,0,W.width,W.height));W.save(B+'/../../_ref/braco.jpg',quality=92)
w,h=W.size;W.resize((2000,round(2000*h/w)),Image.LANCZOS).save(O+'braco.webp',quality=84);W.resize((1520,round(1520*h/w)),Image.LANCZOS).save(O+'braco-p.webp',quality=82)
# do papel a pele
for n,f,a,x,y,l in [('p-cachimbo','005*_3.jpg',0,.5,.53,.98),('p-iansa','003*_5.jpg',90,.5,.5,.60),('p-braco','004*_6.jpg',0,.5,.5,1),('s-braco','004*_1.jpg',0,.5,.5,1),('s-iansa','003*_2.jpg',0,.5,.5,1),('s-cachimbo','005*_1.jpg',0,.46,.60,.62)]:
    c=rec(ab(f),a,x,y,l); c=ImageOps.mirror(c) if n=='p-iansa' else c  # decalque visto pelo verso
    c.resize((900,1125),Image.LANCZOS).save(O+n+'.webp',quality=83)
for n,f,x,y,l in [('print-descanso','010*_3.jpg',.5,.5,1),('print-fool','010*_2.jpg',.5,.5,1)]:
    ab(f).resize((1080,round(1080*ab(f).height/ab(f).width)),Image.LANCZOS).save(O+n+'.webp',quality=84)
ab('perfil.jpg').save(G+'alvaro.webp',quality=88)
fs=sorted(x for x in os.listdir(O) if x.endswith('.webp') and (x.endswith('-p.webp') or x[:2] in('p-','s-') or x[:5]=='print'))
S=Image.new('RGB',(7*260,3*340))
for k,f in enumerate(fs):
    i=Image.open(O+f);i.thumbnail((256,336));S.paste(i,(k%7*260,k//7*340))
S.save(B+'/../../_ref/prep.jpg');print(fs)
