"""Recortes do portfolio. (saida, origem, rotacao, centro x, centro y, largura) em fracao da foto ja girada."""
import glob,os,sys,cv2,numpy as np
from PIL import Image,ImageOps
import pillow_heif;pillow_heif.register_heif_opener()
B=os.path.dirname(os.path.abspath(__file__));I=B+'/../../_ref/ig/';O=B+'/../assets/obras/';os.makedirs(O,exist_ok=True);G=B+'/../assets/img/'
def ab(p): return ImageOps.exif_transpose(Image.open(glob.glob(I+p)[0])).convert('RGB')
def rec(im,ang,cx,cy,l,r=5/4):
    if ang in(90,180,270): im=im.rotate(ang,expand=True)
    elif ang:
        h,w=im.height,im.width;M=cv2.getRotationMatrix2D((w/2,h/2),ang,1)
        im=Image.fromarray(cv2.warpAffine(np.array(im),M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
    w,h=im.size;L=l*w;A=L*r;x=min(max(cx*w-L/2,0),w-L);y=min(max(cy*h-A/2,0),h-A)
    return im.crop((round(x),round(y),round(x+L),round(y+A)))
def qd(im,q,W,H):
    """endireita uma tela fotografada em angulo: q = cantos (sup-esq, sup-dir, inf-dir, inf-esq) em fracao"""
    w,h=im.size;M=cv2.getPerspectiveTransform(np.float32([(x*w,y*h) for x,y in q]),np.float32([(0,0),(W*2,0),(W*2,H*2),(0,H*2)]))
    return Image.fromarray(cv2.warpPerspective(np.array(im),M,(W*2,H*2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)).resize((W,H),Image.LANCZOS)
def salva(c,n):
    c.resize((1600,2000),Image.LANCZOS).save(O+n+'.webp',quality=84,method=6);c.resize((840,1050),Image.LANCZOS).save(O+n+'-p.webp',quality=82,method=6);print(n,c.size)
# D = originais que ele mandou pelo Drive (12 MP); o que nao veio segue do Instagram
D='../drive-17-12/'
P=[('iansa','003*_1.jpg',0,.50,.50,.90),('flor',D+'IMG_9202.HEIC',23,.515,.488,.75),('rosas',D+'IMG_9201.HEIC',23,.51,.50,.80),('rainha',D+'IMG_9203.HEIC',22,.50,.468,.70),
('roxa',D+'IMG_0714.HEIC',0,.5,.57,.93),('capuz',D+'IMG_0717.HEIC',0,.5,.56,.93),('reptil',D+'IMG_4912.JPG',0,.55,.5,.9)]
for n,f,a,x,y,l in P: salva(rec(ab(f),a,x,y,l),n)
# folha digital com transparencia: cada peca isolada e assentada no cinza das outras telas
a=Image.open(I+D+'arte-1.png').convert('RGBA');b=Image.new('RGBA',a.size,'white');b.alpha_composite(a);b=np.array(b.convert('RGB')).astype('f4')
def peca(n,pol,cx,cy,w,ry=.42):
    m=np.zeros(b.shape[:2],'u1');cv2.fillPoly(m,[np.array(pol)],255);d=cv2.GaussianBlur(m,(0,0),12).astype('f4')/255
    # sombra = area lisa em volta da peca: some devagar, sem corte reto; o desenho fica intacto
    g=cv2.copyMakeBorder(b.mean(2).astype('u1'),1,1,1,1,cv2.BORDER_CONSTANT,value=255);g=cv2.GaussianBlur(g,(0,0),1.2);fm=np.zeros((g.shape[0]+2,g.shape[1]+2),'u1')
    cv2.floodFill(g,fm,(0,0),0,3,3,cv2.FLOODFILL_MASK_ONLY|(255<<8)|4);liso=cv2.morphologyEx(fm[2:-2,2:-2],cv2.MORPH_OPEN,np.ones((3,3),'u1'));liso=cv2.GaussianBlur(cv2.erode(liso,np.ones((5,5),'u1')),(0,0),2).astype('f4')/255
    q=np.zeros_like(m);cv2.ellipse(q,(cx,cy),(round(w*.36),round(w*ry)),0,0,360,255,-1);q=cv2.GaussianBlur(q,(0,0),w*.06).astype('f4')/255
    m=(d*(1-liso)+d*q*liso)[...,None]
    c=b*m+255*(1-m);P=600;c=cv2.copyMakeBorder(c,P,P,P,P,cv2.BORDER_CONSTANT,value=(255,255,255));h=w*5//4;x,y=cx-w//2+P,cy-h//2+P
    salva(Image.fromarray((c[y:y+h,x:x+w]*np.float32([222,222,219])/255).clip(0,255).astype('u1')),n)
peca('faca',[(-200,-200),(1130,-200),(1130,1100),(1180,1560),(1060,1790),(760,1770),(640,1790),(560,2300),(-200,2300)],600,930,1500)
peca('lanterna',[(1150,200),(2600,200),(2600,1960),(1900,1960),(1600,1790),(1300,1690),(1170,1450)],1760,1120,1480)
peca('texugo',[(600,1775),(890,1775),(940,1815),(1060,1815),(1110,1750),(1680,1750),(1760,1940),(2100,1940),(2100,2950),(500,2950)],1250,2345,1400,.35)
W=ab(D+'IMG_8449.JPG');w,h=W.size;W=W.crop((round(w*.075),h-round(w*.925*2/3),w,h))
W.resize((2400,1600),Image.LANCZOS).save(O+'braco.webp',quality=84,method=6);W.resize((1680,1120),Image.LANCZOS).save(O+'braco-p.webp',quality=82,method=6)
# do papel a pele
for n,f,a,x,y,l in [('p-cachimbo',D+'IMG_9528.HEIC',0,.5,.53,.98),('p-iansa','003*_5.jpg',90,.5,.5,.60),('p-braco','004*_6.jpg',0,.5,.5,1),('s-braco',D+'IMG_8448.JPG',0,.25,.5,.53),('s-iansa','003*_2.jpg',0,.5,.5,1),('s-cachimbo',D+'IMG_9556.HEIC',0,.46,.55,.62)]:
    c=rec(ab(f),a,x,y,l); c=ImageOps.mirror(c) if n=='p-iansa' else c  # decalque visto pelo verso
    c.resize((900,1125),Image.LANCZOS).save(O+n+'.webp',quality=83,method=6)
for n,f,q in [('print-descanso','IMG_0071.HEIC',[(.0,.27),(.69,.085),(.968,.746),(.285,.955)]),('print-fool','IMG_0070.HEIC',[(.03,.262),(.722,.113),(1,.80),(.23,.985)])]:
    qd(ab(D+f),q,1200,1500).save(O+n+'.webp',quality=86,method=6)
ab('perfil.jpg').save(G+'alvaro.webp',quality=88)
fs=sorted(x for x in os.listdir(O) if x.endswith('.webp') and (x.endswith('-p.webp') or x[:2] in('p-','s-') or x[:5]=='print'))
S=Image.new('RGB',(7*260,3*340))
for k,f in enumerate(fs):
    i=Image.open(O+f);i.thumbnail((256,336));S.paste(i,(k%7*260,k//7*340))
S.save(B+'/../../_ref/prep.jpg');print(fs)
