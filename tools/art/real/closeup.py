import sys,bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
import towers; from skin import *
out,ks,az,el,wd,cx,cy,cz,w,h,sm=sys.argv[1],sys.argv[2].split(','),*map(float,sys.argv[3:9]),*map(int,sys.argv[9:12]); G=towers.all_(ks); G.make('t'); g=Mesh(); g.quad(mat('#c9c7bd',.95),(-9000,-9000,-.05),(9000,-9000,-.05),(9000,9000,-.05),(-9000,9000,-.05)); g.make('g'); scene(None,(cx,cy,cz),az,el,wd,w,h,out,sm)
