"""Marca ALVO redesenhada em vetor sobre o desenho do proprio artista (_ref/logo-plana.png).
Cada traco: centro + largura -> contorno suave. Gera assets/img/marca.svg e _ref/marca-conferencia.png"""
import numpy as np, sys, os
from scipy.interpolate import CubicSpline
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(B,'..')
def traco(p,n=70):
    p=np.array(p,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p[:,:2],axis=0).T)**.6)]
    t=np.linspace(0,d[-1],n); xy=CubicSpline(d,p[:,:2])(t); w=np.interp(t,d,p[:,2])
    k=np.ones(5)/5; w=np.convolve(np.pad(w,2,'edge'),k,'valid')/2
    g=np.gradient(xy,axis=0); g/=np.hypot(*g.T)[:,None]; nn=np.c_[-g[:,1],g[:,0]]*w[:,None]
    return np.r_[xy+nn,(xy-nn)[::-1]]
def poly(a): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)+'Z'
EIXO=779
def esp(p): return [(2*EIXO-x,y,*r) for x,y,*r in p]
def estrela(x,y,a,b,c=.2): return f'M{x} {y-b}Q{x+a*c} {y-b*c} {x+a} {y}Q{x+a*c} {y+b*c} {x} {y+b}Q{x-a*c} {y+b*c} {x-a} {y}Q{x-a*c} {y-b*c} {x} {y-b}Z'
S=[]
add=lambda g,d:S.append((g,d))
# hastes laterais, ganchos, losangos e volutas (espelhados no eixo)
flor=[(352,398,4),(344,350,8),(322,303,12),(288,264,13),(243,249,11),(198,266,9),(171,320,7),(188,368,8),(236,410,14),(283,448,24),(299,478,22),(290,500,9),(256,521,5),(219,504,4),(213,474,4),(236,456,3.5),(262,466,2)]
def gancho(m):
    f=(lambda x:2*EIXO-x) if m else (lambda x:x)
    P=[('M',[(349,200)]),('C',[(349,150),(349,118),(357,90)]),('C',[(363,68),(373,56),(386,56)]),('C',[(402,56),(411,72),(415,104)]),('C',[(418,128),(414,143),(399,148)]),('C',[(408,138),(409,122),(402,114)]),('C',[(391,104),(372,112),(363,136)]),('C',[(357,152),(356,175),(355,200)])]
    return ''.join(c+' '.join(f'{f(x)} {y}' for x,y in q) for c,q in P)+'Z'
for m in(0,1):
    e=esp if m else (lambda p:p); X=1204 if m else 354
    add('haste',poly(traco(e([(352,195,6),(353,400,4.5),(354,585,4)]),20)))
    add('haste',gancho(m))
    add('haste',f'M{X-23} 621Q{X-5} 608 {X} 572Q{X+5} 608 {X+23} 621Q{X+6} 634 {X+2.2} 672L{X+1} 798L{X-1} 798L{X-2.2} 672Q{X-6} 634 {X-23} 621Z')
    add('voluta',poly(traco(e(flor),130)))
# A
add('letra','M438 210L540 210L540 520Q540 553 564 564L464 564Q487 553 487 520L487 286L366 526Q358 550 368 564L288 564Q324 552 338 522L470 244Q468 218 438 210Z')
add('fio','M378 503L470 436Q486 424 478 402L488 402L488 432L380 507Z')
# L
add('letra','M566 210L665 210L665 528Q666 549 690 550L752 549Q780 547 789 538Q789 506 763 464Q768 464 771 468Q798 520 804 564L580 564Q612 553 612 520L612 330Q606 320 594 312Q612 306 612 290L612 246Q604 216 566 210Z')
add('fio','M543 366L612 309L612 315L545 371Z')
# V: perna fina, serifa, haste, laco e estrela
add('fio','M746 224L752 224L846 560L840 560Z')
add('letra','M712 210L924 210Q916 224 884 232L874 236Q888 223 868 222L772 222Q752 222 757 240L750 238Q742 216 712 210Z')
add('letra','M926 210L1024 210Q1002 218 991 244L905 528Q900 554 930 564L842 564Q856 556 862 528L938 246Q944 218 926 210Z')
add('laco',poly(traco([(892,226,6),(864,242,7),(820,260,8),(768,283,13),(724,314,19),(708,350,27),(724,385,27),(770,409,17),(834,422,12),(900,419,10),(964,406,8),(1030,383,7),(1090,351,9),(1126,322,15),(1150,290,22),(1166,262,24)],150)))
add('brilho',estrela(853,336,39,58))
# O
add('letra','M1100 208C1160 208 1198 240 1198 320L1198 470C1198 530 1166 568 1090 568C1030 568 996 540 995 476L994 310C994 244 1030 208 1100 208ZM1104 215C1048 216 1015 250 1011 312L1000 470C1001 532 1034 562 1084 562C1130 561 1148 536 1148 490L1148 290C1148 240 1136 216 1104 215Z')
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="150 40 1258 766" role="img" aria-label="ALVO" fill="currentColor" fill-rule="evenodd">'+''.join(f'<path class="m-{g}" d="{d}"/>' for g,d in S)+'</svg>'
os.makedirs(R+'/assets/img',exist_ok=True)
open(R+'/assets/img/marca.svg','w').write(svg); print(len(svg))

A=[d for g,d in S if g=='letra'][0]
cx='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0d2a18"/><g fill="#f3d768" transform="translate(32 32) scale(.135) translate(-426 -387)"><path d="'+A+'"/></g></svg>'
open(R+'/assets/img/favicon.svg','w').write(cx)
