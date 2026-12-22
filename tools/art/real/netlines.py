"""The eight L lines over the home picture, side by side where they share tracks: python3 netlines.py <out.json>. Positions on the 4000-wide picture."""
import json,math,sys
AZ,EL,WD,CX,CY,W,H=32,30,4700,450,-20,3040,1600; a,e=math.radians(AZ),math.radians(EL); R=(-math.sin(a),math.cos(a)); U=(-math.cos(a)*math.sin(e),-math.sin(a)*math.sin(e),math.cos(e)); K=4000/WD
px=lambda x,y,z:(((x-CX)*R[0]+(y-CY)*R[1])*K+2000,2000*H/W-((x-CX)*U[0]+(y-CY)*U[1]+z*U[2])*K)
ORD=['Brn','Org','Pink','P','G','Red','Y','Blue']; L=[l for l in json.load(open('lines.json'))]; SUB={'Red':(-60,1500,-1500),'Blue':1}
def samp(P,st=9):
    o=[P[0]]
    for p,q in zip(P,P[1:]):
        d=math.dist(p,q); n=max(1,int(d/st)); o+=[(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n) for i in range(1,n+1)]
    return o
S=[(l,samp(l[3])) for l in L]; G={}
sub=lambda i,p:(i=='Red' and -1650<p[1]<3050) or(i=='Blue' and -1500<p[0]+0*p[1]<200 and -900<p[1]<2200) or(i=='Blue' and p[1]>=700 and p[0]>-2300 and p[1]<2400)
for l,P in S:
    for p in P:
        if not sub(l[0],p): G.setdefault((int(p[0]//14),int(p[1]//14)),set()).add(l[0])
O=[]
for l,P in S:
    off=[]
    for p in P:
        if sub(l[0],p): off.append(0); continue
        c=(int(p[0]//14),int(p[1]//14)); N=set().union(*(G.get((c[0]+i,c[1]+j),set()) for i in(-1,0,1) for j in(-1,0,1))); N=[k for k in ORD if k in N]; off.append((N.index(l[0])-(len(N)-1)/2)*2.15)
    off=[sum(off[max(0,i-4):i+5])/len(off[max(0,i-4):i+5]) for i in range(len(off))]; run=[]; u=None
    for i,p in enumerate(P):
        q,r=P[max(0,i-2)],P[min(len(P)-1,i+2)]; d=math.dist(q,r) or 1; n=(-(r[1]-q[1])/d,(r[0]-q[0])/d); n=n if n[0]+n[1]*.99>0 else(-n[0],-n[1]); s=sub(l[0],p); v=px(p[0]+n[0]*off[i],p[1]+n[1]*off[i],1 if s else 12.5); inn=-60<v[0]<4060 and -60<v[1]<2165
        if s!=u or not inn:
            if len(run)>2: O.append([l[2],int(u),[round(t,1) for z in run for t in z]])
            run=run[-1:] if inn and s!=u and run else []
            u=s
        if inn: run.append(v)
    if len(run)>2: O.append([l[2],int(u),[round(t,1) for z in run for t in z]])
json.dump(O,open(sys.argv[1],'w'),separators=(',',':')); print(len(O),[(o[0],o[1],len(o[2])//2) for o in O])
