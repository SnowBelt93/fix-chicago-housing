"""Seasons and hours for the downtown model. LOOK=fall-dusk etc. The city is built once; this changes light, windows, leaves, snow, ice and the river."""
import os,bpy,math,random
LOOK=os.environ.get('LOOK','summer-day'); SEASON,HOUR=LOOK.split('-'); HOLI=SEASON=='holiday'; GREEN=SEASON=='green'; SNOW=SEASON in('winter','holiday'); LEAF={'green':'spring','holiday':'winter'}.get(SEASON,SEASON)
LIT={'dawn':(.012,.7),'day':(0,0),'dusk':(.03,.75),'night':(.038,.85)}[HOUR]                    # share of windows lit, how bright
# sun direction in degrees counterclockwise from east, height, strength, color; sky color and strength
SUN={'dawn':((2,15),4.4,(1,.68,.44),(.62,.70,.98),.62),'day':((-50,44),3.0,(1,.95,.87),(.80,.88,1),.6),'dusk':((142,14),6.0,(1,.50,.26),(.70,.66,.80),.74),'night':((-60,48),.62,(.60,.72,1),(.12,.21,.52),.62)}[HOUR]
if HOUR=='day' and SNOW: SUN=((-58,30),2.7,(1,.93,.84),(.78,.87,1),.62)
if HOUR=='day' and SEASON=='fall': SUN=((-54,36),3.0,(1,.90,.76),(.78,.87,1),.6)
lin=lambda c:[(lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(c.lstrip('#')[i:i+2],16)/255) for i in(0,2,4)]+[1]
def windows(m,N,L,b,mask,cell):
    """lights some windows; cell = the socket that is the same across one window"""
    if not LIT[0]: return
    w=N.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions='4D'; w.inputs['W'].default_value=7.3; L.new(cell,w.inputs[0]); lt=N.new('ShaderNodeMath'); lt.operation='LESS_THAN'; L.new(w.outputs[0],lt.inputs[0]); lt.inputs[1].default_value=LIT[0]
    mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(lt.outputs[0],mu.inputs[0]); L.new(mask,mu.inputs[1]); s=N.new('ShaderNodeSeparateColor'); L.new(w.outputs[1],s.inputs[0]); va=N.new('ShaderNodeMapRange'); va.inputs[3].default_value=.35*LIT[1]; va.inputs[4].default_value=1.25*LIT[1]; L.new(s.outputs[1],va.inputs[0])
    st=N.new('ShaderNodeMath'); st.operation='MULTIPLY'; L.new(mu.outputs[0],st.inputs[0]); L.new(va.outputs[0],st.inputs[1]); L.new(st.outputs[0],b.inputs['Emission Strength'])
    c=N.new('ShaderNodeMix'); c.data_type='RGBA'; c.inputs[6].default_value=lin('#ffa64a'); c.inputs[7].default_value=lin('#ffe0a4'); L.new(s.outputs[2],c.inputs[0]); L.new(c.outputs[2],b.inputs['Emission Color'])
def base(m):
    b=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None; return b
