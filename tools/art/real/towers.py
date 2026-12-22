"""Downtown landmarks on their mapped outlines, with published heights. Faces from photos. No lettering or signs."""
import os
from skin import *
from lake import Fr,pyr,inset,face_windows
import json,random
D=json.load(open('towers.json')); PO=lambda r:Polygon(r[0],r[1:]).buffer(0); big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
def cen(r): p=Polygon(r); return(p.centroid.x,p.centroid.y)
def pick(k,f): return [p for p in D[k]['p'] if f(Polygon(p[0][0]).area,p[1],p[2],Polygon(p[0][0]).bounds)]
def bnd(r): return Polygon(r).bounds
ROOF=lambda:mat('#94938e',.9)
def band(G,m,ring,z0,z1,o=.3):
    P=Polygon(ring).buffer(0); q=big(P.buffer(o,join_style=2)).difference(P.buffer(-.3,join_style=2)); [G.prism(m,RG(g),z0,z1+.03) for g in getattr(q,'geoms',[q]) if g.geom_type=='Polygon' and g.area>.2]
def edges(G,m,ring,z0,z1,step,w,d,o=0):
    """slim upright piers along a face"""
    r=ccw(ring)
    for a,b in zip(r,r[1:]+r[:1]):
        L=math.dist(a,b); n=int(L//step)
        if n<1: continue
        u=((b[0]-a[0])/L,(b[1]-a[1])/L); v=(u[1],-u[0]); [G.box(m,(a[0]+u[0]*q+v[0]*o,a[1]+u[1]*q+v[1]*o),u,w,d,z0,z1) for q in[(i)*L/n for i in range(n+1)]]
def arch(F,m,face,at,c,w,z0,z1,d=.3):
    r=w/2; f=lambda a,b,y,z:F.box(m,a,b,at-d,at+d,y,z) if face in'ns' else F.box(m,at-d,at+d,a,b,y,z); f(c-r,c+r,z0,z1-r); [f(c-r*math.sqrt(1-(k/5)**2),c+r*math.sqrt(1-(k/5)**2),z1-r+k*r/5,z1-r+(k+1)*r/5) for k in range(5)]
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def circ(c,r,n=32,ph=0): return [(c[0]+r*math.cos(2*math.pi*k/n+ph),c[1]+r*math.sin(2*math.pi*k/n+ph)) for k in range(n)]
def dome(G,m,c,r,z,h,n=24,k=6):
    for j in range(k): a0,a1=j/k*math.pi/2,(j+1)/k*math.pi/2; G.cyl(m,*c,z+h*math.sin(a0),z+h*math.sin(a1),r*math.cos(a0),max(.02,r*math.cos(a1)),n)
def vault(G,m,F,s0,s1,t0,t1,z,h,wall=None,n=10):
    """barrel roof running along s"""
    c,w=(t0+t1)/2,(t1-t0)/2; P=[(c-w*math.cos(math.pi*k/n),z+h*math.sin(math.pi*k/n)) for k in range(n+1)]; G.grid(m,[[F.q(s,t,y) for t,y in P] for s in(s0,s1)]); [G.add(wall or m,[F.q(s,t,y) for t,y in P],[tuple(range(n+1))]) for s in(s0,s1)]
# ------------------------------------------------------------------ the Loop
def willis(G):
    bk=skin('black',wall='#2a2927',glass='#3a4750',wx=.72,wz=.64); lv=mat('#1d1c1b',.6); wh=mat('#e9e9e6',.5); o=PO(D['willis']['o'])
    G.tower(skin('black',wall='#3a3936',glass='#5c7078'),RG(big(o.simplify(.6))),0,17,ROOF()); 
    for r,a,h,_,_ in D['willis']['p']:
        P=Polygon(r[0]).simplify(.5)
        if P.area<300 or h<50: continue
        R=RG(P); G.tower(bk,R,0,h,mat('#6d6c68',.9),para=1.2); [band(G,lv,R[0],z,z+9,.18) for z in(118,256,350) if z+9<h+1]; band(G,lv,R[0],h-10,h+1.2,.18)
    for x,y,t in((-672.2,-351.6,527),(-698.6,-351.8,520)): G.cyl(wh,x,y,442,462,3.0,2.4,14); G.cyl(wh,x,y,462,492,1.6,1.3,12); G.cyl(wh,x,y,492,t,.9,.35,8); G.cyl(mat('#b8443a',.6),x,y,t-6,t,.5,.35,8)
def s311(G):
    st=skin('pink',wall='#c0a695',glass='#5b6a72',wx=.5,wz=.62); gl=skin('silver',wall='#e3ebec',glass='#b9ced6',bay=1.6,floor=3.6); 
    for r,a,h,c,_ in D['s311']['p']:
        R=ccw(r[0]); g=c in('#BBC7C7',); G.tower(gl if g else st,[R],a,h,ROOF(),para=1.2 if len(R)<14 else .8)
        if g and Polygon(R).area>200: [G.cyl(mat('#eef4f5',.4),*cen(R),z,z+.8,Polygon(R).area**.5/1.77+.25,None,24) for z in(h-31,h-20,h-10,h-.6)]
    P=PO(D['s311']['o']).simplify(.6); G.tower(st,RG(big(P)),0,19,ROOF())
def bot(G):
    li=skin('lime',wall='#c8bfad',bay=3.4,wx=.42,wz=.74); lm=mat('#c8bfad',.85); cop=mat('#8c9a92',.6); q=D['bot']['p']; o=PO(D['bot']['o']); u=[p for p in q if Polygon(p[0][0]).area>5400 and p[2]>80][0]; t=[p for p in q if 700<Polygon(p[0][0]).area<800][0]; an=[p for p in q if 2000<Polygon(p[0][0]).area<2300][0]
    G.tower(skin('steel',wall='#b9b6ad'),[u_ for u_ in RG(big(o.difference(PO(u[0]).buffer(.3)).simplify(.6)))],0,27,ROOF())
    U=big(PO(u[0]).simplify(.5)); G.tower(li,RG(U),0,86,ROOF(),para=1.4); x0,y0,x1,y1=bnd(t[0][0]); F=Fr(G,(x0+x1)/2,(y0+y1)/2,.5); w,d=(x1-x0)/2,(y1-y0)/2
    G.tower(li,[[F.p(-13.5,d),F.p(13.5,d),F.p(13.5,d+31),F.p(-13.5,d+31)]],0,38,ROOF(),para=2.4); [F.box(mat('#4a565c',.3,.5),-9.6+i*4.8-1,-9.6+i*4.8+1,d+30.8,d+31.3,12,27) for i in range(5)]; F.box(lm,-3.4,3.4,d+30.9,d+31.7,30,40); c=F.p(0,d+31.8); G.bar(mat('#e8dfc4',.5,.3,.2),(*c,35),(c[0],c[1]+.35,35),2.5,20)
    for k,(z0,z1) in enumerate(((0,138),(138,149),(149,156))): s=1-k*.075; G.tower(li,[[F.p(a*w*s,b*d*(1-k*.05)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]],z0,z1,ROOF(),para=1.2); [F.box(lm,a*w*s-1.6*(a>0),a*w*s+1.6*(a<0),-d*.96,d*.96,z1,z1+3) for a in(-1,1)]
    R=[F.p(a*w*.83,b*d*.88) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; T=[F.p(a*4,b*2.2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; [G.quad(cop,(*R[i],157),(*R[(i+1)%4],157),(*T[(i+1)%4],173),(*T[i],173)) for i in range(4)]; G.prism(cop,T,172.6,174.5); al=mat('#d9dee0',.35,.5,0,.3); G.cyl(al,*F.p(0,0),174.5,181,1.5,.9,10); G.cyl(al,*F.p(0,0),181,184.4,.8,.5,8)
    A=PO(an[0]).simplify(.5); b=A.bounds; f=Fr(G,(b[0]+b[2])/2,(b[1]+b[3])/2,.5); G.tower(skin('silver',wall='#cfd2cf',glass='#8aa3ad'),RG(A.buffer(.4,join_style=2)),0,90,ROOF()); ww=(b[2]-b[0])/2-3; dd=(b[3]-b[1])/2-4; f.gable(mat('#8fb0ae',.2,.6),mat('#a7bcbb',.3),-ww,ww,-dd,dd,90,13,'s',.3,.3)
def cityhall(G):
    P=unary_union([Polygon(D['hall1']['o'][0]).buffer(1.2),Polygon(D['hall2']['o'][0]).buffer(1.2)]).buffer(-1.2); P=Polygon(big(P).exterior); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.4); w,d=(x1-x0)/2-.4,(y1-y0)/2-.4; st=mat('#bdb7a9',.85); s2=mat('#aea797',.85); H=64
    G.tower(skin('lime',wall='#bdb7a9',bay=5.1,floor=4.6,wx=.46,wz=.62),[[F.p(-w,-d),F.p(w,-d),F.p(w,d),F.p(-w,d)],[F.p(-9,-20),F.p(-9,20),F.p(9,20),F.p(9,-20)]],0,H,ROOF(),para=2)
    for z,z2,o in((15.5,17,.9),(53,55.5,1.0),(55.5,57,1.9),(62,64,.7)): G.prism(st,[[F.p(-w-o,-d-o),F.p(w+o,-d-o),F.p(w+o,d+o),F.p(-w-o,d+o)],[F.p(-w+.5,-d+.5),F.p(-w+.5,d-.5),F.p(w-.5,d-.5),F.p(w-.5,-d+.5)]],z,z2)
    for n,ax,L,ats in((17,'s',w,(-d-.7,d+.7)),(19,'t',d,(-w-.7,w+.7))):
        for at in ats:
            for i in range(n): c=-L+5.2+i*(2*L-10.4)/(n-1); p=F.p(c,at) if ax=='s' else F.p(at,c); G.cyl(st,*p,17,51.4,1.35,1.12,10); G.box(st,p,F.u,3.1,3.1,51.4,53); G.box(st,p,F.u,3.0,3.0,17,17.8)
    G.box(mat('#8fae6b',.95),F.p(-w/2-2,0),F.u,w-9,2*d-14,H+.1,H+.7); [G.box(mat('#c9c6bd',.8),F.p(-w/2-2+a,b),F.u,9,7,H+.7,H+4.5) for a,b in((0,-18),(3,16),(-4,38))]; G.box(mat('#c9c6bd',.8),F.p(w/2,0),F.u,14,30,H,H+6)
def chase(G):
    F=Fr(G,-195.5,-47.4,.6); sk=skin('gray',wall='#b9b4aa',glass='#5a6a73',bay=2.9,floor=4.3,wx=.7,wz=.52); m=mat('#c0bbb0',.75); H=259; hd=lambda z:15.4+15.2*max(0,1-z/H)**2.3; Z=[H*i/22 for i in range(23)]
    G.loft(sk,[(z,[F.p(-43.4,-hd(z)),F.p(43.4,-hd(z)),F.p(43.4,hd(z)),F.p(-43.4,hd(z))]) for z in Z]); G.prism(ROOF(),[F.p(-43.4,-15.4),F.p(43.4,-15.4),F.p(43.4,15.4),F.p(-43.4,15.4)],H-.4,H)
    for i in range(10):
        s=-43.4+i*86.8/9
        for g in(-1,1): G.grid(m,[[F.q(s+a,g*(hd(z)+b),z) for a,b in((-1,-.2),(-1,1.1),(1,1.1),(1,-.2))] for z in Z])
    for g in(-1,1): G.grid(m,[[F.q(s,g*(hd(z)+1.15),z) for s in(-44.4,44.4)] for z in(H-6,H+1.5)]); [F.box(mat('#4b5257',.5),-43,43,*sorted((g*(hd(z)-.4),g*(hd(z)+.25))),z,z+8) for z in(96,178)]
    [F.box(m,*sorted((g*43.2,g*49)),t-5.5,t+5.5,0,H+3) for g in(-1,1) for t in(-9,9)]; F.box(m,-43.4,43.4,-15.6,-14.8,H,H+1.5); F.box(m,-43.4,43.4,14.8,15.6,H,H+1.5); F.box(mat('#a9a69d',.8),-30,30,-7,7,H,H+5)
def library(G):
    P=Polygon(D['library']['o'][0]); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,-.45); w,d=(x1-x0)/2-.8,(y1-y0)/2-.6; br=mat('#8d4a3b',.9); gr=mat('#a79a8f',.85); gn=mat('#5f8f7d',.5); gg=mat('#4f6e68',.2,.6); R=lambda o:[F.p(-w-o,-d-o),F.p(w+o,-d-o),F.p(w+o,d+o),F.p(-w-o,d+o)]
    G.prism(gr,R(.5),0,9); G.prism(br,R(0),9,35,ROOF()); G.prism(gr,R(.7),35,36.4); G.prism(br,R(-.6),36.4,40,ROOF()); G.prism(gr,R(.3),40,41)
    for f,at,L,n in(('e',w,d,5),('w',-w,d,5),('n',d,w,3),('s',-d,w,3)):
        for i in range(n): c=(i-(n-1)/2)*15.2; arch(F,mat('#3f4c50',.25,.6),f,at,c,7.6,10.5,33,.35); arch(F,gg,f,at,c,5.2,1,7.6,.75); [(F.box(gn,c+k*1.9-.12,c+k*1.9+.12,at-.5,at+.5,10.5,30) if f in'ns' else F.box(gn,at-.5,at+.5,c+k*1.9-.12,c+k*1.9+.12,10.5,30)) for k in(-1,0,1)]
    G.prism(gg,R(-6),41,46,gn); F.gable(gn,gg,-w+5,w-5,-17,17,46,9,'s',.8,.8); F.gable(gn,gg,-14,14,-d+5,d-5,46,8,'t',.8,.8)
    for a in(-1,1):
        for b in(-1,1): p=F.p(a*(w-2),b*(d-2)); G.cyl(gn,*p,41,47,1.8,1.3,8); G.bar(gn,(*p,46),(p[0]+a*2.2,p[1]+b*2.2,50),1.1); G.cyl(gn,*p,47,50.5,1.5,.5,8)
    [G.cyl(gn,*F.p(a*(w-4),0),54,59,1.9,.6,8) for a in(-1,1)]
def theatre(G):
    F=Fr(G,5.1,357.3,.4); te=mat('#d9d4c4',.7); te2=mat('#c5bea9',.75); red=mat('#c23a2e',.5); gold=mat('#e2b54a',.45,.4,.15); P=PO(D['theatre']['o']); G.tower(skin('brick3',wx=.2,wz=.3),RG(big(P.intersection(BX(24,340,80,405)).simplify(.5))),0,31,ROOF()); F.box(te2,1,21,-9,9,0,27,ROOF()); F.box(te,-.4,1.4,-9.3,9.3,0,28.2); F.box(te2,-.8,1.8,-9.7,9.7,26,27.4); arch(F,te2,'w',-.5,0,13.4,6.5,23.6,.3); arch(F,mat('#55646b',.3,.6),'w',-.8,0,11.2,7.5,22.4,.3); [F.box(te,-1.3,-.6,k*2.6-.18,k*2.6+.18,7.5,21) for k in(-1.5,-.5,.5,1.5)]; F.box(te,-1.3,-.6,-5,5,14,14.5)
    F.box(gold,-6.4,-.4,-8.4,8.4,4.2,4.7); F.box(red,-6.2,-.4,-8.2,8.2,4.7,7.2); F.box(mat('#f3ecd6',.5,.3,.3),-6.5,-6.1,-7.4,7.4,5.0,6.8); F.box(gold,-6.0,-.6,-8,8,7.2,7.9); F.box(red,-4.4,-.6,8.6,10.0,9,30.5); F.box(gold,-4.7,-.3,8.4,10.2,30.5,31.3); F.box(gold,-4.7,-.3,8.4,10.2,8.4,9); [G.cyl(mat('#fbf3dd',.5,.3,.6),*F.p(-2.5,8.5),z,z+1.5,.8,None,8) for z in range(11,30,3)]
def cultural(G):
    P=Polygon(D['cultural']['o'][0]); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.4); w,d=(x1-x0)/2-1.2,(y1-y0)/2-2.4; li,l2=mat('#c9c0ad',.85),mat('#b8ae99',.85); dk=mat('#46535b',.35,.5); R=lambda o:[F.p(-w-o,-d-o),F.p(w+o,-d-o),F.p(w+o,d+o),F.p(-w-o,d+o)]
    G.prism(li,R(0),0,29,ROOF()); [G.prism(l2,R(o),a,b) for a,b,o in((0,1.6,.6),(6.2,7,.5),(16,17.4,.7),(25.6,27.2,.6),(27.2,28.4,1.4),(28.4,30.6,.3))]; G.prism(ROOF(),R(-.8),30.4,30.7)
    for f,at,L,n in(('e',w,d,17),('w',-w,d,17),('n',d,w,7),('s',-d,w,7)):
        for i in range(n):
            c=-L+3+(i+.5)*(2*L-6)/n; arch(F,dk,f,at,c,3.3,7.6,15.2,.35); (F.wins if 0 else lambda *a:None)(); b=(lambda m,a0,a1,z0,z1,q:F.box(m,c+a0,c+a1,at-q,at+q,z0,z1) if f in'ns' else F.box(m,at-q,at+q,c+a0,c+a1,z0,z1)); b(dk,-1.5,1.5,18.2,24.8,.35); b(dk,-.9,.9,2.4,5,.7); [b(li,s*2.35-.42,s*2.35+.42,17.4,25.6,.95) for s in(-1,1)]
    F.box(mat('#9fb4b5',.3,.5),-8,8,-34,-14,30.7,33.5); F.box(mat('#9fb4b5',.3,.5),-8,8,16,36,30.7,33.5); dome(G,mat('#8fa9a5',.4,.5),F.p(0,-24),6.4,33.4,4.6)
def carbide(G):
    p=D['carbide']['p']; t=[a for a in p if a[2]>100][0]; b=[a for a in p if a[2]<=100][0]; dg=skin('dark',wall='#2f3f39',glass='#4b5a5c',bay=2.6,floor=3.6,wx=.46,wz=.62); gd=mat('#c9a046',.4,.5,.12,.5); dk=mat('#2f3f39',.6); c=cen(t[0][0]); x0,y0,x1,y1=bnd(t[0][0]); bk=skin('black',wall='#1e2022',glass='#4b5558',bay=3)
    G.tower(bk,b[0],0,48,ROOF()); G.tower(dg,t[0],0,106,ROOF()); band(G,gd,t[0][0],17,17.7,.15); band(G,gd,t[0][0],104.6,106.4,.2); F=Fr(G,c[0],c[1],.5); w,d=(x1-x0)/2,(y1-y0)/2
    G.tower(dg,[[F.p(-w*.62,-d*.8),F.p(w*.62,-d*.8),F.p(w*.62,d*.8),F.p(-w*.62,d*.8)]],106,128,ROOF()); [G.box(gd,F.p(a*w*.62,s*d*.8),F.u,1.3,1.3,106,131) for a in(-1,-.33,.33,1) for s in(-1,1)]; [G.box(gd,F.p(a*w*.98,s*d*.96),F.u,1.6,1.6,96,109) for a in(-1,1) for s in(-1,1)]
    F.box(dk,-7,7,-6.4,6.4,128,138); [G.box(gd,F.p(a*7,s*6.4),F.u,1.4,1.4,128,141) for a in(-1,0,1) for s in(-1,1)]; F.box(gd,-7.4,7.4,-6.8,6.8,137.2,138.6); F.box(gd,-4.2,4.2,-3.8,3.8,138.6,146); F.box(dk,-4.4,4.4,-1.6,1.6,139.5,144.5); G.cyl(gd,*F.p(0,0),146,150,2.6,1.6,8); G.cyl(gd,*F.p(0,0),150,154,.7,.2,6)
def crain(G):
    wh=mat('#ecedeb',.55); sk=skin('white',wall='#e6e7e6',glass='#5d7480',bay=30,floor=4.1,wx=1.0,wz=.5); gl=mat('#8fb2c4',.12,.8); s2=1/math.sqrt(2); dv=lambda p:(p[0]*s2-p[1]*s2); al=[p for q in D['crain']['p'] for p in q[0][0]]; lo=min(map(dv,al)); hi=max(map(dv,al))
    for r,a,h,c,sh in D['crain']['p']:
        P=big(PO(r).simplify(.4)); R=ccw(P.exterior.coords[:-1]) if P.exterior.coords[0]==P.exterior.coords[-1] else ccw(P.exterior.coords)
        if sh!='skillion': G.tower(sk,[R],0,h,ROOF()); continue
        zt=lambda p:h-73*max(0,(dv(p)-lo-9))/(hi-lo-9)
        for p,q in zip(R,R[1:]+R[:1]): G.wall(sk,p,q,0,h,zt(q),zt(p),fl=round(h/4.1))
        t=EC.triangulate_float64(np.array(R,dtype=np.float64),np.array([len(R)],dtype=np.uint32)).reshape(-1,3); G.add(gl,[(*p,zt(p)) for p in R],[tuple(map(int,x)) for x in t.tolist()])
        for p,q in zip(R,R[1:]+R[:1]): G.bar(wh,(*p,zt(p)+.2),(*q,zt(q)+.2),.75)
        for k in range(1,15):                                                                    # stripes across the diamond
            v=lo+9+(hi-lo-9)*k/15; m0=sum(p[0]+p[1] for p in R)/len(R)*s2; l=LineString([(v*s2+(m0-90)*s2,-v*s2+(m0-90)*s2),(v*s2+(m0+90)*s2,-v*s2+(m0+90)*s2)]).intersection(P)
            for g in getattr(l,'geoms',[l]):
                if g.geom_type=='LineString' and g.length>1: a_,b_=g.coords[0],g.coords[-1]; G.bar(wh,(*a_,zt(a_)+.12),(*b_,zt(b_)+.12),.42)
def cna(G):
    red=skin('dark',wall='#b23a30',glass='#4a3537',bay=3.4,floor=4.0,wx=.7,wz=.6,metal=0); rm=mat('#b23a30',.6)
    for r,a,h,c,_ in D['cna']['p']:
        P=big(PO(r).simplify(.5)); A=P.area
        if A>2700: G.tower(red,RG(P),5.5,183,mat('#d9d6cc',.9),para=1.4,cap=rm); edges(G,rm,P.exterior.coords[:-1],0,183,10.3,1.2,.9,.2); G.prism(rm,RG(P.buffer(-9,join_style=2)),183,188,mat('#cfccc2',.9))
        elif A>2000: G.tower(skin('silver',wall='#6b3a35',glass='#7d949c'),RG(P),0,5.5,ROOF(),top=False)
        elif A>400: G.tower(red,RG(P),0,20,ROOF(),cap=rm)
        else: G.tower(red,RG(P),0,6,ROOF(),cap=rm)
def aon(G):
    P=big(PO(D['aon']['o']).simplify(.4)); w=mat('#e6e4dd',.6); sk=skin('white',wall='#e4e2db',glass='#747d82',bay=3.05,floor=3.9,wx=.44,wz=.9); G.tower(sk,RG(P),0,340,mat('#b9b7b0',.9),para=2.4,cap=w); [band(G,mat('#8e9194',.6),P.exterior.coords[:-1],z,z+7,-.05) for z in()]; band(G,mat('#a7a9a8',.6),P.exterior.coords[:-1],322,330,.08); i=D['aon']['p'][0]; G.prism(mat('#c8c6be',.8),i[0],340,346,ROOF()); band(G,w,P.exterior.coords[:-1],0,3,.5)
def pru(G):
    sk=skin('gray',wall='#a3a5a5',glass='#5c7583',bay=2.6,floor=3.9,wx=.62,wz=.62); gl=skin('blue',wall='#a9b7bf',glass='#6f94a6'); m=mat('#b2b4b3',.6); li=mat('#f4f1e2',.5,.3,.25); x0,y0,x1,y1=bnd(D['pru2']['o'][0]); F=Fr(G,(x0+x1)/2,(y0+y1)/2,.6); w,d=(x1-x0)/2-.6,(y1-y0)/2-.6
    def oct_(a,b,c): return [F.p(s,t) for s,t in((-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c))]
    G.tower(sk,[oct_(w,d,4)],0,196,ROOF()); G.tower(sk,[oct_(w-2.4,d-5,4)],196,220,ROOF()); G.tower(sk,[oct_(w-5,d-10,4.5)],220,240,ROOF()); G.tower(sk,[oct_(w-8,d-15,4)],240,252,ROOF())
    for g in(-1,1):                                                                              # stacked chevrons on the north and south faces
        G.wall(gl,F.p(6*g,g*(d+.15))[:2],F.p(-6*g,g*(d+.15))[:2],8,196)
        for z,t,a in((196,d,w-1),(220,d-5,w-3.4),(240,d-10,w-6),(252,d-15,w-9)): [G.bar(li,F.q(s*a*.8,g*(t+.3),z-2),F.q(0,g*(t+.3),z+10),.5) for s in(-1,1)]; T=[F.q(-a*.8,g*t,z-2),F.q(a*.8,g*t,z-2),F.q(0,g*t,z+10)]; B=[F.q(-a*.8,g*(t-5),z-2),F.q(a*.8,g*(t-5),z-2),F.q(0,g*(t-5),z+10)]; G.add(m,T,[(0,1,2)]); G.quad(m,T[0],T[2],B[2],B[0]); G.quad(m,T[2],T[1],B[1],B[2]); G.add(m,B,[(0,1,2)])
    q=[F.p(0,-15),F.p(13,0),F.p(0,15),F.p(-13,0)]; G.prism(m,q,252,258); pyr(G,mat('#8d9ba1',.35,.5,0,.2),q,258,F.p(0,0),283); [G.bar(li,(*p,258.3),(*F.p(0,0),283),.35) for p in q]; G.cyl(mat('#d7dadb',.4),*F.p(0,0),280,303,.7,.15,8)
    k=skin('lime',wall='#c4beb0',glass='#6a7478',bay=2.7,floor=3.6,wx=.5,wz=.7)
    for r,a,h,c,_ in D['pru1']['p']: G.tower(k,RG(big(PO(r).simplify(.4))),0,h,ROOF(),mech=10 if h>100 else 0)
    t=[p for p in D['pru1']['p'] if p[2]>100][0]; c=cen(t[0][0]); wh=mat('#dcdcd8',.5); G.cyl(wh,*c,183,222,2.0,1.5,8); G.cyl(wh,*c,222,278,.9,.3,8); [G.bar(wh,(c[0]+5*math.cos(a),c[1]+5*math.sin(a),193),(*c,214),.35) for a in(.8,2.9,5)]
def aqua(G):
    p=[q for q in D['aqua']['p'] if q[2]>200][0]; P=Polygon(p[0][0]); R=ccw(P.exterior.coords[:-1]); H=258; F=81; body=big(P.buffer(-2.0).simplify(.3)); G.tower(skin('sky',wall='#8fb0c2',glass='#5d90ad',bay=2.0,floor=H/F),RG(body),0,H,mat('#8aa06a',.95)); wh=mat('#eceeea',.6); e=big(P.buffer(-1.4)).exterior; N=84; T=e.length; s=1 if e.is_ccw else -1; pts=[]
    for i in range(N): a,b=e.interpolate(i*T/N),e.interpolate(((i+.4)*T/N)%T); L=math.dist((a.x,a.y),(b.x,b.y)); pts.append((a.x,a.y,(b.y-a.y)/L*s,-(b.x-a.x)/L*s))
    for k in range(3,F):
        z=k*H/F; off=lambda i:(lambda u:max(.15,1.35+1.5*math.sin(u*3+k*.10)+1.15*math.sin(u*5-k*.145+1.3)+.8*math.sin(u*2+k*.06+4)))(2*math.pi*i/N); G.prism(wh,[(x+nx*off(i),y+ny*off(i)) for i,(x,y,nx,ny) in enumerate(pts)],z-.42,z)
    b=[q for q in D['aqua']['p'] if Polygon(q[0][0]).area>5000][0]; G.prism(mat('#bdb9af',.85),RG(big(PO(b[0]).difference(P.buffer(2)))),0,9.2,mat('#9db878',.95)); G.box(mat('#6fb4cf',.1,.8),(636,455),(1,.02),24,9,9.2,9.5)
    sk=skin('brick3'); [G.tower(sk,q[0],0,11,ROOF()) for q in D['aqua']['p'] if Polygon(q[0][0]).area<200]
def regis(G):
    q=sorted(D['regis']['p'],key=lambda p:-p[2]); H=[363,262,184,62]; cs=[('#5fa3bd','#2f7fa3'),('#77b4c8','#3f8fb0'),('#4f93b0','#256f95')]; step=43.5
    for i,(p,h) in enumerate(zip(q,H)):
        P=big(Polygon(p[0][0]).simplify(1.2)); c=(P.centroid.x,P.centroid.y); n=max(1,round(h/step)); zs=[h*k/n for k in range(n+1)]; up=i%2
        ring=[tuple(v) for v in P.minimum_rotated_rectangle.exterior.coords[:-1]]; ring=ccw(ring)
        for k in range(n):
            a,b=((.90,1.03) if (k+up)%2 else(1.03,.90)); g=cs[k%3]; G.loft(skin('blue',wall=g[0],glass=g[1],bay=1.8,floor=3.5,wx=.88,wz=.84),[(zs[k],inset(ring,c,a)),(zs[k+1],inset(ring,c,b))])
        f=(1.03 if ((n-1+up)%2) else .90); r=inset(ring,c,f); G.prism(mat('#7f8d94',.8),r,h-.3,h+.1); G.prism(mat('#4c88a3',.3,.6),[r,inset(r,c,.95)],h,h+2.2) if i else None
        if i==0: G.prism(mat('#1f2f38',.5),inset(ring,c,.985),293,300); G.prism(mat('#3c7f9e',.25,.6),inset(r,c,.9),h,h+3)
    G.tower(skin('silver'),RG(big(PO(D['regis']['o']).simplify(.8))),0,12,mat('#9db878',.95))
def w333(G):
    P=big(PO(D['w333']['o']).simplify(.25)); G.tower(skin('green',wall='#8fbab0',glass='#4f9088',bay=1.8,floor=4.0,wx=.92,wz=.86),RG(P),21,146,ROOF(),para=2.2,mech=5); s=[(k*2.1) for k in range(10)]; a,b=mat('#8b8f8d',.7),mat('#5f7d74',.5); [G.prism(a if i%2 else b,RG(big(P.buffer(.5 if i%2 else .2))),z,z+2.1) for i,z in enumerate(s)]
def mart(G):
    sk=skin('lime',wall='#d3c8b2',bay=3.6,floor=4.0,wx=.46,wz=.66); m=mat('#d3c8b2',.85); cp=mat('#8a9c8f',.7); P=big(PO(D['mart']['o']).simplify(.5)); G.tower(sk,RG(P),0,72,ROOF(),para=1.6); band(G,m,P.exterior.coords[:-1],12,13.4,.5); band(G,m,P.exterior.coords[:-1],66,67,.4); I=big(P.buffer(-14,join_style=2)); G.prism(mat('#b9b0a0',.9),RG(I),72,75,ROOF())
    rn=random.Random(4); x0,y0,x1,y1=I.bounds; [G.box(mat('#c5c1b6',.85),p,(1,.012),6+rn.random()*9,5+rn.random()*7,75,78+rn.random()*4) for p in[(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0)) for _ in range(26)] if I.buffer(-8).contains(Point(p))]
    for r,a,h,c,s in D['mart']['p']:
        if h<50: continue
        R=ccw(Polygon(r[0]).simplify(.4).exterior.coords[:-1]); c_=cen(R); A=Polygon(R).area; hh=h-(11 if A>900 else 4); G.tower(sk,[R],0,hh,ROOF()); q=inset(R,c_,.93)
        if A>900: G.tower(sk,[q],hh,hh+5,ROOF()); q=inset(R,c_,.8); pyr(G,cp,ccw(Polygon(q).minimum_rotated_rectangle.exterior.coords[:-1]),hh+5,c_,h+4)
        else: pyr(G,cp,ccw(Polygon(q).convex_hull.exterior.coords[:-1]),hh,c_,h+1)
def marina(G):
    co=mat('#cfc4a8',.85); c2=mat('#b9ae93',.85); dk=skin('bronze',wall='#6b6254',glass='#4a4d4d',bay=2.2,floor=2.75); dm=mat('#5b5346',.9)
    for k in('marina1','marina2'):
        pt=[p for p in D[k]['p'] if len(p[0][0])>100]; ps=pt[0][0][0] if pt else [(x+ (cen(D['marina2']['o'][0])[0]-cen(D['marina1']['o'][0])[0]),y+(cen(D['marina2']['o'][0])[1]-cen(D['marina1']['o'][0])[1])) for x,y in [p for p in D['marina1']['p'] if len(p[0][0])>100][0][0][0]]; c=cen(ps); R=ccw(ps)
        G.cyl(dm,*c,0,56,11.5,None,28); G.cyl(co,*c,0,1,19,None,40)
        for i in range(19): z=4+i*2.62; G.cyl(co,*c,z,z+.42,17.8,None,40); G.cyl(co,*c,z+.42,z+1.15,17.9,None,40) if 0 else [G.bar(co,(c[0]+17.7*math.cos(a),c[1]+17.7*math.sin(a),z+1.0),(c[0]+17.7*math.cos(a+math.pi/20),c[1]+17.7*math.sin(a+math.pi/20),z+1.0),.32,4) for a in[j*math.pi/20 for j in range(40)]]
        for j in range(16): a=j*math.pi/8; G.bar(co,(c[0]+17.2*math.cos(a),c[1]+17.2*math.sin(a),0),(c[0]+17.2*math.cos(a),c[1]+17.2*math.sin(a),62),.5)
        G.tower(dk,[circ(c,13.6,32)],56,168,ROOF()); fl=40
        for i in range(fl+1): z=61.5+i*2.65; G.prism(co,R,z,z+.34); i<fl and [G.quad(c2,(*a,z+.34),(*b,z+.34),(*b,z+1.2),(*a,z+1.2)) for a,b in zip(R,R[1:]+R[:1])]
        G.prism(co,inset(R,c,.9),167.5,169); G.cyl(c2,*c,169,179,5.2,None,20); G.cyl(co,*c,178.6,179.6,5.6,None,20)
def wrigley(G):
    te=skin('terra',wall='#ebe7db',glass='#76838a',bay=2.9,floor=3.7,wx=.5,wz=.6); w=mat('#efebe0',.65); w2=mat('#dcd6c6',.7); gd=mat('#f3dfa6',.5,.3,.2); T=[p for p in D['wrigley']['p'] if Polygon(p[0][0]).area<200][0]; 
    for p in D['wrigley']['p']:
        if p is T: continue
        P=big(PO(p[0]).simplify(.4)); h=69 if p[2]<80 else 82; G.tower(te,RG(P),0,h,ROOF(),para=2.2,cap=w); [band(G,w,P.exterior.coords[:-1],z,z+1.2,.5) for z in(11,h-9,h-.4)]; h>80 and G.tower(te,RG(big(P.buffer(-6,join_style=2))),h,89.6,ROOF())
    R=ccw(Polygon(T[0][0]).minimum_rotated_rectangle.exterior.coords[:-1]); c=cen(R); s=lambda k:inset(R,c,k); G.tower(te,[s(1.12)],60,94,ROOF(),para=1.6,cap=w); G.prism(w,s(1.0),94,107); [G.box(w2,p,(1,0),1.8,1.8,92,98.5) for p in s(1.1)]
    for a,b in zip(s(1.0),s(1.0)[1:]+s(1.0)[:1]): L=math.dist(a,b); u=((b[0]-a[0])/L,(b[1]-a[1])/L); v=(u[1],-u[0]); m=((a[0]+b[0])/2,(a[1]+b[1])/2); G.bar(mat('#fbf8ee',.4,.3,.3),(m[0],m[1],100.6),(m[0]+v[0]*.35,m[1]+v[1]*.35,100.6),3.7,24); dk=mat('#33383b',.5); [G.bar(dk,(m[0]+v[0]*.45,m[1]+v[1]*.45,100.6),(m[0]+v[0]*.45+u[0]*x,m[1]+v[1]*.45+u[1]*x,100.6+y),.17,4) for x,y in((1.5,1.2),(-.6,2.7))]
    G.prism(w,s(1.08),107,108.4); G.prism(w2,s(.72),108.4,117); [G.cyl(w,*p,108.4,116,.75,.6,8) for p in s(.92)]; [G.cyl(w,(a[0]+b[0])/2,(a[1]+b[1])/2,108.4,116,.6,.5,8) for a,b in zip(s(.92),s(.92)[1:]+s(.92)[:1])]; G.prism(w,s(.98),116,117.6); G.cyl(gd,*c,117.6,125,2.9,2.6,12); [G.cyl(w,c[0]+3.5*math.cos(a),c[1]+3.5*math.sin(a),117.6,124.4,.4,.35,6) for a in[k*math.pi/4 for k in range(8)]]; G.cyl(w,*c,124.4,125.6,4.1,None,12); G.cyl(w2,*c,125.6,131,3.0,.7,12); G.cyl(w,*c,131,138,.4,.1,6)
    G.box(w,(247,845.5),(0,1),9,4.5,44,49)
def tribune(G):
    li=skin('lime',wall='#cbc1ac',glass='#5d676b',bay=2.5,floor=3.6,wx=.44,wz=.78); m=mat('#cbc1ac',.85); t=D['tribune']['p'][0]; P=big(Polygon(t[0][0]).simplify(.4)); O=big(PO(D['tribune']['o']).simplify(.5)); G.tower(li,RG(O),0,24,ROOF(),para=1.4); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.6); w,d=(x1-x0)/2,(y1-y0)/2; G.tower(li,[[F.p(w-1,-d+2),F.p(w+22,-d+2),F.p(w+22,d-4),F.p(w-1,d-4)]],0,64,ROOF())
    G.tower(li,RG(P),0,104,ROOF(),para=2.6); edges(G,m,P.exterior.coords[:-1],0,107,5,1.1,1.1,.3); c=F.p(0,0); r1=[(c[0]+10.5*math.cos(math.radians(22.5+45*k)),c[1]+10.5*math.sin(math.radians(22.5+45*k))) for k in range(8)]; G.tower(li,[r1],104,130,ROOF(),para=1.6); G.prism(m,inset(r1,c,.72),130,136); G.prism(m,inset(r1,c,1.06),126.5,128)
    for k in range(8):
        a=math.radians(22.5+45*k); u=(math.cos(a),math.sin(a)); q=(c[0]+u[0]*14.2,c[1]+u[1]*14.2); G.box(m,q,u,2.4,1.5,100,121); G.cyl(m,*q,121,127,1.1,.12,4); G.bar(m,(*q,119),(c[0]+u[0]*10.4,c[1]+u[1]*10.4,126),.5,4); G.bar(m,(*q,112),(c[0]+u[0]*10.4,c[1]+u[1]*10.4,119),.42,4); q=(c[0]+u[0]*10.6,c[1]+u[1]*10.6); G.box(m,q,u,1.3,1.3,104,133); G.cyl(m,*q,133,138,.8,.1,4)
    G.cyl(m,*c,136,141,1.8,1.2,8); G.cyl(mat('#dddddd',.5),*c,141,149,.16,.1,5)
