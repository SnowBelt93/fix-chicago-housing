"""Streets with paint, trees, cars, trains, boats and bridges. Many small things are merged into one mesh per kind, with color stored on the points."""
from skin import *
import random,json
def rgb(c): return lin(c)[:3]
def vmat(name,rough=.7,spec=.35,jit=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; b=N['Principled BSDF']; a=N.new('ShaderNodeVertexColor'); a.layer_name='Col'; m.node_tree.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; return m
class Kit:
    """one small model: triangles with a color per point; color None = takes the color of each copy"""
    def __init__(s): s.v=[]; s.f=[]; s.c=[]
    def poly(s,pts,faces,c):
        n=len(s.v); s.v+=pts; s.c+=[c]*len(pts)
        for f in faces:
            for i in range(1,len(f)-1): s.f.append((n+f[0],n+f[i],n+f[i+1]))
    def box(s,x0,x1,y0,y1,z0,z1,c,tx=0,ty=0):
        s.poly([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0+tx,y0+ty,z1),(x1-tx,y0+ty,z1),(x1-tx,y1-ty,z1),(x0+tx,y1-ty,z1)],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    def cone(s,x,y,z0,z1,r0,r1,n,c): s.poly([(x+r*math.cos(2*math.pi*k/n),y+r*math.sin(2*math.pi*k/n),z) for r,z in((r0,z0),(r1,z1)) for k in range(n)],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],c)
