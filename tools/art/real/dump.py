from solids import *
import sys
from flat import LM
T=[(n,x,y) for n,x,y,_ in LM if n not in('Art Institute','Field Museum','Shedd Aquarium','Adler Planetarium','Soldier Field')]
ex=[('Civic Opera',0,0),]
R={}
for n,x,y in T:
    p=Point(x,y); c=[(t,g) for t,g in OUT if g.contains(p) or g.distance(p)<12]; c=sorted(c,key=lambda q:-q[1].area if q[1].contains(p) else 1e9)[:1]
    if not c: print('##',n,'NONE'); continue
    t,g=c[0]; ps=[(a,b) for a,b in PART if b.intersection(g).area>.5*b.area]; R[n]=(t,g,ps)
    print('##',n,'|',t.get('name'),[round(v) for v in g.bounds],'A',round(g.area),'n',len(g.exterior.coords) if g.geom_type=='Polygon' else 'multi',{k:v for k,v in t.items() if k in('height','building:levels','roof:shape','roof:height','building:colour','roof:colour','building:material')})
    for a,b in sorted(ps,key=lambda q:-(ph(q[0]) or 0))[:14]: print('    ',[round(v) for v in b.bounds],'A',round(b.area),'n',len(b.exterior.coords) if b.geom_type=='Polygon' else 'm','h',ph(a),'min',round(pmin(a)),{k.replace('building:','').replace('roof:','r-'):v for k,v in a.items() if k in('roof:shape','roof:height','building:colour','roof:colour','building:material','roof:direction','roof:angle')})
    if len(ps)>14: print('     +',len(ps)-14)