def watertower(G):
    y,y2=mat('#d8cba4',.9),mat('#c6b88f',.9); cp=mat('#7fa08f',.6); dk=mat('#4e4a3f',.8); x0,y0,x1,y1=bnd(D['watertower']['o'][0]); c=((x0+x1)/2,(y0+y1)/2); F=Fr(G,*c,1)
    def tier(h,z0,z1,tw):
        F.box(y,-h,h,-h,h,z0,z1); F.box(y2,-h-.3,h+.3,-h-.3,h+.3,z1-.6,z1+.3); [G.box(y,F.p(-h+.6+i*(2*h-1.2)/5,s*h),F.u,.8,.5,z1+.3,z1+1.1) for i in range(6) for s in(-1,1)]; [G.box(y,F.p(s*h,-h+.6+i*(2*h-1.2)/5),F.u,.5,.8,z1+.3,z1+1.1) for i in range(6) for s in(-1,1)]
        [(G.cyl(y,*F.p(a*h,b*h),z0,z1+tw,1.05,None,8),G.cyl(y2,*F.p(a*h,b*h),z1+tw-.5,z1+tw+.4,1.35,None,8),G.cyl(y,*F.p(a*h,b*h),z1+tw+.4,z1+tw+2.2,.9,.1,8)) for a in(-1,1) for b in(-1,1)]; [arch(F,dk,f,s*h,q,1.1,z0+1.4,z0+4.6,.12) for f,s in(('n',1),('s',-1),('e',1),('w',-1)) for q in(-h*.5,0,h*.5)]
    tier(6.4,0,8.6,1.6); tier(4.7,8.6,15.6,1.6); tier(3.6,15.6,20.4,1.2); G.cyl(y,*c,20,41,2.75,2.15,8); [G.cyl(y2,*c,z,z+.5,2.75,None,8) for z in(26.5,33)]; G.cyl(y2,*c,41,42,2.9,3.1,8); G.cyl(y,*c,42,45.4,2.5,None,8); G.cyl(y2,*c,45.4,46.1,3.1,None,8); dome(G,cp,c,2.7,46.1,3.6,12,5); G.cyl(cp,*c,49.5,52.5,.35,.05,6)
    P=big(PO(D['pump']['o']).simplify(.4)); G.prism(y,RG(P),0,8.5,ROOF()); G.prism(y2,[*RG(big(P.buffer(.3,join_style=2)))],7.8,8.7,ROOF()); face_windows(G,dk,P,1.3,3.6,1.8,5.6); q=ccw(P.simplify(3).exterior.coords[:-1]); [(G.cyl(y,*p,0,10.4,1.0,None,8),G.cyl(y2,*p,10.4,11,1.25,None,8)) for p in q]; b=P.bounds; G.box(mat('#8a8d8b',.8),((b[0]+b[2])/2,(b[1]+b[3])/2),(0,1),(b[3]-b[1])*.5,(b[2]-b[0])*.4,8.7,12)
