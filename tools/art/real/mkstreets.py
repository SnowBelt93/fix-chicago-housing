"""Streets, paint, sidewalks, paths, courts, rail, cars, boats and trees for the downtown model, from OpenStreetMap. Writes streets.json"""
from geo import *
import gzip,json,math,random
from shapely.geometry import MultiPolygon,MultiLineString
from shapely.ops import substring
from shapely import prepare
rn=random.Random(7); S=json.load(gzip.open('osm_streets.json.gz')); V=box(-2990,-4390,2990,4490); LAY=lambda t:num(t.get('layer') or 0) or 0
yes=lambda t,k:t.get(k) not in(None,'no')
ways=[]; TY={'motorway':3,'trunk':4,'primary':4,'secondary':4,'tertiary':2,'residential':2,'unclassified':2,'living_street':1}
LSD=lambda t:t.get('highway') in('motorway','trunk') or t.get('highway','').endswith('_link')
for x in S['streets']:
    t=x['t']; h=t.get('highway')
    if h in('service','cycleway') or len(x['g'])<2: continue
    l=L(x['g'])
    if not l.intersects(V) or l.length<1: continue
    if yes(t,'tunnel') or LAY(t)<0: continue
    link=h.endswith('_link'); one=t.get('oneway') in('yes','1','-1') or h=='motorway' or t.get('junction')=='roundabout'
    n=num(t.get('lanes') or ''); base=TY.get(h.replace('_link',''),2); n=int(n) if n and n<9 else (1 if link else base if not one else {'motorway':3,'trunk':3,'primary':3,'secondary':2,'tertiary':2}.get(h,1))
    park=0 if link or h in('motorway','trunk') else (2.2 if h in('residential','tertiary','unclassified') else 1.2); lw=3.4 if h in('motorway','trunk') else 3.05
    if t.get('oneway')=='-1': l=LineString(list(l.coords)[::-1])
    w=max(n*lw+2*park+(1.6 if h in('motorway','trunk') else 0),6.4 if not link else 5.2); ways.append(dict(l=l,t=t,h=h,n=n,one=one,w=w,park=park,lw=lw,link=link,lay=LAY(t),br=yes(t,'bridge')))
print(len(ways),'ways')
# ---- where streets meet
deg={}
for i,y in enumerate(ways):
    c=list(y['l'].coords)
    for k,p in enumerate(c): q=(round(p[0],1),round(p[1],1)); deg.setdefault(q,[]).append((i,1 if k in(0,len(c)-1) else 2))
nodes={q:v for q,v in deg.items() if sum(a for _,a in v)>=3}
road_=[y['l'].buffer(y['w']/2,cap_style=2,join_style=1) for y in ways]; ROAD=unary_union(road_+[Point(q).buffer(max(ways[i]['w'] for i,_ in v)/2) for q,v in nodes.items()]).buffer(.4).buffer(-.4).intersection(V); prepare(ROAD)
svc=[]; 
for x in S['streets']:
    t=x['t']
    if t.get('highway')=='service' and not yes(t,'tunnel') and LAY(t)>=0 and len(x['g'])>1: svc.append(L(x['g']).buffer(2.6 if t.get('service')!='alley' else 2.2,cap_style=2))
bt=STRtree([g for _,g in B if g.area>40]); bg=[g for _,g in B if g.area>40]
clear=lambda p,r=0:not any(bg[i].distance(p)<=r for i in bt.query(p.buffer(r+.01)))
BLD=unary_union([g for t,g in B if g.area>40 and 'building' in t]); SVC=unary_union(svc).difference(ROAD).difference(BLD).intersection(V)
lots=[]
for x in S['ground']:
    if x['t'].get('amenity')=='parking' and x['t'].get('parking') in(None,'surface','street_side') and LAY(x['t'])>=0:
        g=ring(x)
        if g is not None and g.area>150 and g.intersects(V): lots.append(g)
