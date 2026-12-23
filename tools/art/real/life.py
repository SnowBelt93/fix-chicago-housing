"""What makes the city read as lived in: rough open ground, shorelines, people, beaches by season, L stations, parked trains, and the bridges where streets and tracks cross. Data: world.json (mkworld.py)"""
from skin import *
from detail import Kit,scatter,vmat,rgb
import random,json,looks,os
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import prepare
W=None
def world():
    global W; W=W or json.load(open('world.json')); return W
poly=lambda r:Polygon(r[0],r[1:]).buffer(0)
parts=lambda g:[q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and not q.is_empty and q.area>.5]
RR=lambda p:[list(p.exterior.coords)[:-1],*[list(i.coords)[:-1] for i in p.interiors]]
COAT=['#2b3a55','#8d2f2b','#3c3f44','#54683f','#c98a3a','#6d7f8f','#e8e4da','#20242a','#7a4f6b','#2f6f7a']; TEE=['#f4f4f0','#d9534a','#3f7fc0','#f0c34a','#5aa36c','#2b3a55','#e88fa0','#7a6bb0','#f08a3c','#dfe6ea']; SKIN=['#8a5a3c','#c68f6a','#e2b48f','#5b3b28','#a87450']
warm=lambda:looks.SEASON=='summer'
def person(top=None):
    k=Kit(); k.box(-.16,.16,-.22,.22,0,.86,'#39414d',.02,.02); k.box(-.18,.18,-.27,.27,.84,1.48,None,.03,.05); k.cone(0,0,1.5,1.62,.09,.13,6,'#b98362'); k.cone(0,0,1.62,1.82,.13,.07,6,'#4a352a'); return k
def crowd(P,name='people',s=1.15,z=None,seed=3):
    rn=random.Random(seed); C=TEE if looks.SEASON in('summer','spring','green') else COAT; scatter(person(),[(p[0],p[1],p[3] if len(p)>3 else 1.5 if z is None else z,p[2],s*(.9+rn.random()*.2)) for p in P],vmat('paintwork',.32,.6),name,[rgb(rn.choice(C)) for _ in P])
