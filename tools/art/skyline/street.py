# a Chicago street seen straight on, in layers: python3.11 street.py front|back|train|bus out.png w samples
import sys,os; sys.path.insert(0,'..')
import math; import clay; from clay import *; import kit,random
L_,out,W,sm=sys.argv[1],os.path.abspath(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); reset()
WD=150.; H=26.; asp=H/WD
def front():
    box(0,-2.6,-.4,WD+20,5.2,.5,mat('#d9d7cf',rough=.9),bevel=.02); box(0,8,-.4,WD+20,17,.42,mat('#a9c78f',rough=.95),bevel=.02)
    cottage(-71.5,1,col='#c98a5a'); bungalow(-63.4,1); bungalow(-55.4,1.4,brick='#b98a55',flip=True,roofc='#5b6168'); flats(-47.4,0,floors=2,wall='#a65a42',trim='#ece4d2'); flats(-40,0,floors=3,wall='#d3cdbd'); flats(-32.6,0,floors=3,wall='#9c5a45',flip=True,trim='#e6dcc8')
    sixflat(-15.5,0,wall='#c89a5c'); midrise(-1.2,0,W=13.5,floors=3,D=12,panel='#c98d6a',seed=8); cottage(12.8,1,col='#8fa9b8',flip=True); bungalow(20.6,1,brick='#9c5b45',flip=True); cottage(28.4,1,col='#d8c48a')
    flats(37,0,floors=3,wall='#c9bfa8',flip=True); flats(44.4,0,floors=2,wall='#8f4f3e'); frame_up(57.5,0,15,11,5,done=2); crane(66.4,9,0,18.5,11,ang=math.radians(190),m=mat('star',rough=.45)); bungalow(71.6,1,brick='#a65a42',roofc='#6a5a50')
    for x,s in((-67.6,1),(-59.2,1.15),(-51.4,1.1),(-26.6,1.45),(-23.6,1.0),(8.2,1.15),(16.6,1.0),(24.6,1.1),(32.6,1.3),(48.6,1.05),(67.2,1.1),(-9.4,.9)): tree(x,-3.0,s)
    for x in(-44,-6,41,62): lamp(x,-3.9,h=6.2)
    crowd(-30,8,-3.4,-1.6,13,seed=4); crowd(-70,-34,-3.4,-1.8,5,seed=8); crowd(30,70,-3.4,-1.8,9,seed=6)
def back():
    el_track([(-WD/2-12,24),(WD/2+12,24)],z=8.2) 
    for i,x in enumerate((-72,-50,-36,-20,-2,18,34,48,64)): tree(x,18,1.5+.2*(i%3))
    el_station(20,24,z=8.2,L=34)
def train(): ltrain(-23,24,8.9,cars=4)
def bus_(): bus(0,-9,L=12.2)
dict(front=front,back=back,train=train,bus=bus_)[L_]()
B={'front':(WD,H,0,H/2-1.1),'back':(WD,H,0,H/2-1.1),'train':(64,6,0,0),'bus':(14,4.4,0,0)}[L_]
w,h,tx,tz=B; el=5
kit.rig(w,target=(tx,0,tz),elev=el,azim=-90,sun=(50,-62),sun_e=3.4)
if L_=='train': bpy.context.scene.camera.location.z+=13.0; 
if L_=='bus': bpy.context.scene.camera.location.z+=.9
kit.render(out,W,round(W*h/w),sm)
