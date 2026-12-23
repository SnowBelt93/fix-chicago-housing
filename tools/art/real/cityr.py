"""The whole city: python3.11 cityr.py out.png azim elev width_m cx cy w h samples [only]"""
import bpy,json,sys,math,os
bpy.ops.wm.read_factory_settings(use_empty=True)
from skin import *
import random,looks
def water():
    """lake water: slow color change and fine ripples"""
    m=mat('#6aa6c4',.1,.6); 
    if m.get('w'): return m
    m['w']=1; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.0022; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],n.inputs['Vector']); r=N.new('ShaderNodeMix'); r.data_type='RGBA'; r.inputs[6].default_value=lin('#5b98b9'); r.inputs[7].default_value=lin('#7db6cd'); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[2],b.inputs['Base Color'])
    k=N.new('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=.16; k.inputs['Detail'].default_value=4; L.new(g.outputs['Position'],k.inputs['Vector']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.22; u.inputs['Distance'].default_value=1.2; L.new(k.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal']); return m
def ground(D,ST):
    import detail
    G=Mesh(); R=14000; land=mat('#c9c5ba',.9); W2=water(); P=lambda m,rs,z0,z1:G.prism(m,rs,z0,z1)
    G.quad(land,(-R,-R,0),(R,-R,0),(R,R,0),(-R,R,0))
    for r,z in(([(1000,-R),(R,-R),(R,-3290),(1000,-3290)],.5),([(2990,-3300),(R,-3300),(R,4490),(2990,4490)],.5),([(-200,3490),(R,3490),(R,R),(-1500,R)],.5)): P(W2,[r],-1,z)
    for k,z,c,t in(('water',.8,W2,1.2),('green',1.2,mat('#93bd74',.95),1.2),('beach',1.35,mat('#e3d3ab',.95),1.2),('pier',1.9,mat('#c9c3b4',.9),3)):
        for p in D[k]: P(c,p,z-t,z)
    G.quad(land,(-R,3500,.02),(-200,3500,.02),(-1500,R,.02),(-R,R,.02)); G.make('ground')
    detail.streets(ST); G=Mesh(); E=mat('#75706a',.7); E2=mat('#8a7a68',.85); rl=mat('#4b4b4c',.5,.5); nn=0
    for l in ST['el']:
        run=0
        for (a,b),(c,d) in zip(l,l[1:]):
            L=math.hypot(c-a,d-b); nn+=1; j=(nn*37%23)*.012
            if L<.5: continue
            u=((c-a)/L,(d-b)/L); v=(-u[1],u[0]); m=((a+c)/2,(b+d)/2); [G.box(E,(m[0]+v[0]*s*1.5,m[1]+v[1]*s*1.5),u,L+.5,.5,6.2,7.4+j) for s in(-1,1)]; G.box(E2,m,u,L+.2,3.0,7.4+j,7.62+j); [G.box(rl,(m[0]+v[0]*s*.72,m[1]+v[1]*s*.72),u,L+.1,.16,7.62+j,7.82+j) for s in(-1,1)]
            k=(15-run%15)%15
            while k<L: q=(a+u[0]*k,b+u[1]*k); G.box(E,q,v,6.4,.6,5.6,6.3); [G.box(E,(q[0]+v[0]*s*2.9,q[1]+v[1]*s*2.9),u,.5,.5,0,5.7) for s in(-1,1)]; k+=15
            run+=L
    G.make('el'); detail.bridges(ST); LV=os.environ.get('LIVE'); LV or detail.trains(ST); detail.cars([c for c in ST['cars'] if not LV or len(c)<6]); detail.trees(ST['trees'],looks.LEAF); detail.boats(ST['boats'],'summer' if looks.SEASON in('summer','fall') else 'winter',live=LV)
RO=['#a3a29d','#b7b5ae','#8b8b89','#c9c7c0','#9a958c','#7f7e7c','#bab09f']
HOUSE=[('brick','#9c5e4a'),('brick','#8a4f40'),('brick2','#a86a52'),('brick3','#b48a6a'),('lime2','#c9bfa9'),('brick','#7d4a3e'),('terra','#d8cfbd'),('brick2','#935646')]; HROOF=['#5b5652','#6b5a50','#4e5358','#7a5b4e','#66625c']
def small(P,b,s,shape): return 40<P.area<430 and 4.5<b<15.5 and s in('lime','lime2','terra','white','beige','tan','conc','gray','brick','brick2','brick3','pink')
def house(G,P,z,i):
    """a peaked roof along the long side of a small, boxy building"""
    q=P.minimum_rotated_rectangle
    if q.geom_type!='Polygon' or P.area/q.area<.86: return False
    c=list(q.exterior.coords)[:4]; e=(0,1,2,3) if math.dist(c[0],c[1])>=math.dist(c[1],c[2]) else (1,2,3,0); A,B_,C,D_=[c[k] for k in e]; w=math.dist(B_,C); h=min(3.4,w*.36); M=lambda p,r:((p[0]+r[0])/2,(p[1]+r[1])/2,z+h); m0,m1=M(A,D_),M(B_,C); rf=mat(HROOF[i*13%5],.9); wl=mat('#8a5a49',.9); up=lambda p:(p[0],p[1],z); G.add(rf,[up(A),up(B_),m1,m0],[(0,1,2,3)]); G.add(rf,[up(C),up(D_),m0,m1],[(0,1,2,3)]); G.add(wl,[up(D_),up(A),m0],[(0,1,2)]); G.add(wl,[up(B_),up(C),m1],[(0,1,2)]); return True
