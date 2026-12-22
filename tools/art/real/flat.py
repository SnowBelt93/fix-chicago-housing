from geo import *
from PIL import Image,ImageDraw,ImageFont
FT='/mnt/skills/examples/canvas-design/canvas-fonts/InstrumentSans-Bold.ttf'; FR=FT.replace('Bold','Regular')
water=river
# name, probe point (m east, north of State & Madison), way its front faces
LM=[('Willis Tower',-678,-368,''),('311 S. Wacker',-661,-509,''),('Board of Trade',-372,-480,'N'),('City Hall',-322,200,''),('Chase Tower',-195,-48,''),('Washington Library',-35,-637,'E'),('Chicago Theatre',45,374,'W'),('Cultural Center',233,202,''),('Carbide & Carbon',231,498,''),('Crain (150 N. Michigan)',234,309,''),('CNA (Big Red)',178,-517,''),('Art Institute',310,-272,'W'),('Pritzker bandshell',491,179,'S'),('Aon Center',520,360,''),('Two Prudential',421,373,''),('Aqua',657,463,''),('St. Regis',871,570,''),('333 W. Wacker',-674,449,''),('Merchandise Mart',-629,722,'S'),('Marina City',-112,656,''),('Wrigley Building',243,853,''),('Tribune Tower',371,944,'W'),('Water Tower',278,1679,''),('The Hancock',385,1860,''),('Trump Tower',111,761,''),('One Chicago',-104,1572,''),('NEMA',480,-1600,''),('Holy Name Cathedral',50,1520,''),('Drake Hotel',363,2040,''),('860-880 Lake Shore',737,1866,''),('Lake Point Tower',1283,1051,''),('Navy Pier',2022,1080,''),('Union Station',-1043,-375,'E'),('Old Post Office',-909,-714,''),('Field Museum',897,-1757,'N'),('Shedd Aquarium',1175,-1602,'W'),('Adler Planetarium',1758,-1742,'W'),('Soldier Field',922,-2200,'')]
EX=[('Buckingham Fountain',723,-683),('Navy Pier wheel',1690,1075)]
bt=STRtree([g for _,g in B]); H=[None]*len(B)
def big(x,y):
    q=Point(x,y); c=[B[i] for i in bt.query(q.buffer(12)) if B[i][1].distance(q)<12 and ('building' in B[i][0] or 'name' in B[i][0])]; return max(c,key=lambda t:t[1].area) if c else None
NM={'Pritzker bandshell':['Jay Pritzker Pavilion'],'City Hall':['Cook County Building','Chicago City Hall','City Hall'],'Marina City':['Marina City 1','Marina City 2'],'860-880 Lake Shore':['860 Lake Shore Drive','880 Lake Shore Drive','860-880 Lake Shore Drive'],'Holy Name Cathedral':['Holy Name Cathedral'],'NEMA':['NEMA Chicago','NEMA'],'Art Institute':['The Art Institute of Chicago','Modern Wing'],'Navy Pier':['Festival Hall','Aon Grand Ballroom','Navy Pier','Family Pavilion']}
def pickb(n,x,y):
    q=Point(x,y)
    if n=='Soldier Field': c=[b for b in B if b[1].distance(q)<130 and b[1].area>15000]; return c[0]
    if n in NM:
        c=[b for b in B if b[0].get('name') in NM[n] and b[1].distance(q)<600]
        if c: return (dict(c[0][0],name=' + '.join(b[0]['name'] for b in c)),unary_union([b[1] for b in c]))
        print('by name failed',n)
    return big(x,y)