def scatter(kit,P,mat_,name,cols=None):
    """P: rows of x,y,z,turn,scale; cols: row colors for points whose color is None"""
    if not len(P): return
    P=np.asarray(P,dtype=np.float64); V_=np.array(kit.v); F_=np.array(kit.f); n,m=len(P),len(V_); c,s=np.cos(P[:,3]),np.sin(P[:,3]); k=P[:,4]
    X=(V_[None,:,0]*c[:,None]-V_[None,:,1]*s[:,None])*k[:,None]+P[:,0,None]; Y=(V_[None,:,0]*s[:,None]+V_[None,:,1]*c[:,None])*k[:,None]+P[:,1,None]; Z=V_[None,:,2]*k[:,None]+P[:,2,None]
    co=np.stack([X,Y,Z],-1).reshape(-1,3); fi=(F_[None]+np.arange(n)[:,None,None]*m).reshape(-1)
    C=np.ones((n,m,4)); 
    for j,cc in enumerate(kit.c): C[:,j,:3]=np.asarray(cols)[:,:3] if cc is None else (np.asarray(cols)[:,:3]*cc if isinstance(cc,float) else rgb(cc))
    me=bpy.data.meshes.new(name); me.vertices.add(n*m); me.vertices.foreach_set('co',co.ravel()); nf=len(fi)//3; me.loops.add(len(fi)); me.loops.foreach_set('vertex_index',fi.astype(np.int32)); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,len(fi),3,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(nf,3,dtype=np.int32)); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',C.reshape(-1)); me.update(calc_edges=True); me.materials.append(mat_); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def quads(Q,z,m,name):
    if not Q: return
    a=np.asarray(Q,dtype=np.float64).reshape(-1,4,2); co=np.concatenate([a,np.full((len(a),4,1),z)],-1).reshape(-1,3); n=len(a); me=bpy.data.meshes.new(name); me.vertices.add(n*4); me.vertices.foreach_set('co',co.ravel()); me.loops.add(n*4); me.loops.foreach_set('vertex_index',np.arange(n*4,dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(n,4,dtype=np.int32)); me.update(calc_edges=True); me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
Z=dict(land=0,garden=1.27,path=1.32,walk=1.5,svc=1.42,lot=1.46,road=1.56,paint=1.64,yard=.35)
ASPH='#7d8288'
def streets(D):
    G=Sk(); A=mat(ASPH,.92,.2); W=mat('#d2cec3',.9); 
    for k,m in(('yard',mat('#a99e8f',.95)),('garden',mat('#7fae62',.95)),('path',mat('#ddd4bf',.92)),('svc',mat('#8f9296',.92,.2)),('lot',mat('#878b90',.92,.2)),('walk',W),('road',A)):
        for r in D[k]: G.flat(m,Polygon(r[0],r[1:]).buffer(0),Z[k])
    for k in('walk','road'):                                                                      # a little thickness so nothing floats
        for r in D[k]:
            for q in r: [G.quad(W if k=='walk' else A,(*a,Z[k]-.9),(*b,Z[k]-.9),(*b,Z[k]),(*a,Z[k])) for a,b in zip(q,q[1:]+q[:1])]
    G.make('streets'); quads(D['paint']['w'],Z['paint'],mat('#f2f2ee',.8,.2),'white'); quads(D['paint']['y'],Z['paint'],mat('#e6b93c',.8,.2),'yellow')
    courts(D['courts']); import life; tracks(life.world()['tracks'])
def courts(C):
    G=Mesh(); wh=mat('#f4f4f0',.8); col={'tennis':('#4d7fa3','#5d9a6c'),'pickleball':('#4d7fa3','#5d9a6c'),'basketball':('#b06f56','#8b5a49'),'beachvolleyball':('#e3d3ab','#e3d3ab'),'soccer':('#78b159','#78b159'),'running':('#b5604c','#b5604c'),'athletics':('#b5604c','#b5604c')}
    for ci,(r,s,l) in enumerate(C):
        dz=ci%61*.0006
        P=Polygon(r).buffer(0); s=s.split(';')[0]
        if P.is_empty or P.geom_type!='Polygon': continue
        if s in('baseball','softball'):
            q=[tuple(p) for p in r]; c=P.centroid; e=list(P.exterior.coords)[:-1]                       # home plate is the sharpest corner
            def ang(i): a,b,d=e[i-1],e[i],e[(i+1)%len(e)]; u,v=(a[0]-b[0],a[1]-b[1]),(d[0]-b[0],d[1]-b[1]); n=math.hypot(*u)*math.hypot(*v) or 1; return math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])/n)))
            h=e[min(range(len(e)),key=ang)]; d=math.hypot(c.x-h[0],c.y-h[1]) or 1; a=math.atan2(c.y-h[1],c.x-h[0]); k=18.4; at=lambda r_,t:(h[0]+r_*math.cos(a+t),h[1]+r_*math.sin(a+t)); fan=[h]+[at(28,-math.pi/4+i*math.pi/24) for i in range(13)]; F_=Polygon(fan).intersection(P.buffer(1)); G.prism(mat('#7ab35c',.95),[list(P.exterior.coords)[:-1]],1.2,1.3+dz)
            if F_.geom_type=='Polygon' and F_.area>40: G.prism(mat('#c79a6b',.95),[list(F_.exterior.coords)[:-1]],1.2,1.36+dz); G.prism(mat('#7ab35c',.95),[at(4,0),at(k*.98,-math.pi/4*.72),at(k*1.18,0),at(k*.98,math.pi/4*.72)],1.2,1.41+dz)
            continue
        a,b=col.get(s,('#86b567','#86b567')); m=mat(a,.9)
        if s in('running','athletics') and l=='track': 
            i=P.buffer(-8); G.prism(m,RG(P),1.2,1.33+dz); [G.prism(mat('#78b159',.95),RG(g),1.2,1.38+dz) for g in getattr(i,'geoms',[i]) if g.geom_type=='Polygon' and g.area>50]; continue
        G.prism(mat(b,.9),RG(P),1.2,1.33+dz); i=P.buffer(-max(1.2,P.area**.5*.06),join_style=2)
        if i.is_empty or i.geom_type!='Polygon' or s=='beachvolleyball': continue
        G.prism(m,RG(i),1.2,1.37+dz); o=i.difference(i.buffer(-.32,join_style=2)); [G.prism(wh,RG(g),1.2,1.42+dz) for g in getattr(o,'geoms',[o]) if g.geom_type=='Polygon']
        q=list(i.minimum_rotated_rectangle.exterior.coords)[:4]; e=(q[0],q[1],q[2],q[3]) if math.dist(q[0],q[1])>math.dist(q[1],q[2]) else (q[1],q[2],q[3],q[0]); m0=((e[0][0]+e[1][0])/2,(e[0][1]+e[1][1])/2); m1=((e[2][0]+e[3][0])/2,(e[2][1]+e[3][1])/2); L=math.dist(m0,m1); u=((m1[0]-m0[0])/L,(m1[1]-m0[1])/L); G.box(wh,((m0[0]+m1[0])/2,(m0[1]+m1[1])/2),u,L,.32,1.2,1.42+dz)
    G.make('courts')
