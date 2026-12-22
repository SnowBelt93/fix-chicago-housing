import sys,re
src=open('cityr.py').read().replace("    if os.environ.get('EXPORT'): import export; export.run(out,az,el,wd,cx,cy,w,h,SD); sys.exit()","""    looks.apply(SD,[])
    from mathutils import Vector as V
    dg=bpy.context.evaluated_depsgraph_get(); a=math.radians(az); e=math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); R=V((-math.sin(a),math.cos(a),0)); U=d.cross(R); U=U if U.z>0 else -U
    for X,Y in((961,179),(1030,216),(958,177),(1036,214)):
        o=V((cx,cy,0))+R*(X/1800-.5)*wd+U*(.5*.4-Y/1800)*wd+d*5000; r=bpy.context.scene.ray_cast(dg,o,-d); ob=r[4]; print('HIT',X,Y,r[1],r[2],ob.name,[m.name for m in ob.data.materials], ob.data.polygons[r[3]].normal)
    sys.exit()""")
exec(compile(src,'cityr.py','exec'))
