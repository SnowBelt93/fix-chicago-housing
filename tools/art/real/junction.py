"""Clark/Lake from the home page's angle: the L stop where six lines meet is hidden behind towers, so whatever stands in front of the Lake Street tracks is cut down to a low base, like a model with the lids off."""
import math,json
TOP=dict(trump=423,marina=179,marina1=179,marina2=179)
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely.affinity import translate
Z=Polygon([(-505,388),(-20,388),(-20,432),(-505,432)])                                           # Lake Street from Wells to State
def blocks(az,el):
    a=math.radians(az); u=(math.cos(a),math.sin(a)); t=math.tan(math.radians(el)); n=(-u[1],u[0]); C=unary_union([translate(Z,u[0]*s,u[1]*s) for s in range(0,860,12)])
    L=LineString([(-505,412),(-20,412)])
    def hit(P,top):
        if P.is_empty or top<10 or not P.intersects(C) or P.intersection(Z).area>.5*P.area: return False
        q=P.intersection(C)
        if q.area<25: return False
        d=min(((x-0)*u[0]+(y-0)*u[1])-max(((lambda p:p[0]*u[0]+p[1]*u[1])(p)) for p in [min(((-505+i*24.25,430) for i in range(21)),key=lambda p:abs((p[0]-x)*n[0]+(p[1]-y)*n[1]))]) for g in getattr(q,'geoms',[q]) if g.geom_type=='Polygon' for x,y in g.exterior.coords)
        return d>-40 and top>t*max(0,d)+7
    return hit
def cut(T,hit):
    keep=[]; low=[]
    for t in T:
        P=Polygon(t[0][0]).buffer(0)
        if hit(P,t[2]): t[1]<9 and low.append([t[0],0,min(t[2],8.4),t[3],t[4],'flat'])
        else: keep.append(t)
    return keep,low
def towers(F,hit):
    J=json.load(open('towers.json')); bad=[]
    for k in F:
        if k in J and J[k]['o']:
            o=J[k]['o']; P=Polygon(o[0] if isinstance(o[0][0],(list,tuple)) else o).buffer(0)
            if hit(P,TOP.get(k,240)): bad.append((k,P))
    return [k for k in F if k not in [b[0] for b in bad]],bad
def bases(low,bad):
    from skin import Sk,mat,RG
    G=Sk(); w,c=mat('#7f8c99',.85),mat('#9fabb7',.9); rim=mat('#c3ccd5',.85); k=0
    for P in [Polygon(t[0][0],t[0][1:]).buffer(0) for t in low]+[p for _,p in bad]:
        for q in getattr(P,'geoms',[P]):
            if q.geom_type=='Polygon' and q.area>20: k+=1; z=5+k*.021; G.prism(w,RG(q),0,z,c); e=q.difference(q.buffer(-.8,join_style=2)); [G.prism(rim,RG(j),z,z+.7) for j in getattr(e,'geoms',[e]) if j.geom_type=='Polygon' and j.area>.5]
    G.make('bases')