def ground(near,big):
    """weeds, dirt and gravel on open land, stones by the water, and walls where a street bridges the tracks"""
    w=world(); G=Sk(); D=json.load(open('city.json')); rn=random.Random(8); dry,dirt,grav=mat('#aeb07f',.97),mat('#b5a68a',.97),mat('#a8a49a',.97)
    for i,r in enumerate(w['wild']):
        p=poly(r)
        if not near(*p.representative_point().coords[0],900): continue
        [G.flat((dry,dry,dirt)[i%3] if p.area<9000 else dry,q,.5) for q in parts(p)]; x0,y0,x1,y1=p.bounds; prepare(p); L=[]
        for k in range(int(p.area/650)):
            c=(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0))
            if p.contains(Point(c)):
                a=[rn.random()*6.28 for _ in range(3)]; r0=6+rn.random()*13; b=Polygon([(c[0]+r0*(1+.22*math.sin(2*t+a[0])+.13*math.sin(5*t+a[1]))*math.cos(t),c[1]+r0*.7*(1+.22*math.sin(3*t+a[2]))*math.sin(t)) for t in(j*2*math.pi/22 for j in range(22))]).buffer(0).intersection(p); L+=[(q,k) for q in parts(b)]
        [G.flat((dirt,grav,mat('#9fae6d',.97))[k%3],q,.52+k%40*.002) for q,k in L]
    T=[t for t in w['tuft'] if near(t[0],t[1],60)]
    k=Kit(); [k.poly([(math.cos(a)*.75,math.sin(a)*.75,0),(math.cos(a+.9)*.75,math.sin(a+.9)*.75,0),(math.cos(a+.45)*1.15,math.sin(a+.45)*1.15,1.15)],[(0,1,2)],None) for a in(j*.8 for j in range(8))]; k.cone(0,0,0,.95,.8,.15,6,None)
    c={'summer':['#7f9350','#93a05c','#a59d5f'],'spring':['#8fb35e','#a2b867','#a8a468'],'fall':['#a98a4c','#b7974f','#8f7a47']}.get(looks.SEASON,['#94835c','#a3916a','#857553']); scatter(k,[(t[0],t[1],.5,i%7,t[2]*(1.5 if big else 1.15)) for i,t in enumerate(T)],vmat('leaf',.9,.15),'weeds',[rgb(c[i%3]) for i in range(len(T))])
    con,edge=mat('#bdb8ac',.9),mat('#8d8a82',.9)
    for a,b,c_,d in w['wall']:
        L=math.dist((a,b),(c_,d))
        if near((a+c_)/2,(b+d)/2,80): G.box(con,((a+c_)/2,(b+d)/2),((c_-a)/L,(d-b)/L),L+.6,.7,.2,2.75)
    for r in w['under']:                                                                         # tracks over a street: steel sides
        p=poly(r)
        if not near(*p.representative_point().coords[0],80): continue
        for q in parts(p):
            [G.quad(edge,(*a,.6),(*b,.6),(*b,1.62),(*a,1.62)) for a,b in zip(RR(q)[0],RR(q)[0][1:]+RR(q)[0][:1])]
    G.make('open'); wt=unary_union([poly(r) for r in D['water']]).buffer(0)
    G=Mesh(); sand=unary_union([poly(r) for r in D['beach']]); s1,s2=mat('#9cc7cf',.2,.6),mat('#f1f4ee',.6)          # shallow water and a line of foam along the beaches
    lake=[sand.buffer(26).difference(sand),sand.buffer(12).difference(sand)]
    solid=unary_union([poly(r) for k_ in('green','pier') for r in D[k_]]); lk=unary_union([wt,box(1000,-14000,14000,-3290),box(2990,-3300,14000,4490),box(-200,3490,14000,14000)])
    for g,m,z in((lake[0],s1,.86),(lake[1],mat('#b7d6d4',.2,.6),.9),(sand.buffer(1.5).difference(sand),s2,1.0)):
        for q in parts(g.intersection(lk).difference(solid)):
            if near(*q.representative_point().coords[0],600): G.prism(m,RR(q),z-.02,z)
    if looks.SEASON!='winter': G.make('shore')
def people(near):
    w=world(); k={'summer':1,'spring':.8,'fall':.75,'green':1,'holiday':.8,'winter':.42}.get(looks.SEASON,.7)*{'night':.5,'dawn':.4}.get(looks.HOUR,1); rn=random.Random(21); P=[p for p in w['ppl'] if near(p[0],p[1],10) and rn.random()<k]; crowd(P); print('people',len(P))
    b=Kit(); [b.cone(x,0,.33,.35,.33,.33,9,'#22262b') for x in()]; [b.box(x-.34,x+.34,-.03,.03,0,.68,'#22262b') for x in(-.52,.52)]; b.box(-.5,.5,-.04,.04,.5,.62,'#d9534a'); b.box(-.2,.12,-.2,.2,.8,1.45,None,.05,.03); b.cone(.12,0,1.45,1.72,.13,.1,6,'#2b3a55')
    if looks.SEASON not in('winter','holiday'): Q=[p for p in w['ppl'] if p[0]>330 and near(p[0],p[1],10) and rn.random()<.18*k]; scatter(b,[(p[0]+1.2,p[1]+.8,1.35,p[2],1.3) for p in Q],vmat('paintwork',.32,.6),'bikes',[rgb(rn.choice(TEE)) for _ in Q])
