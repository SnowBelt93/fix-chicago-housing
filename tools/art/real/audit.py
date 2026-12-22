from solids import *
from shapely.strtree import STRtree
T=json.load(open('town.json')); Q=json.load(open('towers.json')); L=json.load(open('lake.json'))
LMK={k:unary_union([Polygon(v['o'][0]).buffer(0)]) for k,v in Q.items() if isinstance(v,dict)}
P=[Polygon(t[0][0],t[0][1:]).buffer(0) for t in T]
nm=[(t.get('name') or '',g,t) for t,g in B]; nt=STRtree([g for _,g,_ in nm])
def name(p):
    c=[(nm[i][0],nm[i][1].area,nm[i][2]) for i in nt.query(p) if nm[i][1].intersection(p).area>.5*p.area]; n=[a for a in c if a[0]]; return (min(n,key=lambda a:a[1])[0] if n else '-')
def lid(p):
    """county laser height: the tallest 2022 footprint covering most of it, and how much it covers"""
    c=[ck[i] for i in tr.query(p) if ck[i][1].intersection(p).area>.4*p.area]; return max((h for h,_ in c),default=None)
if __name__=='__main__':
    print('--- drawn inside a landmark that has its own model')
    for t,p in zip(T,P):
        for k,g in LMK.items():
            a=p.intersection(g).area
            if a>.35*p.area and p.area>25: print(k,round(p.area),'z',t[1],t[2],[round(v) for v in p.bounds],name(p))
    print('--- taller than the county measured, or much shorter (over 55 m)')
    for t,p in sorted(zip(T,P),key=lambda q:-q[0][2]):
        h=lid(p); z=t[2]
        if max(z,h or 0)>55 and p.area>150 and (h is None or z>h*1.12+5): print('HIGH' if h else 'NOLIDAR',name(p)[:40],'drawn',round(z),'measured',h and round(h),'area',round(p.area),[round(v) for v in p.bounds])
