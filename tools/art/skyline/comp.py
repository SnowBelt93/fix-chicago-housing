import numpy as np, cv2
FOOT=np.array([0x5c,0x36,0x17][::-1][::-1],float)    # placeholder, set below
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(4,2,0)],np.float32)   # BGR
NAVY=hexc('#17375f')
rd=lambda n: cv2.imread(n,cv2.IMREAD_UNCHANGED)
def prem(im): a=im[...,3:4].astype(np.float32)/255; return im[...,:3].astype(np.float32),a
def save(n,rgb,a,top=0,q=86):
    o=np.dstack([np.clip(rgb,0,255),np.clip(a*255,0,255)]).astype(np.uint8)[top:]; cv2.imwrite(n+'.webp',o,[cv2.IMWRITE_WEBP_QUALITY,q]); cv2.imwrite(n+'.png',o); print(n,o.shape)
dp=rd('depth.png'); d=dp[...,:3].astype(np.float32).mean(2,keepdims=True)/65535 if dp.dtype==np.uint16 else dp[...,:3].astype(np.float32).mean(2,keepdims=True)/255
H,W=d.shape[:2]; base=int(H*(1-.22)); yy=np.arange(H,dtype=np.float32)[:,None,None]
# where the shore is: the lowest row with buildings is the horizon row; water below it
fade=np.clip((yy-(base+6))/(H-base-8),0,1)
def day():
    c,a=prem(rd('day2.png')); air=hexc('#cfe3ef')
    z=np.clip((d-.36)/.50,0,1)**1.1*.62; c=c*(1-z)+air*z                       # far buildings go pale
    g=c.mean(2,keepdims=True); c=g+(c-g)*.92; c=c*1.02
    w=np.clip(fade*1.05,0,1)**1.25; c=c*(1-w)+NAVY*w; a=np.where(yy>base+2,1,a)
    top=np.argmax(a[...,0].max(1)>.02); save('A',c,a,max(0,top-6))
def night():
    c,a=prem(rd('night2.png')); lum=c.max(2,keepdims=True); warm=np.clip((c[...,2:3]-c[...,0:1])/60,0,1)*np.clip((lum-120)/90,0,1)
    land=(yy<base+1)
    b=c*.55+NAVY*.10; b=np.where(land,b,NAVY); b=b*np.array([1.12,.98,.86],np.float32)
    z=np.clip((d-.36)/.55,0,1)*.45; b=b*(1-z)+hexc('#2b4d7c')*z
    lit=c*warm*land; b=b*(1-warm)+np.clip(c*1.15,0,255)*warm
    glow=cv2.GaussianBlur(lit,(0,0),2.2)*1.5+cv2.GaussianBlur(lit,(0,0),14)*1.6; b=b+glow*np.array([.7,.9,1.0],np.float32)
    # the lake: the lights upside down, drawn out into streaks
    n=H-base; src=(b*a)[base-3*n:base][::-1]; src=cv2.resize(src,(W,n),interpolation=cv2.INTER_AREA); src=cv2.GaussianBlur(src,(0,0),sigmaX=1.6,sigmaY=9)
    rng=np.random.default_rng(3); rip=cv2.GaussianBlur(rng.random((n,W)).astype(np.float32),(0,0),sigmaX=14,sigmaY=.8); rip=(rip-rip.min())/(rip.max()-rip.min()); rip=np.clip((rip-.35)*2.2,.25,1.2)[...,None]
    t=np.linspace(1,0,n)[:,None,None]**1.2; wat=NAVY*(1-.0*t)+np.clip(src-NAVY*.4,0,None)*1.25*rip*t; b[base:]=wat; a[base:]=1
    top=np.argmax(a[...,0].max(1)>.02); save('B',b,a,max(0,top-6))
def line():
    f=rd('flat.png')[...,:3].astype(np.float32); n=rd('normal.png')[...,:3].astype(np.float32); n/= (65535 if n.max()>300 else 255); al=rd('normal.png')[...,3].astype(np.float32); al/=al.max()
    def grad(x,k=1): 
        gx=np.abs(np.roll(x,-1,1)-x); gy=np.abs(np.roll(x,-1,0)-x); return np.maximum(gx,gy).max(-1) if x.ndim==3 else np.maximum(gx,gy)
    e1=np.clip(grad(n)*2.6-.15,0,1); dd=d[...,0]*6600; e2=np.clip((grad(dd)-14)/30,0,1); e3=np.clip(grad(al)*1.5,0,1); e4=np.clip((grad(f)-10)/70,0,1)
    main=np.maximum(np.maximum(e2,e3),e1*.8); fine=e4*.42
    near=1-np.clip((d[...,0]-.38)/.45,0,1)*.62; ink=np.clip(np.maximum(main,fine)*near,0,1); mn=cv2.GaussianBlur(ink,(0,0),5); ink=ink*np.clip(.34/np.maximum(mn,.01),.25,1)
    side=n[...,1]                                                              # north or south faces: a light wash, like a drawing
    INK=hexc('#1d4678'); paper=hexc('#f7fbfd'); wash=hexc('#c5dbe9'); glass=hexc('#b9d4e6')
    fl=f.max(2)/255; tone=np.clip((.62-fl)/.45,0,1)[...,None]*.5; body=paper*(1-tone)+hexc('#7ea6c4')*tone; sh=(np.clip(np.abs(side-.5)*2-.5,0,1)*.8)[...,None]; body=body*(1-sh)+wash*sh
    hz=np.clip((d-.38)/.5,0,1)*.55; body=body*(1-hz)+hexc('#e6f1f7')*hz
    c=body*(1-ink[...,None])+INK*ink[...,None]; a=al[...,None].copy()
    # the lake: a few long strokes, then the footer's navy
    wb=np.zeros((H,W),np.float32); rng=np.random.default_rng(5); n_=H-base
    for r in range(8,n_-14,7):
        x=int(rng.integers(-200,200)); p=r/n_
        while x<W:
            L=int(rng.integers(60,420)*(.5+p)); cv2.line(wb,(x,base+r),(x+L,base+r),float(.75-.3*p),1,cv2.LINE_AA); x+=L+int(rng.integers(60,500))
    w=np.clip(fade,0,1)**1.7; wc=hexc('#d3e6f1')*(1-w)+NAVY*w; wc=wc*(1-wb[...,None]*(1-w))+INK*wb[...,None]*(1-w); c=np.where(yy>base+1,wc,c); a=np.where(yy>base+1,1,a)
    top=np.argmax(a[...,0].max(1)>.02); save('C',c,a,max(0,top-6))
import sys
for k in sys.argv[1:]: globals()[k]()
