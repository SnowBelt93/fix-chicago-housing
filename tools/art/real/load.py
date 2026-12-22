import gzip,struct,json,math,numpy as np,pickle
LON0,LAT0=-87.62778,41.88205; KX=111319.49*math.cos(math.radians(LAT0)); KY=111319.49*0+111194.9*1.0
KY=111070.0; KX=111320*math.cos(math.radians(LAT0))+0  # local meters per degree near 41.88N
KX=82990.0
xy=lambda lon,lat:((lon-LON0)*KX,(lat-LAT0)*KY)
def bldgs(box=(-3000,-4400,3000,4500)):
    b=gzip.open('/home/claude/fix-chicago-housing/tools/raw/cook_bldg_2022.bin.gz').read(); n=struct.unpack('<I',b[4:8])[0]; o=8; out=[]
    for _ in range(n):
        h,a,k,lo,la=struct.unpack_from('<ffHii',b,o); o+=18
        x,y=xy(lo/1e6,la/1e6)
        if box[0]<x<box[2] and box[1]<y<box[3]:
            d=np.frombuffer(b,'<i2',2*(k-1),o).reshape(-1,2); p=[(x,y)]+[(x+dx/1e6*KX,y+dy/1e6*KY) for dx,dy in d.tolist()]; out.append((h*.3048,p))
        o+=4*(k-1)
    return out
