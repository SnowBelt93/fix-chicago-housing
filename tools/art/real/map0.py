import gzip,json,pickle,struct
from load import *
from shapely.geometry import Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union
F=box(-1700,-3300,2500,3000); R='/home/claude/fix-chicago-housing/'
m=json.load(open(R+'meta.json')); 
def P(r):
    p=Polygon([xy(*q[:2]) for q in r]); return p if p.is_valid else p.buffer(0)
lake=unary_union([P(q[0] if isinstance(q[0][0],list) else q) for q in m['lake']]).intersection(F)
L=json.load(gzip.open('land.json.gz')); W=[];K=[]
def PH(r):
    p=P(r[0])
    for h in r[1:]: p=p.difference(P(h))
    return p
for r in L:
    if r[1] in('natural=water','leisure=park','leisure=nature_reserve','boundary=protected_area','natural=wood'):
        try:p=PH(r[3])
        except Exception: continue
        if p.intersects(F): (W if 'water' in r[1] else K).append((r[2],p.intersection(F)))
print('lake verts',len(lake.exterior.coords) if lake.geom_type=='Polygon' else lake.geom_type)
B=pickle.load(open('b.pkl','rb'))
from PIL import Image,ImageDraw
S=.42; w,h=int(4200*S),int(6300*S); im=Image.new('RGB',(w,h),'#efece4'); d=ImageDraw.Draw(im); T=lambda c:[((x+1700)*S,(3000-y)*S) for x,y in c]
def poly(g,c):
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='Polygon' and not q.is_empty: d.polygon(T(q.exterior.coords),fill=c); [d.polygon(T(i.coords),fill='#efece4') for i in q.interiors]
poly(lake,'#9cc7de')
for n,p in K: poly(p,'#c5ddb0')
for n,p in W: poly(p,'#6fa9c9')
for hh,p in B:
    if len(p)>2: d.polygon(T(p),fill='#8a8f96')
im.save('/home/claude/work/shots/m0.png'); print(w,h)
