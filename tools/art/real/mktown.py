"""Every ordinary downtown building with a style: from its mapped color or material where there is one, else by age, height and use. Landmarks with their own models are left out."""
from solids import *
import hashlib
S=[]; _app=None
src=open('solids.py').read(); a=src.index('def build():'); code=src[a:].replace('S.append((p,m,q if q else min(h,20)))','S.append((p,m,q if q else min(h,20),{**t,**{k:v for k,v in next((a_ for a_,b_ in ps if b_ is p),{}).items()},"_n":n}))').replace('S.append((g,0,h if h<top*.8 or top==0 else (min(low) if low and cov>.5 else 22)))','S.append((g,0,h if h<top*.8 or top==0 else (min(low) if low and cov>.5 else 22),{**t,"_n":n}))').replace('else: S.append((g,0,h))','else: S.append((g,0,h,{**t,"_n":n}))')
code=code.replace('.buffer(-1).buffer(1),0,179))','.buffer(-1).buffer(1),0,179,{**t,"_n":n+" "}))')
assert code.count('"_n":n')==4; exec(code); S,hc=build()
OWN=json.load(open('own.json')) if __import__('os').path.exists('own.json') else []           # names built in towers.py / lake.py / soldier.py
HEX=lambda c:c if c and c.startswith('#') and len(c)==7 else {'white':'#e8e6e0','black':'#2a2b2d','red':'#a8483c','beige':'#cfc0a6','tan':'#bfa98a','brown':'#7d5a47','gray':'#9d9d9a','grey':'#9d9d9a','lightgrey':'#cfd0cf','lightgray':'#cfd0cf','silver':'#c4cacd','blue':'#6f9bb8','green':'#7fa392','darkgrey':'#6b6d6f','darkgray':'#6b6d6f','yellow':'#d9c27a','cream':'#e5dcc4'}.get(c)
_Q=json.load(open('towers.json')); LMZ={k:Polygon(v['o'][0]).buffer(.5) for k,v in _Q.items() if isinstance(v,dict)}
LMZ.update({k+str(i):Polygon(r[0]).buffer(.5) for k,v in _Q.items() if isinstance(v,list) for i,r in enumerate(v)}); LMZ['navy']=box(1491,1024,1628,1116); LMZ['ball']=box(2225,1045,2392,1125)
OVR=[((185,-630),143),((-790,-405),65),((-368,-622),157),((670,1129),123),((254,1375),130),((-870,620),146)]                # tagged too low; city floor count and measured height agree with each other
KN=[('Mid-Continental','silver'),('Onterie','conc'),('30 North LaSalle','gray'),('120 North LaSalle','steel'),('Heitman','steel'),('One Bennett','lime'),('Club Quarters Hotel, Wacker','terra'),('Kemper','white'),('Optima Signature','steel'),('Optima Center','steel'),('River Plaza','beige'),('55 West Monroe','silver'),('One North LaSalle','lime'),('Chicago Mercantile','pink'),('191 North Wacker','silver'),('155 North Wacker','silver'),('321 North Clark','steel'),('Pittsfield','terra'),('10 South LaSalle','steel'),('200 South Wacker','silver'),('PNC','silver'),('LaSalle - Wacker','lime'),('Bankers Building','brick3'),('33 North LaSalle','lime'),('InterContinental','lime'),('Hotel InterContinental','lime'),('Omni','beige'),('George W. Dunne','conc'),('Randolph Tower','terra'),('Willoughby','lime'),('225 West Wacker','gray'),('300 South Wacker','steel'),('McClurg','conc'),('American Medical','gray'),('Fairmont','pink'),('Northern Trust','conc'),('150 South Wacker','dark'),('Two First National','conc'),('777 North Michigan','conc'),('333 North Michigan','lime'),('Ralph H. Metcalfe','black'),('The Royal Sonesta','dark'),('The Plaza on DeWitt','white'),('Drake Tower','brick3'),('River City','conc'),('Kingsbury Plaza','conc'),('Columbus Plaza','bronze'),('North Harbor','beige'),('The Parkshore','beige'),('Two Illinois','black'),('Three Illinois','black'),('One Illinois','black'),('MILA','sky'),('Millennium Park Plaza','beige'),('500 North Lake','sky'),('Roosevelt University Wabash','teal'),('Jewelers','lime'),('Symphony Center','brick2'),('Auditorium','lime2'),('Congress Plaza','lime'),('Carbon','dark'),('One Financial','silver'),('425 South Financial','silver'),('400 Lake Shore','silver'),('Cirrus','blue'),('Cascade','blue'),('Aqua','sky'),('Salesforce Tower','blue'),('110 North Wacker','silver'),('River Point','blue'),('150 N','silver'),('BMO Tower','blue'),('Legacy','blue'),('300 N','sky'),('Three First','pink'),('77 West','white'),('Blue Cross','blue'),('330 N','black'),('AMA Plaza','black'),('Langham','black'),('Kluczynski','black'),('Dirksen','black'),('Federal Plaza','black'),('IBM','black'),('111 South Wacker','blue'),('71 South Wacker','silver'),('Hyatt Center','silver'),('One North Wacker','blue'),('UBS','blue'),('One South Wacker','steel'),('Water Tower Place','white'),('Olympia','pink'),('One Magnificent','pink'),('NBC Tower','lime'),('Leo Burnett','gray'),('Chicago Title','silver'),('Accenture','blue'),('Citadel','silver'),('Chicago Temple','lime'),('1000M','steel'),('Bennett','lime'),('340 on','sky'),('Heritage','beige'),('Millennium Centre','white'),('Grand Plaza','beige'),('Essex','steel'),('One Museum Park','sky'),('Harbor Point','bronze'),('Outer Drive East','bronze'),('Equitable','black'),('401 N','black'),('Illinois Center','black'),('Michigan Plaza','black'),('Hyatt Regency','brick2'),('Swiss','teal'),('Sheraton','beige'),('Monadnock','brick2'),('Rookery','brick2'),('Marquette','brick3'),('Hilton','brick'),('Palmer House','lime'),('Intercontinental','lime'),('Newberry Plaza','beige'),('Presidential Towers','beige'),('Thompson Center','sky'),('James R. Thompson','sky'),('Everett','dark'),('Mies','black'),('Field Building','lime'),('LaSalle National','lime'),('Bank of America Tower','silver'),('Wolf Point','sky'),('OneEleven','sky'),('Park Millennium','condo'),('Loews','sky'),('Merchandise','lime'),('Apparel','lime'),('Boeing','silver'),('100 North Riverside','silver'),('Gleacher','lime'),('Residence','condo'),('McCormick','lime')]
import colorsys
def calm(c):
    if not c: return c
    r,g_,b=[int(c[i:i+2],16)/255 for i in(1,3,5)]; h,l,s_=colorsys.rgb_to_hls(r,g_,b); r,g_,b=colorsys.hls_to_rgb(h,min(.86,max(.2,l)),min(s_,.38)); return '#%02x%02x%02x'%tuple(round(v*255) for v in(r,g_,b))