def yards():
    G=Sk(); g=mat('#93bd74',.95)
    for r in json.load(open('yards.json')):
        p=Polygon(r[0],r[1:]).buffer(0); [G.flat(g,q,.55) for q in getattr(p,'geoms',[p]) if q.geom_type=='Polygon' and q.area>3]
    G.make('yards')
import works,life
def town(T,skip=lambda p:False):
    from shapely.geometry import LineString as LS; from shapely.ops import unary_union as UU; from shapely import prepare
    rail=UU([LS(l) for l in json.load(open('streets.json'))['el']]).buffer(2.4); prepare(rail)             # old outlines of L stations: life.stations draws those properly
    G=Sk(); seen=set(); gar=json.load(open('garages.json')); top=[]
    for i,(rs,a,b,s,c,shape) in enumerate(T):
        P=Polygon(rs[0],rs[1:]).buffer(0)
        if P.is_empty or skip(P.representative_point()): continue
        if b<23 and P.area>40 and rail.intersects(P) and rail.intersection(P).area>.22*P.area: continue
        if works.gone(P): continue                                                                 # drawn under construction in works.py
        hs=small(P,b,s,shape) and a<1
        if hs: s,c_=HOUSE[(i*7919)%len(HOUSE)]; c=c or c_
        k=(round(P.centroid.x),round(P.centroid.y),round(P.area/30),round(b/3))
        if k in seen: continue
        seen.add(k); P=max(getattr(P,'geoms',[P]),key=lambda g:g.area); q=1-(i*31%17)*.00025; cx,cy=P.centroid.x,P.centroid.y; r=[[(cx+(x-cx)*q,cy+(y-cy)*q) for x,y in t] for t in RG(P)]
        deck=any(abs(cx-g[0])<6 and abs(cy-g[1])<6 for g in gar) and b<32 and shape not in('pyramidal','hipped','gabled','dome'); roof=mat('#83878c' if deck else RO[(i*7)%len(RO)],.9); z=b+(i*7919%97)*.012; sk=skin(s,wall=c) if c else skin(s); pit=shape in('pyramidal','hipped','gabled','dome'); gb=hs and b<12.5 and P.area<300 and i%5<3 and house(G,max(getattr(P,'geoms',[P]),key=lambda g:g.area),b+(i*7919%97)*.012,i); pit=pit and not gb
        G.tower(sk,r,a,z,roof,para=0 if pit or gb else(.9 if b<40 else 1.6) if P.area>90 else 0,mech=0 if b<45 or pit else 4+(i%4)*1.6)
        if gb: continue
        if deck:                                                                                 # parked cars on the roof of a parking garage
            I=P.buffer(-3.5); m_=list(P.minimum_rotated_rectangle.exterior.coords); e=max(zip(m_,m_[1:]),key=lambda t:math.dist(*t)); an=math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0]); u=(math.cos(an),math.sin(an)); v=(-u[1],u[0]); R_=math.dist(*e)/2+30; rn=random.Random(i)
            for r_ in range(-int(R_/17),int(R_/17)+1):
                for sd in(-2.6,2.6):
                    for k_ in range(-int(R_/2.9),int(R_/2.9)+1):
                        x,y=cx+u[0]*k_*2.9+v[0]*(r_*17+sd),cy+u[1]*k_*2.9+v[1]*(r_*17+sd)
                        if rn.random()<.6 and I.contains(Point(x,y)): top.append([x,y,an+math.pi/2*(1 if sd>0 else -1),'car',rn.randrange(14),z+.05])
            continue
        if pit and P.area<2500:
            h=min(18,P.area**.5*.45); R=ccw([(x,y) for x,y in P.convex_hull.exterior.coords[:-1]]); mt=mat('#7f8b88' if b>30 else '#8a7f76',.8); [G.add(mt,[(*p,z),(*v,z),(cx,cy,z+h)],[(0,1,2)]) for p,v in zip(R,R[1:]+R[:1])]
        if a<1 and 13<b<95 and s in('lime','lime2','terra','brick','brick3') and not c and P.area>140:                # cornice
            o=P.buffer(.75,join_style=2).difference(P.buffer(-.2)); cm=mat(ST[s][0],.8); [G.prism(cm,RG(g),z-1.5,z+.35) for g in getattr(o,'geoms',[o]) if g.geom_type=='Polygon']
        if 17<b<95 and P.area>260 and s in('lime','lime2','terra','brick','brick2','brick3','tan') and i%6==0 and not pit:       # wooden water tank
            I=P.buffer(-5); I=max(getattr(I,'geoms',[I]),key=lambda g:g.area) if not I.is_empty else I
            if I.area>12: p=I.representative_point(); wd_=mat('#7d6148',.9); [G.cyl(mat('#54504c',.7),p.x+a_*1.5,p.y+b_*1.5,z,z+4.6,.16,None,5) for a_ in(-1,1) for b_ in(-1,1)]; G.cyl(wd_,p.x,p.y,z+4.4,z+8.4,2.1,2.0,12); G.cyl(mat('#5b5048',.8),p.x,p.y,z+8.4,z+9.9,2.25,.1,12)
        if P.area>330 and not pit:                                                               # rooftop equipment
            I=P.buffer(-4)
            if I.area>60: x0,y0,x1,y1=I.bounds; rn=random.Random(i); [G.box(mat('#c4c2bb',.8),p,(1,.012),3+rn.random()*4,2.5+rn.random()*3,z,z+1.6+rn.random()*1.8) for p in[(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0)) for _ in range(min(26,3+int(P.area/260)))] if I.contains(Point(p))]
    import detail
    if top: detail.cars(top); print('roof cars',len(top))
    return G.make('town')
