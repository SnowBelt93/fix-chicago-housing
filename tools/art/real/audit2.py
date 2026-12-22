from audit import *
ot=[(t,g) for t,g in OUT]; os_=STRtree([g for _,g in ot]); idx={round(g.centroid.x,1)*1e5+round(g.centroid.y,1):t for t,g in ot}
print('--- no height in the map: borrowed from a much bigger neighbour')
bad=0
for t,p in zip(T,P):
    c=[ot[i] for i in os_.query(p) if ot[i][1].intersection(p).area>.9*p.area and abs(ot[i][1].area-p.area)<.12*p.area]
    if not c or t[2]<16 or t[1]>0: continue
    tg=c[0][0]
    if ph(tg) is not None or FIX.get(tg.get('name','')): continue
    s=[ck[i] for i in tr.query(p) if ck[i][1].intersection(p).area>.45*p.area]
    if not s: continue
    own=[h for h,q in s if q.area<p.area*2.2]
    if not own: bad+=1; t[2]>30 and print(round(t[2]),'m',tg.get('name','-')[:36],tg.get('building'),round(p.area),'from',[(round(h),round(q.area)) for h,q in s][:3],[round(v) for v in p.bounds])
print('total',bad)
print('--- drawn much shorter than measured')
for t,p in zip(T,P):
    if p.area<250 or t[1]>0: continue
    s=[(h,q) for i in tr.query(p) for h,q in [ck[i]] if q.intersection(p).area>.6*p.area and .5<q.area/p.area<1.8]
    if s:
        h=max(a for a,_ in s); mx=max(b[2] for b,q in zip(T,P) if q.intersects(p) and q.intersection(p).area>.2*min(q.area,p.area))
        if h>45 and mx<h*.75: print(name(p)[:36],'drawn',round(mx),'measured',round(h),round(p.area),[round(v) for v in p.bounds])
print('--- measured by the county but missing')
pt_=STRtree(P); lm=unary_union(list(LMK.values())+[Polygon(r).buffer(2) for r in json.load(open('zones.json'))])
for h,q in ck:
    if h>30 and q.area>300 and q.within(box(-2000,-3000,2400,3000)) and not lm.intersects(q.representative_point()):
        a=sum(P[i].intersection(q).area for i in pt_.query(q)); a<.3*q.area and print(round(h),round(q.area),[round(v) for v in q.bounds],round(a/q.area,2))
print('--- two towers in one spot')
for i,(t,p) in enumerate(zip(T,P)):
    if t[2]<60: continue
    for j in pt_.query(p):
        if j>i and T[j][2]>60 and P[j].intersection(p).area>.5*min(p.area,P[j].area) and name(p)!=name(P[j]): print(name(p),round(t[2]),'|',name(P[j]),round(T[j][2]),[round(v) for v in p.bounds])
