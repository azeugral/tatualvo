import sys
from PIL import Image
s=sys.argv[1]
def V(cols,w,o):
    C=[]
    for L in cols:
        I=[Image.open(f'{s}/{n}.png').convert('RGB') for n in L];I=[i.resize((w,round(i.height*w/i.width))) for i in I]
        c=Image.new('RGB',(w,sum(i.height+6 for i in I)),'red');y=0
        for i in I:c.paste(i,(0,y));y+=i.height+6
        C.append(c)
    W=Image.new('RGB',(len(C)*(w+8),max(c.height for c in C)),'#444')
    for k,c in enumerate(C):W.paste(c,(k*(w+8),0))
    W.save(f'{s}/{o}.jpg',quality=88);print(W.size)
V([['m-0','m-trabalhos'],['m-artista','m-processo'],['m-consultoria','m-prints','m-rodape'],['m-final','m-luz'],['m-pedido','m-rev']],390,'M')
V([['h1','d-artista','d-consultoria'],['d-prints','d-final','d-pedido']],1000,'D')