def cam(out,az,el,wd,cx,cy,w,h,sm,sun=(-50,44)):
    S=looks.SUN; scene(None,(cx,cy,0),az,el,wd,w,h,out,sm,((S[0][0]+az-32,S[0][1]),*S[1:]))                 # the sun turns with the camera, so every picture is lit from the same side
if __name__=='__main__':
    out,az,el,wd,cx,cy,w,h,sm=sys.argv[1],*map(float,sys.argv[2:7]),*map(int,sys.argv[7:10]); D=json.load(open('city.json')); SD=json.load(open('streets.json'))
    ZM=os.environ.get('ZOOM')
    if ZM:
        import zoom,detail; detail.ICO=1; zx,zy,_=zoom.VIEW[ZM][0]; near=lambda x,y,m=0:math.hypot(x-zx,y-zy)<4700/zoom.VIEW[ZM][1]*.95+m
        for k in('cars','trees','boats'): SD[k]=[t for t in SD[k] if near(t[0],t[1])]
        for k in('w','y'): SD['paint'][k]=[t for t in SD['paint'][k] if near(t[0],t[1])]
    elif wd<2600:                                                                                    # leave out what is far outside the picture
        near=lambda x,y,m=0:math.hypot(x-cx,y-cy)<wd*1.25+m
        for k in('cars','trees','boats'): SD[k]=[t for t in SD[k] if near(t[0],t[1])]
        for k in('w','y'): SD['paint'][k]=[t for t in SD['paint'][k] if near(t[0],t[1])]
    else:                                                                                          # whole city: only what the camera can see, with simpler trees
        import detail; detail.ICO=int(os.environ.get('ICO',0)); a_=math.radians(az); sn=math.sin(math.radians(el))
        def near(x,y,m=120): X,Y=x-cx,y-cy; return abs(-X*math.sin(a_)+Y*math.cos(a_))<wd/2+m and abs(X*math.cos(a_)+Y*math.sin(a_))*sn<wd*h/w/2+m
        for k in('cars','trees','boats'): SD[k]=[t for t in SD[k] if near(t[0],t[1])]
        for k in('w','y'): SD['paint'][k]=[t for t in SD['paint'][k] if near(t[0],t[1])]
        print({k:len(SD[k]) for k in('cars','trees','boats')})
    ground(D,SD); T=json.load(open('town.json'))
    if wd<2600: T=[t for t in T if math.hypot(t[0][0][0][0]-cx,t[0][0][0][1]-cy)<wd*1.9]
    CUT=os.environ.get('CUT')
    F_=low=bad=None
    if ZM: import zoom; T,F_,low,bad=zoom.cut(ZM,T,az,el)
    yards(); life.ground(near,wd>2600); town(T); works.FAT=1.3 if ZM else 2.7 if wd>2600 else 1.6 if wd>1100 else 1; works.all_(); life.stations(near,SD['el']); life.parked(near); life.beach(near)
    if wd<2600 or os.environ.get('ZOOM'): life.people(near)
    if os.environ.get('LM',1)!='0':
        import soldier,lake; Gs=[soldier.soldier(json.load(open('sf.json')))]
        for n_,(f,_) in lake.ALL.items(): g=Mesh(); f(g,0) if n_=='fountain' and os.environ.get('LIVE') else f(g); Gs.append(g)
        try:
            import towers; Gs+=[towers.all_(F_)]
        except ImportError as e: print(e)
        for g in Gs:
            for q in g.make('lm'): q.location=(0,0,1.0)
    if os.environ.get('EXPORT'): import export; export.run(out,az,el,wd,cx,cy,w,h,SD); sys.exit()
    P78=None
    if ZM=='housing': import plan78; plan78.outline(); P78=plan78.build()[1]
    if low is not None: junction=__import__('junction'); junction.bases(low,bad)
    looks.apply(SD,[l for l in json.load(open('flow.json')) if near(*l[0][len(l[0])//2],wd)])
    if ZM: zoom.run(out,ZM,az,el,wd,cx,cy,w,h,sm,P78); sys.exit()
    cam(out,az,el,wd,cx,cy,w,h,sm)
