"""Things the street data leaves out, for a city that reads as real: which roads cross over the tracks and which tracks cross over the roads, railroad tunnels, open ground, people. Writes world.json"""
from geo import *
import gzip,json,math,random
from shapely import prepare
rn=random.Random(4); S=json.load(gzip.open('osm_streets.json.gz')); SD=json.load(open('streets.json')); T=json.load(open('town.json')); D=json.load(open('city.json')); V=box(-2990,-4390,2990,4490)
P=lambda r:Polygon(r[0],r[1:]).buffer(0); U=lambda k:unary_union([P(r) for r in SD[k]]); lay=lambda t:num(t.get('layer') or 0) or 0
pol=lambda g,a=3:[[[[round(x,1),round(y,1)] for x,y in r.coords[:-1]] for r in [q.exterior,*q.interiors]] for q in getattr(g.simplify(.2),'geoms',[g.simplify(.2)]) if q.geom_type=='Polygon' and q.area>a]
R=[(L(x['g']),x['t']) for x in o['roads'] if x['t'].get('railway')=='rail' and len(x['g'])>1]; R=[r for r in R if r[0].intersects(V)]
W_={'motorway':15,'trunk':14,'primary':17,'secondary':15,'tertiary':11.5,'residential':9.5,'unclassified':9.5}
WY=[(L(x['g']),x['t']) for x in S['streets'] if len(x['g'])>1 and x['t'].get('highway','').replace('_link','') in W_]; tr=STRtree([w for w,_ in WY]); road=U('road'); walk=U('walk')
over,under=[],[]
for l,t in R:
    for i in tr.query(l):
        w,q=WY[i]
        if not w.intersects(l) or(t.get('tunnel') and q.get('highway')): continue
        a,b=lay(q),lay(t); wd=W_[q['highway'].replace('_link','')]+(0 if '_link' not in q['highway'] else -5); band=l.buffer(4.2,cap_style=2)
        for p in getattr(w.intersection(l),'geoms',[w.intersection(l)]):
            z=w.intersection(p.centroid.buffer(42)); (over if a>b or(a==b and not t.get('bridge')) else under).append(z.buffer(wd/2+3.4,cap_style=2).intersection(band))
OV=unary_union(over).buffer(1.5,join_style=2).buffer(-1.5,join_style=2); UN=unary_union(under).buffer(1.5).buffer(-1.5); tun=unary_union([l.buffer(3.6) for l,t in R if t.get('tunnel') not in(None,'no')]).buffer(.5)
print('road over rail',round(OV.area),'rail over road',round(UN.area),'tunnels',round(tun.area))
hide=unary_union([OV,tun]); prepare(hide); tk=[]                                                         # tracks as they show from above
for l in SD['tracks']:
    g=LineString(l).difference(hide)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='LineString' and q.length>1.5: tk.append([[round(a,1),round(b,1)] for a,b in q.coords])
print('tracks',len(SD['tracks']),len(tk))
# which of them carry trains through, and cars parked in the yards; nothing crosses the stadium's site
key=lambda p:(round(p[0]),round(p[1])); A_=[LineString(l) for l in SD['tracks']]; TT=[list(l) for l in SD['tracks']]; st={}
for i,l in enumerate(TT): st.setdefault(key(l[0]),[]).append((i,0)); st.setdefault(key(l[-1]),[]).append((i,1))
used=set(); C_=[]
for i,e in sorted(((i,e) for v in st.values() for i,e in v),key=lambda t:len(st[key(TT[t[0]][0 if t[1]==0 else -1])])):
    if i in used: continue
    c=TT[i][:] if e==0 else TT[i][::-1]; mine=[i]
    while True:
        q,p=c[-1],c[-2]; k=key(q); best=None
        for u in(-1,0,1):
            for v in(-1,0,1):
                for j,t in st.get((k[0]+u,k[1]+v),[]):
                    if j in mine: continue
                    l=TT[j] if t==0 else TT[j][::-1]; g=abs(math.remainder(math.atan2(l[1][1]-l[0][1],l[1][0]-l[0][0])-math.atan2(q[1]-p[1],q[0]-p[0]),2*math.pi))+(.35 if j in used else 0)
                    if g<.75 and(best is None or g<best[0]): best=(g,j,l)
        if not best: break
        mine.append(best[1]); c+=best[2][1:]
    used|=set(mine); C_.append((LineString(c).length,mine))
C_.sort(key=lambda t:-t[0]); K_=[]; keep=set()
for L_,m in C_:
    g=LineString([p for i in m for p in(A_[i].interpolate(.5,normalized=True).coords[0],)]) if len(m)>1 else A_[m[0]]; Q_=[A_[i].interpolate(.5,normalized=True) for i in m]
    if L_<900 or(K_ and sum(min(q.distance(k) for k in K_)<11 for q in Q_)>len(Q_)*.6): continue
    K_.append(unary_union([A_[i] for i in m])); keep|=set(m)
    if len(K_)>=16: break