def beach(near):
    """towels, umbrellas, chairs, nets and swimmers in summer; a few walkers in spring and fall; ice, snow fence and walkers in winter"""
    D=json.load(open('city.json')); S=json.load(open('streets.json'))['courts']; se=looks.SEASON; pw=vmat('paintwork',.32,.6); dark=looks.HOUR in('night','dawn'); lk=unary_union([poly(r) for r in D['water']]+[box(2990,-3300,6000,4490),box(-200,3490,6000,6000)]).difference(unary_union([poly(r) for k_ in('pier','green','beach') for r in D[k_]]))
    um,to,pp,ly,sw,ch,bo=[],[],[],[],[],[],[]; C=Mesh(); wood,wh,rd=mat('#c9a271',.8),mat('#f4f4f0',.7),mat('#d2433a',.6); rn=random.Random(17)
    for p in parts(unary_union([poly(r) for r in D['beach']])):
        c=p.centroid
        if c.x<100 or p.area<1200 or not near(c.x,c.y,700): continue
        prepare(p); x0,y0,x1,y1=p.bounds; big=p.area if p.area<40000 else 60000; inn=p.buffer(-3); prepare(inn)
        edge=p.exterior; sh=[]; 
        for s in range(0,int(edge.length),4):
            q=edge.interpolate(s)
            if lk.distance(q)<2.5: sh.append((q.x,q.y))
        shore=lambda x,y:min((math.hypot(x-a,y-b) for a,b in sh),default=99)
        crts=[Polygon(r[0]).buffer(3) for r in S if 'beachvolley' in r[1]]; bz=unary_union([q for q in crts if q.intersects(p)]); pts=lambda n:[(x,y) for x,y in((x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0)) for _ in range(n)) if inn.contains(Point(x,y)) and not bz.contains(Point(x,y))]
        dens={'summer':1,'spring':.12,'fall':.1,'green':.08,'holiday':.05,'winter':.05}.get(se,.1)*(.2 if dark else 1); m=int((x1-x0)*(y1-y0)/p.area*big/34*dens)
        for x,y in pts(m):
            f=shore(x,y)
            if se=='summer' and f>5 and rn.random()<.8:
                if f>75 and rn.random()<.6: continue
                a=rn.random()*6.28; to.append((x,y,1.36,a,1.15)); 
                if rn.random()<.55 and not dark: um.append((x+.9,y+.5,1.35,a,1.1+rn.random()*.35))
                if rn.random()<.75: (ly if rn.random()<.6 else pp).append((x+.2,y+.1,a,1.38))
            else: pp.append((x,y,rn.random()*6.28,1.36))
        if se in('summer','spring','fall'):                                                       # lifeguard chairs face the water, buoys mark the swimming area
            last=None
            for a,b in sh:
                if last and math.dist(last,(a,b))<62: continue
                q=inn.exterior.interpolate(inn.exterior.project(Point(a,b))) if inn.geom_type=='Polygon' else Point(a,b); x,y=q.x+(q.x-a)*1.6,q.y+(q.y-b)*1.6; last=(a,b)
                if not p.contains(Point(x,y)): continue
                ch.append((x,y)); [C.bar(wh,(x+u*1.0,y+v*1.0,1.3),(x+u*.6,y+v*.6,4.0),.13,5) for u in(-1,1) for v in(-1,1)]; C.box(wh,(x,y),(1,0),1.7,1.5,3.9,4.1); C.box(rd,(x-.6,y),(1,0),.15,1.5,4.1,5.1); C.box(rd,(x,y),(1,0),1.2,1.4,4.5,4.65)
                if warm(): bo.append((x+(a-x)*1.7,y+(b-y)*1.7))
        if warm() and sh:
            for a,b in sh:
                q=min(((a+math.cos(t)*k,b+math.sin(t)*k) for t in(j*.4 for j in range(16)) for k in(55,)),key=lambda z:-shore(*z)); 
                if rn.random()<.45 and lk.contains(Point(q)): C.cyl(rd if len(sw)%2 else wh,q[0],q[1],.8,1.5,.55,.3,7)
                for _ in range(2 if not dark else 0):
                    t=rn.random()*6.28; k=4+rn.random()*22; z=(a+math.cos(t)*k,b+math.sin(t)*k)
                    if rn.random()<.5 and lk.contains(Point(z)): sw.append((*z,rn.random()*6,.05))
        if se in('winter','holiday'):                                                            # ice heaps along the waterline, snow fence across the sand
            ice=mat('#eaf2f6',.5); 
            for a,b in sh if se=='winter' else sh[::3]:
                for _ in range(3): t=rn.random()*6.28; k=rn.random()*7; r=1+rn.random()*2.6; C.cyl(ice,a+math.cos(t)*k,b+math.sin(t)*k,.8,1.2+r*.42,r,r*.45,7)
            if p.area>4000:
                for off in(16,30):
                    l=p.buffer(-off); l=max(getattr(l,'geoms',[l]),key=lambda g:g.area) if not l.is_empty else None
                    if l is None or l.geom_type!='Polygon' or l.area<800: continue
                    e=l.exterior; s=0
                    while s<e.length:
                        a,b=e.interpolate(s),e.interpolate(s+2.4)
                        if lk.distance(a)<off+4: C.box(mat('#b0673f',.9),((a.x+b.x)/2,(a.y+b.y)/2),((b.x-a.x)/2.4,(b.y-a.y)/2.4),2.4,.12,1.35,2.6)
                        s+=2.75 if int(s/40)%5 else 14
        if 200<c.x<600 and 2150<c.y<2520 and se in('summer','fall'):                              # Oak Street Beach puts out palms for the season
            tr,lf=mat('#8b7355',.9),mat('#5d9a4b',.8); n=0
            while n<16:
                x,y=x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0)
                if inn.contains(Point(x,y)) and shore(x,y)>22:
                    n+=1; h=6+rn.random()*2.5; C.cyl(tr,x,y,1.3,h,.28,.2,6)
                    for j in range(9): a=j*.698+n; u=(math.cos(a),math.sin(a)); v=(-u[1]*.42,u[0]*.42); P_=[(x+u[0]*r+v[0]*w_,y+u[1]*r+v[1]*w_,h+z) for r,z,w_ in((0,0,1),(0,0,-1),(1.5,.55,-1),(1.5,.55,1))]; C.add(lf,P_,[(0,1,2,3)]); e=(x+u[0]*3,y+u[1]*3,h-.7); C.add(lf,[P_[2],P_[3],e],[(0,1,2)])
    for r,s,l in S:                                                                              # volleyball nets
        if 'beachvolley' not in s or se in('winter','holiday') : continue
        q=Polygon(r).minimum_rotated_rectangle
        if q.geom_type!='Polygon' or not near(q.centroid.x,q.centroid.y,60): continue
        c=list(q.exterior.coords)[:4]; e=(0,1,2,3) if math.dist(c[0],c[1])>math.dist(c[1],c[2]) else (1,2,3,0); a,b,c_,d=[c[i] for i in e]; m0=((a[0]+b[0])/2,(a[1]+b[1])/2); m1=((c_[0]+d[0])/2,(c_[1]+d[1])/2); L=math.dist(m0,m1) or 1; u=((m1[0]-m0[0])/L,(m1[1]-m0[1])/L)
        [C.cyl(wh,*m_,1.3,3.9,.1,None,5) for m_ in(m0,m1)]; C.box(wh,((m0[0]+m1[0])/2,(m0[1]+m1[1])/2),u,L,.06,2.9,3.8); bl=mat('#2b5da0',.7)
        for f,g in zip((a,b,c_,d),(b,c_,d,a)): l_=math.dist(f,g) or 1; C.box(bl,((f[0]+g[0])/2,(f[1]+g[1])/2),((g[0]-f[0])/l_,(g[1]-f[1])/l_),l_,.16,1.36,1.46)
        if se=='summer' and not dark: pp+=[(q.centroid.x+rn.gauss(0,4),q.centroid.y+rn.gauss(0,4),rn.random()*6,1.36) for _ in range(rn.choice([0,4,4,5]))]
    C.make('beachstuff'); rn=random.Random(5)
    k=Kit(); k.cone(0,0,0,2.3,.04,.04,5,'#f2f2ee'); [k.poly([(0,0,2.55),(1.25*math.cos(j*.785),1.25*math.sin(j*.785),2.02),(1.25*math.cos(j*.785+.785),1.25*math.sin(j*.785+.785),2.02)],[(0,1,2)],None if j%2 else '#f7f5ee') for j in range(8)]; U=['#d9534a','#3f8fd0','#f0b93a','#4aa88a','#ee7f4a','#2b5da0']; scatter(k,um,pw,'umbrellas',[rgb(rn.choice(U)) for _ in um])
    k=Kit(); k.box(-1.0,1.0,-.48,.48,0,.05,None); scatter(k,to,pw,'towels',[rgb(rn.choice(U+['#f7f5ee','#e88fa0','#8fc6e0'])) for _ in to])
    k=Kit(); k.box(-.85,-.05,-.17,.17,.05,.2,'#c68f6a'); k.box(-.1,.5,-.24,.24,.05,.26,None); k.cone(.68,0,.05,.28,.14,.1,6,'#4a352a'); scatter(k,[(p[0],p[1],p[3],p[2],1.1) for p in ly],pw,'sunbathers',[rgb(rn.choice(TEE+SKIN)) for _ in ly])
    k=Kit(); k.cone(0,0,.55,1.05,.2,.16,6,None); k.cone(0,0,1.05,1.3,.14,.07,6,'#4a352a'); scatter(k,[(p[0],p[1],.35,p[2],1.15) for p in sw],pw,'swimmers',[rgb(rn.choice(SKIN)) for _ in sw])
    k=Kit(); k.poly([(-1.9,-.6,0),(1.2,-.7,0),(2.2,0,0),(1.2,.7,0),(-1.9,.6,0),(-1.9,-.6,.6),(1.2,-.7,.6),(2.2,0,.75),(1.2,.7,.6),(-1.9,.6,.6)],[(5,6,7,8,9),(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9)],'#f4f4f0'); k.box(-.3,.1,-.6,.6,.6,.72,'#d2433a'); scatter(k,[(x,y,.85,i*2.1,1.3) for i,(x,y) in enumerate(bo)],pw,'rescue',[rgb('#ffffff')]*len(bo)); crowd(pp,'beachgoers',seed=9); print('beach',len(um),len(to),len(pp)+len(ly),len(sw),len(ch))
