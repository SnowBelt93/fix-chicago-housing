"""What the page needs to draw the moving things itself: where lanes, tracks, boats and lights fall in the picture, and where buildings hide them.
All positions are on a 4000-wide picture. Writes <out>.json"""
import bpy,json,math,random
from mathutils import Vector as V
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
TOPICS={}
def zones():
    T=json.load(open('towers.json')); sf=json.load(open('sf.json')); P=lambda k:Polygon(T[k]['o'][0] if isinstance(T[k]['o'][0][0],(list,tuple)) else T[k]['o']).buffer(2)
    return {'budget':(P('hall1').union(P('hall2')),3),'pensions':(P('bot'),3),'bears':(Point(913,-2180).buffer(150),1.6),'housing':(Polygon([(-330,-1590),(150,-1590),(150,-2330),(-330,-2330)]),-1)}
def save(A,f):
    """a transparent picture that is solid where A is 1"""
    from PIL import Image; import numpy as np
    B=np.zeros((*A.shape,4),np.uint8); B[...,3]=A; Image.fromarray(B).save(f,lossless=True,quality=100,method=6)
def where(w,h,C,d,wd):
    """Where in the city every pixel of the picture lies (x, y, z in meters): one quick pass by the renderer instead of a ray for each pixel."""
    import numpy as np,tempfile,os
    os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'; sc=bpy.context.scene; f=tempfile.mktemp(suffix='.exr'); bpy.context.view_layer.use_pass_position=True; q=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',q); sc.collection.objects.link(o); q.type='ORTHO'; q.ortho_scale=wd; q.clip_end=60000; o.location=C+d*9000; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); sc.camera=o; sc.render.engine='CYCLES'
    c=sc.cycles; c.samples=1; c.use_denoising=False; c.max_bounces=0; c.filter_width=.01; sc.render.resolution_x,sc.render.resolution_y=w,h; sc.render.resolution_percentage=100
    im=sc.render.image_settings
    try: im.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; im.exr_codec='ZIP'; sc.render.filepath=f; bpy.ops.render.render(write_still=True)
    import OpenEXR
    e=OpenEXR.File(f,separate_channels=True); ch={n:c for p in e.parts for n,c in p.channels.items()}; print(list(ch)); A=np.dstack([ch[next(q for q in ch if 'Position' in q and q.endswith('.'+c))].pixels for c in 'XYZ']); os.remove(f); return A
def masks(out,sc,C,R,U,d,wd,w,h,fl,band,samp,inside,px,W4):
    """<out>-g.webp: what stands in front of street, water and railroad traffic; <out>-l.webp: in front of the L; <out>-t-<topic>.webp: one building or block as seen in the picture"""
    import numpy as np,shapely; b=out[:-5]; k=w/W4; mp=w/wd; A=where(w,h,C,d,wd); Z0=A[...,2]
    def bandmask(lines,z,r,lim,f):
        N=np.zeros((h,w),bool); rr=max(4,int(r*mp+3)); up=int(5*mp)
        for c in lines:
            for p in samp(c,max(1.5,2.0/mp)):
                X,Y=px(*p,z); X,Y=int(X*k),int(Y*k)
                if -rr<X<w+rr and -rr<Y<h+rr: N[max(0,Y-rr-up):max(0,Y+rr),max(0,X-rr):max(0,X+rr)]=True
        M=((Z0>lim)&N).astype(np.uint8)*255; print(f,int(N.sum()),int((M>0).sum())); save(M,b+f)
    G=[c for c,_ in fl if any(inside(px(*p,2),300) for p in c)]; L=[c for n,cs,_ in band if n=='L' for c in cs]; M=[c for n,cs,_ in band if n!='L' for c in cs]
    bandmask(G+M,2.5,5,4.7,'-g.webp'); L and bandmask(L,9.6,4,11.9,'-l.webp')
    if wd<2600: return
    for n,(Z,zl) in zones().items():
        T=(Z0>zl)&shapely.contains_xy(Z,A[...,0]-d.x*.05,A[...,1]-d.y*.05); J,I=np.nonzero(T)
        if not len(I): print('not seen:',n); continue
        i0,i1,j0,j1=I.min(),I.max()+1,J.min(),J.max()+1; save(T[j0:j1,i0:i1].astype(np.uint8)*255,f'{b}-t-{n}.webp'); TOPICS[n]=[round(float(v/k),1) for v in(i0,j0,i1-i0,j1-j0)]; print(n,TOPICS[n],len(I))
