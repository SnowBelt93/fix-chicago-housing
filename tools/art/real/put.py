"""Copies finished pictures (out/ of the city-art branch, or a test folder) into the site. python3 put.py <folder>"""
import sys,shutil,json,glob,os
S=sys.argv[1]; R='/home/claude/fix-chicago-housing/shape/art/'; H=R+'home/'; C=R+'city/'; n=0
def cp(a,b):
    global n
    shutil.copy(a,b); n+=1
for f in glob.glob(S+'/city-*.webp'):
    b=os.path.basename(f); cp(f,H+(b.replace('city-','live-',1) if b in('city-g.webp','city-l.webp','city-m.webp') else b))
for f in glob.glob(S+'/zoom-*.webp'):
    b=os.path.basename(f)[:-5].split('-')                                                         # zoom-<season>-<hour>-<topic>[-n]
    if b[-1] in 'glm' and len(b)==5: cp(f,f'{H}live-z-{b[3]}-{b[4]}.webp')
    else: cp(f,H+os.path.basename(f))
if os.path.exists(S+'/city.json'):
    D=json.load(open(S+'/city.json')); D['zooms']={k:json.load(open(glob.glob(f'{S}/zoom-*-{k}.json')[0]))['box'] for k in('budget','pensions','bears','housing','transit')}; json.dump(D,open(H+'live.json','w'),separators=(',',':'))
    import runpy; runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'trackside.py'))                      # which way trains run on each track
for v in 'wells hall lake homes soldier news forks sky drive coast pier west south museum'.split():
    for f in glob.glob(f'{S}/{v}-*.webp')+glob.glob(f'{S}/{v}.json'): cp(f,C+os.path.basename(f))
print(n,'files')