def stations(near,el):
    """platforms with canopies, windbreaks, stairs and riders at every elevated L stop"""
    N=json.load(open('stations.json')); G=Mesh(); A=[LineString(l) for l in el]; dk,wd,can,st,gl,bl=mat('#6d675f',.8),mat('#b9a285',.9),mat('#5f7f86',.5,.4),mat('#4a5560',.6),mat('#b8d3dc',.25,.6),mat('#2b5da0',.6); pp=[]; rn=random.Random(3); big=0
    for nm,x,y,ln in N:
        if not near(x,y,160): continue
        c=Point(x,y); L=[l for l in A if l.distance(c)<34]
        if not L: continue
        u_=unary_union(L); n0=min(L,key=lambda l:l.distance(c)); s=n0.project(c); a,b=n0.interpolate(max(0,s-20)),n0.interpolate(min(n0.length,s+20)); q=math.dist((a.x,a.y),(b.x,b.y)) or 1; u=((b.x-a.x)/q,(b.y-a.y)/q)
        v=(-u[1],u[0]); m=n0.interpolate(s); H_=66 if nm!='Clark/Lake' else 74; win=Polygon([(m.x+u[0]*i*H_+v[0]*j*15,m.y+u[1]*i*H_+v[1]*j*15) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))])
        near_=[l for l in A if l.intersects(win) and l.intersection(win).length>1]; t=unary_union([l.intersection(win.buffer(8)) for l in near_]); plat=t.buffer(5.6,cap_style=2).difference(t.buffer(1.72,cap_style=2)).intersection(win).buffer(-.95).buffer(.95); big+=1
        for p in parts(plat):
            if p.area<90: continue
            G.prism(dk,RR(p),7.2,8.55,wd); e=p.buffer(-.15).difference(p.buffer(-.55)); [G.prism(mat('#e6c14a',.7),RR(k),8.55,8.58) for k in parts(e.intersection(t.buffer(2.35)))]
            k=p.buffer(-.25); w_=Polygon([(m.x+u[0]*i*H_*.62+v[0]*j*16,m.y+u[1]*i*H_*.62+v[1]*j*16) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]).intersection(k)
            for g in parts(w_): G.prism(can,RR(g),11.75,12.0,mat('#7f9ea3',.6))
            o=t.buffer(5.2,cap_style=2).boundary.intersection(p)
            for g in getattr(o,'geoms',[o]):
                if g.geom_type!='LineString' or g.length<6: continue
                for z in range(0,int(g.length)-1,5):
                    i,j=g.interpolate(z),g.interpolate(z+3.6); d=math.dist((i.x,i.y),(j.x,j.y)) or 1; G.box(gl if z%15 else bl,((i.x+j.x)/2,(i.y+j.y)/2),((j.x-i.x)/d,(j.y-i.y)/d),d,.12,8.6,10.6); w_.contains(i) and G.box(st,(i.x,i.y),(1,0),.22,.22,8.55,11.8)
            x0,y0,x1,y1=p.bounds; f=0
            for _ in range(900):
                z=Point(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0))
                if k.contains(z): pp.append((z.x,z.y,rn.random()*6,8.58)); f+=1
                if f>(46 if nm=='Clark/Lake' else 16): break
            for sg in(-1,1):                                                                       # stairs down to the street at both ends
                z=Point(m.x+u[0]*sg*H_*.7,m.y+u[1]*sg*H_*.7); r_=p.exterior.interpolate(p.exterior.project(z)); w=1 if (r_.x-m.x)*v[0]+(r_.y-m.y)*v[1]>0 else -1; b0=(r_.x+v[0]*w*1.4,r_.y+v[1]*w*1.4)
                for i in range(16): G.box(dk,(b0[0]+u[0]*sg*i*.62,b0[1]+u[1]*sg*i*.62),u,.7,1.9,8.4-i*.46-.25,8.4-i*.46)
        if nm=='Clark/Lake':                                                                      # the glass bridge over the tracks that ties the station houses together
            for off in(-24,): c0=(m.x+u[0]*off,m.y+u[1]*off); G.box(gl,c0,v,24,6,13.2,17); G.box(can,c0,v,25,7,17,17.5); G.box(dk,c0,v,24,6,12.7,13.2); [G.box(st,(c0[0]+v[0]*j,c0[1]+v[1]*j),u,1,1,0,12.8) for j in(-11,11)]
    G.make('stations'); crowd(pp,'riders',seed=12); print('stations',big,len(pp))
def parked(near):
    """commuter cars resting in the yards"""
    m=Kit(); m.box(-12.4,12.4,-1.5,1.5,.9,4.6,None,.05,.08); m.box(-12,12,-1.53,1.53,1.5,2.3,'#25313a'); m.box(-12,12,-1.53,1.53,3.1,3.8,'#25313a'); m.box(-12.42,12.42,-1.52,1.52,2.5,2.9,'#2b5da0'); m.box(-12,12,-1.1,1.1,4.6,4.85,'#a4abb0',.2,.2)
    P=[p for p in world()['park'] if near(p[0],p[1],20)]; scatter(m,[(p[0],p[1],1.7,p[2],1) for p in P],vmat('metal',.35,.6),'parked',[rgb('#cfd5d8')]*len(P))
