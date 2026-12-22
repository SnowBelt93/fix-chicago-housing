"""Field Museum, Shedd, Adler, Buckingham Fountain, Art Institute on their real outlines (OpenStreetMap); faces from photos. No lettering or banners."""
from rk import *
import json,random
if __name__=='__main__': bpy.ops.wm.read_factory_settings(use_empty=True)
from shapely.geometry import Polygon,LineString,Point,box as BX
from shapely.ops import unary_union
D=json.load(open('lake.json')); PG=lambda k:Polygon(D[k][0],D[k][1:]); big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area); RG=lambda g:[list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]
MA,MB,MC=mat('#dedbd2',.7),mat('#c9c5ba',.8),mat('#b3aea2',.85); DK=mat('#46505a',.4,.5); GLS=mat('#6f95a3',.15,.7); GRN=mat('#5f8f84',.15,.7); WH=mat('#f0f1ee',.5); GR=mat('#8d979b',.7); GRD=mat('#6f7a80',.7); PAT=mat('#7fae9c',.7); PAV=mat('#d6cfc1',.9); LAWN=mat('#7fb562',.95)
class Fr:
    """a local frame: s along, t across"""
    def __init__(f,G,x,y,deg): f.G,f.x,f.y=G,x,y; a=math.radians(deg); f.u=(math.cos(a),math.sin(a)); f.v=(-f.u[1],f.u[0])
    def p(f,s,t): return(f.x+f.u[0]*s+f.v[0]*t,f.y+f.u[1]*s+f.v[1]*t)
    def q(f,s,t,z): return(*f.p(s,t),z)
    def box(f,m,s0,s1,t0,t1,z0,z1,top=None): f.G.prism(m,[f.p(s0,t0),f.p(s1,t0),f.p(s1,t1),f.p(s0,t1)],z0,z1,top)
    def gable(f,roof,wall,s0,s1,t0,t1,z,h,axis='s',o=.8,th=.7):
        """ridge along axis; walls' triangles in wall"""
        w=(lambda a,b,c:f.q(a,b,c)) if axis=='s' else (lambda a,b,c:f.q(b,a,c)); a0,a1,b0,b1=(s0,s1,t0,t1) if axis=='s' else(t0,t1,s0,s1); m=(b0+b1)/2; G=f.G; fl=axis!='s'
        def Q(mt,*P): G.add(mt,P,[(0,1,2,3)[::-1] if fl else (0,1,2,3)])
        for B,sg in((b0-o,1),(b1+o,-1)):
            P=[w(a0-o,B,z),w(a1+o,B,z),w(a1+o,m,z+h),w(a0-o,m,z+h)]; P=P if sg>0 else P[::-1]; U=[(x,y,k+th) for x,y,k in P]; Q(roof,*U); Q(wall,*[P[i] for i in(3,2,1,0)])
            for i in range(4): j=(i+1)%4; Q(wall,P[i],P[j],U[j],U[i])
        for A,sg in((a0,-1),(a1,1)): T=[w(A,b0,z),w(A,b1,z),w(A,m,z+h)]; G.add(wall,T,[(0,1,2),(2,1,0)])
    def wins(f,m,face,at,a0,a1,n,w,z0,z1,d=.25):
        for i in range(n):
            c=a0+(i+.5)*(a1-a0)/n
            if face in'ns': f.box(m,c-w/2,c+w/2,at-d,at+d,z0,z1)
            else: f.box(m,at-d,at+d,c-w/2,c+w/2,z0,z1)
    def cols(f,m,axis,at,a0,a1,n,z0,z1,r,ends=True):
        for i in range(n): c=a0+(i*(a1-a0)/(n-1) if ends else (i+.5)*(a1-a0)/n); P=f.p(c,at) if axis=='s' else f.p(at,c); f.G.cyl(m,*P,z0,z1-.7,r,r*.84,12); f.G.box(m,P,f.u,r*2.4,r*2.4,z1-.7,z1); f.G.box(m,P,f.u,r*2.5,r*2.5,z0,z0+.4)
    def steps(f,m,s0,s1,t0,t1,z0,z1,n,d):
        """d: which way is down: n s e w"""
        for i in range(n):
            z=z1-(i+1)*(z1-z0)/(n+1); k=(i+1)/n; a={'n':(s0,s1,t0,t0+(t1-t0)*k),'s':(s0,s1,t1-(t1-t0)*k,t1),'e':(s0,s0+(s1-s0)*k,t0,t1),'w':(s1-(s1-s0)*k,s1,t0,t1)}[d]; f.box(m,*a,z0-.2,z)