LB={n:pickb(n,x,y) for n,x,y,_ in LM}
def draw(x0,y0,x1,y1,S,out,labels=True,fs=30,box_=None):
    A=2; s=S*A; w,h=int((x1-x0)*s),int((y1-y0)*s); im=Image.new('RGB',(w,h),'#f1eee6'); d=ImageDraw.Draw(im); T=lambda c:[((x-x0)*s,(y1-y)*s) for x,y in c]; fr=box(x0-60,y0-60,x1+60,y1+60)
    def poly(g,c,ol=None,wd=1):
        g=g.intersection(fr) if g.is_valid else g.buffer(0).intersection(fr)
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon' or q.is_empty: continue
            if q.interiors:
                from shapely.ops import triangulate
                mk=Image.new('1',(w,h)); m=ImageDraw.Draw(mk); m.polygon(T(q.exterior.coords),fill=1); [m.polygon(T(i.coords),fill=0) for i in q.interiors]; im.paste(c,(0,0),mk)
            else: d.polygon(T(q.exterior.coords),fill=c)
            if ol: d.line(T(q.exterior.coords),fill=ol,width=wd)
    poly(water,'#a5cde2'); poly(green.difference(water),'#cbe0b8'); poly(beach,'#ecdcb4'); poly(pier,'#e6dfd0')
    for k,t,l in roads:
        if t.get('tunnel') or not l.intersects(fr): continue
        d.line(T(l.coords),fill='#ffffff',width=max(1,int(W[k]*s)),joint='curve')
    for l in rail:
        if l.intersects(fr): d.line(T(l.coords),fill='#c9c4ba',width=max(1,int(2.2*s)))
    for i in bt.query(fr):
        t,g=B[i]
        if 'building:part' in t and 'building' not in t: continue
        if H[i] is None: H[i]=height(t,g)
        v=min(1,H[i]/230)**.6; c=tuple(int(a+(b-a)*v) for a,b in zip((205,203,198),(74,84,98))); poly(g,c)
    for t,l in el:
        if l.intersects(fr) and num(t.get('layer') or 0)!=None and (num(t.get('layer') or 0) or 0)>=0: d.line(T(l.coords),fill='#1d4580',width=max(2,int(7*s)))
    f=ImageFont.truetype(FT,fs*A); used=[]; pts=[]
    for n,x,y,fc in LM:
        if LB[n] is None: print('missing',n); continue
        g=LB[n][1]
        if not g.intersects(box(x0,y0,x1,y1)): continue
        poly(g,'#e4002b'); c=g.centroid; pts.append((n,(c.x,c.y),fc,g))
    for n,x,y in EX:
        if x0<x<x1 and y0<y<y1: pts.append((n,(x,y),'',Point(x,y).buffer(22))); poly(pts[-1][3],'#e4002b')
    for n,c,fc,g in pts:
        if fc:
            dx,dy={'N':(0,1),'S':(0,-1),'E':(1,0),'W':(-1,0)}[fc]; bx=g.bounds; hx=(bx[2]-bx[0])/2 if dx else 0; hy=(bx[3]-bx[1])/2 if dy else 0; m=((bx[0]+bx[2])/2+dx*hx,(bx[1]+bx[3])/2+dy*hy); L_=26/S; a=T([m,(m[0]+dx*L_,m[1]+dy*L_)]); d.line(a,fill='#1a1d21',width=5*A); q=T([(m[0]+dx*L_*1.5,m[1]+dy*L_*1.5),(m[0]+dx*L_*.9-dy*L_*.35,m[1]+dy*L_*.9+dx*L_*.35),(m[0]+dx*L_*.9+dy*L_*.35,m[1]+dy*L_*.9-dx*L_*.35)]); d.polygon(q,fill='#1a1d21'); xs,ys=zip(*(a+q)); used.append((min(xs),min(ys),max(xs),max(ys)))
    obst=[(lambda b:(T([(b[0],b[3])])[0]+T([(b[2],b[1])])[0]))(g.bounds) for _,_,_,g in pts]
    if labels:
        import math
        for (n,c,fc,g) in sorted(pts,key=lambda t:-t[1][1]):
            tw=d.textlength(n,font=f); th=fs*A*1.25; px,py=T([c])[0]; best=None
            for r in range(1,16):
                for a in range(0,360,15):
                    R=(20+r*fs*.7)*A; ax,ay=px+R*math.cos(math.radians(a))*1.3,py+R*math.sin(math.radians(a)); X=ax if math.cos(math.radians(a))>.3 else ax-tw if math.cos(math.radians(a))<-.3 else ax-tw/2; b=(X-8*A,ay-th/2,X+tw+8*A,ay+th/2)
                    if b[0]<4 or b[2]>w-4 or b[1]<4 or b[3]>h-4: continue
                    hit=lambda o:not(b[2]<o[0] or b[0]>o[2] or b[3]<o[1] or b[1]>o[3])
                    if any(hit(o) for o in used) : continue
                    k=sum(hit(o) for o in obst)*60+r*7+(0 if a%90 else 1)
                    if best is None or k<best[0]: best=(k,b,X,ay)
            if not best: print('no label room',n); continue
            _,b,X,ay=best; used.append(b); qx,qy=min(max(px,b[0]),b[2]),min(max(py,b[1]),b[3]); d.line([(px,py),(qx,qy)],fill='#1a1d21',width=2*A); d.ellipse([px-5*A,py-5*A,px+5*A,py+5*A],fill='white',outline='#1a1d21',width=2*A); d.rounded_rectangle(b,radius=8*A,fill='white',outline='#1a1d21',width=A); d.text((X,ay),n,font=f,fill='#1a1d21',anchor='lm')
    if box_: d.line(T(box_),fill='#e4002b',width=6*A)
    nx,ny=w-46*A,h-52*A; d.polygon([(nx,ny-34*A),(nx-14*A,ny+8*A),(nx,ny),(nx+14*A,ny+8*A)],fill='#1a1d21'); d.text((nx,ny+26*A),'N',font=f,fill='#1a1d21',anchor='mm')
    im=im.resize((w//A,h//A),Image.LANCZOS); im.save(out); print(out,im.size)
if __name__=='__main__':
    D='/home/claude/work/'
    draw(-1350,-2650,2350,2350,.36,D+'1 The whole map.png',fs=19)
    draw(-950,300,2350,2300,.5,D+'2 North - river to the Hancock.png',fs=30)
    draw(-1250,-900,1100,800,.7,D+'3 The Loop.png',fs=30)
    draw(-100,-2600,2100,-850,.7,D+'4 Museum Campus.png',fs=32)
    for n in LB: print(n, LB[n] and (LB[n][0].get('name'), round(height(*LB[n]))), end='; ')
