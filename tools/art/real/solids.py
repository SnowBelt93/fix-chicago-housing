from geo import *
import re
V=box(-3000,-3400,2600,3600)
BL=[(t,g) for t,g in B if g.intersects(V) and num(t.get('layer') or 0)!=None and (num(t.get('layer') or 0) or 0)>-5]
OUT=[(t,g) for t,g in BL if 'building' in t and t.get('building:part') in (None,'yes') and t['building'] not in('roof','no') or ('building' not in t and 'building:part' not in t)]
PART=[(t,g) for t,g in BL if t.get('building:part') and 'building' not in t]
pt=STRtree([g for _,g in PART])
def ph(t):
    h=num(t.get('height') or t.get('building:height') or '')
    if h is None and num(t.get('building:levels') or '') is not None: h=num(t['building:levels'])*(3.9 if num(t['building:levels'])>15 else 3.6)+2
    return h
def pmin(t):
    m=num(t.get('min_height') or '')
    return m if m is not None else (num(t.get('building:min_level') or '') or 0)*3.6
RES=('apartments','residential','hotel','condominium','dormitory')
def ph(t):
    h=num(t.get('height') or t.get('building:height') or '')
    L=num(t.get('building:levels') or '')
    if h is None and L is not None: h=L*(3.05 if t.get('building') in RES and L>12 else 3.9 if L>12 else 3.6)+(6 if L>12 else 2)
    return h
FIX=[('BMO Tower',222),('One Magnificent Mile',205),('NBC Tower',191),('Millennium Centre',186),('1000 Lake Shore Plaza',180),('Accenture Tower',179),('The Fordham',175),('Palmolive Building',172),('First United Methodist',120),('Civic Opera House',169),('Harold Washington Library Center',48),('Field Museum',26),('Shedd Aquarium',18),('Adler Planetarium',14),('The Drake Hotel',54),('Old Chicago Post Office',66),('Merchandise Mart',76),('Chicago Water Tower',47),('Holy Name Cathedral',26),('Chicago Cultural Center',32),('Cook County Building',67),('Chicago City Hall',67),('Chicago Union Station',32),('Chicago Theatre',30),('Wrigley Building',89.6)]
FIX=dict(FIX); FIX.update({'One Museum Park East':221,'One Museum Park':221,'The Grant':181,'One Museum Park West':181,'Cirrus':171,'Optima Signature':179,'Sharp Building':57})
import os
if os.path.exists('city13.pkl'):
    C13=[(s_,Polygon(r).buffer(0)) for s_,f_,u_,r in pickle.load(open('city13.pkl','rb'))]; c13=STRtree([p for _,p in C13])
def stories(g,k=.55):
    c=[(C13[i][0],C13[i][1].intersection(g).area/max(C13[i][1].area,g.area)) for i in c13.query(g)]; c=[x for x in c if x[1]>k and x[0]>0]; return max(c,key=lambda x:x[1])[0] if c else None
def guessed(g,c,t):
    """No height in the map. The city's story count first; then a measured height, but only from a footprint about this building's own size, never from a bigger neighbour."""
    s_=stories(g); own=max((q[0] for q in c if q[1].area<g.area*1.8),default=None)
    top_=max((q[0] for q in c),default=None)
    if s_ and top_ and top_<.6*(s_*3.7+2): return min(top_,24)                                # the count belongs to a tower next door
    if s_: e=s_*3.7+2; return own if own and .6*e<own<1.6*e else e
    if own: return own if own<60 or g.area>450 else 14
    if g.area<150: return 5
    big_=max((q[0] for q in c),default=8); return big_ if big_<16 else 32 if (g.area>700 and big_<50) else 14
def build():
    ot=STRtree([g for _,g in OUT]); S=[]
    for k,(t,g) in enumerate(OUT):
        n=t.get('name','')
        ps=[PART[i] for i in pt.query(g) if PART[i][1].intersection(g).area>.6*PART[i][1].area]
        h=FIX.get(n) or ph(t); guess=False
        if h is None:
            inner=[OUT[i] for i in ot.query(g) if i!=k and OUT[i][1].intersection(g).area>.6*OUT[i][1].area and OUT[i][1].area>250]
            c=[ck[i] for i in tr.query(g) if ck[i][1].intersection(g).area>.45*g.area]
            h=18 if inner and g.area>1500 else guessed(g,c,t); guess=True
        if n=='875 N Michigan' or n=='Soldier Field': continue                                # these two have their own shapes below
        if ps:
            hs=[(p,ph(pt_) ,pmin(pt_)) for pt_,p in ps]; cov=unary_union([p for p,_,_ in hs]).intersection(g).area/g.area; top=max((q or 0) for _,q,_ in hs)
            if n=='One Chicago': hs=[(p,296 if p.centroid.x>g.centroid.x-0 else 174,0) for p,_,_ in hs if p.area>1000]; h=30; cov=0
            if n in FIX and top>FIX[n]*1.03 and n!='Wrigley Building': hs=[(p,(q or 0)*FIX[n]/top or None,m*FIX[n]/top) for p,q,m in hs]
            if n=='Optima Signature': S.append((unary_union([g.difference(unary_union([p for p,_,_ in hs]).buffer(.5))]).buffer(-1).buffer(1),0,179))
            low=[q for _,q,m in hs if q and m<3]
            for p,q,m in hs: S.append((p,m,q if q else min(h,20)))
            if cov<.93: S.append((g,0,h if h<top*.8 or top==0 else (min(low) if low and cov>.5 else 22)))
        else: S.append((g,0,h))
    hub=lambda n:[g for t,g in OUT if t.get('name')==n][0]
    # John Hancock Center: 81 x 50 m at the street, 49 x 30 m at the roof, 344 m; two antennas (to 457 m)
    m=max((g for t,g in PART if t.get('height')=='337'),key=lambda g:g.area); c=hub('875 N Michigan').centroid
    return S,(c.x,c.y)