def field(G):
    F=Fr(G,891,-1758.6,.95); P=3.4; W=19.2                                                       # terrace, wing height
    F.box(MB,-116,116,-58,56,0,P-.6,PAV); F.box(MB,-52,18+16,56,78,0,P-.6,PAV) if 0 else None
    F.box(MB,-60,60,56,80,0,P-.6,PAV); F.steps(MB,-46,46,80,86,0,P-.6,4,'n'); F.box(MB,-60,60,-82,-58,0,P-.6,PAV); F.steps(MB,-40,40,-88,-82,0,P-.6,4,'s')
    Z=P-.6
    for sg in(-1,1):                                                                             # two wings: five long halls between open courts, closed by a cross hall at the end
        a,b=sorted((sg*29,sg*106.5)); e0,e1=sorted((sg*88,sg*106.5))
        F.box(MA,a,b,-47,47,Z,11,GRD)
        for k,(t0,t1) in enumerate(((-47.5,-31),(-26,-15.5),(-5.5,5.5),(15.5,26),(31,47.5))):
            ex=k in(0,4); x0,x1=(a,b) ; F.box(MA,x0,x1,t0,t1,Z,W); F.box(MB,x0,x1,t0-.3,t1+.3,W,W+.8); F.gable(GR,MB,x0,x1,t0+.6,t1-.6,W+.8,3.2 if ex else 2.4,'s',.2,.3)
            if not ex: [F.wins(DK,q_,at,x0+2,x1-2,26,1.4,13.5,16) for q_,at in(('n',t1),('s',t0))]
        for face,at in(('n',47.5),('s',-47.5)):                                                  # long fronts: columns between tall windows
            sgn=1 if face=='n' else -1; x0,x1=sorted((sg*30.5,sg*87)); F.box(MB,x0,x1,*sorted((at,at+sgn*1.3)),Z,Z+4.2); F.box(MA,x0,x1,*sorted((at,at+sgn*1.3)),W-3.0,W-.2); F.box(MB,x0,x1,*sorted((at,at+sgn*1.9)),W-.4,W+.8)
            n=17; F.wins(DK,face,at,x0,x1,n,1.9,Z+4.6,Z+8.2,.3); F.wins(DK,face,at,x0,x1,n,1.9,Z+9.4,Z+12.2,.3); F.wins(DK,face,at+sgn*1.3,x0,x1,n,1.7,Z+1.2,Z+2.9,.15); F.cols(MA,'s',at+sgn*.55,x0,x1,n+1,Z+4.2,W-3.0,.62)
        F.box(MA,e0,e1,-50.5,50.5,Z,W+1.4); F.box(MB,e0-.5,e1+.5,-51,51,W+1.4,W+2.2); F.gable(GR,MA,e0,e1,-50.5,50.5,W+2.2,4.6,'t',.8,.6)
        for face,at in(('n',50.5),('s',-50.5)):
            c=(e0+e1)/2; F.wins(DK,face,at,c-3,c+3,1,3.2,Z+1.2,Z+6.4,.3); F.wins(DK,face,at,c-5,c+5,3,2.0,Z+9.2,Z+12.4,.3); F.cols(MA,'s',at+(.5 if face=='n' else -.5),c-5.2,c+5.2,4,Z+8.6,W-2.6,.5)
            [F.box(MB,c+k*8.2-.9,c+k*8.2+.9,*sorted((at,at+(.7 if face=='n' else -.7))),Z,W-1) for k in(-1,1)]
        F.wins(DK,'e',sg*106.5,-47,47,20,1.9,Z+4.6,Z+8.2,.3); F.wins(DK,'e',sg*106.5,-47,47,20,1.9,Z+9.4,Z+12.2,.3); F.wins(DK,'e',sg*106.5,-47,47,20,1.7,Z+1.2,Z+2.9,.3); [F.box(MA,*sorted((sg*106.5,sg*107.1)),-47+k*4.7-.5,-47+k*4.7+.5,Z+4,W-2.6) for k in range(21)]
    F.box(MA,-29,29,-61,61,Z,22.5); F.box(MB,-29.5,29.5,-61.5,61.5,22.5,23.4); F.box(GRD,-28,28,-60,60,23.4,23.9)   # shoulders
    for y in(61,-61):
        [F.wins(DK,'n',y,sg*23.5-3.6,sg*23.5+3.6,4,1.0,19.8,21.2,.3) for sg in(-1,1)]
        for sg in(-1,1): c=sg*23.5; o=1 if y>0 else -1; F.box(MB,c-3.2,c+3.2,*sorted((y,y+o*1.6)),Z+6.6,Z+7.6); F.wins(DK,'n',y,c-1.4,c+1.4,1,2.6,Z+.8,Z+5.4,.35); [F.box(MA,c+k*2.4-.6,c+k*2.4+.6,*sorted((y,y+o*1.3)),Z,Z+6.6) for k in(-1,1)]
    F.box(MA,-18,18,-61,61,Z,26.2); F.box(MB,-18.7,18.7,-68.7,68.7,26.2,27.0); F.gable(GR,MA,-18,18,-68,68,27.0,6.0,'t',.9,.9)            # the long central hall
    [F.wins(DK,'e',sg*18,-58,58,29,1.7,24.0,25.7,.25) for sg in(-1,1)]
    for sg in(-1,1):                                                                             # skylights on both slopes of the roof
        for k in range(22): s0,s1=3.4,14.2; y=-55+k*5; z=lambda s:27.0+6.0*(1-s/18.9)+1.0; A=[F.q(sg*s0,y,z(s0)),F.q(sg*s1,y,z(s1)),F.q(sg*s1,y+3.2,z(s1)),F.q(sg*s0,y+3.2,z(s0))]; G.add(GRD,A,[(0,1,2,3) if sg>0 else(3,2,1,0)])
    for o in(1,-1):                                                                              # porticos, north and south
        y=lambda a,b:sorted((o*a,o*b)); f=P+3.2; F.box(MB,-18,18,*y(61,68),Z,f); F.box(DK,-12.4,12.4,*y(61,61.6),f,19.6); F.box(MA,-12.4,12.4,*y(61,61.9),f+4.8,f+6.4)
        [F.box(MA,*sorted((sg*12.2,sg*18)),*y(61,67.6),f,20.2) for sg in(-1,1)]; F.cols(MA,'s',o*66,-7.8,7.8,4,f,20.2,1.12); F.box(MA,-18,18,*y(61,68),20.2,26.2); F.box(MB,-18.6,18.6,*y(61,68.6),21.6,22.3); [F.box(MB,-15+k*5-1.9,-15+k*5+1.9,*y(68,68.2),23.0,25.4) for k in range(7)]
        F.steps(MB,-15,15,*y(68,78),Z,f,8,'n' if o>0 else 's'); [F.box(MA,*sorted((sg*15,sg*18)),*y(68,77),Z,f+.4) for sg in(-1,1)]
        for s,z in((0,33.6),(-18.4,27.6),(18.4,27.6)): F.box(MA,s-.9,s+.9,*y(68,68.8),z,z+2.2)
    F.box(MA,106.5,125,-16,8,0,7.5,GR); F.box(GLS,125,132,-13,5,0,5.2,WH)                          # the low east entrance