def hancock(G):
    x,y=json.load(open('city.json'))['hancock']; F=Fr(G,x,y,.8); H=344; bk=skin('black',wall='#2b2a29',glass='#454d53',bay=2.4,floor=3.44,wx=.66,wz=.6); br=mat('#3f4042',.5,.5,0,.3); hw=lambda z:40.4-15.9*z/H; hd=lambda z:25.1-9.9*z/H; cr=lambda z:[F.p(-hw(z),-hd(z)),F.p(hw(z),-hd(z)),F.p(hw(z),hd(z)),F.p(-hw(z),hd(z))]
    G.loft(bk,[(z,cr(z)) for z in(0,86,172,258,H)]); G.prism(mat('#4a4a49',.9),cr(H),H-.4,H+.2); G.prism(mat('#1c1c1c',.6),[inset(cr(H),F.p(0,0),1.012),inset(cr(H),F.p(0,0),.95)],H-9,H+2.4)
    Z=[8,69,130,189,246,300,H]                                                                   # five full X's and a half one at the top
    for i,(a,b) in enumerate(zip(Z,Z[1:])):
        for f in range(4):
            P0,P1=cr(a),cr(b); A,B_=P0[f],P0[(f+1)%4]; C_,D_=P1[f],P1[(f+1)%4]; o=((A[0]+B_[0])/2-x,(A[1]+B_[1])/2-y); L=math.hypot(*o); e=lambda p,z:(p[0]+o[0]/L*.35,p[1]+o[1]/L*.35,z); m=((C_[0]+D_[0])/2,(C_[1]+D_[1])/2)
            if i<5: G.bar(br,e(A,a),e(D_,b),1.15,6); G.bar(br,e(B_,a),e(C_,b),1.15,6)
            else: G.bar(br,e(A,a),e(m,b),1.05,6); G.bar(br,e(B_,a),e(m,b),1.05,6)
            G.bar(br,e(A,a),e(B_,a),1.15,6)
    for f in range(4): G.bar(br,(*cr(0)[f],0),(*cr(H)[f],H),1.3,6)
    wh,rd=mat('#ecebe7',.5),mat('#c0473c',.6); F.box(mat('#2d2d2d',.6),-15,15,-8,8,H,H+7)
    for s,t in((-10,457),(10,449)): G.cyl(wh,*F.p(s,0),H+6,H+34,2.6,2.2,12); G.cyl(wh,*F.p(s,0),H+34,H+66,1.3,1.1,10); [G.cyl(rd if k%2 else wh,*F.p(s,0),H+66+k*(t-H-66)/4,H+66+(k+1)*(t-H-66)/4,.75-.12*k,.63-.12*k,8) for k in range(4)]
    G.prism(mat('#b7b2a6',.9),RG(big(PO(D['hancock']['o']).simplify(.6))),0,.8)