SKIP=('hull','paintwork','metal','glow')
def snow():
    """lays snow on everything that faces up; plowed streets and the lake stay clear"""
    for m in bpy.data.materials:
        b=base(m)
        if not b or m.name.startswith(SKIP) or m.get('w') or m.get('glow'): continue
        n=m.name.split('|')[0]; k={'#7d8288':.10,'#8f9296':.5,'#878b90':.45,'#d2cec3':.62,'#4e4d4d':.1,'#85776a':.45,'#a99e8f':.75,'#f2f2ee':0,'#e6b93c':0,'#7fb3ad':.95}.get(n,.94)
        if m.name=='leaf': k=.35
        if not k: continue
        N=m.node_tree.nodes; L=m.node_tree.links; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.35; r.inputs[2].default_value=.8; r.inputs[3].default_value=.92 if n in('#93bd74','#e3d3ab','#c9c5ba','#7fae62') else 0; L.new(s.outputs[2],r.inputs[0])
        z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=.05; z.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],z.inputs['Vector']); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.3; q.inputs[2].default_value=.62; q.inputs[3].default_value=k*.72; q.inputs[4].default_value=k; L.new(z.outputs[0],q.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='MULTIPLY'; L.new(r.outputs[0],f.inputs[0]); L.new(q.outputs[0],f.inputs[1])
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; i=b.inputs['Base Color']
        if i.is_linked: L.new(i.links[0].from_socket,x.inputs[6])
        else: x.inputs[6].default_value=i.default_value[:]
        x.inputs[7].default_value=(.83,.87,.93,1); L.new(f.outputs[0],x.inputs[0]); L.new(x.outputs[2],i)
def water(m):
    """the lake by season and hour; ice in winter; the river dyed green for St. Patrick's Day"""
    b=base(m); N=m.node_tree.nodes; L=m.node_tree.links; col=[n for n in N if n.bl_idname=='ShaderNodeMix'][0]
    A,B={'winter':('#5d8797','#7ea6b1'),'holiday':('#4f8096','#6f9fb0'),'fall':('#4c86a6','#6ea6bd'),'spring':('#5a9bb6','#7dbac8'),'green':('#5a9bb6','#7dbac8')}.get(SEASON,('#5b98b9','#7db6cd')); col.inputs[6].default_value=lin(A); col.inputs[7].default_value=lin(B)
    if HOUR=='dusk': A,B=('#6a83b2','#cf9a98')
    if HOUR=='dawn': A,B=('#7ea6c8','#e2bda8')
    col.inputs[6].default_value=lin(A); col.inputs[7].default_value=lin(B)
    g=N.new('ShaderNodeNewGeometry'); out=col.outputs[2]
    def add(fac,c):
        nonlocal out
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(fac,x.inputs[0]); L.new(out,x.inputs[6]); x.inputs[7].default_value=lin(c); out=x.outputs[2]; L.new(out,b.inputs['Base Color']); return x
    def M(op,a,c):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,c)): (L.new(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',v))
        return n.outputs[0]
    s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); X,Y=s.outputs[0],s.outputs[1]
    if GREEN:                                                                                    # the dyed stretch, fading out at both ends
        r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-760; r.inputs[2].default_value=-560; L.new(X,r.inputs[0]); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=980; q.inputs[2].default_value=720; L.new(X,q.inputs[0]); f=M('MULTIPLY',M('MULTIPLY',r.outputs[0],q.outputs[0]),M('MULTIPLY',M('GREATER_THAN',Y,250.),M('LESS_THAN',Y,900.))); add(f,'#22b84a')
    if SEASON=='winter':                                                                         # pancake ice inside the harbors and along the shore
        v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=.055; L.new(g.outputs['Position'],v.inputs['Vector']); c=N.new('ShaderNodeMapRange'); c.inputs[1].default_value=.03; c.inputs[2].default_value=.09; L.new(v.outputs[0],c.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.0026; n.inputs['Detail'].default_value=6; n.inputs['Roughness'].default_value=.62; L.new(g.outputs['Position'],n.inputs['Vector'])
        sh=N.new('ShaderNodeMapRange'); sh.inputs[1].default_value=1000; sh.inputs[2].default_value=3400; sh.inputs[3].default_value=.05; sh.inputs[4].default_value=-.16; L.new(X,sh.inputs[0]); e=N.new('ShaderNodeMapRange'); e.interpolation_type='SMOOTHSTEP'; e.inputs[1].default_value=.50; e.inputs[2].default_value=.60; L.new(M('ADD',n.outputs[0],sh.outputs[0]),e.inputs[0]); add(M('MULTIPLY',M('MULTIPLY',e.outputs[0],c.outputs[0]),.86),'#e6eef2')
    if HOUR=='night': b.inputs['Roughness'].default_value=.2
def glow_mat(c,s,name='glow'):
    n=f'{name}{c}{s}'; m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; m['glow']=1; b=base(m); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=s; m.cycles.emission_sampling='NONE'; return m
def dots(P,r,c,s,name='dots'):
    """small bright points"""
    if not P: return
    v,f=[],[]
    for x,y,z in P:
        n=len(v); v+=[(x+r,y,z),(x,y+r,z),(x-r,y,z),(x,y-r,z),(x,y,z+r),(x,y,z-r)]; f+=[(n,n+1,n+4),(n+1,n+2,n+4),(n+2,n+3,n+4),(n+3,n,n+4),(n+1,n,n+5),(n+2,n+1,n+5),(n+3,n+2,n+5),(n,n+3,n+5)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(glow_mat(c,s)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
def lamp(x,y,z,p,c,r=3):
    l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o)
def apply(ST,lanes):
    dark=HOUR in('night','dusk'); k={'night':1,'dusk':.45}.get(HOUR,0); rn=random.Random(4)
    for m in bpy.data.materials:
        if m.get('w'): water(m)
    re={'fall':{'#93bd74':'#a3b66a','#7fae62':'#93a65a'},'spring':{'#93bd74':'#93c873','#7fae62':'#7fbf66'},'green':{'#93bd74':'#93c873','#7fae62':'#7fbf66'}}.get(SEASON,{})
    for m in bpy.data.materials:
        n=m.name.split('|')[0]
        if n in re: base(m).inputs['Base Color'].default_value=lin(re[n])
    if SNOW: snow()
    if dark:                                                                                     # streets glow under the lamps, with a point of light at each lamp
        for m in bpy.data.materials:
            n=m.name.split('|')[0]
            if n in('#7d8288','#d2cec3','#8f9296','#878b90'): b=base(m); b.inputs['Emission Color'].default_value=lin('#ffac62'); b.inputs['Emission Strength'].default_value=k*{'#7d8288':.095,'#d2cec3':.13}.get(n,.06)
        P=[]
        for c,_ in lanes:
            s=rn.random()*45
            for a,b in zip(c,c[1:]):
                d=math.dist(a,b)
                while s<d: P.append((a[0]+(b[0]-a[0])*s/d,a[1]+(b[1]-a[1])*s/d,9)); s+=88
                s-=d
        dots([p for p in P if rn.random()<.34],1.0,'#ffc07a',5*k,'lamps')
        lamp(916,-2180,75,2.6e5*k,(.92,.96,1),20); lamp(731,-694,45,(1.3e5 if SEASON in('summer','fall') else 0)*k,(1,.62,.72),12)               # the stadium's lights and the fountain
        dots([(-672.2,-351.6,z) for z in(498,512,526)]+[(-698.6,-351.8,z) for z in(496,508,519)],2.2,'#ffffff',9*k)
    if HOLI:                                                                                     # the season's lights: trees on Michigan and State, the city tree, green and red crowns
        W,Q=[],[]
        for x,y,s in ST.get('xmas',[]):
            for _ in range(16): a=rn.random()*6.28; h=2.6+rn.random()*4.6*s; q=(1.1+rn.random()*1.9)*s; W.append((x+q*math.cos(a),y+q*math.sin(a),h+1))
        g=1 if dark else .5 if HOUR=='dawn' else .28
        dots(W,.42,'#ffe6b0',7*g,'treelights')
        x,y=286,128; v,f=[],[]; n=14                                                             # the tree by Millennium Park
        for z0,z1,r0 in((2,9,6.4),(7,14,5.0),(12,19,3.4)):
            i=len(v); v+=[(x+r0*math.cos(2*math.pi*j/n),y+r0*math.sin(2*math.pi*j/n),z0) for j in range(n)]+[(x,y,z1)]; f+=[(i+j,i+(j+1)%n,i+n) for j in range(n)]
        me=bpy.data.meshes.new('tree'); me.from_pydata(v,[],f); t=bpy.data.materials.new('tree'); t.use_nodes=True; base(t).inputs['Base Color'].default_value=lin('#2f6b3d'); me.materials.append(t); o=bpy.data.objects.new('tree',me); bpy.context.scene.collection.objects.link(o)
        for j,c in enumerate(('#ffd35a','#ff5b4a','#6fd0ff')): dots([(x+q*math.cos(a),y+q*math.sin(a),z) for i in range(46) for z in[2.5+rn.random()*15] for q in[6.6*(1-(z-2)/18.5)+.4] for a in[rn.random()*6.28]],.55,c,8*g)
        dots([(x,y,20)],1.3,'#fff2b8',12*g)
        dots([(-672.2,-351.6,z) for z in range(496,528,5)],2.4,'#ff3b30',9*g); dots([(-698.6,-351.8,z) for z in range(494,520,5)],2.4,'#33d06a',9*g)
