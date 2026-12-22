import sys,math
from PIL import Image,ImageDraw,ImageFont
src,out,az,el,wd,cx,cy=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]); title=sys.argv[8]
im=Image.open(src).convert('RGB'); w,h=im.size; d=ImageDraw.Draw(im); f=ImageFont.truetype('/mnt/skills/examples/canvas-design/canvas-fonts/InstrumentSans-Bold.ttf',30); a,e=math.radians(az),math.radians(el); s=w/wd
def pr(x,y,z): return (w/2+(-(x-cx)*math.sin(a)+(y-cy)*math.cos(a))*s, h/2-(-((x-cx)*math.cos(a)+(y-cy)*math.sin(a))*math.sin(e)+z*math.cos(e))*s)
L=[('Willis Tower',-678,-368,527),('Trump Tower',111,761,357),('St. Regis',871,570,363),('Aon Center',520,360,346),('Hancock',389,1862,457),('311 S. Wacker',-661,-509,293),('NEMA',390,-1674,273),('Soldier Field',913,-2192,46),('Field Museum',897,-1757,26),('Navy Pier',2022,1080,29),('Lake Point Tower',1283,1051,197),('Art Institute',400,-272,25),('Buckingham Fountain',723,-683,5),('Merchandise Mart',-629,722,76),('Salesforce Tower',-820,593,255),('One Chicago',-60,1572,296),('Adler Planetarium',1758,-1742,14),('Marina City',-112,656,179)]
P=sorted([(n,*pr(x,y,z)) for n,x,y,z in L],key=lambda t:t[2]); used=[]
for n,x,y in P:
    if not(0<x<w and 20<y<h): continue
    tw=d.textlength(n,font=f); best=None
    for up in range(40,420,14):
        for dx in (0,-70,70,-150,150,-230,230):
            b=(x+dx-tw/2-12,y-up-22,x+dx+tw/2+12,y-up+22)
            if b[0]<6 or b[2]>w-6 or b[1]<6 or any(not(b[2]<o[0]-6 or b[0]>o[2]+6 or b[3]<o[1]-6 or b[1]>o[3]+6) for o in used): continue
            k=up+abs(dx)*.5
            if best is None or k<best[0]: best=(k,b)
    if not best:
        b=(min(max(x+30,6),w-tw-30),y+20,0,0); b=(b[0],b[1],b[0]+tw+24,b[1]+44); 
    else: b=best[1]
    used.append(b); d.line([(x,y),(min(max(x,b[0]+8),b[2]-8),b[3] if b[3]<y else b[1])],fill='#e4002b',width=4); d.ellipse([x-7,y-7,x+7,y+7],fill='#e4002b'); d.rounded_rectangle(b,8,fill='white'); d.text(((b[0]+b[2])/2,(b[1]+b[3])/2),n,font=f,fill='#1a1d21',anchor='mm')
F=ImageFont.truetype('/mnt/skills/examples/canvas-design/canvas-fonts/InstrumentSans-Bold.ttf',58); d.text((60,h-70),title,font=F,fill='white',anchor='lm'); im.save(out,quality=90)