def trump(G):
    sk=skin('silver',wall='#ccd6da',glass='#8fb0c0',bay=1.7,floor=3.7,wx=.82,wz=.78,metal=.25); st=mat('#dfe4e5',.35,.5,0,.4); lo=skin('steel',wall='#b7b9b6',glass='#5b7078',bay=5,floor=4)
    for i_,(r,a,h,c,_) in enumerate(sorted(D['trump']['p'],key=lambda p:p[2])): P=big(Polygon(r[0]).buffer(-.18*i_).simplify(.35)); G.tower(sk,RG(P),0,h,ROOF(),para=2.4,cap=st); band(G,st,P.exterior.coords[:-1],h-6,h-4.4,.25); band(G,st,P.exterior.coords[:-1],h-1,h+.6,.3)
    P=big(PO(D['trump']['o']).simplify(.5)); G.tower(lo,RG(P),0,18,ROOF()); t=max(D['trump']['p'],key=lambda p:p[2]); c=cen(t[0][0]); G.cyl(st,*c,357,365,4.2,3.4,20); G.cyl(st,*c,365,392,1.5,1.0,12); G.cyl(st,*c,392,423,.8,.15,10)
def north(G):
    p=sorted(D['onechi']['p'],key=lambda q:cen(q[0][0])[0]); O=big(PO(D['onechi']['o']).simplify(.5)); G.tower(skin('steel',wall='#b9b6ae'),RG(O),0,30,mat('#9db878',.95)); G.tower(skin('sky',wall='#c9d3d6',glass='#6e93a4'),RG(big(Polygon(p[0][0][0]).simplify(.4))),30,174,ROOF(),mech=5); G.tower(skin('silver',wall='#dfe3e3',glass='#7c9cab'),RG(big(Polygon(p[-1][0][0]).simplify(.4))),30,290,ROOF(),mech=6)
    P=big(PO(D['drake']['o']).simplify(.5)); w=[q for q in D['drake']['p'] if q[2]>40][0]; sk=skin('lime',wall='#c6bda9',bay=3.3,floor=3.8,wx=.42,wz=.54); G.tower(sk,RG(P),0,9.5,ROOF()); Q=big(PO(w[0]).simplify(.5)); G.tower(sk,RG(Q),0,52,ROOF(),para=1.6); band(G,mat('#c6bda9',.85),Q.exterior.coords[:-1],50.4,52,1.0); band(G,mat('#c6bda9',.85),Q.exterior.coords[:-1],9,10,.4)
    for k in('d860','d880'): P=big(PO(D[k]['o']).simplify(.4)); G.tower(skin('black',wall='#242527',glass='#7d8c91',bay=1.6,floor=3.05,wx=.84,wz=.84),RG(P),5,82,mat('#b7b4aa',.9),para=1); G.tower(skin('silver',wall='#3a3b3c',glass='#8fa5ab'),RG(big(P.buffer(-4,join_style=2))),0,5,ROOF(),top=False); edges(G,mat('#242527',.5),P.exterior.coords[:-1],0,82,6.4,.7,.5,0); G.prism(mat('#4a4b4b',.7),RG(big(P.buffer(-7,join_style=2))),82,87,ROOF())
    # 900 North Michigan: four lanterns on the corners
    li=skin('lime',wall='#cfc6b2',glass='#6b858c',bay=3,floor=3.7,wx=.56,wz=.64); m=mat('#cfc6b2',.8); P=big(PO(D['n900']['o']).simplify(.6)); G.tower(li,RG(P),0,46,ROOF()); r=D['n900']['p'][0][0][0]; q=Polygon(r); x0,y0,x1,y1=q.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,1); G.tower(li,RG(big(q.simplify(.4))),0,234,ROOF()); w,d=(x1-x0)/2,(y1-y0)/2; F.box(m,-w*.55,w*.55,-d*.3,d*.3,234,244,ROOF())
    for a in(-1,1):
        for b in(-1,1): c=F.p(a*(w*.62),b*(d*.42)); G.tower(li,[[(c[0]+s*6.5,c[1]+t*6.5) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]],234,252,ROOF()); [G.box(m,(c[0]+s*6,c[1]+t*6),(1,0),1.5,1.5,252,259) for s in(-1,1) for t in(-1,1)]; G.box(mat('#f6e9bd',.5,.3,.25),c,(1,0),9,9,252,258); G.box(m,c,(1,0),14,14,258,259.5); pyr(G,mat('#8d9c98',.6),[(c[0]+s*6.4,c[1]+t*6.4) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))],259.5,c,265.5)
    be=skin('beige',wall='#cfc3ab',glass='#6d7f85',bay=3.2,floor=3.2); p=sorted(D['park']['p'],key=lambda q:q[2]); G.tower(be,RG(big(PO(p[0][0]).simplify(.4))),0,27,ROOF()); P=big(PO(p[-1][0]).simplify(.4)); G.tower(be,RG(P),0,228,ROOF()); c=(P.centroid.x,P.centroid.y); q=ccw(P.minimum_rotated_rectangle.exterior.coords[:-1]); G.tower(be,[inset(q,c,.84)],228,238,ROOF()); pyr(G,mat('#7f918e',.6),inset(q,c,.86),238,c,257)
    # Palmolive: Art Deco setbacks and the beacon
    li=skin('lime',wall='#cdc3ae',bay=3.0,floor=3.7,wx=.46,wz=.66); P=big(PO(D['palmolive']['o']).simplify(.4)); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.9); w,d=(x1-x0)/2-.6,(y1-y0)/2-.8; [G.tower(li,[[F.p(-w*a,-d*b),F.p(w*a,-d*b),F.p(w*a,d*b),F.p(-w*a,d*b)]],z0,z1,ROOF(),para=1.6) for a,b,z0,z1 in((1,1,0,42),(.88,.92,42,74),(.74,.84,74,103),(.58,.76,103,128),(.4,.62,128,143))]; F.box(mat('#cdc3ae',.85),-4,4,-4,4,143,150); G.cyl(mat('#c9cccb',.4),*F.p(0,0),150,166,1.4,.9,8); G.cyl(mat('#fff3cf',.4,.3,1.0),*F.p(0,0),166,169,1.6,None,10); G.cyl(mat('#c9cccb',.4),*F.p(0,0),169,172,.4,.1,6)
    # Holy Name Cathedral
    st,st2=mat('#c9bd9f',.9),mat('#b8ab8b',.9); rf=mat('#6f7f78',.7); P=big(PO(D['holy']['o']).simplify(.5)); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,1); G.prism(st,RG(P),0,11,rf); w=(x1-x0)/2; F.box(st,-w+1,w-6,-7.5,7.5,0,19); F.gable(rf,st,-w+1,w-6,-7.5,7.5,19,10,'s',.6,.5); F.gable(rf,st,6,20,-15,15,16,8,'t',.4,.4); [arch(F,mat('#4b5560',.4,.4),f,s*15.3,-w+8+i*6,2.4,2.6,9,.6) for f,s in(('n',1),('s',-1)) for i in range(8)]; arch(F,mat('#4b5560',.4,.4),'w',-w+.9,0,5.5,9,18,.3); c=F.p(-w+5,-11.5); G.box(st,c,F.u,8,8,0,33); [G.cyl(st2,c[0]+s*3.8,c[1]+t*3.8,30,37,.8,.1,6) for s in(-1,1) for t in(-1,1)]; [arch(Fr(G,*c,1),mat('#4b4a44',.8),f,s*4,0,2.6,23,31,.2) for f,s in(('n',1),('s',-1),('e',1),('w',-1))]; pyr(G,rf,[(c[0]+4*math.cos(k*math.pi/4),c[1]+4*math.sin(k*math.pi/4)) for k in range(8)],33,c,62); G.cyl(mat('#d9b75a',.4,.5,0,.5),*c,61.5,65,.18,None,5); G.box(mat('#d9b75a',.4),c,(0,1),1.6,.25,63.4,63.8)
