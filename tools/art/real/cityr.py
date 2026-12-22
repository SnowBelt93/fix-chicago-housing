"""The whole city: python3.11 cityr.py out.png azim elev width_m cx cy w h samples [only]"""
import bpy,json,sys,math,os
bpy.ops.wm.read_factory_settings(use_empty=True)
from skin import *
import random
def ground(D):
    G=Mesh(); R=14000; land=mat('#cbc8be',.9); W2=mat('#6fa9c6',.12,.6); P=lambda m,rs,z0,z1:G.prism(m,rs,z0,z1)
    G.quad(land,(-R,-R,0),(R,-R,0),(R,R,0),(-R,R,0))
    for r,z in(([(1000,-R),(R,-R),(R,-3290),(1000,-3290)],.5),([(2990,-3300),(R,-3300),(R,4490),(2990,4490)],.5),([(-200,3490),(R,3490),(R,R),(-1500,R)],.5)): P(W2,[r],-1,z)
    for k,z,c,t in(('water',.8,W2,1.2),('green',1.2,mat('#93bb73',.95),1.2),('beach',1.35,mat('#e3d3ab',.95),1.2),('roads',1.55,mat('#9ba0a6',.9),.8),('pier',1.9,mat('#c9c3b4',.9),3)):
        for p in D[k]: P(c,p,z-t,z)
    G.quad(land,(-R,3500,.02),(-200,3500,.02),(-1500,R,.02),(-R,R,.02)); G.make('ground')
    G=Mesh(); E=mat('#6d7a86',.7); E2=mat('#8a8176',.8)
    nn=0
    for l in D['el']:
        for (a,b),(c,d) in zip(l,l[1:]):
            nn+=1; j=(nn*37%23)*.012
            L=math.hypot(c-a,d-b)
            if L<.5: continue
            u=((c-a)/L,(d-b)/L); G.box(E,((a+c)/2,(b+d)/2),u,L+.6,8.6,6.6+j,7.6+j); G.box(E2,((a+c)/2,(b+d)/2),u,L,6.6,7.6+j,7.9+j)
            for k in range(int(L//16)): q=(a+u[0]*(8+16*k),b+u[1]*(8+16*k)); [G.box(E,(q[0]-u[1]*s*3.6,q[1]+u[0]*s*3.6),u,.7,.7,0,6.6) for s in(-1,1)]
    G.make('el')
RO=['#a3a29d','#b7b5ae','#8b8b89','#c9c7c0','#9a958c','#7f7e7c','#bab09f']
def town(T,skip=lambda p:False):
    G=Sk(); seen=set()
    for i,(rs,a,b,s,c,shape) in enumerate(T):
        P=Polygon(rs[0],rs[1:]).buffer(0)
        if P.is_empty or skip(P.representative_point()): continue
        k=(round(P.centroid.x),round(P.centroid.y),round(P.area/30),round(b/3))
        if k in seen: continue
        seen.add(k); P=max(getattr(P,'geoms',[P]),key=lambda g:g.area); q=1-(i*31%17)*.00025; cx,cy=P.centroid.x,P.centroid.y; r=[[(cx+(x-cx)*q,cy+(y-cy)*q) for x,y in t] for t in RG(P)]
        roof=mat(RO[(i*7)%len(RO)],.9); z=b+(i*7919%97)*.012; sk=skin(s,wall=c) if c else skin(s); pit=shape in('pyramidal','hipped','gabled','dome')
        G.tower(sk,r,a,z,roof,para=0 if pit else(.9 if b<40 else 1.6) if P.area>90 else 0,mech=0 if b<45 or pit else 4+(i%4)*1.6)
        if pit and P.area<2500:
            h=min(18,P.area**.5*.45); R=ccw([(x,y) for x,y in P.convex_hull.exterior.coords[:-1]]); mt=mat('#7f8b88' if b>30 else '#8a7f76',.8); [G.add(mt,[(*p,z),(*v,z),(cx,cy,z+h)],[(0,1,2)]) for p,v in zip(R,R[1:]+R[:1])]
        elif P.area>500 and i%3 and b<45:                                                        # rooftop boxes
            I=P.buffer(-5)
            if I.area>60: x0,y0,x1,y1=I.bounds; rn=random.Random(i); [G.box(mat('#c4c2bb',.8),p,(1,.012),3+rn.random()*4,2.5+rn.random()*3,z,z+1.6+rn.random()*1.8) for p in[(x0+rn.random()*(x1-x0),y0+rn.random()*(y1-y0)) for _ in range(3)] if I.contains(Point(p))]
    return G.make('town')
def cam(out,az,el,wd,cx,cy,w,h,sm,sun=(-50,44)):
    scene(None,(cx,cy,0),az,el,wd,w,h,out,sm,sun)
if __name__=='__main__':
    out,az,el,wd,cx,cy,w,h,sm=sys.argv[1],*map(float,sys.argv[2:7]),*map(int,sys.argv[7:10]); D=json.load(open('city.json')); ground(D); T=json.load(open('town.json'))
    if wd<2600: T=[t for t in T if math.hypot(t[0][0][0][0]-cx,t[0][0][0][1]-cy)<wd*1.9]
    town(T)
    if os.environ.get('LM',1)!='0':
        import soldier,lake; Gs=[soldier.soldier(json.load(open('sf.json')))]
        for f,_ in lake.ALL.values(): g=Mesh(); f(g); Gs.append(g)
        try:
            import towers; Gs+=[towers.all_()]
        except ImportError as e: print(e)
        for g in Gs:
            for q in g.make('lm'): q.location=(0,0,1.0)
    cam(out,az,el,wd,cx,cy,w,h,sm)
