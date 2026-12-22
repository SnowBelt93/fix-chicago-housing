"""A window through the towers: City Hall and the Board of Trade are hidden from the home page's angle, so each is drawn once more without the buildings in front of it.
CUT=budget|pensions with the usual arguments writes a small see-through picture (webp) and its place on the 4000-wide picture (json)."""
import json,math,os
import numpy as np
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from shapely.affinity import translate
def zone(n): import export; return export.zones()[n][0]
def blocks(n,az,el):
    Z=zone(n); a=math.radians(az); u=(math.cos(a),math.sin(a)); t=math.tan(math.radians(el)); near=Z.buffer(10); C=unary_union([translate(near,u[0]*s,u[1]*s) for s in range(0,900,12)]); f=max(x*u[0]+y*u[1] for x,y in Z.convex_hull.exterior.coords)
    def hit(P,top): 
        if P.is_empty or not P.intersects(C) or P.intersection(Z).area>.3*P.area: return False
        return top>t*max(0,min(x*u[0]+y*u[1] for x,y in P.convex_hull.exterior.coords)-f)+3
    return hit
def town(T,hit): return [t for t in T if not hit(Polygon(t[0][0]).buffer(0),t[2])]
def towers(F,hit):
    J=json.load(open('towers.json')); bad=[]
    for k in F:
        if k in J and J[k]['o']:
            o=J[k]['o']; P=Polygon(o[0] if isinstance(o[0][0],(list,tuple)) else o).buffer(0)
            if hit(P,400): bad.append(k)
    import towers as t_
    if hit(Polygon(J['daley']['o'][0]),200): t_.SKIP.add('daley'); print('and the Daley Center')
    print('towers left out:',bad); return [k for k in F if k not in bad]
def save(out,n,az,el,wd,cx,cy,w,h,sm):
    """beauty pass and position pass of just this part, twice the picture's sharpness"""
    import bpy,export,shapely,cv2
    from mathutils import Vector as V
    from PIL import Image
    sc=bpy.context.scene; a,e=math.radians(az),math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); R=V((-math.sin(a),math.cos(a),0)); U=d.cross(R); U=U if U.z>0 else -U; C=V((cx,cy,0)); Z=zone(n); x0,y0,x1,y1=Z.bounds; H=200 if n=='pensions' else 80
    q=[((V((x,y,z))-C).dot(R)/wd+.5,.5-(V((x,y,z))-C).dot(U)/(wd*h/w)) for x in(x0,x1) for y in(y0,y1) for z in(0,H)]; m=26/wd; u0,u1,v0,v1=min(p[0] for p in q)-m,max(p[0] for p in q)+m,min(p[1] for p in q)-m*w/h,max(p[1] for p in q)+m*w/h
    K=3; i0,i1,j0,j1=int(u0*w*K),int(u1*w*K),int(v0*h*K),int(v1*h*K); r=sc.render; r.resolution_x,r.resolution_y=w*K,h*K; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=i0/(w*K),i1/(w*K),1-j1/(h*K),1-j0/(h*K); sc.cycles.samples=sm; r.filepath=out+'.png'; bpy.ops.render.render(write_still=True)
    A=export.where(w*K,h*K,C,d,wd); im=Image.open(out+'.png').convert('RGB'); print(A.shape,im.size); zl=2.5; T=(A[...,2]>zl)&shapely.contains_xy(Z.buffer(.6),A[...,0]-d.x*.05,A[...,1]-d.y*.05); T=T[:im.height,:im.width].astype(np.uint8)*255
    k=int(9*w*K/wd)|1; B=cv2.dilate(T,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1))); B=cv2.GaussianBlur(B,(2*k+1,2*k+1),k*.45); al=np.maximum(T,B); im.putalpha(Image.fromarray(al)); im.save(out+'.webp',quality=86,method=6)
    json.dump([round(v,1) for v in(i0/K/w*4000,j0/K/w*4000,(i1-i0)/K/w*4000,(j1-j0)/K/w*4000)],open(out+'.json','w')); os.remove(out+'.png'); print('cut',n,im.size,int((T>0).sum()))
