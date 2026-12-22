"""Building skins: walls carry whole-window coordinates (one unit = one bay across, one floor up), so windows always fit the face they are on."""
from rk import *
from shapely.geometry import Polygon,LineString,Point,box as BX
from shapely.ops import unary_union
def lin(c): h=c.lstrip('#'); s=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4; return [s(int(h[i:i+2],16)/255) for i in(0,2,4)]+[1]
# wall, glass, bay m, floor m, glass share across, glass share up, wall roughness, metal
ST={
 'lime':('#cfc5b0','#59656c',3.1,3.8,.46,.56,.85,0),'lime2':('#c3b8a2','#525d63',3.3,3.8,.5,.58,.85,0),'terra':('#e4dfd2','#66737a',3.0,3.7,.5,.56,.7,0),'white':('#e6e5df','#5f6f7a',3.0,3.2,.6,.6,.7,0),
 'beige':('#cdbfa8','#5d666a',3.2,3.2,.55,.58,.85,0),'tan':('#b9a487','#4f575b',3.2,3.2,.52,.56,.85,0),'conc':('#b5b1a8','#56636b',3.2,3.1,.62,.6,.85,0),'gray':('#9c9c99','#4c5860',3.0,3.4,.58,.58,.8,0),
 'brick':('#9c5e4a','#4a4f53',3.2,3.4,.42,.54,.9,0),'brick2':('#7f4c3f','#474c50',3.2,3.4,.42,.54,.9,0),'brick3':('#b48a6a','#4d5356',3.2,3.4,.42,.54,.9,0),'pink':('#c7a08f','#5b6063',3.2,3.7,.5,.58,.8,0),
 'blue':('#a9c0cc','#5d8dab',1.6,3.7,.86,.76,.35,.1),'sky':('#c3d3da','#7aa8bf',1.6,3.2,.84,.72,.35,.1),'teal':('#9dbcbd','#4f8a90',1.6,3.8,.86,.78,.35,.1),'silver':('#c9d1d4','#8197a3',1.6,3.8,.8,.7,.35,.2),'steel':('#8d9aa3','#48606f',1.6,3.8,.84,.74,.35,.2),
 'dark':('#45413d','#2b3238',1.8,3.7,.74,.66,.45,.2),'black':('#26272a','#2f3840',1.7,3.8,.7,.62,.4,.3),'bronze':('#5d4f42','#3a3b3a',1.8,3.6,.74,.66,.45,.25),'green':('#8fb0a2','#4a8274',1.6,3.8,.88,.8,.3,.1),
 'condo':('#d8d6cf','#6f93a6',4.2,3.0,.84,.66,.7,0),'condo2':('#bdb8ad','#5b7b8c',4.2,3.0,.8,.64,.75,0),
}
SM={}; SHOPS=0
def skin(name,wall=None,glass=None,bay=None,floor=None,wx=None,wz=None,rough=None,metal=None):
    """returns (material, bay, floor); any piece of a style can be overridden"""
    v=[o if o is not None else d for o,d in zip((wall,glass,bay,floor,wx,wz,rough,metal),ST[name])]; k='sk'+repr(v)
    if k in SM: return SM[k]
    m=bpy.data.materials.new(k[:60]+str(len(SM))); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
    def M(op,a,b_=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a,b_)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: L.new(x,n.inputs[i])
        return n.outputs[0]
    uv=N.new('ShaderNodeUVMap'); uv.uv_map='UV'; s=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],s.inputs[0]); U,Vv=s.outputs[0],s.outputs[1]
    inside=lambda c,w:M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',c),.5)),w/2)
    mask=M('MULTIPLY',inside(U,v[4]),inside(Vv,v[5]))
    c=N.new('ShaderNodeCombineXYZ'); L.new(M('FLOOR',U),c.inputs[0]); L.new(M('FLOOR',Vv),c.inputs[1]); ge=N.new('ShaderNodeNewGeometry'); L.new(ge.outputs['Random Per Island'],c.inputs[2]); wn=N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='3D'; L.new(c.outputs[0],wn.inputs[0])
    g=N.new('ShaderNodeMix'); g.data_type='RGBA'; g.inputs[6].default_value=[x*.78 for x in lin(v[1])[:3]]+[1]; g.inputs[7].default_value=[min(1,x*1.3+.01) for x in lin(v[1])[:3]]+[1]; L.new(wn.outputs[0],g.inputs[0])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mask,mx.inputs[0]); mx.inputs[6].default_value=lin(v[0]); L.new(g.outputs[2],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
    L.new(M('ADD',M('MULTIPLY',mask,.16-v[6]),v[6]),b.inputs['Roughness']); b.inputs['Metallic'].default_value=v[7]; b.inputs['Specular IOR Level'].default_value=.45
    import looks; looks.windows(m,N,L,b,mask,c.outputs[0]); m['mask']=1; SM[k]=(m,v[2],v[3]); return SM[k]
class Sk(Mesh):
    """Mesh plus walls with window coordinates"""
    def __init__(s): super().__init__(); s.w={}
    def wall(s,sk,p,q,z0,z1,z2=None,z3=None,v0=None,n=None,fl=None):
        """one wall from p to q; z2,z3 = other tops at q and p for a sloped top"""
        m,bay,floor=sk; L=math.dist(p[:2],q[:2]); 
        if L<.05: return
        n=n if n is not None else max(1,round(L/bay)) if L>bay*.6 else 0; h=(z1-z0); fl=fl or max(1,round(h/floor)); f=h/fl; v0=v0 or 0; zq=z1 if z2 is None else z2; zp=z1 if z3 is None else z3
        vs,fs,uv=s.w.setdefault(m.name,([],[],[])); k=len(vs); vs+=[(p[0],p[1],z0),(q[0],q[1],z0),(q[0],q[1],zq),(p[0],p[1],zp)]; fs.append((k,k+1,k+2,k+3)); uv+=[(0,v0),(n,v0),(n,v0+(zq-z0)/f),(0,v0+(zp-z0)/f)] if n else [(0,0)]*4
    def tower(s,sk,rings,z0,z1,roof=None,para=.9,top=True,cap=None,mech=0,smooth_=0,base=True):
        """a prism with windows, a parapet and a roof; mech = height of a set-back machine room"""
        if not isinstance(rings[0][0],(list,tuple)): rings=[rings]
        roof=roof or mat('#8f8f8c',.9); a=sum(rings[0][i-1][0]*rings[0][i][1]-rings[0][i][0]*rings[0][i-1][1] for i in range(len(rings[0])))
        for r in rings:
            ar=sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r))); q=list(r) if (ar>0)==(r is rings[0]) else list(r)[::-1]
            shop=z0<1 and z1-z0>15 and base                                                       # a taller, glassier ground floor
            for a_,b_ in zip(q,q[1:]+q[:1]):
                if shop: s.wall(shops(sk),a_,b_,z0,z0+4.8); s.wall(sk,a_,b_,z0+4.8,z1)
                else: s.wall(sk,a_,b_,z0,z1)
        if top:
            P=Polygon(rings[0],rings[1:]).buffer(0)
            s.flat(roof,P,z1); c=cap or mat(ST_WALL.get(sk[0].name,'#b0aca2'),.8)
            if para and P.area>60:
                rim=P.difference(P.buffer(-.7,join_style=2)); [s.prism(c,RG(g),z1,z1+para) for g in getattr(rim,'geoms',[rim]) if g.geom_type=='Polygon' and g.area>.5]
            if mech and P.area>250:
                i=P.buffer(-max(3.5,P.area**.5*.2),join_style=2); i=max(getattr(i,'geoms',[i]),key=lambda g:g.area)
                if i.area>40: s.prism(c,RG(MR(i)),z1,z1+mech,roof)
    def flat(s,m,P,z):
        for g in getattr(P,'geoms',[P]):
            if g.geom_type!='Polygon' or g.area<.5: continue
            R=RG(g); fl=[p for r in R for p in r]; t=EC.triangulate_float64(np.array([p[:2] for p in fl],dtype=np.float64),np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3); up=[]
            for a,b,c in t.tolist(): A,B,C=fl[a],fl[b],fl[c]; up.append((a,b,c) if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])>0 else (a,c,b))
            s.add(m,[(p[0],p[1],z) for p in fl],up)
    def loft(s,sk,secs,close=True):
        """walls between stacked rings with the same number of points; floors counted over the whole height"""
        m,bay,floor=sk; H=secs[-1][0]-secs[0][0]; f=H/max(1,round(H/floor)); r0=secs[0][1]; n=len(r0); N=[max(1,round(math.dist(r0[i],r0[(i+1)%n])/bay)) if math.dist(r0[i],r0[(i+1)%n])>bay*.6 else 0 for i in range(n)]; U=[0]
        for i in range(n): U.append(U[-1]+N[i])
        vs,fs,uv=s.w.setdefault(m.name,([],[],[]))
        for (za,ra),(zb,rb) in zip(secs,secs[1:]):
            for i in range(n if close else n-1):
                j=(i+1)%n; k=len(vs); vs+=[(*ra[i],za),(*ra[j],za),(*rb[j],zb),(*rb[i],zb)]; fs.append((k,k+1,k+2,k+3)); va,vb=(za-secs[0][0])/f,(zb-secs[0][0])/f; uv+=[(U[i],va),(U[i+1],va),(U[i+1],vb),(U[i],vb)]
    def make(s,name='o'):
        out=super().make(name)
        for k,(v,f,uv) in s.w.items():
            me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',[c for p in uv for c in p]); me.update(); me.materials.append(bpy.data.materials[k]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); out.append(o)
        return out
ST_WALL={}
_skin=skin
def skin(name,**k):
    r=_skin(name,**k); ST_WALL[r[0].name]=k.get('wall') or ST[name][0]; return r
def shops(sk): return skin('gray',wall=ST_WALL.get(sk[0].name,'#b0aca2'),glass='#3d4a52',bay=5.2,floor=4.8,wx=.84,wz=.7)
def MR(i):
    q=i.minimum_rotated_rectangle.intersection(i.buffer(1.5)) if len(i.exterior.coords)>14 else i.simplify(.5); q=i.buffer(-4,join_style=2).buffer(4,join_style=2).simplify(3.5) if len(i.exterior.coords)>14 else q; return q if q.geom_type=='Polygon' and not q.is_empty else i.simplify(.5)
def RG(g): return [list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]
def ccw(r): return list(r) if sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r)))>0 else list(r)[::-1]