def lpt(G):
    t=[p for p in D['lpt']['p'] if Polygon(p[0][0]).area<600]; P=None
    import_=json.load(open('lpt.json')); P=big(PO(import_)); br=skin('bronze',wall='#4a433b',glass='#4f5a5c',bay=1.8,floor=2.8,wx=.84,wz=.66,metal=.35); G.tower(br,RG(big(P.simplify(.25))),12,191,mat('#6f6b63',.9),para=1.2); G.prism(mat('#3d3833',.6),t[0][0],191,197.5); G.tower(skin('tan',wall='#a59478'),RG(big(PO(D['lpt']['o']).simplify(.5))),0,12,mat('#8fb06f',.95)); G.box(mat('#6fb4cf',.1,.8),(1215,1050),(1,0),22,9,12,12.4)
def loop2(G):
    rose=skin('pink',wall='#c2a08d',glass='#5d666a',bay=2.8,floor=3.9,wx=.5,wz=.74); m=mat('#c2a08d',.8); wh=mat('#ece8de',.55)
    for r,a,h,c,_ in D['franklin']['p']:
        P=big(PO(r).simplify(.4)); 
        if h<100: G.tower(rose,RG(P),0,h,ROOF()); continue
        b=P.bounds; F=Fr(G,(b[0]+b[2])/2,(b[1]+b[3])/2,.6); w,d=(b[2]-b[0])/2-.5,(b[3]-b[1])/2-.5; R=lambda a,b_:[F.p(-w*a,-d*b_),F.p(w*a,-d*b_),F.p(w*a,d*b_),F.p(-w*a,d*b_)]; G.tower(rose,RG(P),0,200,ROOF()); G.tower(rose,[R(.84,.9)],200,244,ROOF()); G.tower(rose,[R(.66,.8)],244,268,ROOF()); G.tower(rose,[R(.5,.66)],268,281,ROOF()); [(G.box(m,F.p(s*w*.5,t*d*.66),F.u,3,3,262,287),G.cyl(wh,*F.p(s*w*.5,t*d*.66),287,307,1.0,.12,8)) for s in(-1,1) for t in(-1,1)]; [(G.box(m,F.p(s*w*.8,t*d*.86),F.u,3,3,238,252),G.cyl(wh,*F.p(s*w*.8,t*d*.86),252,262,.9,.1,8)) for s in(-1,1) for t in(-1,1)]
    P=big(PO(D['franklin2']['o']).simplify(.4)); G.tower(rose,RG(P),0,150,ROOF()); G.tower(rose,RG(big(P.buffer(-6,join_style=2))),150,164,ROOF())
    li=skin('lime',wall='#cbc2ae',bay=3.2,floor=3.8,wx=.44,wz=.66); G.tower(li,RG(big(PO(D['opera']['o']).simplify(.5))),0,58,ROOF())
    for r,a,h,c,_ in D['opera']['p']:
        if h<70: continue
        P=big(PO(r).simplify(.4)); hh=150 if h>150 else 91.8; G.tower(li,RG(P),0,hh,ROOF(),para=1.8)
        if h>150: b=P.bounds; F=Fr(G,(b[0]+b[2])/2,(b[1]+b[3])/2,.6); w,d=(b[2]-b[0])/2-2,(b[3]-b[1])/2-3; G.tower(li,[[F.p(-w,-d),F.p(w,-d),F.p(w,d),F.p(-w,d)]],150,157,ROOF()); F.gable(mat('#8b9a93',.7),mat('#cbc2ae',.85),-w,w,-d,d,157,11,'t',.6,.6)
    if 'daley' not in SKIP: P=big(PO(D['daley']['o']).simplify(.4)); co=mat('#6e4d3e',.75); sk=skin('bronze',wall='#6e4d3e',glass='#6b5a4c',bay=2.6,floor=5.4,wx=.92,wz=.5,metal=0); G.tower(sk,RG(P),7,197,mat('#8a8378',.9),para=1.5,cap=co); G.tower(skin('silver',wall='#6e4d3e',glass='#8fa3a8'),RG(big(P.buffer(-5,join_style=2))),0,7,ROOF(),top=False); edges(G,co,P.exterior.coords[:-1],0,197,14,1.6,1.4,.3)
    # Chicago Temple: a church on top of an office block
    m=mat('#c9c0ad',.85); P=big(PO(D['temple']['o']).simplify(.4)); c=(P.centroid.x,P.centroid.y); G.tower(li,RG(P),0,82,ROOF(),para=1.8); o8=lambda r:[(c[0]+r*math.cos(math.radians(22.5+45*k)),c[1]+r*math.sin(math.radians(22.5+45*k))) for k in range(8)]; G.tower(li,[[(c[0]+a*9,c[1]+b*9) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]],82,104,ROOF(),para=1.4); [G.cyl(m,c[0]+a*8.4,c[1]+b*8.4,104,116,1.1,.1,6) for a in(-1,1) for b in(-1,1)]; G.tower(li,[o8(6.6)],104,122,ROOF()); [G.cyl(m,*p,120,130,.8,.1,6) for p in o8(6.4)]; pyr(G,mat('#8f9c96',.7),o8(5.6),122,c,167); G.cyl(mat('#d9b75a',.4,.5,0,.5),*c,166,173,.18,None,5); G.box(mat('#d9b75a',.4),c,(1,0),2.2,.3,170,170.4)
    # London Guarantee: the round colonnade on the roof; 35 East Wacker: the dome and corner turrets
    P=big(PO(D['london']['o']).simplify(.4)); G.tower(li,RG(P),0,84,ROOF(),para=1.8); m=mat('#cbc2ae',.85); band(G,m,P.exterior.coords[:-1],14,15.2,.6); band(G,m,P.exterior.coords[:-1],82.6,84,.9); c=(P.centroid.x,P.centroid.y); G.cyl(m,*c,84,87,6.4,None,20); G.cyl(m,*c,87,94,3.4,None,16); [G.cyl(m,c[0]+5*math.cos(a),c[1]+5*math.sin(a),87,94,.5,.42,8) for a in[k*math.pi/6 for k in range(12)]]; G.cyl(m,*c,94,95.4,6,None,20); dome(G,m,c,4.8,95.4,3.4,16,5)
    te=skin('terra',wall='#ddd3bf',glass='#667176',bay=2.9,floor=3.6); m=mat('#ddd3bf',.8); P=big(PO(D['jewel']['o']).simplify(.4)); G.tower(te,RG(P),0,94,ROOF(),para=1.8); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.6); w,d=(x1-x0)/2-3.4,(y1-y0)/2-3.4; [(G.cyl(m,*F.p(s*w,t*d),94,103,2.6,None,10),dome(G,m,F.p(s*w,t*d),2.8,103,3.6,10,4)) for s in(-1,1) for t in(-1,1)]; G.tower(te,[[F.p(-13,-13),F.p(13,-13),F.p(13,13),F.p(-13,13)]],94,144,ROOF()); G.cyl(m,*F.p(0,0),144,152,9,None,24); [G.cyl(m,*F.p(10*math.cos(a),10*math.sin(a)),144,151,.6,None,6) for a in[k*math.pi/8 for k in range(16)]]; dome(G,m,F.p(0,0),8.6,152,7.6,20,6); G.cyl(m,*F.p(0,0),159,163,.9,.2,8)
