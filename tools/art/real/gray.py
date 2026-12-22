"""Step 2: plain gray blocks at real heights. python3.11 gray.py out.png azim elev width_m cx cy w h samples"""
import bpy,json,sys,math,bmesh
from mathutils import Vector as V
import mapbox_earcut as E, numpy as np
def tris(rings):
    v=np.array([p for r in rings for p in r],dtype=np.float64); return E.triangulate_float64(v,np.cumsum([len(r) for r in rings]).astype(np.uint32)).reshape(-1,3).tolist()
out,az,el,wd,cx,cy,w,h,sm=sys.argv[1],*map(float,sys.argv[2:7]),*map(int,sys.argv[7:10]); D=json.load(open('city.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,c,r=.85):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; c=c.lstrip('#'); b.inputs['Base Color'].default_value=[((int(c[i:i+2],16)/255)**2.2) for i in(0,2,4)]+[1]; b.inputs['Roughness'].default_value=r; return m
def solid(items,m,name):
    vs,fs=[],[]
    for rings,a,b_ in items:
        n0=len(vs); flat=[p for r in rings for p in r]; N=len(flat); vs+=[(x,y,a) for x,y in flat]+[(x,y,b_) for x,y in flat]
        for t in tris(rings):
            p=[flat[i] for i in t]; s=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]); t=t if s>0 else t[::-1]; fs.append(tuple(n0+N+i for i in t))
        k=0
        for r in rings:
            L=len(r); ar=sum(r[i][0]*r[(i+1)%L][1]-r[(i+1)%L][0]*r[i][1] for i in range(L)); cc=(ar>0)==(r is rings[0])
            for i in range(L):
                j=(i+1)%L; q=(n0+k+i,n0+k+j,n0+N+k+j,n0+N+k+i); fs.append(q if cc else q[::-1])
            k+=L
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update(); me.materials.append(m); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
R=14000; solid([([[(-R,-R),(R,-R),(R,R),(-R,R)]],-6,0)],mat('land','#c9c6bc'),'land')
fl=lambda k,z,c,t=1.2: solid([(p,z-t,z) for p in D[k]],mat(k,c),k)
solid([([[(1000,-R),(R,-R),(R,-3290),(1000,-3290)]],-1,.5),([[(2990,-3300),(R,-3300),(R,4490),(2990,4490)]],-1,.5),([[(-200,3490),(R,3490),(R,R),(-1500,R)]],-1,.5)],mat('water2','#7fb0cb'),'w2'); fl('water',.8,'#7fb0cb'); fl('green',1.2,'#9fc085'); fl('beach',1.3,'#e6d9b8'); fl('pier',3,'#d9d3c4',4); fl('roads',2.6,'#a9acb0',1)
solid([([[(-R,3500),(-200,3500),(-1500,R),(-R,R)]],-1,0)],bpy.data.materials['land'],'l2'); g=mat('gray','#cfcdc6',.8); seen={}
import os
if os.environ.get('SF'):
    import soldier,lake,rk; from shapely.geometry import Polygon as PG; from shapely.ops import unary_union as UU
    S_=json.load(open('sf.json')); Z=[UU([PG(v[0]) for v in S_.values()]).convex_hull.buffer(6)]+[UU([PG(lake.D[k][0]).buffer(.5) for k in ks]).buffer(2) for ks in lake.ZONE.values() if ks]; zone=UU(Z)
    n_=len(D['b']); D['b']=[b for b in D['b'] if not PG(b[0]).buffer(0).representative_point().within(zone)]; print('hidden',n_-len(D['b']))
    for G in [soldier.soldier(S_)]+[(lambda G:(f(G),G)[1])(rk.Mesh()) for f,_ in lake.ALL.values()]:
        for q_ in G.make('lm'): q_.location=(0,0,1.0)
for b in D['b']:                                    # the same outline listed twice: keep the taller one
    r=b[0]; k=(round(sum(p[0] for p in r)/len(r)/2),round(sum(p[1] for p in r)/len(r)/2),len(b),round(b[-2]/4),round(abs(sum(r[i][0]*r[i-1][1]-r[i-1][0]*r[i][1] for i in range(len(r))))/60))
    if k not in seen or seen[k][-1]<b[-1]: seen[k]=b
def shrink(rs,q):                                   # a hair smaller each, so walls that touch never share a surface
    cx=sum(p[0] for p in rs[0])/len(rs[0]); cy=sum(p[1] for p in rs[0])/len(rs[0]); return [[(cx+(x-cx)*q,cy+(y-cy)*q) for x,y in r] for r in rs]
solid([(shrink(b[:-2],1-(i*31%17)*.00025),b[-2],b[-1]+(i*7919%97)*.012) for i,b in enumerate(seen.values())],g,'b')
x,y=D['hancock']; me=bpy.data.meshes.new('h'); q=lambda a,b_,z:[(x-a,y-b_,z),(x+a,y-b_,z),(x+a,y+b_,z),(x-a,y+b_,z)]; me.from_pydata(q(40.5,25,0)+q(24.5,15,344),[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]); me.materials.append(g); sc.collection.objects.link(bpy.data.objects.new('h',me))
an=[(x-9,y,344,457,2.2),(x+9,y,344,457,2.2)]
for ax,ay,a,b_,r in an+[(-689,-368,442,527,2.6),(-662,-368,442,520,2.6)]: solid([([[(ax+r*math.cos(t*.785),ay+r*math.sin(t*.785)) for t in range(8)]],a,b_)],g,'an')
from math import hypot
for l in D['el']:
    it=[]
    for (a,b_),(c,d) in zip(l,l[1:]):
        L=hypot(c-a,d-b_)
        if L<.5: continue
        nx,ny=-(d-b_)/L*5,(c-a)/L*5; it.append(([[(a+nx,b_+ny),(a-nx,b_-ny),(c-nx,d-ny),(c+nx,d+ny)]],6.5,8))
    if it: solid(it,bpy.data.materials.get('el') or mat('el','#5f6f86'),'el')
a,e=math.radians(az),math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=wd; c.clip_end=40000; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=V((cx,cy,0))+d*12000; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); sc.camera=o
s=bpy.data.lights.new('s','SUN'); s.energy=2.5; s.angle=.06; so=bpy.data.objects.new('s',s); sc.collection.objects.link(so); so.rotation_euler=V((math.cos(math.radians(-50))*.75,math.sin(math.radians(-50))*.75,.72)).to_track_quat('Z','Y').to_euler()
wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True; wo.node_tree.nodes['Background'].inputs[0].default_value=(.82,.89,1,1); wo.node_tree.nodes['Background'].inputs[1].default_value=.5
sc.render.engine='CYCLES'; sc.cycles.samples=sm; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform='Standard'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
