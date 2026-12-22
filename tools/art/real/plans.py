from geo import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S={'field':(740,-1880,1060,-1650),'shedd':(1070,-1700,1280,-1510),'adler':(1690,-1830,1830,-1660),'fountain':(640,-780,790,-620),'art':(290,-420,580,-130)}
fig,ax=plt.subplots(2,3,figsize=(24,16)); ax=ax.flat
for a,(k,b) in zip(ax,S.items()):
    bb=box(*b); a.set_title(k); a.set_aspect('equal'); a.set_xlim(b[0],b[2]); a.set_ylim(b[1],b[3]); a.grid(alpha=.3)
    for h,p in ck:
        if p.intersects(bb) and p.area>20: a.fill(*p.exterior.xy,fc='#ffd9b0',ec='#d60',lw=.8,alpha=.35); a.text(p.centroid.x,p.centroid.y,f'L{h:.0f}',color='#c40',fontsize=8)
    for g in getattr(river.intersection(bb),'geoms',[river.intersection(bb)]):
        if g.geom_type=='Polygon': a.fill(*g.exterior.xy,fc='#9cf',alpha=.5)
    n=0
    for t,g in B:
        if not g.intersects(bb): continue
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon': continue
            a.plot(*q.exterior.xy,lw=1.4,color='#00f' if t.get('building:part') else '#000'); [a.plot(*i.xy,lw=1,color='#090') for i in q.interiors]
        n+=1; c=g.representative_point(); a.text(c.x,c.y,n,fontsize=9,color='#00a'); print(k,n,t.get('name',''),[round(v) for v in g.bounds],round(g.area),{x:y for x,y in t.items() if x in('height','building:levels','building:part','roof:shape','roof:height','min_height','building:min_level','roof:colour','building:colour','roof:levels')})
    for x in o['green']:
        if 'g' in x and x['t'].get('leisure')in('garden',None):
            g=ring(x)
            if g is not None and g.intersects(bb) and g.area<30000 and g.geom_type=='Polygon': a.plot(*g.exterior.xy,lw=.7,color='#5a5')
plt.tight_layout(); plt.savefig('../shots/plans.png',dpi=70)
