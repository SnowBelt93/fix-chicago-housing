import numpy as np, cv2
rd=lambda n: cv2.imread(n,cv2.IMREAD_UNCHANGED)
def out(n,im,q=86): cv2.imwrite(n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]); cv2.imwrite(n+'_.png',im); print(n,im.shape)
f=rd('Df.png'); H=f.shape[0]; a=f[...,3]; print(H)
# the curb: cut everything under the sidewalk
row=a.min(1); full=[y for y in range(H) if row[y]>250]; print('solid rows',full[0],full[-1]); 
g=f[...,:3].astype(int); m=[g[y,::40].mean(0).round().tolist() for y in range(full[0],H,3)]; print(m)
w=rd('west.png').astype(np.float32); d=rd('westd.png')[...,:3].astype(np.float32).mean(2); d/= (65535 if d.max()>300 else 255)
al=w[...,3:4]/255; hx=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32); pale=hx('#9cc0d8'); g=w[...,:3].mean(2,keepdims=True); c=pale*(.80+.36*g/255)
ys=np.where(al[...,0].max(1)>.3)[0]; print('west',ys[0],w.shape); base=int(w.shape[0]*.9)-6
o=np.dstack([np.clip(c,0,255),al*255*.72]).astype(np.uint8)[max(0,ys[0]-4):base]; out('Dw',o,80)