def tracks(T):
    t,r=[],[]
    for l in T:
        for a,b in zip(l,l[1:]):
            d=math.dist(a,b)
            if d<.3: continue
            n=(-(b[1]-a[1])/d,(b[0]-a[0])/d); s=lambda o,w:[a[0]+n[0]*(o+w),a[1]+n[1]*(o+w),a[0]+n[0]*(o-w),a[1]+n[1]*(o-w),b[0]+n[0]*(o-w),b[1]+n[1]*(o-w),b[0]+n[0]*(o+w),b[1]+n[1]*(o+w)]; t.append(s(0,1.3)); r+=[s(-.72,.13),s(.72,.13)]
    quads(t,1.66,mat('#85776a',.95),'ties'); quads(r,1.75,mat('#4e4d4d',.5,.5),'rails')
# ------------------------------------------------------------------ trees, cars, boats, trains
ICO=1
def ico(n=1):
    t=(1+5**.5)/2; v=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]; f=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]; N=lambda p:(lambda l:tuple(x/l for x in p))(math.sqrt(sum(x*x for x in p))); v=[N(p) for p in v]
    for _ in range(n):
        c={}; g=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in c: v.append(N(tuple((x+y)/2 for x,y in zip(v[a],v[b])))); c[k]=len(v)-1
            return c[k]
        for a,b,d in f: x,y,z=mid(a,b),mid(b,d),mid(d,a); g+=[(a,x,z),(b,y,x),(d,z,y),(x,y,z)]
        f=g
    return v,f
LEAF={'summer':['#5f9a4b','#6da656','#548f47','#7bb062'],'spring':['#8cc268','#a5cf78','#f0b9c8','#7fb85f'],'fall':['#d98b3a','#c9562f','#e3b343','#a8763a'],'winter':None}
def trees(T,season='summer',near=None):
    rn=random.Random(3); tr='#6d5a48'; v,f=ico(ICO); cl=LEAF[season]
    for k in range(4):
        P=[t for t in T if t[3]==k]; K=Kit(); K.cone(0,0,0,3.2,.32,.2,5,tr)
        if cl:
            for x,y,z,r,sh in (((0,0,5.6,3.3,1.0),(1.5,.6,4.6,2.1,.93),(-1.2,-1,4.8,2.2,.95)),((0,0,5.2,3.0,1.0),(.6,-1.3,6.6,2.0,1.06)),((0,0,6.2,2.7,1.0),(.2,.2,4.2,2.5,.92),(-.2,.1,8.0,1.7,1.07)),((0,0,5.0,3.5,1.0),(-1.6,.7,5.9,2.0,1.05),(1.4,-1,5.5,2.1,.97)))[k]: K.poly([(x+a*r*(.9+rn.random()*.2),y+b*r*(.9+rn.random()*.2),z+c*r*.86*(.9+rn.random()*.2)) for a,b,c in v],f,float(sh))
        else:
            K.cone(0,0,3.2,8.4,.2,.05,4,tr)
            for j in range(26):                                                                   # bare branches
                a=j*2.4+k; h=2.6+j*.17; r=(3.0-j*.055)*(.85+rn.random()*.3); u=(math.cos(a),math.sin(a)); e=(u[0]*r,u[1]*r,h+1.5+rn.random()*1.3); K.poly([(0,0,h),(-u[1]*.17+u[0]*r*.5,u[0]*.17+u[1]*r*.5,h+.9),e,(u[1]*.17+u[0]*r*.5,-u[0]*.17+u[1]*r*.5,h+.9)],[(0,1,2,3)],'#7d6a58')
                for t in(-1,1): b=a+t*.6; m=(u[0]*r*.55,u[1]*r*.55,h+1); K.poly([m,(m[0]+.12,m[1]+.12,m[2]+.1),(m[0]+math.cos(b)*r*.5,m[1]+math.sin(b)*r*.5,m[2]+1.3)],[(0,1,2)],'#8a7866')
        pal=[rgb(c) for c in cl] if cl else [rgb(tr)]*4; C=[]
        for t in P: q=pal[(k+int(t[0]*7+t[1]*3))%4]; j=.88+rn.random()*.24; C.append([min(1,x*j) for x in q])
        scatter(K,[(t[0],t[1],1.0,rn.random()*6.28,t[2]*.92) for t in P],vmat('leaf',.9,.15),'trees',C)
