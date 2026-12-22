"""Soldier Field on its real outline (OpenStreetMap), heights and faces from photos. No lettering, no team marks."""
from rk import *
import json
def soldier(D=None):
    D=D or json.load(open('sf.json')); G=Mesh(); PX=lambda x,y:(913+(x-650)/4.2,-2180-(y-880)/4.2); S01=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
    st,st2=mat('#d3cabb',.85),mat('#c1b7a5',.9); roof=mat('#5d5f62',.7); sky=mat('#8fa3ad',.3,.6); rw=mat('#d5d9d8',.7); dk=mat('#4c4a45',.8); deck=mat('#b9b4a8',.9); red=mat('#a2483c',.85); wh=mat('#eef0ee',.5); sil=mat('#c4cace',.4,.5,0,.25); gl=mat('#86adb8',.15,.7); gl2=mat('#5f8492',.15,.7); sof=mat('#4b535c',.6); seat=mat('#2f4068',.75); seat2=mat('#8b8d90',.8); ais=mat('#a9aeb4',.8); grass=mat('#64a552',.95); grass2=mat('#72b25f',.95); conc=mat('#a3a5a5',.85); scr=mat('#20262e',.3,.6); lit=mat('#5d8fc4',.3,.5,.5)
    c0=(921,-2191)
    from shapely.geometry import Polygon,LineString,Point
    from shapely.ops import unary_union
    P={k:Polygon(v[0]) for k,v in D.items()}; R=lambda g:[list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]
    # ---- 1924: limestone base, curved at the south end
    base=unary_union([P[k].buffer(1.5) for k in('ring','colE','colW','west','suites','bowl','club')]).buffer(14).buffer(-15.5); base=Polygon(base.exterior); arc=P['ring'].convex_hull; base=unary_union([base,arc]).simplify(.2); hole=Polygon(P['bowl'].exterior).buffer(-.5).union(P['club'].buffer(.3)); big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area); hole=Polygon(big(hole).exterior); pod=base.difference(hole); from shapely.geometry import box as BX; pod=pod.difference(P['bowl'].buffer(3).intersection(BX(700,-2112,1200,-1900))); pod=max(getattr(pod,'geoms',[pod]),key=lambda g:g.area); ZP=11.5
    G.prism(st,R(pod),0,ZP,deck); rim=pod.exterior.buffer(.8).intersection(pod); [G.prism(st2,R(q),ZP,ZP+1.1) for q in getattr(rim,'geoms',[rim])]
    e=LineString(pod.exterior.coords); n=NP=int(e.length/6.2)
    for k in range(n):                                                                       # window slots all the way round the base
        p,q=e.interpolate((k+.5)*e.length/n),e.interpolate((k+.5)*e.length/n+.4); u=(q.x-p.x,q.y-p.y); L=math.hypot(*u); u=(u[0]/L,u[1]/L)
        if p.y>-2110 or math.dist((p.x,p.y),PX(727,1600))<19: continue
        G.box(dk,(p.x,p.y),u,1.5,.5,5.6,8.6); k%2 or G.box(dk,(p.x,p.y),u,1.3,.5,1.0,3.4); k%8 or G.box(st2,(p.x,p.y),u,2.2,1.6,0,ZP+1.6)
    ex=Polygon(pod.exterior).exterior; d0=ex.project(Point(*PX(727,1640))); p,q=ex.interpolate(d0-14),ex.interpolate(d0+14); u=(q.x-p.x,q.y-p.y); L=math.hypot(*u); u=(u[0]/L,u[1]/L); v=(u[1],-u[0]); m=ex.interpolate(d0); v=v if v[1]<0 else (-v[0],-v[1]); at=lambda s_,t:(m.x+u[0]*s_+v[0]*t,m.y+u[1]*s_+v[1]*t); G.box(st,at(0,-2),u,34,8,0,13.4); G.box(st2,at(0,-2),u,35,9,13.4,14.1); [G.box(dk,at((k-3)*4.3,2),u,2.4,.5,.4,6.2) for k in range(7)]; [G.cyl(dk,*at((k-1)*4.3,1.9),9.0,9.3,.1) for k in()]
    for k in('wallE','wallW'): G.prism(st,R(P[k].buffer(.9)),0,ZP-.6)
    # ---- the two colonnades
    for k,sg in(('colE',1),('colW',-1)):
        r=P[k].minimum_rotated_rectangle; q=list(r.exterior.coords); a,b=max(zip(q,q[1:]),key=lambda s:math.dist(*s)); u=((b[0]-a[0]),(b[1]-a[1])); L=math.hypot(*u); u=(u[0]/L,u[1]/L); u=u if u[1]>0 else (-u[0],-u[1]); nn=(-u[1],u[0]); nn=nn if nn[0]*sg>0 else (-nn[0],-nn[1]); W=15.5
        c=r.centroid; edge=max((p[0]-c.x)*nn[0]+(p[1]-c.y)*nn[1] for p in q); m=(c.x+nn[0]*(edge-W/2),c.y+nn[1]*(edge-W/2)); at=lambda s,t:(m[0]+u[0]*s+nn[0]*t,m[1]+u[1]*s+nn[1]*t); T=13.0
        G.box(st,at(0,0),u,L,W,0,ZP+.4); G.box(st2,at(0,0),u,L+.8,W+.8,ZP-.6,ZP+.2); G.box(st,at(0,0),u,L-T*2+4,9.6,ZP,ZP+1.0)
        for i in range(17): G.box(dk,at(-L/2+T+4+(i+.5)*(L-2*T-8)/17,W/2),u,1.7,.5,4.6,8.4)
        H=11.6; z=ZP+.4; N=20
        for i in range(N):
            s=-L/2+T+1.6+i*(L-2*T-3.2)/(N-1)
            for t in(W/2-2.0,W/2-7.6): G.cyl(st,*at(s,t),z,z+H,.98,.78,12); G.box(st,at(s,t),u,2.3,2.3,z+H,z+H+.6)
        G.box(st,at(0,W/2-4.8),u,L-2*T+1,8.2,z+H+.6,z+H+3.4); G.box(st2,at(0,W/2-4.8),u,L-2*T+1,9.2,z+H+3.4,z+H+4.0); G.box(roof,at(0,W/2-4.8),u,L-2*T,7.0,z+H+4,z+H+4.5); [G.box(sky,at(-L/2+T+3+(i+.5)*(L-2*T-6)/9,W/2-4.8),u,(L-2*T-6)/9-1.2,3.2,z+H+4.5,z+H+5.1) for i in range(9)]
        for e_ in(-1,1):                                                                     # end pavilions with red tile roofs
            s0=e_*(L/2-T/2); G.box(st,at(s0,0),u,T+1.2,W+1.6,0,ZP+1.2); G.box(dk,at(s0,W/2+.8),u,2.4,.4,3.5,8.8)
            for i in range(4):
                for j in range(4):
                    if i in(0,3) or j in(0,3): s=s0-T/2+1.5+i*(T-3)/3; t=-W/2+1.5+j*(W-3)/3; G.cyl(st,*at(s,t),z+.8,z+H+.9,1.05,.85,12); G.box(st,at(s,t),u,2.4,2.4,z+H+.9,z+H+1.5)
            G.box(st,at(s0,0),u,T,W,z+H+1.5,z+H+4.6); G.box(st2,at(s0,0),u,T+1.4,W+1.4,z+H+4.6,z+H+5.3); y=z+H+5.3; A=lambda s,t,h:(*at(s0+s,t),y+h); hs,ht=T/2+.5,W/2+.5; G.quad(red,A(-hs,-ht,0),A(-hs,ht,0),A(0,ht,3),A(0,-ht,3)); G.quad(red,A(hs,ht,0),A(hs,-ht,0),A(0,-ht,3),A(0,ht,3)); G.add(st,[A(-hs,ht,0),A(hs,ht,0),A(0,ht,3)],[(0,1,2),(2,1,0)]); G.add(st,[A(-hs,-ht,0),A(hs,-ht,0),A(0,-ht,3)],[(0,1,2),(2,1,0)])
    # ---- field
    hl=Polygon(D['bowl'][1]); G.prism(conc,R(hl.buffer(3)),.1,.5,grass); f=D['pitch'][0]; f=sorted(f,key=lambda p:p[1]); s_,n_=sorted(f[:2]),sorted(f[2:]); B_=lambda u,v:((s_[0][0]*(1-u)+s_[1][0]*u)*(1-v)+(n_[0][0]*(1-u)+n_[1][0]*u)*v,(s_[0][1]*(1-u)+s_[1][1]*u)*(1-v)+(n_[0][1]*(1-u)+n_[1][1]*u)*v)
    q=lambda m,u0,u1,v0,v1,z:G.quad(m,*[(*B_(u,v),z) for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))])
    for k in range(12): q(grass2 if k%2 else grass,0,1,k/12,(k+1)/12,.62)
    for k in range(11): v=1/12+k/12; q(wh,0,1,v-.002,v+.002,.7)
    for a in((0,.012,0,1),(.988,1,0,1),(0,1,0,.006),(0,1,.994,1)): q(wh,*a,.7)
    for v in(.004,.996): x,y=B_(.5,v); ye=mat('#e8c53a',.5); G.cyl(ye,x,y,.6,3.6,.22); G.bar(ye,(x-2.8,y+.2,3.6),(x+2.8,y-.2,3.6),.16); [G.bar(ye,(x+k*2.8,y-k*.2,3.6),(x+k*2.8,y-k*.2,13),.14) for k in(-1,1)]
    # ---- lower bowl: rays from midfield; the north stand climbs highest
    NA=160; inner,outer=[],[]; OB=Polygon(P['bowl'].exterior); from_=lambda g,a:(lambda i:max((p for p in (getattr(i,'geoms',[i]))),key=lambda p:0) if False else i)(None)
    def hit(g,a,far):
        l=LineString([c0,(c0[0]+400*math.cos(a),c0[1]+400*math.sin(a))]).intersection(g.exterior); pts=[p for p in getattr(l,'geoms',[l]) if p.geom_type=='Point'] or [l.centroid]; return (max if far else min)(pts,key=lambda p:p.distance(Point(*c0))).coords[0]
    hs=big(hl.buffer(-5).buffer(5))
    def zt(a): s=math.sin(a); return 13.4+(12.5*S01((s-.55)/.4) if s>0 else 3.0*S01((-s-.6)/.35))
    ROW=18; ang=[2*math.pi*k/NA for k in range(NA+1)]; I=[hit(hs,a,True) for a in ang]; O_=[hit(OB,a,True) for a in ang]
    def pt(i,t,dz=0): a=ang[i]; p,q_=I[i],O_[i]; return (p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t,2.0+(zt(a)-2.0)*t**1.06+dz)
    def stand(pt,N,R_,skip,al,m1,m2=None,tun=True):
        """stepped rows of seats with light aisles"""
        for i in range(N):
            for r in range(R_):
                t0,t1=r/R_,(r+1)/R_; m=ais if (i%al==0 and False) or r in skip else (m2 if m2 and r>=R_*.55 else m1); a,b,c,d=V(pt(i,t0)),V(pt(i+1,t0)),V(pt(i+1,t1)),V(pt(i,t1)); up=V((0,0,1)); h=(c.z-b.z)*.75
                G.quad(m,a,b,b+up*h,a+up*h); G.quad(m,a+up*h,b+up*h,c-up*(c.z-b.z-h)+up*0,d-up*(d.z-a.z-h))
            if i%al==0:
                for r in range(0,R_,1): a,b=V(pt(i,r/R_,.5)),V(pt(i,(r+1)/R_,.5)); s=(V(pt(i+1,r/R_))-V(pt(i,r/R_))); s.z=0; s=s.normalized()*.5 if s.length>.01 else s; G.quad(ais,a-s,a+s,b+s,b-s)
        for i in range(al//2,N-1,al*2) if tun else ():
            a,b=V(pt(i,(skip[0]+.2)/R_)),V(pt(i+1,(skip[0]+.2)/R_)); w=(b-a); w.z=0; w=w.normalized(); q_=V(pt(i,(skip[0]+1.6)/R_)); G.box(ais,((a.x+q_.x)/2,(a.y+q_.y)/2),(w.x,w.y),3.6,(V((q_.x-a.x,q_.y-a.y))).length,a.z-1,q_.z+1.0); G.box(dk,(a.x*.98+q_.x*.02,a.y*.98+q_.y*.02),(w.x,w.y),2.2,.5,a.z,a.z+2.2)
    stand(pt,NA,ROW,(9,),4,seat)
    G.grid(conc,[[pt(i,1),(*pt(i,1)[:2],ZP-3)] for i in range(NA+1)]); G.grid(st,[[(*pt(i,1.012)[:2],ZP+1),(*pt(i,1.012)[:2],0)] for i in range(NA+1) if .42<math.sin(ang[i])]); G.grid(st2,[[(*pt(i,1.0)[:2],ZP+1),(*pt(i,1.012)[:2],ZP+1)] for i in range(NA+1) if .42<math.sin(ang[i])]); G.grid(conc,[[(*pt(i,0)[:2],.4),pt(i,0)] for i in range(NA+1)])
    # ---- west grandstand: a crescent with two sharp ends, hanging out over the old columns
    r=D['west'][0]; a,b=split(r,PX(453,446),PX(520,1424)); mx=lambda l:sum(p[0] for p in l)/len(l); inn,out=(a,b) if mx(a)>mx(b) else (b,a); fi,fo=line(smooth(inn,2)),line(smooth(out,3)); NW=72
    zo=lambda u:37+9.5*math.sin(math.pi*u)**.7; TP=lambda i:S01(1-min(i,NW-i)/15); zi=lambda i:14.2+13*TP(i)
    def wp(i,t,dz=0): u=i/NW; p,q_=fi(u),fo(u); return (p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t,zi(i)+(zo(u)-3.0-zi(i))*t**1.05+dz)
    stand(lambda i,t,dz=0:wp(i,t*.9,dz),NW,26,(7,),3,seat)
    ctr=(905,-2191); nrm=[]
    for i in range(NW+1): u=i/NW; p,q_=fo(max(0,u-.01)),fo(min(1,u+.01)); d=(q_[0]-p[0],q_[1]-p[1]); L=math.hypot(*d); v=(d[1]/L,-d[0]/L); o_=fo(u); v=v if v[0]*(o_[0]-ctr[0])+v[1]*(o_[1]-ctr[1])>0 else (-v[0],-v[1]); nrm.append(v)
    ring=[]
    for i in range(NW+1):                                                                    # silver visor along the rim
        u=i/NW; x,y=fo(u); v=nrm[i]; z=zo(u); w=.5+.5*math.sin(math.pi*u)**.4; ring.append([(x+v[0]*d*w,y+v[1]*d*w,z+h) for d,h in((-1.2,-.4),(.6,.6),(2.6,-.6),(3.0,-3.0),(1.4,-5.2),(-1.4,-5.0),(-1.2,-.4))])
    G.grid(sil,ring); G.add(sil,ring[0],[tuple(range(6))]); G.add(sil,ring[-1],[tuple(range(6))[::-1]])
    tr=lambda i,t,h:(lambda p:(p[0],p[1],p[2]+h))(wp(i,t))
    for i in range(3,NW-2,2): G.bar(wh,tr(i,.86,2.2),(fo(i/NW)[0]-nrm[i][0]*1,fo(i/NW)[1]-nrm[i][1]*1,zo(i/NW)-.6),.28)                                                   # open trellis behind the visor
    for i in range(3,NW-2): G.bar(wh,tr(i,.86,2.2),tr(i+1,.86,2.2),.34); G.bar(wh,tr(i,.935,1.9),tr(i+1,.935,1.9),.2)
    und=lambda i,t:(lambda u,p,q_:(p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t))(i/NW,fi(i/NW),fo(i/NW))
    tip=lambda i:S01(1-min(i,NW-i)/14); z0=lambda i:min(22+9*tip(i),zo(i/NW)-6); zs=lambda i,t:min(z0(i)+(zo(i/NW)-5.0-z0(i))*max(0,(t-.42)/.58)**.95,wp(i,t)[2]-1.3); W0,W1=9,NW-9
    G.grid(sof,[[(*und(i,t),zs(i,t)) for t in(0,.14,.28,.42,.6,.8,1.0)] for i in range(NW+1)],True); G.grid(sof,[[(*und(i,t),zs(i,t)-.02) for t in(0,.14,.28,.42,.6,.8,1.0)] for i in range(NW+1)])
    G.grid(gl2,[[(*und(i,.62),ZP),(*und(i,.52),zs(i,.52))] for i in range(W0,W1+1)]); G.grid(gl2,[[(*und(i,.62),ZP),(*und(i,.52),zs(i,.52))] for i in range(W0,W1+1)],True)
    [G.grid(m_,[[(*und(i,0),a_(i)),(*und(i,0),zi(i))] for i in I_],f_) for m_,a_,I_ in((conc,lambda i:ZP-2,range(W0,W1+1)),(sil,lambda i:zi(i)-1.6,range(0,W0+1)),(sil,lambda i:zi(i)-1.6,range(W1,NW+1))) for f_ in(False,True)]; [G.quad(gl2,(*und(i,0),ZP-2),(*und(i,.62),ZP),(*und(i,.52),zs(i,.52)),(*und(i,0),zi(i)-1)) for i in(W0,W1)]
    for i in range(4,NW-3,6): G.bar(wh,(*und(i,.72),ZP),(*und(i,.86),zs(i,.86)-.1),.5); G.bar(wh,(*und(i,.86),zs(i,.86)-.1),(*und(i,1.0),zs(i,1)-.1),.42)
    # ---- east club seats
    r=D['club'][0]; a,b=split(r,PX(870,548),PX(924,1253)); inn,out=(a,b) if mx(a)<mx(b) else (b,a); ci,co=line(smooth(inn,2)),line(smooth(out,2)); NC=36
    def cp(i,t,dz=0): u=i/NC; p,q_=ci(u),co(u); return (p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t,14.6+(10.5*math.sin(math.pi*u)**.6)*t+dz)
    stand(cp,NC,12,(5,),3,seat2); G.grid(conc,[[(*ci(i/NC),12.2),(*ci(i/NC),14.7)] for i in range(NC+1)],True); G.grid(conc,[[(*ci(i/NC),12.2),(*ci(i/NC),14.7)] for i in range(NC+1)])
    # ---- the suites: glass floors that wrap the east side and the south end, thin and floating at both tips
    r=D['suites'][0]; a,b=split(r,PX(688,396),PX(533,1398)); inn,out=(a,b) if mx(a)<mx(b) else (b,a); L=len(inn); si,so=line(smooth(inn,1)),line(smooth(out,3)); NS=110; F=5
    top=lambda u:45.0-5.5*S01((u-.62)/.38)-3.0*S01((.2-u)/.2); bot=lambda u:19.5+6.0*S01((u-.7)/.3)+11.0*S01((.2-u)/.2)
    nv=[]
    for i in range(NS+1): u=i/NS; p,q_=so(max(0,u-.008)),so(min(1,u+.008)); d=(q_[0]-p[0],q_[1]-p[1]); l=math.hypot(*d); v=(d[1]/l,-d[0]/l); o_=so(u); v=v if v[0]*(o_[0]-c0[0])+v[1]*(o_[1]-c0[1])>0 else (-v[0],-v[1]); nv.append(v)
    bul=lambda t:-3.4+4.4*math.sin(math.pi*(.12+.62*t)); wd=lambda u:min(1,u/.05,(1-u)/.05)**.5 if 0<u<1 else 0
    def op(i,t,d=0): u=i/NS; x,y=so(u); v=nv[i]; k=(bul(t)+d)*(.25+.75*wd(u)); return (x+v[0]*k,y+v[1]*k,bot(u)+(top(u)-bot(u))*t)
    def ip(i,t,d=0): u=i/NS; x,y=si(u); v=nv[i]; return (x-v[0]*d,y-v[1]*d,bot(u)+(top(u)-bot(u))*t)
    for f in range(F):
        t0,t1=f/F,(f+1)/F; g=t0+.24/F
        G.grid(wh,[[op(i,t0,.55),op(i,g,.55)] for i in range(NS+1)]); G.grid(wh,[[op(i,g,.55),op(i,g,-.3)] for i in range(NS+1)]); G.grid(wh,[[op(i,t0,-.3),op(i,t0,.55)] for i in range(NS+1)]); G.grid(gl,[[op(i,g,-.1),op(i,(g+t1)/2,-.05),op(i,t1,-.1)] for i in range(NS+1)])
        G.grid(wh,[[ip(i,t0,.5),ip(i,g+.1/F,.5)] for i in range(NS+1)],True); G.grid(wh,[[ip(i,g+.1/F,.5),ip(i,g+.1/F,-1.4)] for i in range(NS+1)],True); G.grid(gl2 if f else sof,[[ip(i,g,-1.4),ip(i,t1,-1.4)] for i in range(NS+1)],True)
        for i in range(0,NS,1): G.quad(wh,op(i,g,.02),(lambda p,q_:tuple(p[k]+(q_[k]-p[k])*.045 for k in range(3)))(op(i,g,.02),op(i+1,g,.02)),(lambda p,q_:tuple(p[k]+(q_[k]-p[k])*.045 for k in range(3)))(op(i,t1,.02),op(i+1,t1,.02)),op(i,t1,.02))
    G.grid(sof,[[ip(i,0,.5),op(i,0,.5)] for i in range(NS+1)]); G.grid(sof,[[ip(i,0,.5),op(i,0,.5)] for i in range(NS+1)],True)
    up=lambda p,h:(p[0],p[1],p[2]+h); G.grid(wh,[[ip(i,1,.6),op(i,1,.8)] for i in range(NS+1)],True); G.grid(rw,[[up(ip(i,1,.6),1.5),up(op(i,1,.8),1.5)] for i in range(NS+1)],True); G.grid(wh,[[op(i,1,.8),up(op(i,1,.8),1.5)] for i in range(NS+1)]); G.grid(wh,[[ip(i,1,.6),up(ip(i,1,.6),1.5)] for i in range(NS+1)],True)
    for i,fl in((0,False),(NS,True)): v=[ip(i,0,.5),op(i,0,.5),up(op(i,1,.8),1.5),up(ip(i,1,.6),1.5)]; G.add(wh,v,[(0,1,2,3),(3,2,1,0)])
    for i in range(22,NS-6,4): p,q_=ip(i,0),op(i,0); G.cyl(wh,p[0]*.45+q_[0]*.55,p[1]*.45+q_[1]*.55,ZP,bot(i/NS)+.1,.7,None,8)
    lw=lambda i,k:(lambda p,q_:(p[0]+(q_[0]-p[0])*k,p[1]+(q_[1]-p[1])*k))(ip(i,0),op(i,0))
    U0,U1=26,NS-13; G.grid(gl2,[[(*lw(i,.42),ZP),(*lw(i,.42),bot(i/NS)+.2)] for i in range(U0,U1+1)]); G.grid(wh,[[(*lw(i,.42),ZP+4.6),(*lw(i,.72),ZP+4.6)] for i in range(U0,U1+1)],True); G.grid(wh,[[(*lw(i,.72),ZP+4.6),(*lw(i,.72),ZP+5.6)] for i in range(U0,U1+1)],True); G.grid(wh,[[(*lw(i,.72),ZP+4.6),(*lw(i,.72),ZP+5.6)] for i in range(U0,U1+1)]); G.grid(wh,[[(*lw(i,.42),ZP+5.6),(*lw(i,.72),ZP+5.6)] for i in range(U0,U1+1)],True)
    for i in range(U0,U1,2): G.bar(wh,(*lw(i,.44),ZP),(*lw(i,.44),bot(i/NS)),.16)
    for i in range(20,62,2): p=ip(i,1); G.bar(sil,up(p,1.5),up(p,4.6),.16); G.bar(sil,up(p,4.6),up(ip(i+2,1),4.6),.2); G.box(wh,p[:2],(1,0),1.7,1.0,p[2]+4.0,p[2]+5.2)                              # lights along the roof
    for i in range(26,96,5): p,q_=ip(i,1),op(i,1); G.box(conc,((p[0]+q_[0])/2,(p[1]+q_[1])/2),(0,1),(4,6,3)[i//5%3],(3,4,3)[i//5%3],p[2]+1.5,p[2]+(2.6,3.1,2.4)[i//5%3])
    # ---- the two video boards hang from the tips
    for A_,B2,z0,z1 in((PX(684,428),PX(822,506),31.5,41.5),(PX(700,1372),PX(536,1367),26.5,36.5)):
        c=((A_[0]+B2[0])/2,(A_[1]+B2[1])/2); u=(B2[0]-A_[0],B2[1]-A_[1]); l=math.hypot(*u); u=(u[0]/l,u[1]/l); n=(-u[1],u[0]); n=n if n[0]*(c0[0]-c[0])+n[1]*(c0[1]-c[1])>0 else (-n[0],-n[1]); G.box(scr,(c[0]+n[0]*1.2,c[1]+n[1]*1.2),u,l*.96,1.6,z0,z1); G.box(lit,(c[0]+n[0]*2.1,c[1]+n[1]*2.1),u,l*.6,.3,z0+1,z1-1); [G.box(lit,(c[0]+n[0]*2.1+u[0]*s*l*.39,c[1]+n[1]*2.1+u[1]*s*l*.39),u,l*.14,.3,z0+1,z1-1) for s in(-1,1)]
    # ---- flag poles on the terrace
    for k in range(NP):
        p=e.interpolate((k+.5)*e.length/NP)
        q_=Point(p.x+(c0[0]-p.x)*.07,p.y+(c0[1]-p.y)*.07)
        if k%4==1 and p.y<-2245 and not OB.buffer(3).contains(q_) and not P['west'].buffer(2).contains(q_): G.cyl(wh,q_.x,q_.y,ZP,ZP+11,.2,.12,6)
    return G
if __name__=='__main__':
    import sys
    bpy.ops.wm.read_factory_settings(use_empty=True); G=soldier(); objs=G.make('soldier'); print('faces',sum(len(o.data.polygons) for o in objs))
    g=Mesh(); g.quad(mat('#a9c98e',.95),(-500,-4000,-.05),(2500,-4000,-.05),(2500,-500,-.05),(-500,-500,-.05)); g.make('ground')
    v={'ne':(32,30,330),'se':(-52,32,330),'sw':(-128,30,330),'top':(-90,89,420),'nw':(140,30,330)}[sys.argv[1]]; scene(None,(917,-2188,12),v[0],v[1],v[2],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]))
