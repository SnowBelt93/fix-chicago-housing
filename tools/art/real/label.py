"""Names on the picture: python3 label.py in.png out.jpg azim elev width cx cy [min height]"""
import sys,json,math
from audit import *
from PIL import Image,ImageDraw,ImageFont
src,out,az,el,wd,cx,cy=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]); mh=float(sys.argv[8]) if len(sys.argv)>8 else 120
im=Image.open(src).convert('RGB'); W,H=im.size; a,e=math.radians(az),math.radians(el); d=(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)); r=(-math.sin(a),math.cos(a),0); u=(-math.cos(a)*math.sin(e),-math.sin(a)*math.sin(e),math.cos(e)); k=W/wd
pr=lambda x,y,z:(W/2+k*((x-cx)*r[0]+(y-cy)*r[1]),H/2-k*((x-cx)*u[0]+(y-cy)*u[1]+z*u[2])); dep=lambda x,y,z:x*d[0]+y*d[1]+z*d[2]
NM={'willis':('Willis Tower',442),'s311':('311 S. Wacker',293),'bot':('Board of Trade',184),'hall2':('City Hall',64),'chase':('Chase Tower',259),'library':('Washington Library',60),'theatre':('Chicago Theatre',30),'cultural':('Cultural Center',31),'carbide':('Carbide & Carbon',153),'crain':('Crain (diamond roof)',177),'cna':('Big Red (CNA)',183),'aon':('Aon Center',346),'pru2':('Two Prudential',303),'pru1':('One Prudential',183),'aqua':('Aqua',262),'regis':('St. Regis',363),'w333':('333 W. Wacker',146),'mart':('Merchandise Mart',104),'marina1':('Marina City',179),'marina2':('Marina City',179),'wrigley_all':('Wrigley Building',130),'tribune':('Tribune Tower',141),'watertower':('Water Tower',50),'hancock':('The former Hancock',344),'trump':('Trump Tower',360),'onechi':('One Chicago',290),'nema':('NEMA',273),'holy':('Holy Name',62),'drake':('Drake Hotel',52),'d860':('860–880 Lake Shore',82),'lpt':('Lake Point Tower',197),'union':('Union Station',48),'post':('Old Post Office',60),'franklin':('Franklin Center',300),'n900':('900 N. Michigan',265),'park':('Park Tower',257),'opera':('Civic Opera',168),'daley':('Daley Center',198),'palmolive':('Palmolive',172),'london':('London House',98),'jewel':('35 E. Wacker',160),'temple':('Chicago Temple',173)}
I=[]
for key,(n,h) in NM.items():
    v=Q[key]; g=Polygon((v[0][0] if isinstance(v,list) else v['o'][0])); 
    if key in('trump','willis','hancock','bot','chase','park','n900','franklin','lpt','aon','tribune') and isinstance(v,dict) and v['p']: g=Polygon(max(v['p'],key=lambda p:p[2] if Polygon(p[0][0]).area>250 else 0)[0][0])
    I.append((n,h,g,True))
seen={n for n,*_ in I}
for t,p in zip(T,P): I.append((name(p),t[2],p,False))
box_=[]
for n,h,g,_ in I: q=[pr(x,y,z) for x,y in g.convex_hull.exterior.coords for z in(0,h)]; from shapely.geometry import MultiPoint; box_.append((MultiPoint(q).convex_hull,dep(g.centroid.x,g.centroid.y,0)))
f=ImageFont.truetype(next(p for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if __import__('os').path.exists(p)),int(W/95)); D=ImageDraw.Draw(im); used=[]; done=set(); n_=0
for i in sorted(range(len(I)),key=lambda i:(-I[i][3],-I[i][1])):
    n,h,g,lm=I[i]
    if (not lm and h<mh) or n in('-','') or (n in done): continue
    c=g.representative_point(); x,y=pr(c.x,c.y,h); 
    if not(20<x<W-20 and 30<y<H-20): continue
    base=dep(c.x,c.y,0)
    if any(j!=i and b[1]>base+4 and I[j][1]>15 and b[0].contains(Point(x,y)) for j,b in enumerate(box_)): continue
    n=n if len(n)<30 else n[:28]+'…'; w=D.textlength(n,font=f); hh=int(W/72)
    for dy in(-34,-58,-82,-106,-130,-154,24): 
        X=min(max(x-w/2,4),W-w-12); b=(X-5,y+dy-2,X+w+5,y+dy+hh)
        if b[1]>2 and not any(b[0]<q[2]+3 and b[2]>q[0]-3 and b[1]<q[3]+3 and b[3]>q[1]-3 for q in used): break
    else: continue
    used.append(b); done.add(I[i][0]); n_+=1; D.line([(x,y),(x,b[3] if dy<0 else b[1])],fill='#1a1d21',width=2); D.ellipse((x-3,y-3,x+3,y+3),fill='#1a1d21'); D.rounded_rectangle(b,5,fill='#ffffff' if not lm else '#1c3f73',outline='#1a1d21'); D.text((X,y+dy),n,font=f,fill='#1a1d21' if not lm else '#ffffff')
im.save(out,quality=92); print(n_,'labels')