CAR=['#eceeee','#d5d8da','#a9aeb3','#5a5f64','#2b2e31','#1f2123','#b23a33','#2f5f9a','#7f8d98','#efefec','#3d4a57','#8a2f2b','#e2c15a','#c9c4b6']
def cars(C,k=1.18):
    b=Kit(); b.box(-2.3,2.3,-.95,.95,.35,1.0,None,.12,.08); b.box(-1.35,1.05,-.84,.84,1.0,1.62,'#27313a',.42,.12); b.box(-1.0,.62,-.74,.74,1.6,1.66,None); [b.box(x-.33,x+.33,s*.93-.1,s*.93+.1,0,.62,'#1c1d1f') for x in(-1.45,1.45) for s in(-1,1)]; b.box(2.2,2.34,-.75,.75,.6,.82,'#f6f1da'); b.box(-2.34,-2.2,-.75,.75,.6,.82,'#a3322c')
    u=Kit(); u.box(-6,6,-1.28,1.28,.4,3.1,'#e9ebeb',.1,.06); u.box(-5.7,5.8,-1.31,1.31,1.5,2.5,'#2a3640'); u.box(-6.02,6.02,-1.3,1.3,.7,1.05,'#2b5da0'); u.box(-3,1,-.8,.8,3.1,3.4,'#cfd3d4'); [u.box(x-.5,x+.5,s*1.25-.1,s*1.25+.1,0,.95,'#1c1d1f') for x in(-3.6,3.7) for s in(-1,1)]
    t=Kit(); t.box(-3.9,1.6,-1.2,1.2,.8,3.5,'#eceae4'); t.box(1.75,3.9,-1.1,1.1,.5,2.5,None,.3,.1); t.box(2.9,3.7,-1.0,1.0,1.6,2.4,'#27313a'); [t.box(x-.48,x+.48,s*1.1-.12,s*1.1+.12,0,.95,'#1c1d1f') for x in(-2.7,2.8) for s in(-1,1)]
    for q,n in((b,'car'),(u,'bus'),(t,'truck')): P=[c for c in C if c[3]==n]; scatter(q,[(c[0],c[1],c[5] if len(c)>5 and c[5]!='m' else Z['road'],c[2],k if n=='car' else 1.05) for c in P],vmat('paintwork',.32,.6),n,[rgb(CAR[c[4]]) for c in P])
