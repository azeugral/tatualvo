"""Extrai do PDF do cartao do cliente (vetor) a marca oficial e as figuras inteiras: python tools/cartao.py"""
import os,re,pymupdf
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
d=pymupdf.open(R+'/../_ref/cliente-17-12/Cartão-Alvo.pdf')
K=10  # 1 ponto do cartao = 10 unidades
n=lambda v:str(round(v*K))
def subs(x):
    """lista de subcaminhos de um desenho"""
    out=[];cur=None
    for it in x['items']:
        if it[0]=='l': pts=[it[1],it[2]];c='L'
        elif it[0]=='c': pts=list(it[1:5]);c='C'
        elif it[0]=='re': r=it[1];out.append(f'M{n(r.x0)} {n(r.y0)}H{n(r.x1)}V{n(r.y1)}H{n(r.x0)}Z');cur=None;continue
        else: raise SystemExit(it[0])
        if cur is None or abs(cur.x-pts[0].x)+abs(cur.y-pts[0].y)>.002: out.append(f'M{n(pts[0].x)} {n(pts[0].y)}')
        o=(round(pts[0].x*K),round(pts[0].y*K));s=' '.join(f'{round(p.x*K)-o[0]} {round(p.y*K)-o[1]}' for p in pts[1:])
        out[-1]+=c.lower()+s.replace(' -','-');cur=pts[-1]
    return [s if s.endswith('Z') else s+'z' for s in out]
def caixa(xs):
    r=pymupdf.Rect()
    for x in xs:r|=x['rect']
    return r
A,B,C=[p.get_drawings() for p in d]
fig={'cavaleiro':B[1:25],'santa':B[26:76],'flor':C[1:2],'passaro':C[2:28],'lobo':C[28:]}
os.makedirs(R+'/assets/arte',exist_ok=True)
for k,xs in fig.items():
    r=caixa(xs)+(-1,-1,1,1);p=''.join(f'<path d="{"".join(subs(x))}"/>' for x in xs)
    open(f'{R}/assets/arte/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n(r.x0)} {n(r.y0)} {n(r.width)} {n(r.height)}" width="{n(r.width)}" height="{n(r.height)}" fill="#fff">{p}</svg>')
    print(k,[round(v*K) for v in (r.x0,r.y0,r.width,r.height)],os.path.getsize(f'{R}/assets/arte/{k}.svg')//1024,'KB')
# marca: desenho + "Tattoo" em curvas
K=100
marca=[''.join(subs(x)) for x in A];tracos=[s for x in A for s in subs(x)]
svg=d[0].get_svg_image(text_as_path=True)
gl=dict(re.findall(r'<path id="(font_[^"]+)" d="([^"]+)"',svg))
tat=''
for m,i in re.findall(r'<use[^>]*?transform="matrix\(([^)]+)\)"[^>]*?href="#(font_[^"]+)"',svg)+[(b,a) for a,b in re.findall(r'<use[^>]*?href="#(font_[^"]+)"[^>]*?transform="matrix\(([^)]+)\)"',svg)]:
    a,b,c,e,x,y=map(float,m.replace(',',' ').split());tat+=f'<path transform="matrix({a*K:.4f} {b*K:.4f} {c*K:.4f} {e*K:.4f} {x*K:.1f} {y*K:.1f})" d="{gl[i]}"/>'
assert tat,svg[:1500]
r=caixa(A);vb=f'{n(r.x0)} {n(r.y0)} {n(r.width)} {n(r.height)}'
corpo='<g class="m-cheio">'+''.join(f'<path d="{s}"/>' for s in marca)+'</g><g class="m-tattoo">'+tat+'</g>'
cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="ALVO Tattoo" fill="currentColor">'
open(R+'/assets/img/marca.svg','w').write(cab+corpo+'</svg>')
open(R+'/tools/marca-hero.svg','w').write(cab+corpo+'<g class="m-traco" fill="none" stroke="currentColor">'+''.join(f'<path pathLength="1" d="{s}"/>' for s in tracos)+'</g></svg>')
e=min(A,key=lambda x:x['rect'].width);q=e['rect'];t=max(q.width,q.height)*1.35;cx,cy=(q.x0+q.x1)/2,(q.y0+q.y1)/2
bx=f'{n(cx-t/2)} {n(cy-t/2)} {n(t)} {n(t)}'
open(R+'/assets/img/favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx}"><rect x="{n(cx-t/2)}" y="{n(cy-t/2)}" width="{n(t)}" height="{n(t)}" fill="#001005"/><path fill="#f3d768" d="{"".join(subs(e))}"/></svg>')
print(vb,len(tracos))
