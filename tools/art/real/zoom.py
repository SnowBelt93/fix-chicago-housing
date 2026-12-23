"""Sharp close-ups for the home page's five topics: the same angle and the same city as the big picture, only nearer, with the topic's place bright and the rest dimmed.
ZOOM=<topic> with the home picture's usual arguments writes <out>.webp and <out>.json (its place on the 4000-wide picture). Housing also writes <out>-1..5.webp, the planned buildings front to back.
MASK=1 also writes <out>-g/-l/-m.webp: what hides street traffic, L trains and railroad trains in this view."""
import json,math,os
import numpy as np
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
import shapely
VIEW=dict(budget=((-298,199,40),3.7,2.9),pensions=((-339,-515,95),3.1,2.45),bears=((913,-2180,15),2.9,2.3),housing=((-390,-1990,60),2.45,2.0),transit=((-258,410,10),8.0,5.6))   # place, how far the page zooms in, sharpness
DIM={'day':.42,'dawn':.38,'dusk':.32,'night':.24}; NAVY=(10,20,44)
def cut(k,T,az,el):
    """towers that stand in front of the topic's place are cut down to a low base, like a model with the lids off"""
    import junction,towers,cut as c
    if k=='transit': hit=junction.blocks(az,el)
    elif k in('budget','pensions'): hit=c.blocks(k,az,el)
    else: return T,None,None,None
    keep,low=junction.cut(T,hit); F,bad=junction.towers(towers.F_ALL,hit); J=json.load(open('towers.json')); d=Polygon(J['daley']['o'][0])
    if k!='transit' and hit(d,200): towers.SKIP.add('daley'); bad.append(('daley',d))
    print('cut down',len(low),[b[0] for b in bad]); return keep,F,low,bad
def place(k):
    import export
    if k in('budget','pensions','bears'): return export.zones()[k][0].buffer(1.2)
    if k=='housing': import plan78; return plan78.SITE().buffer(5.4,join_style=2)
    import junction; L=unary_union([LineString(l) for l in json.load(open('streets.json'))['el']]).intersection(box(-560,-600,120,900)); return L.buffer(6.2).union(box(-520,397,-10,424))