def boats(B,season='summer',live=None):
    if season=='winter': return
    w='#f3f4f2'; m=Kit(); hull=[(-4.6,-1.5),(2.2,-1.5),(5.2,0),(2.2,1.5),(-4.6,1.5)]; H=lambda K,p,z0,z1,c,s=.86:K.poly([(x*s,y*s,z0) for x,y in p]+[(x,y,z1) for x,y in p],[tuple(range(len(p),2*len(p)))]+[(i,(i+1)%len(p),len(p)+(i+1)%len(p),len(p)+i) for i in range(len(p))],c)
    H(m,hull,0,1.3,w); m.box(-3.6,1.2,-1.0,1.0,1.3,2.5,w,.5,.15); m.box(-2.6,1.0,-1.03,1.03,1.65,2.2,'#2a3a48',.35,.1); m.box(-4.4,-3.6,-1.1,1.1,1.3,1.5,'#b98d62')
    s=Kit(); H(s,[(-4.8,-1.1),(1.5,-1.4),(5.2,0),(1.5,1.4),(-4.8,1.1)],0,1.1,w); s.box(-2.2,1.6,-.75,.75,1.1,1.7,'#dfe4e6',.3,.1); s.cone(.7,0,1.1,13.5,.13,.07,5,'#c9ced1'); s.box(-3.6,.6,-.16,.16,2.1,2.5,'#2f4f86'); 
    for q,n in((m,'motor'),(s,'sail')): scatter(q,[(b[0],b[1],.7,b[2],b[4]) for b in B if b[3]==n],vmat('hull',.4,.5),n,[rgb(w)]*sum(b[3]==n for b in B))
    f=Kit(); H(f,[(-5.2,-1.3),(1.5,-1.6),(5.8,0),(1.5,1.6),(-5.2,1.3)],0,1.2,w); f.cone(.8,0,1.2,16,.13,.07,5,'#c9ced1'); f.poly([(.6,.1,2.4),(-4.6,1.2,2.6),(.7,0,15.6)],[(0,1,2)],'#fbfbf8'); f.poly([(1.0,0,2.2),(5.4,-.2,1.6),(.9,0,13.5)],[(0,1,2)],'#f4f5f2')
    if live: return                                                                              # the page draws these
    rn=random.Random(12); P=[]; 
    while len(P)<30:
        x,y=1500+rn.random()*1900,-1500+rn.random()*3000
        if (x>2500 or y<880) and not(1480<x<2420 and 960<y<1700) and x>1330+max(0,(y+200))*.35 and x+y*.2>1500: P.append((x,y,.7,rn.gauss(2.4,.5),1.25+rn.random()*.5))
    scatter(f,P,vmat('hull',.4,.5),'sails',[rgb(w)]*len(P))
    t=Kit(); H(t,[(-17,-3.6),(11,-3.6),(18,0),(11,3.6),(-17,3.6)],0,1.9,w); t.box(-15,8,-3.1,3.1,1.9,4.2,'#e9ecec',.3,.1); t.box(-14.5,7.6,-3.14,3.14,2.5,3.7,'#34495a'); t.box(-15,6,-3.3,3.3,4.2,4.5,'#2b5da0'); [t.box(x,x+.9,s-1.0,s+1.0,4.5,5.1,'#e6b93c') for x in range(-13,4,2) for s in(-1.6,1.6)]
    scatter(t,[(270,742,.7,2.9,1),(-250,560,.7,3.35,.95),(1010,650,.7,.33,1),(-745,120,.7,1.6,.9),(1930,1160,.7,.02,1.3),(1700,985,.7,3.16,1.35)],vmat('hull',.4,.5),'tour',[rgb(w)]*6)
def walk_line(l,s):
    for a,b in zip(l,l[1:]):
        d=math.dist(a,b)
        if s<=d and d>0: u=((b[0]-a[0])/d,(b[1]-a[1])/d); return(a[0]+u[0]*s,a[1]+u[1]*s,math.atan2(u[1],u[0]))
        s-=d