LOT=unary_union(lots).difference(BLD).difference(ROAD).intersection(V)
city=[y for y in ways if not LSD(y['t'])]; WALK=unary_union([y['l'].buffer(y['w']/2+3.4,cap_style=1) for y in city]).difference(ROAD).difference(SVC).intersection(V); WALK=WALK.difference(river.difference(pier)).difference(lake if False else Polygon())
print('surfaces')
# ---- paint
P={'w':[],'y':[],'g':[]}                                                                    # white, yellow, green: quads
def strip(k,a,b,w):
    d=math.dist(a,b)
    if d<.05: return
    n=(-(b[1]-a[1])/d*w/2,(b[0]-a[0])/d*w/2); P[k].append([round(v,2) for v in(a[0]+n[0],a[1]+n[1],a[0]-n[0],a[1]-n[1],b[0]-n[0],b[1]-n[1],b[0]+n[0],b[1]+n[1])])
def along(k,l,w,dash=None):
    if l.is_empty or l.length<1: return
    if dash:
        a,g=dash; s=g/2
        while s+a<l.length: strip(k,l.interpolate(s).coords[0],l.interpolate(s+a).coords[0],w); s+=a+g
    else:
        c=list(l.simplify(.15).coords); [strip(k,p,q,w) for p,q in zip(c,c[1:])]
