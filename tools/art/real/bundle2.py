import re,os,shutil,glob
R='/home/claude/fix-chicago-housing/';O='/home/claude/work/homeart/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
A=r'(shape|news/data|plans/areas\.json|wards/data|wards\.json|tracker/data\.json|preview/home-e)'
def rel(t):
    t=re.sub(r'(["\'`(=])/'+A+r'(?=[/"\'`)?]|$)',r'\1\2',t)
    t=re.sub(r'(["\'`(=])/(shape|news/data|wards/data|preview/home-e)/',r'\1\2/',t)
    t=re.sub(r'href=(["\'])/(?=[a-z"\'#])(?!shape)',r'href=\1https://shapechicago.city/',t)
    t=re.sub(r'href=\\?"/"','href="https://shapechicago.city/"',t)
    return t
def put(src,dst=None):
    dst=O+(dst or src);os.makedirs(os.path.dirname(dst),exist_ok=True)
    if src.endswith(('.js','.css','.html')): t=rel(open(R+src).read()); t=t.replace('(shape/','(').replace('("shape/','("').replace("('shape/","('") if src.endswith('.css') else t; open(dst,'w').write(t)
    else: shutil.copy(R+src,dst)
for f in ['shape/shape.css','shape/shape.js','shape/guard.js','shape/plans.js','shape/ward.js','shape/addr.js','shape/es.json','shape/zh.json','shape/pl.json','shape/site.json','shape/icon.svg','news/data/news.json','wards/data/wards.json','wards/data/meetings.json','plans/areas.json','wards.json','tracker/data.json','preview/home-e/city.js','shape/live.js','shape/when.js']: put(f)
for g in ['shape/art/home/city-*.webp','shape/art/home/live*','shape/art/home/cut-*.webp','shape/art/icons/*.webp','shape/art/*.webp','shape/art/progress/*.webp','shape/art/motion/*']:
    for f in glob.glob(R+g): put(f[len(R):])
h=rel(open(R+'preview/home-e/index.html').read())
h=h.replace('<title>Shape Chicago</title>','<title>New home page</title>\n<meta name="claude:search" content="Review copy of a new home page for a Chicago civic site: downtown Chicago in 3D that changes with the season and hour, with moving cars, trains and boats, five problems to tap, a budget slider, and links to look things up below.">').replace('viewport-fit=cover','viewport-fit=auto').replace('<link rel="manifest" href="/site.webmanifest">','')
h=re.sub(r'<link rel="(icon|apple-touch-icon|manifest)"[^>]*>','',h)
h=h.replace('Plans people share show up here. Couldn\\\'t reach the gallery just now;','Shared plans show up here on the real site;')
h=re.sub(r'action="/lot/"','action="https://shapechicago.city/lot/" target="_blank"',h)
open(O+'index.html','w').write(h)
print(len([1 for _,_,f in os.walk(O) for x in f]),sum(os.path.getsize(os.path.join(d,x)) for d,_,f in os.walk(O) for x in f)//1024,'KB'); print(re.findall(r'(?:src|href)="/[^"]*"',h)[:10])