def west(G):
    li=mat('#c4bba7',.85); l2=mat('#b3aa95',.85); sk=skin('lime',wall='#c4bba7',bay=4.2,floor=4.2,wx=.42,wz=.56); P=big(PO(D['union']['o']).simplify(.5)); x0,y0,x1,y1=P.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,.5); w,d=(x1-x0)/2-1,(y1-y0)/2-1; R=lambda a:[F.p(-w+a,-d+a),F.p(w-a,-d+a),F.p(w-a,d-a),F.p(-w+a,d-a)]
    G.tower(sk,[R(0)],0,25,ROOF(),para=1.4); G.prism(li,[R(-1.2),R(1)],21.6,23.4); G.prism(li,[R(-.5),R(1)],19.6,21.6); I=[F.p(-19,-31),F.p(-19,31),F.p(19,31),F.p(19,-31)]; G.tower(sk,[R(8),I],25,45,ROOF(),para=1.4); G.prism(li,[R(7.3),R(9)],43.4,45); vault(G,mat('#8fa7ad',.25,.6),Fr(G,*F.p(0,0),90.5),-31,31,-13,13,30,9,mat('#b9c4c4',.5)); F.box(li,-19,19,-31,31,24,30)
    F.box(mat('#4a4f50',.7),w-1.2,w+.4,-46,46,3,19.4); F.cols(li,'t',w+1.2,-44,44,16,2.6,19.6,1.35); F.box(l2,w-1,w+3,-47,47,0,2.6); F.box(li,w-1,w+3,-47,47,19.6,21.6)
    ps=skin('lime2',wall='#c3baa6',bay=4.4,floor=4.6,wx=.56,wz=.8); O=big(PO(D['post']['o']).simplify(.6)); G.tower(ps,RG(O),0,30,ROOF())
    for r,a,h,c,_ in D['post']['p']:
        if h<30: continue
        Q=big(PO(r).buffer(.25 if h>40 else -.25 if Polygon(r[0]).area>5000 else .12,join_style=2).simplify(.5)); hh={41:65,38:55}.get(int(h),46 if h<35 else 50); G.tower(ps,RG(Q),0,hh,ROOF() if Q.area<5000 else mat('#a9b487',.95),para=1.4)
    n=big(PO(D['nema']['o']).simplify(.5)); x0,y0,x1,y1=n.bounds; F=Fr(G,(x0+x1)/2,(y0+y1)/2,1); w,d=(x1-x0)/2-.6,(y1-y0)/2-.6; sk=skin('steel',wall='#9fb3bd',glass='#55788b',bay=1.8,floor=3.3); G.tower(sk,RG(n),0,58,ROOF())
    for s0,s1,t0,t1,h in((-w,0,-d*.7,0,180),(-w,0,0,d*.7,226),(0,w,-d*.7,0,226),(0,w,0,d*.7,267)): G.tower(sk,[[F.p(s0+.1,t0+.1),F.p(s1-.1,t0+.1),F.p(s1-.1,t1-.1),F.p(s0+.1,t1-.1)]],0,h,ROOF(),para=1.6,mech=5 if h>260 else 0)