def run(out,k,az,el,wd,cx,cy,w,h,sm,plan=None):
    import bpy,cv2,export,looks
    from mathutils import Vector as V
    from PIL import Image
    p0,z,K=VIEW[k]; sc=bpy.context.scene; a,e=math.radians(az),math.radians(el); d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); R=V((-math.sin(a),math.cos(a),0)); U=d.cross(R); U=U if U.z>0 else -U; C=V((cx,cy,0)); q=V(p0)-C; sx,sy=q.dot(R)/wd+.5,.5-q.dot(U)/(wd*h/w)
    if os.environ.get('NEAR'): z*=float(os.environ['NEAR'])
    u0,u1,v0,v1=max(0,sx-.6/z),min(1,sx+.52/z),max(0,sy-.52/z),min(1,sy+.62/z); K*=float(os.environ.get('KS',1)); FW,FH=round(w*K),round(h*K); i0,i1,j0,j1=int(u0*FW),int(u1*FW),int(v0*FH),int(v1*FH); r=sc.render
    def border():
        r.resolution_x,r.resolution_y=FW,FH; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=i0/FW,i1/FW,1-j1/FH,1-j0/FH
    import sys; cityr=sys.modules['__main__']
    cityr.cam(out+'.tmp.png',az,el,wd,cx,cy,64,34,1); cam=sc.camera; S=dict(s=sm,den=sc.cycles.use_denoising,mb=sc.cycles.max_bounces,fw=sc.cycles.filter_width,ff=r.image_settings.file_format)
    try: S['mt']=r.image_settings.media_type
    except Exception: pass
    def shot(f):
        border(); sc.camera=cam; sc.cycles.samples=sm; sc.cycles.use_denoising=S['den']; sc.cycles.max_bounces=S['mb']; sc.cycles.filter_width=S['fw']
        if 'mt' in S: r.image_settings.media_type=S['mt']
        r.image_settings.file_format=S['ff']; r.filepath=f; bpy.ops.render.render(write_still=True); return np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
    def pos(): border(); return export.where(FW,FH,C,d,wd)
    Z=place(k); shapely.prepare(Z); hr=looks.HOUR; dim=DIM[hr]; up={'night':1.45,'dusk':1.18}.get(hr,1.03)*(1.22 if k=='transit' else 1)
    def tone(I,A):
        T=shapely.contains_xy(Z,A[...,0]-d.x*.05,A[...,1]-d.y*.05); T=T&(A[...,2]>(1.6 if k in('budget','pensions','bears') else -5))&((A[...,2]<18) if k=='transit' else True); m=cv2.GaussianBlur(cv2.dilate(T.astype(np.float32),np.ones((3,3))),(0,0),1.1 if k!='bears' else 3)[...,None]; o=I*(1-dim)+np.array(NAVY,np.float32)*dim; return np.clip(o*(1-m)+np.minimum(255,I*up)*m,0,255)
    if plan: [setattr(x,'hide_render',True) for g in plan for x in g]
    I=shot(out+'.tmp.png'); A=pos(); H_,W_=I.shape[:2]; A=A[:H_,:W_]; T=tone(I,A); fe=int(W_*.05); al=np.ones((H_,W_),np.float32)
    ramp=np.clip(np.arange(fe)/fe,0,1); ramp=ramp*ramp*(3-2*ramp)
    if i0>0: al[:,:fe]*=ramp
    if i1<FW: al[:,-fe:]*=ramp[::-1]
    if j0>0: al[:fe]*=ramp[:,None]
    if j1<FH: al[-fe:]*=ramp[::-1,None]
    def save(P,a,f,q=80): Image.fromarray(np.dstack([P,a*255]).round().astype(np.uint8)).save(f,quality=q,method=6)
    save(T,al,out+'.webp'); BX=[round(v,2) for v in(i0/FW*4000,j0/FW*4000,(i1-i0)/FW*4000,(j1-j0)/FW*4000)]; json.dump(dict(box=BX,at=[round(sx,4),round(sy,4)]),open(out+'.json','w'))
    if plan:
        import plan78
        [setattr(x,'hide_render',False) for g in plan for x in g]; I2=shot(out+'.tmp.png'); A=pos()[:H_,:W_]; T2=tone(I2,A); P=plan78.plan(); n=plan78.N; gs=[unary_union([p for i,(p,s) in enumerate(P) if min(n-1,i*n//len(P))==g]).buffer(3.2) for g in range(n)]
        X,Y=A[...,0]-d.x*.05,A[...,1]-d.y*.05; own=np.full((H_,W_),-1,np.int8)
        for g in range(n): own[(own<0)&(A[...,2]>2.4)&shapely.contains_xy(gs[g],X,Y)]=g
        df=np.abs(I2-I).max(-1)>5; df=cv2.morphologyEx(df.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)))>0; J,Q=np.nonzero(df&(own<0)); D=np.stack([shapely.distance(shapely.points(X[J,Q][::1],Y[J,Q][::1]),gs[g]) for g in range(n)]) if len(J) else np.zeros((n,0)); own[J,Q]=np.where(D.min(0)<170,D.argmin(0),-1)
        for g in range(n):
            m=(own==g).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3))); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0); c=T2.copy(); c[m<=0]=0; save(c,np.maximum(m,(own==g))*al,f'{out}-{g+1}.webp'); print('group',g+1,int((own==g).sum()))
    if os.environ.get('MASK'):
        w_=json.load(open('world.json')); po=lambda r:Polygon(r[0],r[1:]).buffer(0); hid=unary_union([po(r) for n_ in('over','tun') for r in w_[n_]]); shapely.prepare(hid); z0=A[...,2]; un=shapely.contains_xy(hid,A[...,0],A[...,1])
        for n_,M in(('g',z0>4.7),('l',z0>11.9),('m',(z0>4.7)|un)):
            m=cv2.resize(M.astype(np.uint8)*255,(W_*2//3,H_*2//3),interpolation=cv2.INTER_AREA); export.save(m,f'{out}-{n_}.webp')
    os.remove(out+'.tmp.png'); print('zoom',k,W_,H_,BX)
