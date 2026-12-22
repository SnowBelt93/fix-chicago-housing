"""The 78 as planned (master plan shown to the Plan Commission in Sept. 2025), built in the housing tool's blue so it reads as proposed: real footprints from the plan, assumed heights.
Buildings are grouped front to back so the page can bring them in one group at a time."""
import json,math,random
from skin import *
import looks
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely.affinity import rotate
OX,OY=-366.8,-1927.1; N=5
SITE=lambda:Polygon(json.load(open('site78.json'))[0]).buffer(0)
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
BLUE=[('sky','#a9cdf0','#3f7ec4',2.2,3.3,.72,.62),('sky','#8fbcea','#2f6cb4',1.8,3.3,.8,.7),('lime','#c3dcf5','#4a86c8',3.2,3.4,.5,.58),('sky','#79a9de','#235a9f',1.7,3.4,.84,.74),('lime','#b4d2f0','#3d78bb',3.0,3.3,.56,.6)]
def plan():
    M=json.load(open('plan78.json')); rail=unary_union([LineString(l) for l in json.load(open('world.json'))['tracks'] if -460<l[0][0]<-200 and -2480<l[0][1]<-1600]).buffer(3.4); a=math.radians(32); O=[]
    for r,st,use in M:
        if use==2: continue
        p=Polygon(r).buffer(0).difference(rail)
        if p.is_empty: continue
        p=big(p.buffer(-2,join_style=2).buffer(2,join_style=2))
        if p.area<350: continue
        O.append((p.simplify(.3),st))
    O.sort(key=lambda t:-(t[0].centroid.x*math.cos(a)+t[0].centroid.y*math.sin(a))); return O
def outline():
    """one clean blue line around the whole site"""
    S=SITE(); G=Mesh(); r=S.buffer(3.4,join_style=2).difference(S.buffer(-3.4,join_style=2)); w=S.buffer(5.2,join_style=2).difference(S.buffer(3.4,join_style=2)).union(S.buffer(-3.4,join_style=2).difference(S.buffer(-5.2,join_style=2)))
    for g,m,z in((w,looks.glow_mat('#ffffff',.85,'line'),2.5),(r,looks.glow_mat('#1f6fe0',1.0,'line'),2.9)):
        for q in getattr(g,'geoms',[g]): q.geom_type=='Polygon' and q.area>1 and G.prism(m,RG(q),1.7,z)
    return G.make('outline78')
