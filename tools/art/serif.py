"""Saved for later (owner, Jan. 1, 2027: "It’s not bad so we may come back to it"): Newsreader Display (OFL), heavy, with every flat serif end drawn out to a point like the star’s.
Works on the letters' own curves, so nothing is redrawn that doesn't change."""
import math, sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from array import array
SRC='fonts3/fontsource-variable-newsreader/files/newsreader-%s-opsz-normal.woff2'
def build(part, out, wght=760, opsz=44, skip_digits=True):
    f=TTFont(SRC%part); f=instancer.instantiateVariableFont(f,{'wght':wght,'opsz':opsz}); u=f['head'].unitsPerEm; MX=u*.075; MN=u*.006
    cm=f.getBestCmap(); inv={}
    for c,n in cm.items(): inv.setdefault(n,c)
    g=f['glyf']; cut=0
    for n in f.getGlyphOrder():
        q=g[n]
        if q.isComposite() or q.numberOfContours<=0: continue
        ch=chr(inv[n]) if n in inv else ''
        if ch and not ch.isalpha(): continue
        P=list(q.coordinates); F=list(q.flags); E=list(q.endPtsOfContours); NP=[];NF=[];NE=[]; s=0
        for e in E:
            c=[(P[i],F[i]&1) for i in range(s,e+1)]; s=e+1
            c=[x for i,x in enumerate(c) if not (x[0]==c[i-1][0] and len(c)>3)]
            m=len(c); drop=set()
            d=lambda a,b:(b[0]-a[0],b[1]-a[1])
            an=lambda v:math.degrees(math.atan2(v[1],v[0]))
            for k in range(m):
                a,b=c[k],c[(k+1)%m]
                if not(a[1] and b[1]): continue
                v=d(a[0],b[0]); L=math.hypot(*v)
                if not(MN<L<MX) or abs(v[0])>.45*abs(v[1]): continue
                p=d(c[k-1][0],a[0]); w=d(b[0],c[(k+2)%m][0]); t0=(an(v)-an(p)+180)%360-180; t1=(an(w)-an(v)+180)%360-180
                if not(t0<-40 and t1<-40): continue
                h0=abs(p[1])/max(1,math.hypot(*p)); h1=abs(w[1])/max(1,math.hypot(*w)); L0,L1=math.hypot(*p),math.hypot(*w)
                go=(k+1)%m if h0<h1-.02 else k if h1<h0-.02 else ((k+1)%m if L0>L1 else k)
                if k in drop or (k+1)%m in drop: continue
                drop.add(go)
            r=[x for i,x in enumerate(c) if i not in drop]; cut+=len(drop)
            if len(r)<3: r=c
            NP+=[x[0] for x in r]; NF+=[x[1] for x in r]; NE.append(len(NP)-1)
        q.coordinates=GlyphCoordinates(NP); q.flags=array('B',NF); q.endPtsOfContours=NE; q.numberOfContours=len(NE)
        if hasattr(q,'program'): q.program.fromBytecode(b'')
        q.recalcBounds(g)
    for t in ('fvar','gvar','HVAR','MVAR','STAT','avar','DSIG','fpgm','prep','cvt ','gasp','meta'):
        if t in f: del f[t]
    for r in f['name'].names:
        if r.nameID in (1,3,4,16): r.string='Shape Serif'
        if r.nameID==6: r.string='ShapeSerif'
    f['OS/2'].usWeightClass=700
    f.flavor='woff2'; f.save(out); print(part,len(f.getGlyphOrder()),'glyphs',cut,'points',os.path.getsize(out)//1024,'KB')
if __name__=='__main__':
    os.makedirs('out',exist_ok=True); build('latin','shape/fonts/shape-serif.woff2'); build('latin-ext','shape/fonts/shape-serif-ext.woff2')
