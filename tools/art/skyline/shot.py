# python3.11 shot.py file.blend out.png pass(beauty|depth|normal) dist height cy width w h samples [sun az el strength]
import bpy,sys,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector as V
f,out,ps=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]),sys.argv[3]; dist,hgt,cy,wd=map(float,sys.argv[4:8]); w,h,sm=map(int,sys.argv[8:11]); X0=900.
bpy.ops.wm.open_mainfile(filepath=f); sc=bpy.context.scene
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; WE=os.environ.get('WEST'); o.location=(-2400-dist,cy,hgt) if WE else (X0+dist,cy,hgt); o.rotation_euler=V((-1 if WE else 1,0,0)).to_track_quat('Z','Y').to_euler(); c.clip_end=60000; c.clip_start=10
c.angle=2*math.atan(wd/2/dist); c.sensor_fit='HORIZONTAL'
base=float(sys.argv[11]) if len(sys.argv)>11 else .12      # where the horizon sits, as a share of the picture's height from the bottom
c.shift_y=(.5-base)*h/w
sc.render.engine='CYCLES'; sc.cycles.samples=sm; sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform='Standard'; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=out; sc.cycles.max_bounces=5; sc.cycles.use_denoising=ps=='beauty'
if ps=='beauty':
    import looks_sun as L
    (sa,se),en,co,sky,ss=L.SUN[sys.argv[12] if len(sys.argv)>12 else 'day']; s=bpy.data.lights.new('s','SUN'); s.energy=en; s.angle=.05; s.color=co; so=bpy.data.objects.new('s',s); sc.collection.objects.link(so); q=V((math.cos(math.radians(sa))*math.cos(math.radians(se)),math.sin(math.radians(sa))*math.cos(math.radians(se)),math.sin(math.radians(se)))); so.rotation_euler=q.to_track_quat('Z','Y').to_euler()
    wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True; b=wo.node_tree.nodes['Background']; b.inputs[0].default_value=(*sky,1); b.inputs[1].default_value=ss
elif ps=='flat':
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        N=m.node_tree.nodes; K=m.node_tree.links; b=N.get('Principled BSDF'); u=[n for n in N if n.type=='OUTPUT_MATERIAL']
        if not b or not u: continue
        e=N.new('ShaderNodeEmission'); i=b.inputs['Base Color']
        if i.is_linked: K.new(i.links[0].from_socket,e.inputs[0])
        else: e.inputs[0].default_value=i.default_value[:]
        K.new(e.outputs[0],u[0].inputs[0])
    sc.cycles.max_bounces=0
else:
    m=bpy.data.materials.new('ov'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); e=N.new('ShaderNodeEmission'); u=N.new('ShaderNodeOutputMaterial'); K.new(e.outputs[0],u.inputs[0])
    if ps=='depth':
        cd=N.new('ShaderNodeCameraData'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=dist-2400; r.inputs[2].default_value=dist+4200; K.new(cd.outputs['View Z Depth'],r.inputs[0]); K.new(r.outputs[0],e.inputs[0])
    else:
        g=N.new('ShaderNodeNewGeometry'); a=N.new('ShaderNodeVectorMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=(.5,.5,.5); a.inputs[2].default_value=(.5,.5,.5); K.new(g.outputs['True Normal'],a.inputs[0]); K.new(a.outputs[0],e.inputs[0])
    bpy.context.view_layer.material_override=m; sc.view_settings.view_transform='Raw'; sc.render.image_settings.color_depth='16'; sc.cycles.max_bounces=0
bpy.ops.render.render(write_still=True)