def run(out,az,el,wd,cx,cy,w,h,SD):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; a,e=math.radians(az),math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); R=V((-math.sin(a),math.cos(a),0)); U=d.cross(R); U=U if U.z>0 else -U; C=V((cx,cy,0)); HH=h/w; W4=4000
    def px(x,y,z): p=V((x,y,z))-C; return (p.dot(R)/wd+.5)*W4,(.5*HH-p.dot(U)/wd)*W4
    inside=lambda q,m=0:-m<=q[0]<=W4+m and -m<=q[1]<=W4*HH+m
    def clear(x,y,z): return not sc.ray_cast(dg,V((x,y,z))+d*.6,d,distance=6000)[0]
    def samp(c,st):
        P=[]; s=0
        for p,q in zip(c,c[1:]):
            l=math.dist(p,q)
            while s<l: P.append((p[0]+(q[0]-p[0])*s/l,p[1]+(q[1]-p[1])*s/l)); s+=st
            s-=l
        return P
    def runs(c,z,st,gap,mn,ext=3):
        """visible stretches of a line"""
        P=samp(c,st); Q=[px(x,y,z) for x,y in P]; ok=[inside(q,6) and clear(x,y,z) for (x,y),q in zip(P,Q)]; i=0; o=[]
        while i<len(P):
            if not ok[i]: i+=1; continue
            j=i; last=i
            while j<len(P) and (ok[j] or j-last<=gap):
                if ok[j]: last=j
                j+=1
            if last-i>=mn: o.append(Q[max(0,i-ext):last+1+ext])
            i=j
        return o
    def thin(q,t=.8): l=LineString(q).simplify(t); return [v for x,y in l.coords for v in(round(x),round(y))]
    fl=json.load(open('flow.json')); lanes=[]
    for c,k in fl:
        if not any(inside(px(*p,2),900) for p in c): continue
        for q in runs(c,2.2,6,2,5): lanes.append([k,*thin(q)])
    print('lanes',len(lanes),sum(math.dist(l[1:3],l[-2:]) for l in lanes))
    # trains: walk the tracks, always going as straight as possible
    band=[]
    def walks(T,mn,n,z,name,sep):
        mn=min(mn,wd*.4)
        key=lambda p:(round(p[0]),round(p[1])); st={}
        for i,l in enumerate(T): st.setdefault(key(l[0]),[]).append((i,0)); st.setdefault(key(l[-1]),[]).append((i,1))
        used=set(); O=[]
        ends=sorted(((i,s) for k,v in st.items() for i,s in v),key=lambda t:len(st[key(T[t[0]][0 if t[1]==0 else -1])]))
        for i,s in ends:
            if i in used: continue
            c=list(T[i]) if s==0 else list(T[i])[::-1]; mine={i}; cur=i
            while True:
                b=c[-1]; a_=c[-2]; k=key(b); N=[(j,t) for kk in[(k[0]+u,k[1]+v) for u in(-1,0,1) for v in(-1,0,1)] for j,t in st.get(kk,[]) if j not in mine]
                best=None
                for j,t in N:
                    l=T[j] if t==0 else T[j][::-1]; g=abs(math.remainder(math.atan2(l[1][1]-l[0][1],l[1][0]-l[0][0])-math.atan2(b[1]-a_[1],b[0]-a_[0]),2*math.pi))
                    if g<.75 and (best is None or g+(.35 if j in used else 0)<best[0]): best=(g+(.35 if j in used else 0),j,l)
                if not best: break
                mine.add(best[1]); c+=best[2][1:]
            used|=mine; O.append(c)
        R_=[]
        for c in O:
            P=samp(c,7); Q=[px(x,y,z) for x,y in P]; I=[i for i,q in enumerate(Q) if inside(q,60)]
            if len(I)*7<mn: continue
            i0,b=I[0],I[-1]+1; vis=sum(1 for i in range(i0,b,2) if inside(Q[i]) and clear(*P[i],z))*14
            if vis>=min(mn*.3,160): R_.append((vis,P[i0:b],Q[i0:b]))
        R_.sort(key=lambda t:-t[0]); K=[]; from shapely.strtree import STRtree
        for v,P,Q in R_:                                                                            # one route per track, and for the railroad not every track in the yard
            l=LineString(P[::4] if len(P)>8 else P)
            if any(sum(k.distance(Point(p))<sep for p in P[::6])>len(P[::6])*.5 for k in(q[0] for q in K)): continue
            K.append((l,P,Q,v))
            if len(K)>=n: break
        print(name,len(O),len(R_),[k[3] for k in K]); band.append((name,[k[1] for k in K],z)); return [[[round(v,1) for q in k[2] for v in q],''] for k in K]
    el_=walks(SD['el'],700,12,9.6,'L',2.2); me=walks(SD['tracks'],1200,4,3.8,'metra',14)
    # open water for sailboats
    D=json.load(open('city.json')); poly=lambda rs:Polygon(rs[0],rs[1:]).buffer(0); solid=unary_union([poly(p) for k in('pier','green','beach') for p in D[k]]).buffer(28); rn=random.Random(5); sails=[]; tries=0
    lake=unary_union([poly(p) for p in D['water']]+[box(2990,-3300,6000,4490)]).buffer(1).difference(solid).intersection(box(1250,-3300,6000,4400)); lake=max(getattr(lake,'geoms',[lake]),key=lambda g:g.area).buffer(-12)
    while len(sails)<46 and tries<9000:
        tries+=1; x,y=1300+rn.random()*2700,-2700+rn.random()*4700; g=rn.random()*6.283; L=700+rn.random()*1300; b=(x+L*math.cos(g),y+L*math.sin(g))
        if inside(px(x,y,1),60) and lake.contains(LineString([(x,y),b])) and all(clear(x+(b[0]-x)*t,y+(b[1]-y)*t,4) for t in(0,.25,.5,.75,1)): sails.append([round(v) for v in(*px(x,y,.7),*px(*b,.7))])
    # tour boats follow the river: the middle of each bridge, in order from the lake
    riv=[(1330,650),(1200,712),(1050,712),(900,703),(750,709),(600,726),(450,750),(300,755),(200,753),(100,677),(0,612),(-200,602),(-400,604),(-600,605),(-705,575),(-770,520),(-825,400),(-839,300),(-849,200),(-862,100),(-870,0),(-858,-300),(-796,-600),(-674,-900),(-613,-1300)]
    P=samp(riv,8); river=[[round(v,1) for x,y in P for v in px(x,y,1.5)],'']; band.append(('river',[P],1.5))
    masks(out,sc,C,R,U,d,wd,w,h,fl,band,samp,inside,px,W4)
    # new homes for the housing topic: boxes on the open land of The 78, in the housing tool's colors
    T=json.load(open('town.json')); bz=unary_union([Polygon(t[0][0]).buffer(9) for t in T if -1100<t[0][0][0][0]<-200 and -2700<t[0][0][0][1]<-1300]+[poly(r).buffer(6) for k in('road','svc','yard','tracks') for r in SD.get(k,[]) if k!='tracks' if poly(r).intersects(box(-1000,-2700,-200,-1400))]+[poly(p).buffer(8) for p in D['water']+D['green'] if poly(p).intersects(box(-1000,-2700,-200,-1400))]+[box(-600,-1440,-460,-1340),box(-478,-2068,-230,-1752)]); lots=[]
    for x in range(-900,-250,50):
        for y in range(-2560,-1500,56):
            q=box(x-19,y-14,x+19,y+14)
            if not bz.intersects(q) and Point(x,y).distance(Point(-520,-1900))<680: t=rn.choice([2,2,3,3,3,4,4,5]); hh={2:14,3:21,4:42,5:96}[t]*(.85+rn.random()*.3); lots.append([t,round(hh*W4/wd*math.cos(e),1),*[round(v,1) for p in((x-19,y-14),(x+19,y-14),(x+19,y+14),(x-19,y+14)) for v in px(*p,.5)]])
    lots=[l for l in lots if inside(l[2:4],50)]; lots.sort(key=lambda l:l[3]); print('new homes',len(lots))
    # windows that switch on and off, and roofs that steam in the cold
    win,steam=[],[]; i=0
    while len(win)<170 and i<60000:
        i+=1; u,v=rn.random(),rn.random(); o=C+R*(u-.5)*wd+U*(.5-v)*HH*wd+d*5000; hit,p,n,*_=sc.ray_cast(dg,o,-d)
        if hit and abs(n.z)<.2 and p.z>14: win.append([round(u*W4),round(v*W4*HH)])
    i=0
    while len(steam)<26 and i<60000:
        i+=1; u,v=rn.random(),rn.random(); o=C+R*(u-.5)*wd+U*(.5-v)*HH*wd+d*5000; hit,p,n,*_=sc.ray_cast(dg,o,-d)
        if hit and n.z>.95 and 45<p.z<260 and all(math.dist((u*W4,v*W4*HH),s)>70 for s in steam): steam.append([round(u*W4),round(v*W4*HH)])
    AT={'wheel':(1685,1072,32.5),'willis':(-685,-351,440),'willis_a':(-672.2,-351.6,528),'willis_b':(-698.6,-351.8,521),'fountain':(731.5,-694,8),'soldier':(916,-2180,20),'adler':(1748,-1742,20),'train':(-60,-380,10),'hancock':(389,1862,350),'cityhall':(-298,199,50),'bot':(-339,-515,184),'homes':(0,-1790,8),'crane':(-529,-1392,55),'fire':(-355,-1893,6),'xtree':(286,128,19),'green':(120,560,1),'pier':(2352,1088,34)}
    json.dump({'lots':lots,'topics':TOPICS,'w':W4,'h':round(W4*HH),'m':round(W4/wd,4),'lanes':lanes,'el':el_,'rail':me,'sails':sails,'river':river,'win':win,'steam':steam,'at':{k:[round(v,1) for v in px(*p)] for k,p in AT.items()},
        'wheel':[[round(v,2) for v in(px(1685,1072+29,32.5)[0]-px(1685,1072,32.5)[0],px(1685,1072+29,32.5)[1]-px(1685,1072,32.5)[1])],[0,round(px(1685,1072,32.5+29)[1]-px(1685,1072,32.5)[1],2)]],
        'ax':[[round(v,4) for v in(px(1,0,0)[0]-px(0,0,0)[0],px(1,0,0)[1]-px(0,0,0)[1])],[round(v,4) for v in(px(0,1,0)[0]-px(0,0,0)[0],px(0,1,0)[1]-px(0,0,0)[1])],round(px(0,0,1)[1]-px(0,0,0)[1],4)]},open(out,'w'),separators=(',',':'))
