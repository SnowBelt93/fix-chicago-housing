"""Big jobs under construction, as last reported (checked Dec. 22, 2026): city tower crane permits (cranes.py) and Chicago YIMBY's site visits.
A crane stands only where one was reported up or has an open permit. 400 Lake Shore, 566 W. Van Buren, 370 N. Morgan and the Shedd lost theirs earlier in 2026."""
from skin import *
import random
from shapely.geometry import Polygon,Point,LineString,box
CON,CO2,NET,YL,DK,DIRT,RED=('#c4c0b6',.9),('#aeaaa0',.9),('#e07a2e',.8),('#f0b429',.5,.4),('#4a4e52',.8),('#b59f7f',.97),('#8d3f31',.7)
R_=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
FAT=1                                                                                          # cranes are drawn thicker when the whole city is in view, or they vanish
GONE=[(-529,-1393,12),(-355,-1893,20),(-2081,745,14),(-2054,790,12),(-327,347,6)]                                 # map outlines these drawings replace
def gone(P): return P.area>150 and any(abs(P.centroid.x-x)<r and abs(P.centroid.y-y)<r for x,y,r in GONE)
def crane(G,c,H,deg,R=58,load=.7,drop=30):
    """a hammerhead tower crane: mast to H meters, jib R meters long pointing to compass-free angle deg"""
    F=FAT; yl,dk,co=mat(*YL),mat(*DK),mat(*CO2); an=math.radians(deg); u=(math.cos(an),math.sin(an)); at=lambda r,z,w=0:(c[0]+u[0]*r-u[1]*w,c[1]+u[1]*r+u[0]*w,z)
    for a in(-1,1):
        for b in(-1,1): G.box(yl,(c[0]+a*1.05,c[1]+b*1.05),(1,0),.46*F**1.3,.46*F**1.3,0,H)
    for k in range(int(H/4)): z=k*4; [G.bar(yl,(c[0]+a*1.05,c[1]-1.05,z),(c[0]+a*1.05,c[1]+1.05,z+4),.2*F,4) for a in(-1,1)]; [G.bar(yl,(c[0]-1.05,c[1]+b*1.05,z),(c[0]+1.05,c[1]+b*1.05,z+4),.2*F,4) for b in(-1,1)]
    for w in(-.8,.8): G.bar(yl,at(-18,H,w),at(R,H,w),.45*F,4)
    G.bar(yl,at(0,H+2.2),at(R,H+1.4),.42*F,4); [G.bar(yl,at(r,H,-.8 if r//3%2 else .8),at(r+3,H+2,0),.2*F,4) for r in range(0,int(R)-1,3)]; G.box(co,at(-16,0)[:2],u,5,2.4,H-3.4,H); G.box(mat('#eef0ee',.5),at(1.5,0,1.8)[:2],u,2.4,1.7,H-2.4,H)
    G.bar(yl,at(0,H),at(0,H+9),.6*F,4); [G.bar(dk,at(0,H+9),at(r,H+1.6),.16*F,4) for r in(-15,R*.42,R*.8)]; G.bar(dk,at(R*load,H),at(R*load,H-drop),.16*F,4); G.box(mat(*NET),at(R*load,0)[:2],u,4,1.2,H-drop-1,H-drop); G.box(co,c,(1,0),7,7,.4,1.4)
def crawler(G,c,deg,L=46,tilt=66):
    """a crane on tracks with a lattice boom"""
    F=FAT; yl,dk=mat(*YL),mat(*DK); an=math.radians(deg); u=(math.cos(an),math.sin(an)); n=(-u[1],u[0]); t=math.radians(tilt)
    for s in(-1,1): G.box(dk,(c[0]+n[0]*2.7*s,c[1]+n[1]*2.7*s),u,8,1.1,.5,1.8)
    G.box(yl,(c[0]-u[0]*1.5,c[1]-u[1]*1.5),u,8,3.4,1.9,4.6); tip=lambda r,w,q=0:(c[0]+u[0]*(2+r*math.cos(t)-q*math.sin(t))+n[0]*w,c[1]+u[1]*(2+r*math.cos(t)-q*math.sin(t))+n[1]*w,2.5+r*math.sin(t)+q*math.cos(t))
    for w,q in((-.8,0),(.8,0),(0,1.5)): G.bar(yl,tip(0,w,q),tip(L,w*.4,q*.4),.24*F,4)
    for k in range(0,L-3,3): G.bar(yl,tip(k,-.8+k/L*.5),tip(k+3,.8-k/L*.5),.14*F,4)
    G.bar(dk,(c[0]-u[0]*5,c[1]-u[1]*5,8),tip(L,0),.12*F,4); G.bar(dk,(c[0]-u[0]*5,c[1]-u[1]*5,8),(c[0],c[1],4),.25*F,4); e=tip(L,0); G.bar(dk,e,(e[0],e[1],14),.12*F,4)
def yard(G,P,seed,n=22):
    """fence, stacks and trailers inside polygon P"""
    rn=random.Random(seed); x0,y0,x1,y1=P.bounds; k=0; X=list(P.exterior.coords)
    for a,b in zip(X,X[1:]):
        l=math.dist(a,b)
        if l>1: G.box(mat(*CO2),((a[0]+b[0])/2,(a[1]+b[1])/2),((b[0]-a[0])/l,(b[1]-a[1])/l),l,.2,.5,2.8)
    while k<n:
        p=(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0))
        if P.buffer(-4).contains(Point(p)): G.box(rn.choice([mat(*NET),mat(*CON),mat(*YL),mat('#3f6fa3',.6),mat(*CO2),mat('#eceae4',.7)]),p,(1,0) if rn.random()<.6 else (0,1),2.4+rn.random()*6,2+rn.random()*1.2,.6,1.8+rn.random()*1.8)
        k+=1
def frame(G,P,z0,n,f,glass,cores=(),skin_='sky',wall='#c9d3d6',gl='#6f9fb6',nets=0):
    """a concrete building of n floors, f meters each, over rectangle P: windows in on the lowest `glass` floors, bare above; nets on the top floors"""
    x0,x1,y0,y1=P; con,co2=mat(*CON),mat(*CO2); cx,cy,w,h=(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0
    if glass: G.tower(skin(skin_,wall=wall,glass=gl),[R_(*P)],z0,z0+f*glass,con,para=0)
    for k in range(glass,n+1):
        z=z0+f*k; G.box(con,(cx,cy),(1,0),w,h,z-.32,z+.02)
        if k<n:
            m,q=max(2,round(w/8.5)),max(2,round(h/8.5)); [G.box(co2,(x0+1+(w-2)*i/(m-1),y0+1+(h-2)*j/(q-1)),(1,0),.75,.75,z,z+f) for i in range(m) for j in range(q)]
            if k==glass: G.box(mat('#8fb7c8',.3,.6),(cx-w*.14,y0+.1),(1,0),w*.7,.2,z,z+f); G.box(mat('#8fb7c8',.3,.6),(x1-.1,cy-h*.1),(1,0),.2,h*.75,z,z+f)
        if n-nets<k<=n: [G.box(mat(*NET),(cx,y),(1,0),w,.15,z,z+1.2) for y in(y0,y1)]; [G.box(mat(*NET),(x,cy),(1,0),.15,h,z,z+1.2) for x in(x0,x1)]
    for x,y,a,b,up in cores: G.box(con,(x,y),(1,0),a,b,z0,z0+f*n+up)
def stadium(G):
    """the Fire's stadium at The 78 (1331 S. Wells): lower bowl nearly all poured in Nov. 2026, first steel, one tower crane on the east side and a crawler crane on the west"""
    O=Polygon([(-434.1,-1992.8),(-438.7,-1796.3),(-276.4,-1792.6),(-271.9,-1989.0)]); H=Polygon([(-399.5,-1837.8),(-397.3,-1950.2),(-386.7,-1959.3),(-324.1,-1958.1),(-313.7,-1945.8),(-315.8,-1838.7),(-326.2,-1827.9),(-390.2,-1829.1)]); con,co2,dirt,red=mat(*CON),mat(*CO2),mat(*DIRT),mat(*RED)
    site=O.buffer(34,join_style=2).intersection(box(-470,-2060,-238,-1760)); import life; site=site.difference(unary_union([LineString(l) for l in life.world()['tracks'] if abs(l[0][0]+300)<200]).buffer(5)).buffer(-3).buffer(3); site=max(getattr(site,'geoms',[site]),key=lambda g:g.area); G.flat(dirt,site,.62); yard(G,site,7,46); RR=lambda p:[list(p.exterior.coords)[:-1],*[list(i.coords)[:-1] for i in p.interiors]]
    G.flat(mat('#a58d6b',.97),H,.7); ne=box(-330,-1860,-250,-1770)                                    # the northeast corner is still open
    for k in range(20):
        p=H.buffer((k+1)*1.05).difference(H.buffer(k*1.05)).difference(ne if k>7 else Polygon())
        for q in getattr(p,'geoms',[p]):
            if q.geom_type=='Polygon' and q.area>1: G.prism(con if k%2 else co2,RR(q),.6,1.2+k*.47)
    c=O.buffer(-1).difference(H.buffer(21)).difference(ne)
    for q in getattr(c,'geoms',[c]): G.prism(con,RR(q),5.6,6.05)
    u=LineString([*O.buffer(-2,join_style=2).exterior.coords]); v=LineString([*H.buffer(23).exterior.coords])
    for s in range(0,int(u.length),9):
        p=u.interpolate(s); q=v.interpolate(v.project(p)); 
        if ne.contains(p): continue
        for a in(p,q): G.box(co2,(a.x,a.y),(1,0),.8,.8,.6,5.6)
        if(p.x<-428 and p.y<-1880)or(p.y<-1985 and p.x<-340):                                                    # steel so far: west side and part of the south end
            h=19; G.bar(red,(p.x,p.y,6),(p.x,p.y,h),.42,4); G.bar(red,(q.x,q.y,6),(q.x,q.y,12.5),.4,4); G.bar(red,(p.x,p.y,h),(q.x,q.y,12.5),.42,4); G.bar(red,(p.x,p.y,12.5),(q.x,q.y,12.5),.32,4); n=u.interpolate(s+9)
            if(n.x<-428 and n.y<-1880)or(n.y<-1985 and n.x<-340): [G.bar(red,(p.x,p.y,z),(n.x,n.y,z),.3,4) for z in(12.5,h)]
    crane(G,(-262,-1905),62,150,58,.75,34); crawler(G,(-455,-1880),-50,50,64)
def wells(G):
    """1010 S. Wells (Riverline): 22 stories, about to top out in early Oct. 2026 with four floors of glass on; drawn topped out with glass on the lower floors"""
    G.tower(skin('conc'),[R_(-562,-497,-1415,-1371)],0,13.5,mat('#a9b48b',.95)); z0=17
    for x in(-566,-554,-506,-493):
        for y in(-1405,-1380): G.box(mat(*CON),(x,y),(1,0),1.6,1.6,0,z0)
    frame(G,(-570,-488,-1409,-1376),z0,19,3.12,8,[(-540,-1392,13,9,6),(-512,-1392,9,8,4)],nets=3); T_=z0+3.12*19
    [G.box(mat(*DK),(-486.6,-1392+s*1.5),(1,0),.4,.4,0,T_-4) for s in(-1,1)]; G.box(mat(*YL),(-486.2,-1392),(1,0),2.4,2.8,24,28); crane(G,(-528,-1364),108,-48,58,.7,T_>0 and 18); yard(G,box(-576,-1368,-484,-1350),2)
def others(G):
    """566 W. Van Buren: 12 floors topped out, crane down in Sept. 2026, glass going up; 370 N. Morgan: 32 floors topped out in spring 2026, crane down in May; 410 N. Elizabeth: crane up in Oct. 2026, first floors"""
    con=mat(*CON); frame(G,(-1211,-1163,-578,-560),5,11,3.3,8,[(-1204,-569,8,8,5)]); frame(G,(-1211,-1192,-560,-524),5,11,3.3,8,[(-1201,-532,7,7,4)]); G.box(con,(-1187,-551),(1,0),48,54,0,5)
    G.tower(skin('brick'),[R_(-2115,-2042,722,800)],0,18,mat('#a9b48b',.95)); G.tower(skin('sky',wall='#d8d4ca',glass='#7d9fb0'),[R_(-2094,-2063,730,792)],18,104,con,mech=5)
    s=box(-2668,776,-2604,836); G.flat(mat(*DIRT),s,.62); yard(G,s,5,18); frame(G,(-2660,-2620,786,824),.6,4,3.6,0,[(-2640,805,10,9,7)],nets=2); crane(G,(-2614,818),92,205,58,.7,40)
def thompson(G):
    """the Thompson Center in its new clear glass skin (Google, 2025-26), with the sliced glass drum over the atrium"""
    import json
    r=next(t[0] for t in json.load(open('town.json')) if gone(Polygon(t[0][0])) and abs(Polygon(t[0][0]).centroid.x+327)<6); sk=skin('sky',wall='#dbe6ea',glass='#8fb9ca',bay=1.8,floor=4.2)
    G.tower(sk,r,0,74,mat('#c3c6c6',.9),para=1.2); c=(-318,338); n=28; gl=mat('#a9cbd8',.25,.6); P=[(c[0]+25*math.cos(2*math.pi*k/n),c[1]+25*math.sin(2*math.pi*k/n)) for k in range(n)]; z=lambda p:91+(p[0]-c[0]-(p[1]-c[1]))*-.16
    G.add(gl,[(x,y,74) for x,y in P]+[(x,y,z((x,y))) for x,y in P],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))]); w=mat('#eef2f2',.5)
    for k in range(n): a,b=P[k],P[(k+1)%n]; G.bar(w,(*a,z(a)),(*b,z(b)),.3,4); G.bar(w,(*a,74),(*a,z(a)),.18,4)
def all_():
    G=Sk(); [f(G) for f in(stadium,wells,others,thompson)]; G.make('works')