def build():
    """returns one list of objects per group"""
    from detail import trees; import bpy,detail
    P=plan(); rn=random.Random(78); S=SITE(); low=[p for p,s in P if s<20]; out=[]; OLD=set(bpy.data.objects)
    stad=Polygon([(-434.1,-1992.8),(-438.7,-1796.3),(-276.4,-1792.6),(-271.9,-1989.0)]).buffer(12,join_style=2); sd=json.load(open('streets.json')); near=box(-640,-2500,-160,-1580); poly=lambda r:Polygon(r[0],r[1:]).buffer(0)
    hard=unary_union([poly(r) for r in sd['road'] if poly(r).intersects(near)]).intersection(near); rail=unary_union([LineString(l) for l in json.load(open('world.json'))['tracks'] if near.contains(Point(l[0]))]).buffer(5); al=unary_union([p for p,_ in P])
    G=Sk(); pave,lawn,st,walk=mat('#b9c1c8',.92),mat('#8fbf72',.95),mat('#8b949d',.92),mat('#eef1f3',.92); base=S.buffer(-6).difference(unary_union([hard,rail,stad]))
    str_=base.difference(al.buffer(7.5,join_style=2)).buffer(-2.2).buffer(2.2)                      # the gaps between blocks are the streets; along the river they open into a park
    riv=base.intersection(Polygon([(-580,-2440),(-528,-2440),(-528,-2330),(-541,-2100),(-541,-1900),(-541,-1630),(-580,-1630)]))
    for g,m,z in((base,pave,1.40),(str_.intersection(al.buffer(20)).difference(riv),st,1.52),(str_.difference(al.buffer(22)).difference(stad.buffer(24)).difference(riv).buffer(-5).buffer(5),lawn,1.56),(riv.difference(al.buffer(6)),lawn,1.60)): [G.flat(m,q,z) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>8]
    G.make('site78'); T=[]
    for p in low:
        e=p.buffer(4.6,join_style=2).exterior
        for s in range(0,int(e.length),11):
            q=e.interpolate(s+rn.random()*2)
            if S.contains(q) and not hard.contains(q) and not rail.contains(q) and not al.buffer(2).contains(q) and not stad.contains(q): T.append([q.x,q.y,.62+rn.random()*.3,rn.randrange(4)])
    pk=riv.difference(al.buffer(6)).union(str_.difference(al.buffer(24)).difference(stad.buffer(24))); x0,y0,x1,y1=pk.bounds
    for _ in range(2600):
        q=Point(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0))
        if pk.buffer(-4).contains(q) and all(math.dist((q.x,q.y),t[:2])>8 for t in T): T.append([q.x,q.y,.8+rn.random()*.45,rn.randrange(4)])
    trees(T,looks.LEAF); site=[o for o in bpy.data.objects if o not in OLD]; groups=[]
    for g in range(N):
        G=Sk(); O0=set(bpy.data.objects)
        for i,(p,s) in enumerate(P):
            if min(N-1,i*N//len(P))!=g: continue
            nm,wl,gl,bay,fl,wx,wz=BLUE[(i*7)%5 if s<20 else (1,3,0)[i%3]]; sk=skin(nm,wall=wl,glass=gl,bay=bay,floor=fl,wx=wx,wz=wz,rough=.6,metal=0); roof,cap=mat('#dbe9f7',.9),mat('#c6dcf2',.8); R=RG(p); H=s*fl+1.5
            if s<20:
                if p.area>1500 and s>=5:                                                           # a courtyard over the shops
                    G.tower(sk,R,0,6.4,mat('#9cc58a',.95),para=.9,cap=cap); y=p.buffer(-15.5,join_style=2); up=p.buffer(-1.2,join_style=2)
                    if not y.is_empty and y.area>90: up=up.difference(big(y).buffer(3).buffer(-3))
                    gap=big(p.minimum_rotated_rectangle.buffer(0)); c=list(gap.exterior.coords)[:4]; m=((c[0][0]+c[1][0])/2,(c[0][1]+c[1][1])/2); up=up.difference(LineString([m,(p.centroid.x,p.centroid.y)]).buffer(6,cap_style=2)) if y.area>90 else up
                    for q in getattr(up,'geoms',[up]):
                        if q.geom_type=='Polygon' and q.area>60: h=H-(rn.randrange(3) if s>5 else rn.randrange(2))*fl; G.tower(sk,RG(q),6.4,h,roof,para=1,cap=cap,base=False); deck(G,q,h,rn)
                else: G.tower(sk,R,0,H,roof,para=1,cap=cap); deck(G,p,H,rn)
            else:                                                                                  # a slim tower with a set-back crown and balconies
                a=H*(.8+.1*rn.random()); q=big(p.buffer(-3.2,join_style=2)); G.tower(sk,R,0,a,roof,para=1.2,cap=cap); G.tower(sk,RG(q),a,H,roof,para=1.4,cap=cap,mech=6,base=False)
                x=list(p.minimum_rotated_rectangle.exterior.coords)[:4]; bal=mat('#e6f0fa',.7)
                for k in range(2,int(a/fl)):
                    for u_ in((0,1),(2,3)): A,B=x[u_[0]],x[u_[1]]; L=math.dist(A,B); u=((B[0]-A[0])/L,(B[1]-A[1])/L); G.box(bal,((A[0]+B[0])/2,(A[1]+B[1])/2),u,L*.62,2.6,k*fl-.12,k*fl+.12)
        G.make(f'g{g}'); groups.append([o for o in bpy.data.objects if o not in O0])
    return site,groups
def deck(G,p,z,rn):
    """something on every roof: green roof, a terrace, machine rooms"""
    i=p.buffer(-3,join_style=2)
    if i.is_empty: return
    i=big(i); 
    if i.area<50: return
    if rn.random()<.6: G.flat(mat('#a9cf97',.95),i,z+.12)
    c=i.representative_point(); x0,y0,x1,y1=i.bounds
    for _ in range(int(3+i.area/140)):
        q=(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0))
        if i.buffer(-1.5).contains(Point(q)): G.box(mat('#c6dcf2',.8),q,(1,.02),2.5+rn.random()*4,2+rn.random()*2.5,z,z+1.4+rn.random()*1.6)
