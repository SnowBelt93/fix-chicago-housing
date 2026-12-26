# a Chicago street seen straight on, in layers: python3.11 street.py front|back|train|bus|car out.png w samples
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import math; import clay; from clay import *; import kit,random
L_,out,W,sm=sys.argv[1],os.path.abspath(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); reset()
WD=150.; H=26.; asp=H/WD
def leafy(x,y,s,seed=0):      # a fuller, rounder street tree than the kit's
    r=random.Random(seed or int(x*31+y*17)); cyl(x,y,.1,.17*s,2.6*s,'trunk',verts=12,bevel=0,r2=.12*s); G=[mat(c,rough=.95) for c in('#7fa36b','#73985f','#89ae76','#6b9159')]
    for a,l in((.5,1.3),(-.6,1.1)): o=cyl(x+math.sin(a)*.45*s,y,2.1*s,.07*s,l*s,'trunk',verts=8,bevel=0); o.rotation_euler=(0,a,0)
    sphere(x,y+.2,3.7*s,1.5*s,G[0],sub=4,sz=.95)
    for k in range(11):
        a=k*2.4+r.random(); q=.95+.35*r.random(); h=2.75+2.1*((k*.618)%1); w=1.05-.35*abs(h-3.7)
        sphere(x+math.cos(a)*q*w*s,y+math.sin(a)*q*w*s*.8,h*s,(.62+r.random()*.28)*s,G[k%4],sub=4)
def lattice(x,y,h,jib,back=6):      # a tower crane with a see-through mast and arm; the arm points left
    m=mat('#d8232f',rough=.5); W_=.62; bar=lambda a,b,t=.075:strut(a,b,t,m)
    for sx in(-W_,W_):
        for sy in(-W_,W_): bar((x+sx,y+sy,0),(x+sx,y+sy,h),.11)
    n=round(h/1.5)
    for k in range(n):
        z0,z1=h*k/n,h*(k+1)/n; f=1 if k%2 else -1; bar((x-W_*f,y-W_,z0),(x+W_*f,y-W_,z1)); bar((x-W_*f,y+W_,z0),(x+W_*f,y+W_,z1)); bar((x-W_,y-W_,z1),(x+W_,y-W_,z1),.06)
    top=h+3.4; bar((x-W_,y,h),(x,y,top),.1); bar((x+W_,y,h),(x,y,top),.1); a,b=x-jib,x+back
    bar((a,y-.45,h+.3),(b,y-.45,h+.3),.09); bar((a,y+.45,h+.3),(b,y+.45,h+.3),.09); bar((a+.8,y,h+1.35),(x-W_,y,h+1.35),.09); k=0; q=a
    while q<x-1.2: bar((q,y-.45,h+.3),(q+.75,y,h+1.35),.05); bar((q+.75,y,h+1.35),(q+1.5,y-.45,h+.3),.05); q+=1.5
    bar((x,y,top),(a+2.4,y,h+1.35),.045); bar((x,y,top),(b-.6,y,h+.4),.045); box(b-1.2,y,h-.9,1.9,1.1,1.5,mat('#9aa1a8',rough=.8),bevel=.05); box(x-.1,y-.9,h-1.7,1.5,1.2,1.7,mat('#eef1f3',rough=.5),bevel=.08); box(x-.45,y-1.51,h-1.2,.8,.05,.9,'glassdk',bevel=.01)
    hx=x-jib+3.4; strut((hx,y,h+.3),(hx,y,h-.5),.04,mat('#2a2e36')); box(hx,y,h-.75,.5,.4,.35,mat('#e0a030'),bevel=.04)
def strut(a,b,r,m):
    from mathutils import Vector as V; a,b=V(a),V(b); d=b-a; o=cyl(0,0,0,r,d.length,m,verts=8,bevel=0); o.location=(a+b)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def tank(x,y,z): 
    for a in(-.9,.9):
        for b in(-.9,.9): strut((x+a,y+b,z),(x+a*.8,y+b*.8,z+2.4),.09,mat('#54504c'))
    cyl(x,y,z+2.3,1.35,2.5,mat('#8a6a4d',rough=.95),verts=28,bevel=.02,r2=1.28); [cyl(x,y,z+2.7+.7*k,1.38,.07,mat('#4c463f'),verts=28,bevel=0) for k in range(3)]; cyl(x,y,z+4.8,1.5,1.1,mat('#5b5048',rough=.9),verts=28,bevel=0,r2=.05)
def front():
    box(0,-2.6,-.4,WD+20,5.2,.5,mat('#d9d7cf',rough=.9),bevel=.02); box(0,8,-.4,WD+20,17,.42,mat('#a9c78f',rough=.95),bevel=.02)
    cottage(-71.5,1,col='#c98a5a'); bungalow(-63.4,1); bungalow(-55.4,1.4,brick='#b98a55',flip=True,roofc='#5b6168'); flats(-47.4,0,floors=2,wall='#a65a42',trim='#ece4d2'); flats(-40,0,floors=3,wall='#d3cdbd'); flats(-32.6,0,floors=3,wall='#9c5a45',flip=True,trim='#e6dcc8')
    sixflat(-15.5,0,wall='#c89a5c'); midrise(-1.2,0,W=13.5,floors=3,D=12,panel='#c98d6a',seed=8); cottage(12.8,1,col='#8fa9b8',flip=True); bungalow(20.6,1,brick='#9c5b45',flip=True); cottage(28.4,1,col='#d8c48a')
    flats(37,0,floors=3,wall='#c9bfa8',flip=True); flats(44.4,0,floors=2,wall='#8f4f3e'); frame_up(57.5,0,15,11,5,done=2); lattice(66.6,9,18.6,13); bungalow(71.6,1,brick='#a65a42',roofc='#6a5a50')
    for x,s in((-67.6,1),(-59.2,1.15),(-51.4,1.1),(-26.6,1.45),(-23.6,1.0),(8.2,1.15),(16.6,1.0),(24.6,1.1),(32.6,1.3),(48.6,1.05),(67.2,1.1),(-9.4,.9)): leafy(x,-3.0,s)
    tank(-4.4,6,14.3)
    for x in(-44,-6,41,62): lamp(x,-3.9,h=6.2)
    crowd(-30,8,-3.4,-1.6,13,seed=4); crowd(-70,-34,-3.4,-1.8,5,seed=8); crowd(30,70,-3.4,-1.8,9,seed=6)
def back():
    el_track([(-WD/2-12,24),(WD/2+12,24)],z=8.2) 
    for i,x in enumerate((-72,-50,-36,-20,-2,18,34,48,64)): leafy(x,18,1.55+.2*(i%3))
    el_station(20,24,z=8.2,L=34)
def train(): ltrain(-23,24,8.9,cars=4)
def bus_(): bus(0,-9,L=12.2)
def car_(): car(0,-6,col='#d7a13b',flip=True)
dict(front=front,back=back,train=train,bus=bus_,car=car_)[L_]()
B={'front':(WD,H,0,H/2-1.1),'back':(WD,H,0,H/2-1.1),'train':(64,6,0,0),'bus':(14,4.4,0,0),'car':(6,2.4,0,0)}[L_]
w,h,tx,tz=B; el=5
kit.rig(w,target=(tx,0,tz),elev=el,azim=-90,sun=(50,-62),sun_e=3.4)
if L_=='train': bpy.context.scene.camera.location.z+=13.0; 
if L_=='bus': bpy.context.scene.camera.location.z+=.9
if L_=='car': bpy.context.scene.camera.location.z+=.35
kit.render(out,W,round(W*h/w),sm)
