"""Fontes do cartao do cliente: Abril Fatface (titulos) e Poppins (texto), ambas OFL. python tools/fontes.py PASTA_TTF assets/fonts"""
import sys
from fontTools.ttLib import TTFont
from fontTools import subset
src,out=sys.argv[1],sys.argv[2]
U=list(range(0x20,0x17f))+[0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0x2022,0x2026,0x2190,0x2192,0x2193,0x2715]
for a,n in(('AbrilFatface-Regular','abril-fatface'),('Poppins-Regular','poppins-400'),('Poppins-Medium','poppins-500'),('Poppins-SemiBold','poppins-600')):
    f=TTFont(f'{src}/{a}.ttf');o=subset.Options();o.flavor='woff2';o.layout_features=['kern','liga','mark','mkmk','ccmp','locl']
    s=subset.Subsetter(o);s.populate(unicodes=U);s.subset(f);f.flavor='woff2';f.save(f'{out}/{n}.woff2');print(n)