def pritzker(G):
    si=mat('#d3d7d8',.28,.6,0,.75); s2=mat('#b7bdbf',.35,.6,0,.7); P=big(PO(D['harris']['o']).simplify(.5)); G.prism(mat('#cfccc3',.85),RG(P),0,9,mat('#a7b98a',.95)); c=(490,163); G.box(mat('#8a6a4c',.7),(490,168),(1,.01),44,12,0,13); G.box(mat('#4a3a2e',.8),(490,161.6),(1,.01),32,1,1.5,12)
    rn=random.Random(3)
    def sheet(x0,x1,z0,h,out,tw,m,y0=164):                                                         # one curling ribbon of steel
        P=[]
        for i in range(9):
            u=i/8; x=x0+(x1-x0)*u; row=[]
            for j in range(9): v=j/8; a=v*math.pi*.92; row.append((x+tw*v*v*(u-.5)*2,y0-out*math.sin(a)*(.65+.35*math.sin(math.pi*u))+3.5*(1-math.cos(a)),z0+h*v*(.8+.2*math.sin(math.pi*u))+2.2*math.sin(a)))
            P.append(row)
        G.grid(m,P)
    for a in((466,514,12,11,11,7,si),(470,494,19,9,8,-6,s2),(488,512,18,10,9,8,si),(452,470,6,16,10,-9,si),(510,528,6,16,10,9,s2),(443,458,2,15,8,-8,s2),(522,537,2,15,8,8,si),(476,506,24,8,6,4,si),(456,474,17,9,7,-8,si),(506,524,17,9,7,8,s2)): sheet(*a)
    e=(490,66); A,B=46,92; G.prism(mat('#a4c97f',.95),[(e[0]+(A+3)*math.cos(t),e[1]+(B+3)*math.sin(t)) for t in[k*math.pi/32 for k in range(64)]],0,.55); G.prism(mat('#b5483e',.8),[(456,148),(524,148),(518,118),(462,118)],.5,1.1); [G.box(mat('#d9d3c6',.8),(490,146-k*3.6),(1,0),62,.8,1.0,1.35) for k in range(8)]
    for sg in(-1,1):                                                                               # the open steel trellis over the lawn
        th=math.radians(90+sg*38); u=(math.cos(th),math.sin(th)); v=(-u[1],u[0])
        for k in range(-6,7):
            o=k*13.0; q=[]; 
            for i in range(121):
                s=-110+i*220/120; x,y=u[0]*s+v[0]*o,u[1]*s+v[1]*o
                if (x/A)**2+(y/B)**2<=1: q.append((x,y))
            if len(q)<6: continue
            q=[q[round(i*(len(q)-1)/10)] for i in range(11)]; z=lambda p:4.5+13.5*(1-((p[0]/A)**2+(p[1]/B)**2))**.55; W=[(e[0]+x,e[1]+y,z((x,y))) for x,y in q]; [G.bar(s2,a,b,.3,6) for a,b in zip(W,W[1:])]; [G.bar(s2,(p[0],p[1],0),p,.42,6) for p in(W[0],W[-1])]