def pyr(G,m,ring,z0,c,z1):
    for a,b in zip(ring,ring[1:]+ring[:1]): G.add(m,[(*a,z0),(*b,z0),(*c,z1)],[(0,1,2)])
def inset(ring,c,k): return [(c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for x,y in ring]
def face_windows(G,m,poly,w,gap,z0,z1,keep=lambda p,n:True,d=.25):
    """windows along the straight sides of an outline"""
    r=list(poly.exterior.coords); s=1 if poly.exterior.is_ccw else -1
    for a,b in zip(r,r[1:]):
        L=math.dist(a,b); n=int((L-1.5)//gap)
        if n<1: continue
        u=((b[0]-a[0])/L,(b[1]-a[1])/L); o=(u[1]*s,-u[0]*s)
        for i in range(n):
            q=(i+.5)*L/n; p=(a[0]+u[0]*q,a[1]+u[1]*q)
            if keep(p,o): G.box(m,p,u,w,d*2,z0,z1)
def shedd(G):
    PR=mat('#cdc9c0',.85); LAN=mat('#56736f',.25,.6); GR=PR
    T=[tuple(p) for p in D['shedd_tower'][0]]; c=(sum(p[0] for p in T)/8,sum(p[1] for p in T)/8); F=Fr(G,c[0],c[1],-1.1); old=big(PG('shedd_old').simplify(1.2)); all_=PG('shedd_all'); sea=PG('shedd_sea').simplify(.3); TER=mat('#d8d3c6',.9)
    # old building: a cross of four gabled arms with lower corners, marble
    G.prism(MA,RG(old),0,11.0,GR); G.prism(MB,RG(old.buffer(.45,join_style=2)),11.0,11.8,MB); G.prism(MB,RG(old.buffer(-1.2)),11.8,12.0,GR)
    face_windows(G,DK,old,1.5,5.2,4.6,8.2,lambda p,n:n[0]<.4)
    X0,X1,Y0,Y1=1090.6-c[0],1183-c[0],-1649.4+604.4+0-(c[1]+604.4),-1558.8-c[1]
    for s0,s1,t0,t1,ax in((X0+2,-11,-10.8,10.8,'s'),(11,X1-8,-10.8,10.8,'s'),(-10.8,10.8,11,Y1-.5,'t'),(-10.8,10.8,Y0+.5,-11,'t')): F.box(MA,s0,s1,t0,t1,0,12.8); F.box(MB,s0-.4,s1+.4,t0-.4,t1+.4,12.8,13.4); F.gable(GR,MA,s0,s1,t0,t1,13.4,2.6,ax,.4,.4)
    for s,t in((-24,-24),(-24,24),(24,-24),(24,24)): F.box(WH,s-5,s+5,t-5,t+5,11.6,12.6)
    # west portico: six columns, pediment, wide stairs
    x=X0+2; f=4.2; F.box(MB,x-6.5,x,-12,12,0,f); F.box(DK,x-.3,x+.2,-8.6,8.6,f,12.0); F.cols(MA,'t',x-4.6,-6.9,6.9,4,f,12.4,1.02); [F.box(MA,x-6,x,*sorted((q_*8.6,q_*11.4)),f,12.4) for q_ in(-1,1)]; F.box(MA,x-6.2,x,-11.6,11.6,12.4,14.8); F.box(MB,x-6.7,x,-12.1,12.1,14.8,15.4); F.gable(GR,MA,x-6.2,x+6,-11.6,11.6,15.4,4.0,'s',.5,.6)
    F.steps(MB,x-20,x-6.5,-11,11,0,f,9,'w'); [F.box(MA,x-20,x-6.5,*sorted((q_*11,q_*13)),0,2.6) for q_ in(-1,1)]; [F.box(MA,x-6.6,x-5.4,t-.7,t+.7,z,z+1.6) for t,z in((0,19.8),(-11.6,15.8),(11.6,15.8))]
    # octagon tower with its glass and bronze lantern roof
    G.prism(MA,T,11,21.8); G.prism(MB,inset(T,c,1.04),21.8,22.6); G.prism(MB,inset(T,c,1.02),14.6,15.2); face_windows(G,DK,Polygon(T),1.3,3.0,17.6,20.2)
    r=inset(T,c,.98); G.prism(DK,inset(T,c,.96),22.6,23.4); pyr(G,LAN,r,23.4,c,29.8); 
    for p in r: G.bar(GRD,(*p,23.5),(*c,29.9),.28)
    for k in(.35,.68): q=inset(r,c,1-k); z=23.4+6.4*k+.05; [G.bar(GRD,(*a,z),(*b,z),.18) for a,b in zip(q,q[1:]+q[:1])]
    G.cyl(GRD,*c,28.8,30.8,1.4,1.1,8); G.cyl(GRD,*c,30.6,33.4,.35,.05,6)
    # the lakeside pavilion: curved wall of glass under a white ribbed roof
    rest=all_.difference(old.buffer(.2)).difference(sea.buffer(.2)); rest=[g for g in getattr(rest,'geoms',[rest]) if g.area>60]; pav=[g.simplify(.6) for g in rest]; 
    for g in pav:
        if g.bounds[2]<1115: G.prism(MB,RG(g),0,3.6,PR); continue
        G.prism(WH if g.area<2500 else MA,RG(g),0,10.4,GR); G.prism(MB,RG(g.buffer(.3,join_style=2)),10.4,11.2,GR); face_windows(G,DK,g,1.6,4.2,1.4,3.9,lambda p,n:not all_.buffer(-1.5).contains(Point(p))); face_windows(G,DK,g,1.6,4.2,6.0,8.6,lambda p,n:not all_.buffer(-1.5).contains(Point(p)))
    e=[tuple(p) for p in sea.exterior.coords[:-1]]; cc=(1165.5,-1603.5); far=[p for p in e if math.dist(p,cc)>70]; far.sort(key=lambda p:math.atan2(p[1]-cc[1],p[0]-cc[0])); near=[p for p in e if math.dist(p,cc)<48]; near.sort(key=lambda p:math.atan2(p[1]-cc[1],p[0]-cc[0]))
    fo,fi=line(far),line(near); N=60; top=[[(*[fi(i/N)[k]+(fo(i/N)[k]-fi(i/N)[k])*t for k in(0,1)],14.6+2.4*math.sin(math.pi*min(1,t*.8+.1))) for t in(0,.25,.5,.75,1)] for i in range(N+1)]; G.grid(WH,top,True)
    for i in range(0,N+1,2): [G.bar(MB,(*a[:2],a[2]+.25),(*b[:2],b[2]+.25),.3) for a,b in zip(top[i],top[i][1:])]
    n=lambda i:(lambda p:((p[0]-cc[0])/math.dist(p,cc),(p[1]-cc[1])/math.dist(p,cc)))(fo(i/N)); out=lambda i,d,z:(fo(i/N)[0]+n(i)[0]*d,fo(i/N)[1]+n(i)[1]*d,z)
    zt=top[0][-1][2]; G.grid(WH,[[out(i,0,zt+.02),out(i,1.8,zt),out(i,1.8,11.8),out(i,0,11.8)] for i in range(N+1)],True); G.grid(WH,[[out(i,1.8,zt),out(i,1.8,11.8)] for i in range(N+1)],True); G.grid(GRN,[[out(i,0,11.9),out(i,0,.4)] for i in range(N+1)],True)
    for i in range(0,N+1,5): G.cyl(WH,*out(i,.9,0)[:2],0,11.9,.62,None,10)
    for z in(3.2,6.1,9.0): [G.bar(WH,out(i,.06,z),out(i+1,.06,z),.09) for i in range(N)]
    for i in range(N+1): G.bar(WH,out(i,.06,.4),out(i,.06,11.8),.07)
    G.prism(MA,RG(sea.buffer(-.4)),0,.9); 
    for i,sd in((0,1),(N,-1)): a,b=top[i][0],top[i][-1]; G.quad(MA,(*a[:2],0),(*b[:2],0),b,a); G.quad(MA,a,b,(*b[:2],0),(*a[:2],0)); [G.quad(MA,(p[0],p[1],14.5),(q[0],q[1],14.5),q,p) or G.quad(MA,p,q,(q[0],q[1],14.5),(p[0],p[1],14.5)) for p,q in zip(top[i],top[i][1:])]
    G.grid(MA,[[(*fi(i/N),9),(*fi(i/N),top[i][0][2])] for i in range(N+1)],True)
def adler(G):
    ro,ro2=mat('#a48d85',.75),mat('#907a72',.8); dom=mat('#8f7b74',.5,.5,0,.25); gl=mat('#4c6877',.12,.8); st=mat('#c0b0a6',.85); rf=mat('#a5a29e',.8)
    c=(1741.3,-1742.5); ring12=lambda r,ph=15:[(c[0]+r*math.cos(math.radians(ph+30*k)),c[1]+r*math.sin(math.radians(ph+30*k))) for k in range(12)]; R=24.0
    G.prism(st,ring12(R+7),0,1.2,PAV); G.prism(ro,ring12(R),0,7.4,ro2); G.prism(ro2,ring12(R+.4),6.6,7.6); G.prism(ro,ring12(19.6),7.6,10.6,ro2); G.prism(ro2,ring12(19.9),10.2,10.9)
    for r,z0,z1,rr in((R,0,7.6,.55),(19.6,7.6,10.9,.5)): [G.cyl(ro2,*p,z0,z1+.5,rr,None,6) for p in ring12(r+.1)]
    G.cyl(ro,*c,10.6,13.4,14.2,None,48); G.cyl(ro2,*c,13.0,13.6,14.6,None,48); n,m=48,9; r0,h=13.3,11.2; z0=13.5
    for j in range(m):                                                                           # a dome of stepped copper courses
        a0,a1=j/m*math.pi/2,(j+1)/m*math.pi/2; ra,rb=r0*math.cos(a0),r0*math.cos(a1); za,zb=z0+h*math.sin(a0),z0+h*math.sin(a1); G.cyl(dom,*c,za,zb,ra+.12,max(.02,rb),n)
    G.cyl(dom,*c,z0+h-.1,z0+h+.5,.9,.5,10)
    F=Fr(G,*c,0); F.box(ro,-R-4,-R+3,-6,6,0,8.4,ro2); F.box(DK,-R-4.2,-R-3.9,-3.6,3.6,1.2,6.2); [F.box(ro2,-R-4.6,-R-3.8,t-.5,t+.5,0,8.0) for t in(-4.2,-1.4,1.4,4.2)]; F.steps(st,-R-12,-R-4,-7,7,0,1.3,4,'w')
    # sky pavilion: glass sloping up from the lawn around the lake side
    C=(1741,-1742.4); Ro,Ri=51.6,27.0; N=60; ang=[math.radians(-93+186*i/N) for i in range(N+1)]; at=lambda a,r,z:(C[0]+r*math.cos(a),C[1]+r*math.sin(a),z); hi=lambda i:10.2
    G.grid(gl,[[at(a,Ri+4,10.2),at(a,Ro-1,2.6)] for a in ang],True) ; G.grid(rf,[[at(a,Ri-2,10.2),at(a,Ri+4,10.2)] for a in ang],True); G.grid(st,[[at(a,Ro-1,2.6),at(a,Ro,2.6),at(a,Ro,0)] for a in ang],True); G.grid(ro,[[at(a,Ri-2,10.2),at(a,Ri-2,6)] for a in ang]); 
    for i in range(0,N+1): G.bar(WH if i%4 else WH,at(ang[i],Ri+4,10.35),at(ang[i],Ro-1,2.75),.22 if i%4==0 else .1)
    for k in(.25,.5,.75): [G.bar(WH,at(a,Ri+4+(Ro-Ri-5)*k,10.25-7.6*k),at(b,Ri+4+(Ro-Ri-5)*k,10.25-7.6*k),.08) for a,b in zip(ang,ang[1:])]
    for a in(ang[0],ang[-1]):                                                                    # solid stone ends, cut like wedges
        s=-1 if a<0 else 1; P=[at(a,Ri-3,0),at(a,Ro+.6,0),at(a,Ro+.6,3.2),at(a,Ri+4,11.2),at(a,Ri-3,11.2)]; Q=[(x-(3.2),y,z) for x,y,z in P]; G.add(ro2,P,[(0,1,2,3,4),(4,3,2,1,0)]); G.add(ro2,Q,[(0,1,2,3,4),(4,3,2,1,0)]); [G.quad(ro2,P[i],P[(i+1)%5],Q[(i+1)%5],Q[i]) or G.quad(ro2,Q[i],Q[(i+1)%5],P[(i+1)%5],P[i]) for i in range(5)]
    d=(1814.8,-1741.5); G.cyl(mat('#a8a59c',.8),*d,0,6.2,6.2,None,24); [G.cyl(mat('#cfd3d4',.4,.5),*d,6.2+5.6*math.sin(j/6*math.pi/2),6.2+5.6*math.sin((j+1)/6*math.pi/2),6.3*math.cos(j/6*math.pi/2),max(.02,6.3*math.cos((j+1)/6*math.pi/2)),24) for j in range(6)]; [G.bar(DK,(d[0]-6.35*math.cos(a),d[1],6.2+5.65*math.sin(a)),(d[0]-6.35*math.cos(a+.2),d[1],6.2+5.65*math.sin(a+.2)),.55) for a in(.3,.5,.7,.9,1.1,1.3)]
def fountain(G,jets=1):
    pk,pk2=mat('#d8a99a',.8),mat('#c98f80',.85); wa=mat('#7fb3ad',.08,.8); br=mat('#5c9e8c',.6); foam=mat('#f4fafb',.6,.3,.25); plaza=mat('#cfa697',.9)
    p=big(PG('pool')).simplify(.4); c=(p.centroid.x,p.centroid.y); b=p.bounds; F=Fr(G,*c,.6)
    G.prism(plaza,[F.p(s,t) for s,t in((-78,-62),(-62,-78),(62,-78),(78,-62),(78,62),(62,78),(-62,78),(-78,62))],0,.35); G.prism(LAWN,RG(p.buffer(6.5)),0,.75); G.prism(pk,RG(p.buffer(1.5)),0,1.5); G.prism(wa,RG(p.buffer(-.5)),0,1.62)
    # three stacked basins: 103, 60 and 24 feet across, the top lip 25 feet above the water
    def basin(r,z0,z1,n,w):
        G.cyl(pk2,*c,z0,z1-.6,r*.9,r*.96,n); G.cyl(pk,*c,z1-.6,z1,r*.98,r,n); G.cyl(wa,*c,z1,z1+.06,r-.7,None,n)
        for k in range(n): a=2*math.pi*(k+.5)/n; q=lambda R,z:(c[0]+R*math.cos(a),c[1]+R*math.sin(a),z); jets and k%2==0 and [G.bar(foam,q(r+.1,z1),q(r+.7,(z0+z1)/2),w),G.bar(foam,q(r+.7,(z0+z1)/2),q(r+.9,z0),w*.8)]
    basin(15.7,1.6,4.4,64,.34); basin(9.15,4.4,7.0,48,.28); basin(3.65,7.0,9.3,24,.2)
    for k in range(4):                                                                           # four pairs of bronze seahorses, simplified
        a=math.radians(45+90*k); q=(c[0]+25.5*math.cos(a),c[1]+25.5*math.sin(a)); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0])
        for s in(-1,1): m=(q[0]+v[0]*s*2.2,q[1]+v[1]*s*2.2); G.box(br,m,u,5.2,1.7,1.5,3.0); G.bar(br,(m[0]+u[0]*1.5,m[1]+u[1]*1.5,2.6),(m[0]+u[0]*3.2,m[1]+u[1]*3.2,5.0),.7); G.bar(br,(m[0]+u[0]*3.1,m[1]+u[1]*3.1,5.0),(m[0]+u[0]*4.2,m[1]+u[1]*4.2,4.5),.5); G.bar(br,(m[0]-u[0]*2.2,m[1]-u[1]*2.2,2.4),(m[0]-u[0]*3.8+v[0]*s,m[1]-u[1]*3.8+v[1]*s,3.8),.5)
    if jets:
        def arc(a,b,h,r):
            P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t+4*h*t*(1-t)) for t in[i/8 for i in range(9)]]; [G.bar(foam,x,y,r*(1+.5*i/8)) for i,(x,y) in enumerate(zip(P,P[1:]))]
        def plume(x,y,z,h,r):
            rnd=random.Random(int(x*7+y)); [G.bar(foam,(x,y,z),(x+math.cos(k*2.4)*r*(k/16),y+math.sin(k*2.4)*r*(k/16),z+h*(1-.55*k/16)*(.9+.1*rnd.random())),.42 if k<5 else .28,5) for k in range(17)]
        for k in range(24): a=2*math.pi*k/24; arc((c[0]+20*math.cos(a),c[1]+20*math.sin(a),2.2),(c[0]+10.5*math.cos(a),c[1]+10.5*math.sin(a),6.8),4.2,.16)
        for k in range(16): a=2*math.pi*(k+.5)/16; arc((c[0]+3*math.cos(a),c[1]+3*math.sin(a),9.4),(c[0]+8.4*math.cos(a),c[1]+8.4*math.sin(a),7.1),4.6,.15)
        plume(*c,9.2,30,3.4); [plume(c[0]+33*math.cos(math.radians(90*k)),c[1]+33*math.sin(math.radians(90*k)),1.6,8,1.8) for k in range(4)]
