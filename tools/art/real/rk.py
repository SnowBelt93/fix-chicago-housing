"""Clay kit in real meters: x east, y north, z up."""
import bpy, math, numpy as np
from mathutils import Vector as V
import mapbox_earcut as EC
M={}
def mat(c,r=.8,spec=.3,emit=0,metal=0):
    k=f'{c}|{r}|{spec}|{emit}|{metal}'
    if k in M: return M[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; h=c.lstrip('#'); s=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4; col=[s(int(h[i:i+2],16)/255) for i in(0,2,4)]+[1]
    b.inputs['Base Color'].default_value=col; b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    if emit: b.inputs['Emission Color'].default_value=col; b.inputs['Emission Strength'].default_value=emit
    M[k]=m; return m
class Mesh:
    """Collects quads by material, then makes one object per material."""
    def __init__(s): s.d={}; s.seen=set()
    def add(s,m,vs,fs):
        k=lambda q:frozenset((round(vs[i][0],3),round(vs[i][1],3),round(vs[i][2],3)) for i in q); keep=[]
        for q in fs:                                                                         # never the same face twice: Cycles would shade one of them black
            z=k(q)
            if z not in s.seen: s.seen.add(z); keep.append(q)
        fs=keep; v,f=s.d.setdefault(m.name,([],[])); n=len(v); v+=[tuple(p) for p in vs]; f+=[tuple(n+i for i in q) for q in fs]
    def quad(s,m,*p): s.add(m,p,[(0,1,2,3)])
    def prism(s,m,rings,z0,z1,top=None):
        if not isinstance(rings[0][0],(list,tuple)): rings=[rings]
        flat=[p for r in rings for p in r]; N=len(flat); t=EC.triangulate_float64(np.array([p[:2] for p in flat],dtype=np.float64),np.cumsum([len(r) for r in rings]).astype(np.uint32)).reshape(-1,3)
        up=[]
        for a,b,c in t.tolist():
            A,B,C=flat[a],flat[b],flat[c]; up.append((a,b,c) if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])>0 else (a,c,b))
        s.add(top or m,[(p[0],p[1],z1) for p in flat],up)
        for r in rings:
            ar=sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r))); q=r if (ar>0)==(r is rings[0]) else r[::-1]
            for a,b in zip(q,q[1:]+q[:1]): s.quad(m,(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1))
    def box(s,m,c,u,l,w,z0,z1):
        """box centered at c, long side l along unit vector u, width w"""
        n=(-u[1],u[0]); P=[(c[0]+a*u[0]*l/2+b*n[0]*w/2,c[1]+a*u[1]*l/2+b*n[1]*w/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; s.prism(m,P,z0,z1)
    def cyl(s,m,x,y,z0,z1,r,r2=None,n=10):
        r2=r if r2 is None else r2; a=[2*math.pi*k/n for k in range(n)]; vs=[(x+r*math.cos(t),y+r*math.sin(t),z0) for t in a]+[(x+r2*math.cos(t),y+r2*math.sin(t),z1) for t in a]; s.add(m,vs,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))])
    def bar(s,m,a,b,r,n=6):
        a,b=V(a),V(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); vs=[p+u*r*math.cos(2*math.pi*k/n)+w*r*math.sin(2*math.pi*k/n) for p in(a,b) for k in range(n)]; s.add(m,vs,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)])
    def grid(s,m,P,flip=False):
        """P[i][j] points -> surface"""
        a,b=len(P),len(P[0]); vs=[p for r in P for p in r]; f=[(i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)]; s.add(m,vs,[q[::-1] for q in f] if flip else f)
    def make(s,name='o',smooth=()):
        out=[]
        for k,(v,f) in s.d.items():
            me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); me.materials.append(bpy.data.materials[k]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); out.append(o)
        return out
def line(pts):
    """polyline by arc length: returns f(u), u in 0..1"""
    d=[0]
    for a,b in zip(pts,pts[1:]): d.append(d[-1]+math.dist(a,b))
    def f(u):
        q=max(0,min(1,u))*d[-1]
        for i in range(len(pts)-1):
            if q<=d[i+1]+1e-9: t=(q-d[i])/max(1e-9,d[i+1]-d[i]); return (pts[i][0]+(pts[i+1][0]-pts[i][0])*t,pts[i][1]+(pts[i+1][1]-pts[i][1])*t)
        return pts[-1]
    f.L=d[-1]; return f
def smooth(pts,k=2):
    for _ in range(k): pts=[pts[0]]+[q for a,b in zip(pts,pts[1:]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]+[pts[-1]]
    return pts
def split(ring,a,b):
    """the two sides of a ring between its corners nearest a and b"""
    i=min(range(len(ring)),key=lambda k:math.dist(ring[k],a)); j=min(range(len(ring)),key=lambda k:math.dist(ring[k],b)); n=len(ring); go=lambda i,j:[ring[(i+k)%n] for k in range((j-i)%n+1)]; return go(i,j),go(j,i)[::-1]
def scene(cam,target,az,el,width,w,h,out,samples=48,sun=(-50,46),fov=None,bg='#dfe8ee'):
    sc=bpy.context.scene; a,e=math.radians(az),math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); c.type='ORTHO'; c.ortho_scale=width; c.clip_end=60000; o.location=V(target)+d*9000; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); sc.camera=o
    if len(sun)==2: sun=(sun,3.0,(1,.95,.87),(.80,.88,1),.6)
    (sa,se_),en,co,sky,ss=sun; s=bpy.data.lights.new('s','SUN'); s.energy=en; s.angle=.05; s.color=co; so=bpy.data.objects.new('s',s); sc.collection.objects.link(so); q=V((math.cos(math.radians(sa))*math.cos(math.radians(se_)),math.sin(math.radians(sa))*math.cos(math.radians(se_)),math.sin(math.radians(se_)))); so.rotation_euler=q.to_track_quat('Z','Y').to_euler()
    wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True; wo.node_tree.nodes['Background'].inputs[0].default_value=(*sky,1); wo.node_tree.nodes['Background'].inputs[1].default_value=ss
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform='Standard'; sc.render.filepath=out; sc.render.use_persistent_data=True; bpy.ops.render.render(write_still=True); return o