def pier(G):
    br=skin('brick',wall='#a4684f',glass='#5b6a70',bay=3.4,floor=4.2,wx=.5,wz=.62); bm=mat('#a4684f',.9); li=mat('#dfd6c2',.8); gn=mat('#6f9c88',.6); wh=mat('#eef0ee',.5); gl=mat('#9fc0c6',.15,.7); st=mat('#8d9aa0',.5); F=Fr(G,0,0,0); z=2
    def tw(x,y,h,w=7.2): G.tower(br,[rect(x-w/2,y-w/2,x+w/2,y+w/2)],0,h,ROOF()); G.box(li,(x,y),(1,0),w+1,w+1,h,h+1); [G.box(li,(x+a*w*.36,y+b*w*.36),(1,0),1.3,1.3,h+1,h+5.6) for a in(-1,1) for b in(-1,1)]; G.box(li,(x,y),(1,0),w,w,h+5.6,h+6.5); pyr(G,gn,rect(x-w*.48,y-w*.48,x+w*.48,y+w*.48),h+6.5,(x,y),h+12); G.cyl(wh,x,y,h+11.6,h+17,.14,.08,5)
    # west end: the 1916 head house
    G.tower(br,[rect(1497,1028,1573,1113)],0,13,ROOF(),para=1.2); G.tower(br,[rect(1493,1031,1499,1060)],0,17,ROOF()); G.tower(br,[rect(1493,1081,1499,1110)],0,17,ROOF()); tw(1501,1038,27); tw(1501,1103,27); vault(G,wh,F,1499,1573,1050,1091,13,12,gl); [vault(G,st,F,1499+k*12.3-.3,1499+k*12.3+.3,1049.6,1091.4,13,12.4) for k in range(7)]; [arch(F,mat('#4b5458',.4,.5),'w',1492.9,1034+k*4.6,2.8,3,14.6,.3) for k in(0,1,2,3,4,5,11,12,13,14,15,16)]
    vault(G,gl,F,1574,1626,1039,1105,5,20,gl); [vault(G,wh,F,1574+k*7.4-.22,1574+k*7.4+.22,1038.7,1105.3,5,20.4) for k in range(8)]; F.box(li,1574,1626,1038.4,1105.6,0,5)
    # the wheel, facing east and west
    c=(1685,1072,31.5); R=27.5; P=lambda a,r,x:(c[0]+x,c[1]+r*math.cos(a),c[2]+r*math.sin(a)); N=42
    for x in(-1.7,1.7):
        for r,t in((R,.42),(R-2.6,.26)): [G.bar(wh,P(2*math.pi*k/N,r,x),P(2*math.pi*(k+1)/N,r,x),t) for k in range(N)]
        [G.bar(wh,P(2*math.pi*k/21,R-2.6,x),P(2*math.pi*k/21,1.6,x*1.4),.13,5) for k in range(21)]; [G.bar(wh,P(2*math.pi*k/N,R,x),P(2*math.pi*(k+.5)/N,R-2.6,x),.13,4) for k in range(N)]
        [G.bar(wh,(c[0]+x*4.6,c[1]+s*15,z),(c[0]+x*1.5,c[1],c[2]),.75,8) for s in(-1,1)]
    G.bar(st,(c[0]-3.6,c[1],c[2]),(c[0]+3.6,c[1],c[2]),1.5,12); os.environ.get('LIVE') or [G.box(mat('#2f4f86',.35,.6),P(2*math.pi*k/N,R+1.5,0)[:2],(1,0),3.4,2.2,P(2*math.pi*k/N,R+1.5,0)[2]-1.3,P(2*math.pi*k/N,R+1.5,0)[2]+1.2) for k in range(N)]; G.box(li,(1685,1072),(1,0),24,44,0,2.4)
    # tented stage, halls with white vaults, the hotel along the south side
    G.box(st,(1747,1074),(1,0),76,48,0,8)
    for i in range(3): x=1722+i*25; [G.add(wh,[(x-12.5,1050,9),(x+12.5,1050,9),(x+12.5,1098,9),(x-12.5,1098,9),(x,1074,25)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])]; G.cyl(wh,x,1074,8,28,.3,.15,6)
    G.tower(br,[rect(1864,1045,2221,1112)],0,12,mat('#d9dad6',.8)); [vault(G,wh,F,1868+k*117,1868+k*117+113,1052,1106,12,10,gl,12) for k in range(3)]; [vault(G,st,F,1868+k*13-.2,1868+k*13+.2,1051.8,1106.2,12,10.2,None,12) for k in range(28)]
    [G.box(li,(1941+k*41,1114),(1,0),11,12,0,15) for k in range(7)]; s=skin('silver',wall='#cfd4d3',glass='#6f8d99',bay=3.4,floor=3.4); G.tower(s,[rect(1952,1025,2188,1043)],4,24,mat('#a9b48b',.95)); [G.cyl(li,1956+k*12,1026,0,4,.5,None,6) for k in range(20)]; [G.cyl(li,1956+k*12,1042,0,4,.5,None,6) for k in range(20)]
    G.tower(br,[rect(2221,1047,2242,1123)],0,14,ROOF()); tw(2231,1055,24,6); tw(2231,1115,24,6); G.box(li,(2283,1088),(1,0),82,40,0,2.4)
    # east end: the domed ballroom
    c=(2352,1088); ar=[(c[0]+31*math.cos(a),c[1]+29*math.sin(a)) for a in[math.radians(-90+180*k/24) for k in range(25)]]; ring=[(2328,1059),*ar,(2328,1117)]; G.tower(br,[ring],0,13,mat('#bdb8ab',.9),para=1.0); G.prism(li,[inset(ring,c,1.03),inset(ring,c,.93)],12,13.8); r2=inset(ring,c,.78); G.tower(skin('terra',wall='#dcd3bf',glass='#66787c',bay=3),[r2],13,19,ROOF()); tw(2331,1062,31,6.4); tw(2331,1114,31,6.4)
    N=20; prof=[(1,0),(.86,5),(.66,9.4),(.4,12.6),(.14,14.0),(0.01,14.3)]; h=[[(c[0]-10+(33*k_)*math.cos(math.radians(-90+180*i/N)),c[1]+(23.5*k_)*math.sin(math.radians(-90+180*i/N)),19+z_) for k_,z_ in prof] for i in range(N+1)]; G.grid(gn,h); G.grid(gn,[[(x-16,y,q) for x,y,q in h[0]],h[0]]); G.grid(gn,[[(x-16,y,q) for x,y,q in h[-1]],h[-1]]); G.grid(wh,[[(c[0]-26,c[1]-23.5*k_,19+z_) for k_,z_ in prof],[(c[0]-26,c[1]+23.5*k_,19+z_) for k_,z_ in prof]])
F_ALL={'willis':willis,'s311':s311,'bot':bot,'cityhall':cityhall,'chase':chase,'library':library,'theatre':theatre,'cultural':cultural,'carbide':carbide,'crain':crain,'cna':cna,'aon':aon,'pru':pru,'aqua':aqua,'regis':regis,'w333':w333,'mart':mart,'marina':marina,'wrigley':wrigley,'tribune':tribune,'watertower':watertower,'hancock':hancock,'trump':trump,'north':north,'lpt':lpt,'loop2':loop2,'west':west,'pritzker':pritzker,'pier':pier}
SKIP=set()
def all_(only=None):
    G=Sk(); import traceback
    for k,f in F_ALL.items():
        if only and k not in only: continue
        try: f(G)
        except Exception: print('FAILED',k); traceback.print_exc(limit=-2)
    return G
