# builds the downtown model once (LOOK env) and saves it as a .blend, so many views can be rendered from it. run from tools/art/real
import sys,os; sys.path.insert(0,os.getcwd())
import looks; looks.LIT=(.15,1.0)
import cityr,bpy,json,math
from cityr import *
import detail,works,life,looks
detail.ICO=0; out=sys.argv[1]
D=json.load(open('city.json')); SD=json.load(open('streets.json'))
near=lambda x,y,m=120: x>-2600 and -3400<y<3600
E=lambda x,y,m=0: x>250 and -3000<y<3400      # street-level detail only near the lake; the rest is hidden behind buildings
for k in('cars','trees','boats'): SD[k]=[t for t in SD[k] if E(t[0],t[1])]
for k in('w','y'): SD['paint'][k]=[]
ground(D,SD); T=json.load(open('town.json')); yards(); life.ground(near,True); town(T); works.FAT=2.2; works.all_(); life.beach(E)
import soldier,lake,towers
Gs=[soldier.soldier(json.load(open('sf.json')))]
for n_,(f,_) in lake.ALL.items(): g=Mesh(); f(g); Gs.append(g)
Gs+=[towers.all_(None)]
for g in Gs:
    for q in g.make('lm'): q.location=(0,0,1.0)
looks.apply(SD,[l for l in json.load(open('flow.json')) if E(*l[0][len(l[0])//2])])
bpy.ops.wm.save_as_mainfile(filepath=out,compress=False); print('SAVED')