print('through routes',[round(k.length) for k in K_]); main=[SD['tracks'][i] for i in sorted(keep)]; tq=STRtree(A_); idle=[l for i,l in enumerate(SD['tracks']) if i not in keep and len(tq.query(A_[i].interpolate(.5,normalized=True).buffer(35),predicate='intersects'))>=13]
print('through',len(main),'yard',len(idle)); mu=unary_union([LineString(l) for l in main]); prepare(mu); park=[]
for l in idle:
    g=LineString(l).difference(hide.buffer(4))
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='LineString' or q.length<60 or rn.random()<.35: continue
        n=min(8,int(q.length/26)); s=(q.length-n*26)*rn.random(); 
        for k in range(n):
            a,b=q.interpolate(s+k*26+1),q.interpolate(s+k*26+25); c=q.interpolate(s+k*26+13)
            if c.distance(mu)>4.2 and all(math.hypot(c.x-p[0],c.y-p[1])>4 for p in park[-400:]): park.append([round(c.x,1),round(c.y,1),round(math.atan2(b.y-a.y,b.x-a.x),3)])
print('parked cars',len(park))
# walls along the roads that bridge the tracks
wall=[]
for q in getattr(OV,'geoms',[OV]):
    c=list(q.exterior.coords)
    for a,b in zip(c,c[1:]):
        m=Point((a[0]+b[0])/2,(a[1]+b[1])/2); d=math.dist(a,b)
        if d<2: continue
        u=((b[0]-a[0])/d,(b[1]-a[1])/d); n=(-u[1],u[0]); s=[road.contains(Point(m.x+n[0]*k,m.y+n[1]*k)) or walk.contains(Point(m.x+n[0]*k,m.y+n[1]*k)) for k in(2.2,-2.2)]
        if s[0]!=s[1]: wall.append([round(v,1) for v in(*a,*b)])
print('walls',len(wall))
# open ground: nothing on it in any of the layers
bl=unary_union([P(t[0]) for t in T if len(t[0][0])>3]+[Polygon(b[0]).buffer(0) if isinstance(b,dict) else Point(0,0).buffer(.1) for b in []])
solid=unary_union([road,walk,bl]+[U(k) for k in('svc','lot','yard','path','garden')]+[unary_union([P(r) for r in D[k]]) for k in('water','green','beach','pier')]).buffer(2.5)
wild=V.intersection(box(-2990,-4390,1500,4490)).difference(solid).buffer(-13).buffer(13).difference(solid); wild=[q for q in getattr(wild,'geoms',[wild]) if q.area>3500]; print('open ground',len(wild),round(sum(q.area for q in wild)/4047),'acres',sorted((round(q.area),round(q.centroid.x),round(q.centroid.y)) for q in wild)[-8:])
tuft=[]
for q in wild:
    a,b,c,d=q.bounds; prepare(q)
    for _ in range(int(q.area/70)):
        x,y=a+rn.random()*(c-a),b+rn.random()*(d-b)
        if q.contains(Point(x,y)) and math.sin(x*.021+1.3*math.sin(y*.017))+math.cos(y*.026+x*.007)>-.1: tuft.append([round(x,1),round(y,1),round(.35+rn.random()**2*1.1,2)])
print('tufts',len(tuft))
# people: sidewalks downtown, park paths, the lakefront trail
def crowd(k,gap,box_,w=1):
    O=[]
    for r in SD[k]:
        q=P(r)
        if not q.intersects(box_): continue
        c=q.buffer(-.7)
        for g in getattr(c,'geoms',[c]):
            if g.geom_type!='Polygon' or g.is_empty: continue
            e=g.exterior; s=rn.random()*gap*2
            while s<e.length:
                p=e.interpolate(s); f=math.hypot(p.x+150,(p.y-100)*.6); s+=gap*(.4+rn.random()*1.4)*(1+max(0,f-600)/420)
                if box_.contains(p): O.append([round(p.x+rn.gauss(0,.5),1),round(p.y+rn.gauss(0,.5),1),round(rn.random()*6.28,2)])
    return O
ppl=crowd('walk',15,box(-1500,-2700,1500,2700))+crowd('path',26,box(150,-2700,2300,4000)); print('people',len(ppl))
json.dump(dict(over=pol(OV),under=pol(UN),tun=pol(tun),tracks=tk,wall=wall,wild=[p for q in wild for p in pol(q)],tuft=tuft,ppl=ppl,main=main,park=park),open('world.json','w'),separators=(',',':'))