def artinst(G):
    li,li2,li3=mat('#cfc6b3',.8),mat('#bdb39f',.85),mat('#a99f8c',.85); gl=mat('#7fa0ab',.2,.6); tar=mat('#a6a7a3',.9); cop=mat('#979a96',.8); wall=mat('#cdbfa8',.85); con=mat('#a69e92',.9)
    a=PG('ai_all'); main=PG('ai_main').simplify(.6); F=Fr(G,309.3,-276.8,.75); Z=2.2
    # 1893 building
    F.box(li2,-5,64,-54,55,0,Z,PAV); m=Fr(G,309.3,-276.8,.75); m.box(li,4.2,60,-48.2,49.6,0,17.4,tar); m.box(li2,3.6,60.4,-48.8,50.2,15.4,16.0); m.box(li2,3.2,60.6,-49.2,50.6,17.4,18.4,tar)
    for t0,t1 in((-46,-13),(15,47)): m.gable(cop,li,9,26,t0,t1,18.4,3.6,'t',.2,.3); m.box(gl,30,55,t0+2,t1-2,18.4,19.6,WH); m.gable(gl,WH,31,54,t0+3,t1-3,19.6,3.0,'t',.1,.2)
    [m.bar if 0 else None]
    for t0,t1 in((-47,-15.4),(16.8,48.6)):                                                       # Michigan Avenue wings: windows below, blind arches above
        m.wins(DK,'w',4.2,t0,t1,6,3.0,Z+1.6,Z+4.6,.35); m.box(li2,3.7,4.4,t0-1,t1+.9,Z+5.8,Z+6.5)
        for i in range(8): t=t0+(i+.5)*(t1-t0)/8; m.box(li2,3.9,4.4,t-1.45,t+1.45,Z+7.2,Z+10.4); G.cyl(li2,0,0,0,.01,.01) if 0 else [m.box(li2,3.9,4.4,t-1.45*math.sqrt(1-(k/4)**2),t+1.45*math.sqrt(1-(k/4)**2),Z+10.4+k*.36,Z+10.4+(k+1)*.36) for k in range(4)]; [m.box(li3,3.7,4.3,t+s*1.75-.14,t+s*1.75+.14,Z+7.2,Z+10.6) for s in(-1,1)]
        m.box(li3,3.9,4.4,t0-1,t1+.9,Z+12.4,Z+12.7)
    # center: three great arches over five doors, under the pediment
    c=.7; m.box(li,0,30,c-14.6,c+14.6,0,18.0,tar); m.box(li2,-.5,30,c-15.1,c+15.1,18.0,18.9); m.gable(cop,li,-.2,30,c-14.6,c+14.6,18.9,5.8,'s',.7,.7); m.box(li2,-.4,.2,c-14.8,c+14.8,Z+5.9,Z+6.7); m.box(li2,-.4,.2,c-14.8,c+14.8,Z+12.6,Z+13.1)
    def arch(t,w,z0,z1): r=w/2; m.box(DK,-.25,.2,t-r,t+r,z0,z1-r); [m.box(DK,-.25,.2,t-r*math.sqrt(1-(k/6)**2),t+r*math.sqrt(1-(k/6)**2),z1-r+k*r/6,z1-r+(k+1)*r/6) for k in range(6)]
    [arch(c+k*5.4,2.7,Z+.6,Z+5.0) for k in range(-2,3)]; [arch(c+k*4.7,3.3,Z+7.0,Z+12.4) for k in(-1,0,1)]; [m.cols(li,'t',-.5,c+k*4.7-2.35,c+k*4.7+2.35,2,Z+6.7,Z+12.6,.3) for k in(-1,0,1)]; [m.box(li2,-.3,.2,c+s*11.2-2.4,c+s*11.2+2.4,Z+9.2,Z+12) for s in(-1,1)]
    G.cyl(li2,*m.p(0,c),25.2,27.4,.9,.7,10); m.steps(li2,-15,-.4,c-13,c+13,0,Z+.5,7,'w')
    for s in(-1,1):                                                                              # the two bronze lions
        x,t=-9.5,c+s*15.4; m.box(li2,x-3.4,x+3.4,t-1.5,t+1.5,0,Z+.7); q=lambda ds,z:m.q(x+ds,t,Z+.7+z); [G.bar(PAT,m.q(x+dx,t+dt,Z+.7),m.q(x+dx,t+dt,Z+2.3),.28) for dx in(-1.7,1.5) for dt in(-.45,.45)]; G.bar(PAT,q(-1.8,2.3),q(1.8,2.2),.72,8); G.bar(PAT,q(-1.5,2.5),q(-2.3,3.4),.85,8); G.bar(PAT,q(-2.2,3.3),q(-3.1,3.3),.5,8); G.bar(PAT,q(1.8,2.4),q(2.8,1.4),.16)
    # gallery range beside the tracks, and the bridge of galleries over them
    r1=a.intersection(BX(364,-388,385.7,-161)).difference(main.buffer(.3)); r1=big(r1).simplify(.6); G.prism(li2,RG(r1),0,13.6,tar); G.prism(li3,RG(r1.buffer(.35,join_style=2)),13.0,13.9,tar); face_windows(G,gl,r1,2.4,6,4,9.5,lambda p,n:abs(n[0])>.7)
    for y0,y1 in((-384,-335),(-222,-166)): G.box(gl,(375.5+(0 if y0<-300 else -1),(y0+y1)/2),(0,1),y1-y0,9,13.9,15.2)
    br=big(a.intersection(BX(383,-284,446,-264))).simplify(.5); G.prism(li,RG(br),6.2,15.4,tar); G.prism(li2,RG(br.buffer(.3,join_style=2)),14.8,15.8,tar); G.box(gl,(414,-274.4),(1,.01),56,7,15.8,17.0)
    [G.box(li3,(x,-274),(0,1),17,1.2,0,6.4) for x in(398,414,430)]
    # east side: older galleries around the garden court
    mod=PG('ai_modern'); se=PG('ai_se'); pavl=PG('ai_pav'); e=a.intersection(BX(445,-400,560,-150)).difference(unary_union([mod.buffer(.3),se.buffer(.2),pavl.buffer(.2)])); e=big(e.buffer(-.4).buffer(.4)); G.prism(li2,RG(e.simplify(.5)),0,14.2,tar); G.prism(li3,RG(e.simplify(.5).buffer(.3,join_style=2)),13.6,14.8,tar); face_windows(G,gl,e.simplify(.8),2.2,6.5,3.4,8.8)
    G.box(gl,(467,-345),(.01,1),80,16,14.8,16.6); G.box(li,(503,-234),(1,.01),36,30,14.8,20.4); G.prism(LAWN,D['ai_all'][1],0,.8); [G.cyl(mat('#5f9a55',.95),475.5+31*i,-283+22*j,.8,7,3.4,2.0,8) for i in(0,1) for j in(0,1)]; G.box(mat('#7fb9c4',.1,.8),(491.6,-272.5),(1,.01),13,9,.8,1.1)
    # southeast building: concrete with a long wall of glass sloping to Columbus Drive
    s=se.simplify(1.0); w=big(s.intersection(BX(480,-400,528,-290))); G.prism(con,RG(w),0,17.5,tar); G.prism(con,RG(w.buffer(.3)),17.5,18.2,tar); b=[(528,-296,17.5),(528,-370,17.5),(550,-370,6),(550,-296,6)]; mg=mat('#5d7480',.1,.8); G.add(mg,b,[(0,1,2,3),(3,2,1,0)][:1]); G.add(mg,b,[(3,2,1,0)]); G.quad(mg,(550,-370,0),(550,-296,0),(550,-296,6),(550,-370,6)); [G.add(mg,[(528,y,0),(550,y,0),(550,y,6),(528,y,17.5)],[(0,1,2,3),(3,2,1,0)]) for y in(-296,-370)]
    [G.bar(WH,(528,-296-k*6.17,17.6),(550.1,-296-k*6.17,6.1),.12) for k in range(13)]; [G.bar(WH,(528+22*k,-296,17.6-11.5*k),(528+22*k,-370,17.6-11.5*k),.12) for k in(.25,.5,.75,1)]; face_windows(G,mg,w,3.0,7,3,8,lambda p,n:n[0]<.5)
    # Modern Wing: glass and limestone under a thin white roof that floats on slim columns
    mw=big(mod.simplify(.6)); G.prism(wall,RG(mw),0,14.6,WH); G.prism(wall,RG(mw.buffer(.2,join_style=2)),14.6,15.4,WH); face_windows(G,gl,mw,4.6,5.2,1.0,13.4,lambda p,n:abs(n[1])>.7 and p[1]>-170 or n[0]<-.7 and p[1]>-240); G.box(gl,(456,-205),(.012,1),86,8,15.4,17.4)
    G.box(wall,(441.5,-174),(0,1),21,8,0,17.8); G.box(gl,(452,-159),(1,0),14,8,14.6,18.6)
    P=pavl.simplify(.6); G.prism(gl,RG(P.buffer(-.8)),0,15.6,WH); q=P.bounds; W=Fr(G,(q[0]+q[2])/2,(q[1]+q[3])/2,.9); hs,ht=(q[2]-q[0])/2-.4,(q[3]-q[1])/2-.6
    for s0 in(-hs,hs): W.box(wall,s0-1.2,s0+1.2,-ht,ht,0,16.2)
    for t0 in(ht,-ht): [W.box(WH,-hs+2+i*(2*hs-4)/40-.09,-hs+2+i*(2*hs-4)/40+.09,t0-.5,t0+.7,1,15.4) for i in range(41)]; [W.box(WH,-hs+1,hs-1,t0-.4,t0+.75,z,z+.25) for z in(5.4,10.4,15.2)]
    r=PG('ai_roof').bounds; X0,X1,Y0,Y1=r[0]-1,r[2]+1,r[1]-1,r[3]+1; zr=19.4; [G.box(WH,((X0+X1)/2,y),(1,.012),X1-X0,.55,zr,zr+.7) for y in[Y0+k*(Y1-Y0)/46 for k in range(47)]]; [G.box(WH,(x,(Y0+Y1)/2),(-.012,1),Y1-Y0,.7,zr-.5,zr) for x in[X0+.4+k*(X1-X0-.8)/8 for k in range(9)]]; [G.box(WH,((X0+X1)/2,y),(1,.012),X1-X0,.8,zr-.2,zr+.9) for y in(Y0,Y1)]; [G.box(WH,(x,(Y0+Y1)/2),(-.012,1),Y1-Y0,.8,zr-.2,zr+.9) for x in(X0,X1)]
    for x in[X0+3+k*(X1-X0-6)/5 for k in range(6)]: [G.cyl(WH,x,y,0,zr-.4,.34,None,8) for y in(Y0+2,Y1-2)]
ALL={'field':(field,(891,-1758,8)),'shedd':(shedd,(1168,-1604,6)),'adler':(adler,(1748,-1742,4)),'fountain':(fountain,(731.5,-694,6)),'art':(artinst,(433,-277,5))}
ZONE={'field':['field'],'shedd':['shedd_all'],'adler':['adler','doane'],'fountain':[],'art':['ai_all','ai_main','ai_modern','ai_se','ai_pav','ai_roof']}
if __name__=='__main__':
    import sys
    k,az,el,wd,w,h,out,sm=sys.argv[1],*map(float,sys.argv[2:5]),*map(int,sys.argv[5:7]),sys.argv[7],int(sys.argv[8]); G=Mesh(); f,c=ALL[k]; f(G); o=G.make(k); print('faces',sum(len(x.data.polygons) for x in o)); g=Mesh(); g.quad(mat('#a9c98e',.95),(-3000,-5000,-.05),(6000,-5000,-.05),(6000,4000,-.05),(-3000,4000,-.05)); g.make('g'); scene(None,c,az,el,wd,w,h,out,sm)