off=lambda l,d:l if abs(d)<.01 else l.parallel_offset(abs(d),'left' if d>0 else 'right') if l.length>.5 else l
upper=[(y['lay'],r) for y,r in zip(ways,road_) if y['lay']>0]; ut=STRtree([r for _,r in upper]) if upper else None
cars=[]; stops=[]; PAL=14
for i,y in enumerate(ways):
    l=y['l']; cut=[]
    for p in l.coords:
        v=nodes.get((round(p[0],1),round(p[1],1)))
        if not v: continue
        o_=[ways[j]['w'] for j,_ in v if j!=i and (ways[j]['t'].get('name')!=y['t'].get('name') or ways[j]['link'])]
        if o_: r=max(o_)/2; s=l.project(Point(p)); m=(r+5.2 if not LSD(y['t']) else 2); cut.append((s-m,s+m,r))
    cut.sort(); seg=[]; a=0
    for c0,c1,_ in cut:
        if c0>a: seg.append((a,c0))
        a=max(a,c1)
    if a<l.length: seg.append((a,l.length))
    fast=y['h'] in('motorway','trunk'); W_=.5 if fast else .34
    for a,b in seg:
        if b-a<4: continue
        q=substring(l,a,b)
        if q.geom_type!='LineString': continue
        if ut is not None:
            U=[upper[j][1] for j in ut.query(q) if upper[j][0]>y['lay'] and not upper[j][1].contains(q)]
            if U: q=q.difference(unary_union(U))
        for z in getattr(q,'geoms',[q]):
            if z.length<4: continue
            n,lw=y['n'],y['lw']
            try:
                if y['one']:
                    for k in range(1,n): along('w',off(z,(k-n/2)*lw),W_*.8,(4,7) if fast else (3,6))
                    if fast or y['link']: along('w',off(z,-(n*lw/2+.1)),W_*.8); along('y',off(z,n*lw/2+.1),W_*.8)
                elif n>=2 or y['h'] in('secondary','tertiary','primary'):
                    m=n//2
                    if n%2 and n>2: along('y',off(z,lw/2),W_*.8); along('y',off(z,-lw/2),W_*.8)
                    elif y['w']>8.5: along('y',off(z,.26),W_*.62); along('y',off(z,-.26),W_*.62)
                    for k in range(1,m): [along('w',off(z,s*(k+(.5 if n%2 else 0))*lw),W_*.75,(3,6)) for s in(-1,1)]
                bike=any(y['t'].get(k) in('lane','track') for k in('cycleway','cycleway:right','cycleway:left','cycleway:both'))
                if y['park']>1.9 and y['h']=='tertiary' or bike: [along('w',off(z,s*(n*lw/2)),W_*.55) for s in(-1,1)]
            except Exception as e: pass
            # moving cars, in their lanes, driving on the right
            dens={'motorway':34,'trunk':30,'primary':38,'secondary':46,'tertiary':80,'residential':150}.get(y['h'].replace('_link',''),130); lanes=[((k+.5-n/2)*lw,1) for k in range(n)] if y['one'] else [(-(k+.5)*lw,1) for k in range(max(1,n//2))]+[((k+.5)*lw,-1) for k in range(max(1,n//2))]
            for o_,dr in lanes:
                s=rn.expovariate(1/dens)
                while s<z.length-3:
                    if s>3:
                        p,q2=z.interpolate(s-.5),z.interpolate(s+.5); dx,dy=q2.x-p.x,q2.y-p.y; d=math.hypot(dx,dy) or 1; dx,dy=dx/d,dy/d; bus=y['h'] in('secondary','primary') and rn.random()<.045; cars.append([round((p.x+q2.x)/2-dy*o_,1),round((p.y+q2.y)/2+dx*o_,1),round(math.atan2(dy*dr,dx*dr),3),'bus' if bus else 'truck' if rn.random()<.05 else 'car',rn.randrange(PAL),'m'])
                    s+=7.5+rn.expovariate(1/dens)
            if y['park']>=2 and not y['br']:                                                        # parked cars at the curb
                for sd in(-1,1):
                    s=4+rn.random()*8
                    while s<z.length-4:
                        if rn.random()<.42: p,q2=z.interpolate(s-.5),z.interpolate(s+.5); dx,dy=q2.x-p.x,q2.y-p.y; d=math.hypot(dx,dy) or 1; dx,dy=dx/d,dy/d; o_=sd*(y['w']/2-1.05); cars.append([round(p.x-dy*o_,1),round(p.y+dx*o_,1),round(math.atan2(dy,dx)+(0 if (sd<0 or y['one']) else math.pi),3),'car',rn.randrange(PAL)])
                        s+=6.4
print('lanes',{k:len(v) for k,v in P.items()},'cars',len(cars))
# ---- lanes the home page drives cars along: whole streets, in the direction of travel
def chains(Y):
    """joins pieces of one street end to end, keeping the direction of one-way streets"""
    k=lambda p:(round(p[0],1),round(p[1],1)); st={}
    for i,y in enumerate(Y): st.setdefault(k(y['l'].coords[0]),[]).append(i)
    into={}
    for i,y in enumerate(Y): into.setdefault(k(y['l'].coords[-1]),[]).append(i)
    used=set(); out=[]
    for i in sorted(range(len(Y)),key=lambda i:len(into.get(k(Y[i]['l'].coords[0]),[]))>0):
        if i in used: continue
        c=list(Y[i]['l'].coords); used.add(i); w=[Y[i]]
        while True:
            a,b=c[-2],c[-1]; n=[j for j in st.get(k(b),[]) if j not in used and Y[j]['l'].coords[1]!=a]
            if not n: break
            g=lambda j:(lambda e:abs(math.remainder(math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0])-math.atan2(b[1]-a[1],b[0]-a[0]),2*math.pi)))(Y[j]['l'].coords[:2]); j=min(n,key=g)
            if g(j)>.9: break
            used.add(j); c+=list(Y[j]['l'].coords)[1:]; w.append(Y[j])
        out.append((LineString(c),w))
    return out
FL=[]; RANK={'motorway':3,'trunk':3,'primary':2,'secondary':1,'tertiary':0}; grp={}
for y in ways:
    h=y['h'].replace('_link','')
    if h in RANK and not y['link']: grp.setdefault((y['t'].get('name') or y['t'].get('ref') or '',h,y['one']),[]).append(y)
for (nm,h,one),Y in grp.items():
    Z=[]
    if one: Z=chains(Y)
    else:
        from shapely.ops import linemerge
        m=linemerge([y['l'] for y in Y]); Z=[(z,Y) for z in getattr(m,'geoms',[m])]
    for z,w in Z:
        if z.length<60: continue
        n=round(sorted(y['n'] for y in w)[len(w)//2]); lw=w[0]['lw']; z=z.simplify(.5)
        for o_,dr in ([((k+.5-n/2)*lw,1) for k in range(n)] if one else [(-(k+.5)*lw,1) for k in range(max(1,n//2))]+[((k+.5)*lw,-1) for k in range(max(1,n//2))]):
            try: q=off(z,o_)
            except Exception: continue
            for g in getattr(q,'geoms',[q]):
                if g.geom_type!='LineString' or g.length<50: continue
                c=[[round(a,1),round(b,1)] for a,b in g.coords]
                if (c[0][0]-z.coords[0][0])**2+(c[0][1]-z.coords[0][1])**2>(c[-1][0]-z.coords[0][0])**2+(c[-1][1]-z.coords[0][1])**2: c=c[::-1]
                FL.append([c if dr>0 else c[::-1],RANK[h]])
json.dump(FL,open('flow.json','w'),separators=(',',':')); print('lanes for driving',len(FL),round(sum(LineString(c).length for c,_ in FL)/1000),'km')
# ---- crosswalks where the map has them: bars laid along the traffic
nx=0; rt=STRtree(road_)
for x in S['cross']:
    t=x['t']
    if t.get('footway')!='crossing' or t.get('crossing:markings')=='no' or t.get('crossing')=='unmarked' or 'g' not in x or LAY(t)<0: continue
    q=L(x['g']).intersection(ROAD)
    for z in getattr(q,'geoms',[q]):
        if z.geom_type!='LineString' or not 4<z.length<48: continue
        nx+=1; a,b=z.coords[0],z.coords[-1]; d=math.dist(a,b); u=((b[0]-a[0])/d,(b[1]-a[1])/d); n=int(d/1.25); ln=3.0
        near=[ways[j]['l'] for j in rt.query(z) if ways[j]['l'].intersects(LineString([a,b]).buffer(1))]; v=(-u[1],u[0])
        if near: c=near[0]; s=c.project(z.centroid); p,r=c.interpolate(max(0,s-1)),c.interpolate(s+1); e=math.hypot(r.x-p.x,r.y-p.y); v=((r.x-p.x)/e,(r.y-p.y)/e) if e>.1 and abs(((r.x-p.x)*u[0]+(r.y-p.y)*u[1])/e)<.7 else v
        for k in range(n): c=(a[0]+u[0]*(k+.5)*d/n,a[1]+u[1]*(k+.5)*d/n); strip('w',(c[0]-v[0]*ln/2,c[1]-v[1]*ln/2),(c[0]+v[0]*ln/2,c[1]+v[1]*ln/2),.62)
print('crosswalks',nx)
# ---- parking lot stalls and cars
for g in getattr(LOT,'geoms',[LOT]):
    if g.area<300: continue
    r=g.minimum_rotated_rectangle.exterior.coords; e=max(zip(r,r[1:]),key=lambda q:math.dist(*q)); a=math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0]); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); c=g.centroid; R_=int(math.dist(*e)/2)+8; gi=g.buffer(-2.6)
    for i in range(-R_//17-1,R_//17+2):
        for sd in(-1,1):
            for k in range(-int(R_/2.75),int(R_/2.75)):
                x_,y_=c.x+u[0]*k*2.75+v[0]*(i*17+sd*2.7),c.y+u[1]*k*2.75+v[1]*(i*17+sd*2.7)
                if gi.contains(Point(x_,y_)): strip('w',(x_+u[0]*1.37-v[0]*2.5,y_+u[1]*1.37-v[1]*2.5),(x_+u[0]*1.37+v[0]*2.5,y_+u[1]*1.37+v[1]*2.5),.16); rn.random()<.5 and cars.append([round(x_,1),round(y_,1),round(a+math.pi/2*sd,3),'car',rn.randrange(PAL)])
# ---- parks: paths, gardens, courts and fields
fw=[]; 
for x in o['roads']:
    t=x['t']
    if t.get('highway') in('footway','path','pedestrian') and not yes(t,'tunnel') and LAY(t)>=0 and len(x['g'])>1:
        l=L(x['g']); closed=x['g'][0]==x['g'][-1] and t.get('highway')=='pedestrian' and len(x['g'])>3
        if closed: fw.append(Polygon(l.coords).buffer(0))
        else: fw.append(l.buffer((4 if t.get('highway')=='pedestrian' else 3 if t.get('highway')=='path' else 2.6)/2,cap_style=1))
GP=unary_union([green,pier.buffer(0)]).difference(ROAD); PATH=unary_union(fw).intersection(GP).difference(BLD).intersection(V).buffer(0)
garden=unary_union([g for x in o['green'] if x['t'].get('leisure')=='garden' for g in [ring(x)] if g is not None and g.area<4000]).difference(ROAD).difference(BLD).intersection(V)
courts=[]
for x in o['green']:
    t=x['t']
    if t.get('leisure') in('pitch','track') and 'g' in x:
        g=ring(x)
        if g is not None and g.geom_type=='Polygon' and g.area>60 and g.within(V) and g.distance(Point(913,-2192))>90: courts.append([[[round(a,1),round(b,1)] for a,b in g.simplify(.3).exterior.coords[:-1]],t.get('sport') or '',t.get('leisure')])
yard=unary_union([g for x in S['ground'] if x['t'].get('landuse')=='railway' for g in [ring(x)] if g is not None]).intersection(V).difference(ROAD); tracks=[l for l in rail if l.intersects(V)]
bal=unary_union([l.buffer(2.6,cap_style=2) for l in tracks]); YARD=unary_union([yard,bal]).difference(BLD).difference(ROAD).difference(river)
print('parks',len(courts))
# ---- trees where the map has them, kept off streets and roofs
T=[]; wt=river.difference(pier)
prepare(BLD); prepare(wt)
for x,y in trees:
    p=Point(x,y)
    if V.contains(p) and not ROAD.contains(p) and not BLD.contains(p) and not wt.contains(p): T.append([round(x,1),round(y,1),round(.75+rn.random()*.6,2),rn.randrange(4)])
have=STRtree([Point(a,b) for a,b,*_ in T]); wood=unary_union([g for x in o['green'] if x['t'].get('natural') in('wood','scrub') and 'g' in x for g in [ring(x)] if g is not None]).intersection(V); n0=len(T)
for g in getattr(wood,'geoms',[wood]):
    a,b,c,d=g.bounds
    for _ in range(int(g.area/38)):
        p=Point(a+rn.random()*(c-a),b+rn.random()*(d-b)); g.contains(p) and not ROAD.contains(p) and not BLD.contains(p) and T.append([round(p.x,1),round(p.y,1),round(.6+rn.random()*.5,2),rn.randrange(4)])
# street trees on residential streets the map has not counted (outside the well mapped center)
for y in city:
    if y['h'] not in('residential','tertiary') or y['br']: continue
    l=y['l']
    for sd in(-1,1):
        s=6+rn.random()*8
        while s<l.length-6:
            p,q=l.interpolate(s-.5),l.interpolate(s+.5); dx,dy=q.x-p.x,q.y-p.y; d=math.hypot(dx,dy) or 1; o_=sd*(y['w']/2+1.9); c=Point(p.x-dy/d*o_,p.y+dx/d*o_)
            if rn.random()<.5 and V.contains(c) and not ROAD.contains(c) and clear(c,1.2) and not len(have.query(c.buffer(14))): T.append([round(c.x,1),round(c.y,1),round(.55+rn.random()*.4,2),rn.randrange(4)])
            s+=11
print('trees',n0,len(T))
XM=unary_union([y['l'] for y in ways if y['t'].get('name') in('North Michigan Avenue','South Michigan Avenue','North State Street','South State Street','East Wacker Drive','West Wacker Drive')]).buffer(24); prepare(XM); XT=[t[:3] for t in T if XM.contains(Point(t[0],t[1])) and -1200<t[1]<1750 and t[0]<620]; print('trees with holiday lights',len(XT))
# ---- river bridges: where a street deck crosses the water
BR=[]; rv=river.difference(box(1100,-4400,3000,4500)).buffer(0)
for y in ways:
    if not y['br'] or y['h'] in('motorway',) : continue
    q=y['l'].intersection(rv)
    for z in getattr(q,'geoms',[q]):
        if z.geom_type=='LineString' and z.length>18: a,b=z.coords[0],z.coords[-1]; BR.append([round(v,1) for v in(*a,*b)]+[round(y['w'],1),y['t'].get('name') or ''])
RB=[]
for l in tracks+[l for _,l in el]:
    q=l.intersection(rv)
    for z in getattr(q,'geoms',[q]):
        if z.geom_type=='LineString' and z.length>18: RB.append([round(v,1) for v in(*z.coords[0],*z.coords[-1])])
print('bridges',len(BR),len(RB),sorted({b[5] for b in BR}))
# ---- boats beside the dock fingers
boats=[]; pp=[g for g in getattr(pier.difference(box(1490,1000,2400,1130)),'geoms',[]) if g.area>20]; lk=unary_union([lake,river]).difference(pier); prepare(lk)
for z0 in(box(1050,-3300,2100,-1750),box(1000,-150,1750,760)):
    m=pier.intersection(z0); e=m.boundary
    for c in getattr(e,'geoms',[e]):
        s=0
        while s<c.length:
            p,q=c.interpolate(s),c.interpolate(min(c.length,s+1)); dx,dy=q.x-p.x,q.y-p.y; d=math.hypot(dx,dy)
            if d>.5:
                for sd in(-1,1):
                    k=(p.x-dy/d*sd*3.0,p.y+dx/d*sd*3.0); far=(p.x-dy/d*sd*5.4,p.y+dx/d*sd*5.4)
                    if lk.contains(Point(k)) and lk.contains(Point(far)) and rn.random()<.62: boats.append([round(k[0],1),round(k[1],1),round(math.atan2(dy,dx)+(math.pi if rn.random()<.5 else 0),3),rn.choice(['motor','motor','sail']),round(.8+rn.random()*.45,2)]); break
            s+=12.5+rn.random()*3
keep=[]; bt2={}
for b in boats:
    k=(int(b[0]//7),int(b[1]//7))
    if any(math.dist(b[:2],c[:2])<6.2 for i in(-1,0,1) for j in(-1,0,1) for c in bt2.get((k[0]+i,k[1]+j),())): continue
    bt2.setdefault(k,[]).append(b); keep.append(b)
boats=keep
for i in range(17):                                                                                # Monroe Harbor's mooring field
    for j in range(9):
        x,y=905+i*21+j*9+rn.random()*5,-880+i*42-j*2+rn.random()*6; x+=60
        if lake.contains(Point(x,y).buffer(12)) and not pier.buffer(6).contains(Point(x,y)) and rn.random()<.75: boats.append([round(x,1),round(y,1),round(.5+rn.random()*.3,3),rn.choice(['sail','sail','motor']),round(.8+rn.random()*.5,2)])
print('boats',len(boats))
pol=lambda g,a=3:[[[[round(x,1),round(y,1)] for x,y in r.coords[:-1]] for r in [q.exterior,*[i for i in q.interiors if Polygon(i).area>1.5]]] for q in getattr(g.simplify(.18),'geoms',[g.simplify(.18)]) if q.geom_type=='Polygon' and q.area>a]
json.dump(dict(road=pol(ROAD),svc=pol(SVC),lot=pol(LOT,40),walk=pol(WALK,6),path=pol(PATH),garden=pol(garden),yard=pol(YARD,20),courts=courts,paint=P,cars=cars,trees=T,xmas=XT,bridges=BR,rbridges=RB,boats=boats,tracks=[[[round(a,1),round(b,1)] for a,b in z.coords] for l in tracks for z in [l.intersection(V)] if z.geom_type=='LineString' and z.length>3],el=[[[round(a,1),round(b,1)] for a,b in l.coords] for t,l in el if LAY(t)>=0 and l.intersects(V)]),open('streets.json','w'),separators=(',',':'))
