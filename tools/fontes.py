"""Alvo Titulo = Elsie (OFL) alongada na vertical, como a serifa condensada das capas dele. Arquivos WOFF2 so com latim."""
import sys,glob
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools import subset
from fontTools.varLib import instancer
src,out=sys.argv[1],sys.argv[2]
U=list(range(0x20,0x17f))+[0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0x2022,0x2026,0x2190,0x2192,0x2193,0x2715]
def sub(f,nome):
    o=subset.Options();o.flavor='woff2';o.layout_features=['*'];o.notdef_outline=True;o.name_IDs=['*']
    s=subset.Subsetter(o);s.populate(unicodes=U);s.subset(f);f.flavor='woff2';f.save(out+'/'+nome);print(nome)
f=TTFont(src+'/Elsie-Regular.ttf');gs=f.getGlyphSet();K=1.62
N={}
for n in f.getGlyphOrder():
    if True:
        from fontTools.pens.recordingPen import DecomposingRecordingPen
        r=DecomposingRecordingPen(gs);gs[n].draw(r);p=TTGlyphPen(None);r.replay(TransformPen(p,(.94,0,0,K,0,0)))
    N[n]=p.glyph()
assert 'glyf' in f
for n,g in N.items():
    f['glyf'][n]=g;a,l=f['hmtx'][n];g.recalcBounds(f['glyf']);f['hmtx'][n]=(round(a*.94),getattr(g,'xMin',0) or 0)
for t in('fpgm','prep','cvt ','gasp','hdmx','VDMX','DSIG'):
    if t in f:del f[t]
h=f['hhea'];o=f['OS/2']
for t,ks in((h,('ascent','descent')),(o,('sTypoAscender','sTypoDescender','usWinAscent','usWinDescent','sxHeight','sCapHeight'))):
    for k in ks:
        if hasattr(t,k):setattr(t,k,round(getattr(t,k)*K))
for r in f['name'].names:
    if r.nameID in(1,3,4,6,16):r.string='AlvoTitulo' if r.nameID==6 else 'Alvo Titulo'
sub(f,'alvo-titulo.woff2')
sub(TTFont(src+'/GreatVibes-Regular.ttf'),'great-vibes.woff2')
v=TTFont(glob.glob(src+'/Archivo*.ttf')[0]);v=instancer.instantiateVariableFont(v,{'wdth':100,'wght':(400,700)});sub(v,'archivo.woff2')
