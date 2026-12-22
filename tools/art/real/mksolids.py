from solids import *
from shapely.geometry import mapping
S,hc=build(); S=[(g,min(a,30),min(b,42)) if g.intersects(box(900,-3500,1900,-2700)) and g.area>20000 else (g,a,b) for g,a,b in S if b]; V=box(-2990,-4390,2990,4490); out=[]
for t,g in PART:
    if g.within(box(790,-2380,1050,-1980)) and ph(t): S.append((g,0,ph(t)*(.78 if ph(t)>25 else 1)))
S.append((max((g for t,g in B if t.get('name')=='Soldier Field'),key=lambda g:g.area).buffer(0),0,8))
def polys(g): return [q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>6]
for g,a,b_ in S:
    if not g.intersects(V) or not b_ or b_-a<1: continue
    for q in polys(g.simplify(.6)): out.append([[[round(x,1),round(y,1)] for x,y in r.coords[:-1]] for r in [q.exterior,*q.interiors]]+[round(a,1),round(b_,1)])
flat=lambda g:[[[[round(x,1),round(y,1)] for x,y in r.coords[:-1]] for r in [q.exterior,*q.interiors]] for q in polys(g.simplify(.8))]
SF=[(t,g) for t,g in B if g.distance(Point(913,-2192))<170 and g.area>400]; print([(t,round(g.area),[round(v) for v in g.bounds]) for t,g in SF])
rd=unary_union([l.buffer(W[k]/2,cap_style=1) for k,t,l in roads if not t.get('tunnel')]).intersection(V)
river=river.buffer(0)
water=river.difference(pier)
els=[list(map(lambda p:[round(p[0],1),round(p[1],1)],l.coords)) for t,l in el if (num(t.get('layer') or 0) or 0)>=0 and l.intersects(V)]
json.dump({'b':out,'hancock':hc,'water':flat(water.intersection(box(-3000,-4400,3000,4500))),'green':flat(green.difference(river).intersection(V)),'beach':flat(beach.intersection(V)),'roads':flat(rd.difference(green.buffer(-3)) if False else rd),'el':els,'pier':flat(pier.intersection(box(-3000,-4400,3000,4500)))},open('city.json','w'))
print(len(out),max(b[-1] for b in out),{k:len(v) for k,v in json.load(open('city.json')).items()})