def style(t,g,h):
    r=int(hashlib.md5(f"{t.get('_n') or ''}{round(g.centroid.x/4)}{round(g.centroid.y/4)}".encode()).hexdigest()[:8],16)/2**32
    mt=t.get('building:material') or t.get('material') or ''; c=calm(HEX(t.get('building:colour'))); y=num((t.get('start_date') or '')[:4]) if (t.get('start_date') or '')[:4].isdigit() else None; res=t.get('building') in RES; x,yy=g.centroid.x,g.centroid.y; loop=-760<x<260 and -900<yy<560
    pick=lambda *o:o[int(r*len(o))]
    for k_,v_ in KN:
        if h>30 and (t.get('_n') or t.get('name') or '').startswith(k_): return v_,None
    if h<14 and yy<520 and x>262 and y is None: return 'lime2',c
    if 'glass' in mt or 'mirror' in mt: s=pick('blue','steel','silver','sky','teal','blue','silver')
    elif 'brick' in mt: s=pick('brick','brick2','brick3')
    elif mt in('limestone','stone','sandstone','granite'): s=pick('lime','lime2')
    elif 'concrete' in mt: s=pick('conc','beige','condo2')
    elif 'metal' in mt or 'steel' in mt: s=pick('steel','black','silver')
    elif 'terracotta' in mt: s='terra'
    elif h<16 and g.area<130: s='lime2'
    elif h<16: s=pick('brick','brick2','brick3','brick','gray','tan','lime2','conc')
    elif h<34: s=pick('brick','brick3','brick2','lime','tan','conc','gray','beige')
    elif h<75: s=pick('lime','lime2','terra','brick3','brick','beige','lime','conc') if loop or (y and y<1945) else pick('brick3','beige','condo','conc','tan','condo2','sky','brick')
    elif y and y<1945: s=pick('lime','terra','lime2')
    elif res or (h<150 and not loop): s=pick('condo','beige','sky','condo2','conc','white','lime2','blue','tan','condo','beige','silver')
    elif loop: s=pick('lime','steel','blue','silver','dark','pink','gray','lime2','silver','terra','lime')
    else: s=pick('blue','sky','silver','steel','condo','beige')
    return s,c
out=[]; V=box(-2990,-4390,2990,4490); sf=Point(913,-2192).buffer(150); from collections import Counter; C=Counter(); OZ=unary_union([Polygon(r).buffer(1) for r in json.load(open('zones.json'))]) if __import__('os').path.exists('zones.json') else Polygon()
for g,a,b_,t in S:
    if not b_ or b_-a<1 or not g.intersects(V) or g.within(sf): continue
    if t.get('_n') in OWN or t.get('name') in OWN or OZ.contains(g.representative_point()): continue
    if g.intersects(box(900,-3500,1900,-2700)) and g.area>20000: a,b_=min(a,30),min(b_,42)
    if any(g.intersection(q).area>.5*g.area and not(b_<8 and q is LMZ.get('marina1')) for q in LMZ.values()): continue
    for q_,h_ in OVR:
        if a==0 and g.contains(Point(q_)): b_=h_
    if g.within(box(1600,1025,1800,1125)): b_=min(b_,6)
    g=g.simplify(.6); s,c=style(t,g,b_)
    if g.intersects(box(1560,1180,2300,1700)) and g.area>1500: s,c='conc',None; C[s]+=1
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='Polygon' and q.area>8: out.append([[[[round(x,1),round(y,1)] for x,y in r.coords[:-1]] for r in [q.exterior,*[i for i in q.interiors if Polygon(i).area>12]]],round(a,1),round(b_,1),s,c,t.get('roof:shape') or ''])
json.dump(out,open('town.json','w')); print(len(out),C)
