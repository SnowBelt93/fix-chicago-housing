"""Grass around the small homes, kept off streets, sidewalks and lots. Writes yards.json"""
import json,math
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
T=json.load(open('town.json')); SD=json.load(open('streets.json')); src=open('cityr.py').read(); exec(src[src.index('def small('):src.index('def house(')])
H=[Polygon(t[0][0]).buffer(0) for t in T]; hm=[p for p,t in zip(H,T) if small(p,t[2],t[3],t[5]) and t[1]<1]; print(len(hm),'small homes')
def tiles(p,s=150):
    a,b,c,d=p.bounds
    if (c-a)<s*1.5 and (d-b)<s*1.5: return [p]
    m=(a+c)/2 if c-a>d-b else (b+d)/2; L,R=(box(a,b,m,d),box(m,b,c,d)) if c-a>d-b else (box(a,b,c,m),box(a,m,c,d)); o=[]
    for h in(L,R):
        q=p.intersection(h)
        for g in getattr(q,'geoms',[q]):
            if g.geom_type=='Polygon' and g.area>.5: o+=tiles(g,s)
    return o
X=[g for k in('road','walk','svc','lot','yard') for r in SD[k] for p in [Polygon(r[0],r[1:]).buffer(0)] for q in getattr(p,'geoms',[p]) for g in tiles(q)]; print(len(X)); tr=STRtree(X); u=unary_union([p.buffer(7,join_style=2) for p in hm]); O=[]
for p0 in getattr(u,'geoms',[u]):
    for p in tiles(p0):
        j=tr.query(p); q=p.difference(unary_union([X[i] for i in j]).buffer(.3)) if len(j) else p
        for r in getattr(q,'geoms',[q]):
            if r.geom_type=='Polygon' and r.area>14: O.append([[[round(x,1),round(y,1)] for x,y in c.coords[:-1]] for c in[r.exterior,*r.interiors]])
import re as _r; json.dump(O,open('yards.json','w'),separators=(',',':')); print(len(O))