def trains(D):
    si='#d3d8db'; c=Kit(); c.box(-7.1,7.1,-1.38,1.38,.75,3.7,si,.05,.06); c.box(-6.7,6.7,-1.41,1.41,1.95,2.9,'#26333d'); c.box(-7.12,7.12,-1.4,1.4,1.15,1.4,'#2b5da0'); c.box(-6.6,6.6,-1.0,1.0,3.7,3.95,'#aab0b4',.3,.2); [c.box(x-1.2,x+1.2,-1.1,1.1,.1,.75,'#3a3c3f') for x in(-4.6,4.6)]
    m=Kit(); m.box(-12.6,12.6,-1.52,1.52,.9,4.7,'#cfd5d8',.05,.08); m.box(-12,12,-1.55,1.55,1.5,2.3,'#25313a'); m.box(-12,12,-1.55,1.55,3.1,3.8,'#25313a'); m.box(-12.62,12.62,-1.54,1.54,2.5,2.9,'#2b5da0'); m.box(-12,12,-1.1,1.1,4.7,4.9,'#a4abb0',.2,.2); [m.box(x-1.5,x+1.5,-1.2,1.2,.1,.9,'#3a3c3f') for x in(-9,9)]
    rn=random.Random(5); ln=lambda l:sum(math.dist(a,b) for a,b in zip(l,l[1:]))
    def run(L,n,car,gap,count,sep):
        P=[]; used=[]; L=[l for l in L if ln(l)>n*gap+4]; rn.shuffle(L)
        for l in L:
            if len(used)>=count: break
            s0=2+rn.random()*max(0,ln(l)-n*gap-4); q=walk_line(l,s0+n*gap/2)
            if not q or any(math.dist(q[:2],u)<sep for u in used): continue
            used.append(q[:2]); [P.append((p[0],p[1],0,p[2],1)) for k in range(n) for p in [walk_line(l,s0+(k+.5)*gap)] if p]
        return P
    e=run(D['el'],8,c,14.7,9,330)+run(D['el'],4,c,14.7,8,260); scatter(c,[(x,y,7.95,a,s) for x,y,_,a,s in e],vmat('metal',.35,.6),'L',[rgb(si)]*len(e)); r=run(D['tracks'],7,m,25.7,16,60)+run(D['tracks'],4,m,25.7,16,40); scatter(m,[(x,y,1.75,a,s) for x,y,_,a,s in r],vmat('metal',.35,.6),'metra',[rgb(si)]*len(r)); print('trains',len(e)//6,len(r)//6)
def bridges(D):
    G=Mesh(); mr,mr2=mat('#7a3a34',.6),mat('#63302b',.65); st=mat('#5f6f7a',.6)
    for x0,y0,x1,y1,w,n in D['bridges']:
        L=math.dist((x0,y0),(x1,y1)); u=((x1-x0)/L,(y1-y0)/L); v=(-u[1],u[0]); c=((x0+x1)/2,(y0+y1)/2); L+=8
        for s in(-1,1):
            o=(c[0]+v[0]*s*(w/2+3.2),c[1]+v[1]*s*(w/2+3.2)); G.box(mr2,o,u,L,.7,.5,1.7); G.box(mr,o,u,L,.28,2.7,2.95); [G.box(mr,(o[0]+u[0]*q,o[1]+u[1]*q),u,.22,.22,1.7,2.8) for q in[-L/2+i*2.4 for i in range(int(L/2.4)+1)]]; p=(c[0]+v[0]*s*(w/2+1.6),c[1]+v[1]*s*(w/2+1.6)); G.box(mat('#d2cec3',.9),p,u,L,3.1,.8,1.6)
            [G.box(mr2,(o[0]+u[0]*e*(L/2-4),o[1]+u[1]*e*(L/2-4)),u,6,1.5,.4,2.4) for e in(-1,1)]
        G.box(mr2,c,u,.35,w+6,1.58,1.72)
    for x0,y0,x1,y1 in D['rbridges']:
        L=math.dist((x0,y0),(x1,y1)); u=((x1-x0)/L,(y1-y0)/L); v=(-u[1],u[0]); c=((x0+x1)/2,(y0+y1)/2); [G.box(st,(c[0]+v[0]*s*2.6,c[1]+v[1]*s*2.6),u,L+4,.45,1.2,2.9) for s in(-1,1)]
    G.make('bridges')
