"""What the page needs to draw the moving things itself: where lanes, tracks, boats and lights fall in the picture, and where buildings hide them.
All positions are on a 4000-wide picture. Writes <out>.json"""
import bpy,json,math,random
from mathutils import Vector as V
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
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
    def runs(c,z,st,gap,mn):
        """visible stretches of a line"""
        P=samp(c,st); Q=[px(x,y,z) for x,y in P]; ok=[inside(q,6) and clear(x,y,z) for (x,y),q in zip(P,Q)]; i=0; o=[]
        while i<len(P):
            if not ok[i]: i+=1; continue
            j=i; last=i
            while j<len(P) and (ok[j] or j-last<=gap):
                if ok[j]: last=j
                j+=1
            if last-i>=mn: o.append(Q[i:last+1])
            i=j
        return o
    def thin(q,t=.8): l=LineString(q).simplify(t); return [v for x,y in l.coords for v in(round(x),round(y))]
    fl=json.load(open('flow.json')); lanes=[]
    for c,k in fl:
        if not any(inside(px(*p,2),900) for p in c): continue
        for q in runs(c,2.2,6,2,5): lanes.append([k,*thin(q)])
    print('lanes',len(lanes),sum(math.dist(l[1:3],l[-2:]) for l in lanes))
    # trains: walk the tracks, always going as straight as possible
    def walks(T,mn,n,z,name):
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
            P=samp(c,7); Q=[px(x,y,z) for x,y in P]; ok=[inside(q,4) and clear(x,y,z) for (x,y),q in zip(P,Q)]; I=[i for i,q in enumerate(Q) if inside(q,40)]
            if len(I)*7<mn or sum(ok)*7<mn*.4: continue
            a_,b=I[0],I[-1]+1; R_.append((sum(ok),[round(v,1) for q in Q[a_:b] for v in q],''.join('1' if k else '0' for k in ok[a_:b])))
        R_.sort(key=lambda t:-t[0]); print(name,len(O),[r[0]*7 for r in R_[:n]]); return [[r[1],r[2]] for r in R_[:n]]
    el_=walks(SD['el'],700,14,9.6,'L'); me=walks(SD['tracks'],1200,10,3.8,'metra')
    # open water for sailboats
    D=json.load(open('city.json')); poly=lambda rs:Polygon(rs[0],rs[1:]).buffer(0); solid=unary_union([poly(p) for k in('pier','green','beach') for p in D[k]]).buffer(28); rn=random.Random(5); sails=[]; tries=0
    lake=unary_union([poly(p) for p in D['water']]+[box(2990,-3300,6000,4490)]).buffer(1).difference(solid).intersection(box(1250,-3300,6000,4400)); lake=max(getattr(lake,'geoms',[lake]),key=lambda g:g.area).buffer(-12)
    while len(sails)<46 and tries<9000:
        tries+=1; x,y=1300+rn.random()*2700,-2700+rn.random()*4700; g=rn.random()*6.283; L=700+rn.random()*1300; b=(x+L*math.cos(g),y+L*math.sin(g))
        if inside(px(x,y,1),60) and lake.contains(LineString([(x,y),b])) and all(clear(x+(b[0]-x)*t,y+(b[1]-y)*t,4) for t in(0,.25,.5,.75,1)): sails.append([round(v) for v in(*px(x,y,.7),*px(*b,.7))])
    # tour boats follow the river: the middle of each bridge, in order from the lake
    riv=[(1330,650),(1200,712),(1050,712),(900,703),(750,709),(600,726),(450,750),(300,755),(200,753),(100,677),(0,612),(-200,602),(-400,604),(-600,605),(-705,575),(-770,520),(-825,400),(-839,300),(-849,200),(-862,100),(-870,0),(-858,-300),(-796,-600),(-674,-900),(-613,-1300)]
    P=samp(riv,8); river=[[round(v,1) for x,y in P for v in px(x,y,1.5)],''.join('1' if inside(px(x,y,1.5),4) and clear(x,y,4) else '0' for x,y in P)]; print('river',len(P),river[1].count('1'),[tuple(map(round,p)) for p in riv])
    # windows that switch on and off, and roofs that steam in the cold
    win,steam=[],[]; i=0
    while len(win)<520 and i<60000:
        i+=1; u,v=rn.random(),rn.random(); o=C+R*(u-.5)*wd+U*(.5-v)*HH*wd+d*5000; hit,p,n,*_=sc.ray_cast(dg,o,-d)
        if hit and abs(n.z)<.2 and p.z>14: win.append([round(u*W4),round(v*W4*HH)])
    i=0
    while len(steam)<26 and i<60000:
        i+=1; u,v=rn.random(),rn.random(); o=C+R*(u-.5)*wd+U*(.5-v)*HH*wd+d*5000; hit,p,n,*_=sc.ray_cast(dg,o,-d)
        if hit and n.z>.95 and 45<p.z<260 and all(math.dist((u*W4,v*W4*HH),s)>70 for s in steam): steam.append([round(u*W4),round(v*W4*HH)])
    AT={'wheel':(1685,1072,32.5),'willis':(-685,-351,440),'willis_a':(-672.2,-351.6,528),'willis_b':(-698.6,-351.8,521),'fountain':(731.5,-694,8),'soldier':(916,-2180,20),'adler':(1748,-1742,20),'train':(-60,-380,10),'hancock':(389,1862,350),'cityhall':(-298,199,50),'bot':(-339,-515,184),'xtree':(286,128,19),'green':(120,560,1),'pier':(2352,1088,34)}
    json.dump({'w':W4,'h':round(W4*HH),'m':round(W4/wd,4),'lanes':lanes,'el':el_,'rail':me,'sails':sails,'river':river,'win':win,'steam':steam,'at':{k:[round(v,1) for v in px(*p)] for k,p in AT.items()},
        'wheel':[[round(v,2) for v in(px(1685,1072+29,32.5)[0]-px(1685,1072,32.5)[0],px(1685,1072+29,32.5)[1]-px(1685,1072,32.5)[1])],[0,round(px(1685,1072,32.5+29)[1]-px(1685,1072,32.5)[1],2)]],
        'ax':[[round(v,4) for v in(px(1,0,0)[0]-px(0,0,0)[0],px(1,0,0)[1]-px(0,0,0)[1])],[round(v,4) for v in(px(0,1,0)[0]-px(0,0,0)[0],px(0,1,0)[1]-px(0,0,0)[1])],round(px(0,0,1)[1]-px(0,0,0)[1],4)]},open(out,'w'),separators=(',',':'))
