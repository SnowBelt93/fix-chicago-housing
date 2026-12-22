"""The city's 2013 building footprints with story counts, in this map's meters"""
import json,struct,numpy as np,glob,os,pickle
from shapely.geometry import Polygon,box
R='/home/claude/fix-chicago-housing/'; M=json.load(open(R+'meta.json')); out=[]
LON0,LAT0,KX,KY=-87.62778,41.88205,82990,111070
for a in M['areas']:
    f=R+'b/%s.wasm'%a.get('num',a.get('id',a.get('n')))
    if not os.path.exists(f): continue
    d=open(f,'rb').read(); N,V=struct.unpack_from('<II',d,0); lo,la=struct.unpack_from('<dd',d,8)
    if abs(lo-LON0)>.12 or abs(la-LAT0)>.09: continue
    v=np.frombuffer(d,'<i2',2*V,24).reshape(-1,2)*.5; p=24+4*V; nv=np.frombuffer(d,'u1',N,p); st=np.frombuffer(d,'u1',N,p+N); fl=np.frombuffer(d,'u1',N,p+2*N); p+=3*N+(3*N)%2; un=np.frombuffer(d,'<u2',N,p)
    kx=111319.49*np.cos(np.radians(la)); X=(lo+v[:,0]/kx-LON0)*KX; Y=(la+v[:,1]/111319.49-LAT0)*KY; i=0
    for k in range(N):
        n=int(nv[k]); r=list(zip(X[i:i+n],Y[i:i+n])); i+=n
        if n>2 and -3000<r[0][0]<3000 and -4400<r[0][1]<4500: out.append((int(st[k]),int(fl[k]),int(un[k]),r))
pickle.dump(out,open('city13.pkl','wb')); print(len(out),sum(s>0 for s,*_ in out))
