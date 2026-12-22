import gzip,json,pickle
from load import *
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union,polygonize,linemerge
from shapely.strtree import STRtree
o=json.load(gzip.open('osm.json.gz')); F=box(-3000,-4400,3000,4500)
L=lambda g:LineString([xy(*p) for p in g])
def ring(x):
    if 'g' in x: return Polygon([xy(*p) for p in x['g']]).buffer(0) if len(x['g'])>3 and x['g'][0]==x['g'][-1] else None
    a=unary_union(list(polygonize(linemerge([L(g) for r,g in x['m'] if r!='inner' and len(g)>1])))) if any(r!='inner' for r,_ in x['m']) else None
    i=[L(g) for r,g in x['m'] if r=='inner' and len(g)>1]
    return a.difference(unary_union(list(polygonize(linemerge(i) if len(i)>1 else i)))) if a is not None and i else a
def many(k,f): return [g.intersection(F) for x in o[k] if f(x['t']) for g in [ring(x)] if g is not None and not g.is_empty and g.intersects(F)]
coast=unary_union([L(x['g']) for x in o['water'] if 'g' in x and x['t'].get('natural')=='coastline'])
pcs=list(polygonize(unary_union([coast.intersection(F.buffer(1)),F.exterior])))
lake=unary_union([p for p in pcs if p.contains(Point(2900,-3000)) or p.contains(Point(2900,3000)) or p.contains(Point(1900,0))])
river=unary_union(many('water',lambda t:t.get('natural')=='water'))
pier=unary_union([g for x in o['water'] if x['t'].get('man_made') in('pier','breakwater','groyne') for g in [ring(x) or (L(x['g']).buffer(1.5 if x['t'].get('man_made')=='pier' and x['t'].get('width') is None else 4) if 'g' in x else None)] if g is not None])
beach=unary_union(many('water',lambda t:t.get('natural') in('beach','sand')))
green=unary_union(many('green',lambda t:t.get('leisure') in('park','garden') or t.get('landuse') in('grass','recreation_ground') or t.get('natural') in('wood','scrub')))
trees=[xy(*x['p']) for x in o['green'] if 'p' in x]
W={'motorway':26,'trunk':22,'primary':20,'secondary':17,'tertiary':14,'residential':11,'unclassified':11,'motorway_link':9,'trunk_link':9,'primary_link':8,'secondary_link':8,'tertiary_link':8}
roads=[(x['t']['highway'],x['t'],L(x['g'])) for x in o['roads'] if x['t'].get('highway') in W]
el=[(x['t'],L(x['g'])) for x in o['roads'] if x['t'].get('railway') in('subway','light_rail') and not x['t'].get('tunnel')]
rail=[L(x['g']) for x in o['roads'] if x['t'].get('railway')=='rail']
B=[(x['t'],g) for x in o['build'] for g in [ring(x)] if g is not None and not g.is_empty and g.area>12 and g.intersects(F)]
def num(s):
    try: return float(str(s).replace('m','').split()[0])
    except Exception: return None
ck=[(h,Polygon(p).buffer(0)) for h,p in pickle.load(open('b.pkl','rb')) if len(p)>2]; tr=STRtree([p for _,p in ck])
def height(t,g):
    h=num(t.get('height') or t.get('building:height') or '') or (num(t['building:levels'])*3.6+3 if num(t.get('building:levels') or '') else None)
    if h: return h
    c=[ck[i] for i in tr.query(g) if ck[i][1].intersection(g).area>.45*g.area]; return max((h for h,_ in c),default=8)
