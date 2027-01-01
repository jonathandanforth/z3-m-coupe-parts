"""brake booster, master cylinder and fluid reservoir, redrawn at the place and size that three photos of like cars solved together give"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
from sdfkit import *
import math,cadquery as cq
from fuse7 import many
D='project/w/d3/stl/'
E0=np.array([388.,374.,680.]);TI,AZ=np.radians(18.),np.radians(-1.);nF=np.array([math.sin(AZ)*math.cos(TI),-math.cos(AZ)*math.cos(TI),math.sin(TI)])   # points out of the front end, nose up
# ---- fluid reservoir (level)
CAP=(359.,467.);FL=[(332,425.5),(336.5,485),(345,493),(437,491),(446,484),(443,455),(424,393),(411.5,378.5),(404,380)]
from fuse7 import off
FLR=[(331.5,425.5),(335,493.5),(446.5,491.5),(444,455),(424.5,391.5),(407,378.5)]
FLI=min((off(FLR,q) for q in(9.,-9.)),key=lambda p:abs(inpoly(np.array([385.]),np.array([450.]),p)[0]))
def reservoir():
    P,lo,n=grid((322,366,690),(462,503,790),.62);x,y,z=P[...,0],P[...,1],P[...,2]
    d=inpoly(x,y,FLI)-9.;big_=lambda i:d+i
    def up(i):return smax(smax(big_(4.2+i+(z-727)*.055),z-(767.6-i),5.),724-z,.6)
    bot=704.5
    def dn(i):return smax(smax(big_(5.4+i+(727-z)*.12),(bot+i)-z,5.),z-728,.6)
    f=smin(up(0),dn(0),1.);f=smin(f,smax(big_(0),abs(z-727)-1.7,.8),1.2)
    c=np.hypot(x-CAP[0],y-CAP[1]);f=smin(f,np.maximum(c-24.6,np.maximum(z-768.9,745-z)),1.5)                              # seat of the ring
    neck=np.maximum(c-20.6,np.maximum(z-782,760-z));f=np.minimum(f,neck)
    q=P-E0.astype('f4');ax_=-nF
    for s in(48,90):
        a=E0+ax_*s;r=np.hypot(x-a[0],y-a[1]);f=smin(f,np.maximum(r-10.4,np.maximum(z-712,(a[2]+16.5)-z)),1.2)
    f=smin(f,cyl(P,(440,462,735),(1,.12,0),5.6,0,15.5,.8),1.5);f=smin(f,cyl(P,(453,463.6,735),(1,.12,0),6.4,0,2.2,.6),.4)            # hose nipple to the clutch
    cav=np.minimum(np.minimum(up(2.4),dn(2.4)),smax(big_(7.2),abs(z-727)-5,.5))
    cav=np.minimum(cav,np.maximum(c-17.6,740-z));cav=np.minimum(cav,cyl(P,(436,461.5,735),(1,.12,0),3.6,0,40))
    f=np.maximum(f,-cav)
    # the raised words on the lid are part of a fine relief: letters 1 mm proud
    m=mesh(f,lo,.62,n);m=polish(m,f,lo,.62,n);T=[]
    def tx(s,x0,y0,h,d,al='left',k='regular'):return cq.Workplane(cq.Plane(origin=(x0,y0,766.6),xDir=d,normal=(0,0,1))).text(s,h,1.75,font='DejaVu Sans',kind=k,halign=al,combine=False)
    T.append(tx('Lucas',415,481,6.6,(1,0,0),'center','bold'))
    for i,L in enumerate(('WARNING','CLEAN FILLER CAP','BEFORE REMOVING','USE ONLY DOT 4','FLUID FROM A','SEALED CONTAINER')):T.append(tx(L,394+i*5.6,424,4.,(-.06,1,0)))
    w=cq.Workplane('XY',origin=(409,411,766.6));T+=[w.circle(6.8).circle(6.1).extrude(1.75),w.circle(3.7).circle(3.1).extrude(1.75)]
    k=man(m)
    for t in T:
        for s in t.vals():
            h=many(cq.Workplane(obj=s),.1,.4);k=k+man(h)
    return unman(k)
def revol(pr,n=128):
    return cq.Workplane('XZ').polyline(pr).close().revolve(360,(0,0,0),(0,1,0))
def ring():
    r=revol([(20.8,769.),(25.4,769.),(26.,769.8),(26.,784.),(24.,785.4),(19.4,786.),(18.2,786.6),(18.2,789.6),(13.,789.6),(13.,783.),(20.8,782.2)])
    for i in range(24):r=r.union(cq.Workplane('XY',origin=(0,0,770.5)).polarArray(25.7,i*15,360,1).circle(1.35).extrude(13.2))
    r=r.union(cq.Workplane('YZ',origin=(17,0,786.)).rect(6,5).extrude(11));return r.translate((CAP[0],CAP[1],0))
def cap():
    r=revol([(0,785.),(12.6,785.),(12.6,789.7),(17.6,789.7),(18.2,790.4),(18.2,794.6),(17.,795.8),(13.6,795.8),(13.,794.7),(0,794.7)]);return r.translate((CAP[0],CAP[1],0))
def disc():
    w=cq.Workplane('XY',origin=(CAP[0],CAP[1],794.7));r=w.circle(12.8).extrude(.6);t=[w.workplane(offset=.5).circle(4.8).circle(3.6).extrude(.7),w.workplane(offset=.5).rect(1.1,4.2).extrude(.7)]
    for s in(1,-1):t.append(w.workplane(offset=.5).moveTo(s*6.6*math.cos(1),6.6*math.sin(1)).threePointArc((s*6.6,0),(s*6.6*math.cos(1),-6.6*math.sin(1))).lineTo(s*7.9*math.cos(1),-7.9*math.sin(1)).threePointArc((s*7.9,0),(s*7.9*math.cos(1),7.9*math.sin(1))).close().extrude(.7))
    for q in t:r=r.union(q)
    return r
# ---- master cylinder: s = depth behind the front end, along the axis
def fr():
    u=np.cross([0,0,1.],nF);u/=np.linalg.norm(u);v=np.cross(nF,u);return u,v        # u to the car's right (seen from the front: left), v up
U,V=fr()
def at(s,a=0,b=0):return E0-nF*s+U*a+V*b
def cx(p,d,h,r):
    d=np.array(d,float);d/=np.linalg.norm(d);x=np.cross(d,[.3,.2,.9]);return cq.Workplane(cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,x)),normal=tuple(map(float,d)))).circle(r).extrude(h)
def hx(p,d,h,af):
    d=np.array(d,float);d/=np.linalg.norm(d);x=np.cross(d,[.3,.2,.9]);return cq.Workplane(cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,x)),normal=tuple(map(float,d)))).polygon(6,af/math.cos(math.pi/6)).extrude(h).faces('>Z' if 0 else None) if 0 else cq.Workplane(cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,x)),normal=tuple(map(float,d)))).polygon(6,af/math.cos(math.pi/6)).extrude(h)
def axrev(pr):
    p=cq.Plane(origin=tuple(map(float,E0)),xDir=tuple(map(float,U)),normal=tuple(map(float,np.cross(U,-nF))))          # local x = U, local y = along the axis to the rear
    return cq.Workplane(p).polyline(pr).close().revolve(360,(0,0,0),(0,1,0))
PD=np.array([40.,7.,10.]);PD/=np.linalg.norm(PD)
def master():
    r=axrev([(0,2.4),(12.6,2.4),(13.2,0),(17.4,0),(18.4,1.4),(18.4,17),(16.6,20),(17.4,24),(17.8,60),(17.8,88),(18.6,92),(20.4,114),(20.4,121),(0,121)])
    for s in(48,90):a=at(s);r=r.union(cx((a[0],a[1],a[2]),(0,0,1),17.4,12.4))
    p=at(24);r=r.union(cx(p,PD,33,11.)).union(cx(p,PD,36.5,8.6)).union(hx(p+PD*35,PD,7.5,12)).union(cx(p+PD*42,PD,5,4.4))
    p2=at(74);d2=PD-V*.35;r=r.union(cx(p2,d2,27,9.4)).union(hx(p2+d2/np.linalg.norm(d2)*26,d2,7.5,12))
    ph=np.radians(-140);a=np.array([math.cos(ph),math.sin(ph)]);b=np.array([-a[1],a[0]])                                  # flange, turned about the axis
    W=lambda q:tuple(map(float,q));pl=cq.Plane(origin=W(at(114)),xDir=W(U*a[0]+V*a[1]),normal=W(-nF))
    r=r.union(cq.Workplane(pl).polyline([(-57,-15),(-53,-19),(-20,-26),(20,-26),(53,-19),(57,-15),(57,15),(53,19),(20,26),(-20,26),(-53,19),(-57,15)]).close().extrude(7.5).edges('|Z' if 0 else None) if 0 else cq.Workplane(pl).polyline([(-57,-15),(-53,-19),(-20,-26),(20,-26),(53,-19),(57,-15),(57,15),(53,19),(20,26),(-20,26),(-53,19),(-57,15)]).close().extrude(7.5))
    for s in(1,-1):
        q=at(114)+(U*a[0]+V*a[1])*44*s;r=r.union(hx(q,nF,6.4,13)).union(cx(q,nF,10.5,4.)).union(cx(q,nF,1.6,8.4))
    return r
def booster():
    h=[(0,121.6),(44,121.6),(47,123),(60,125.8),(76,130.4),(90,136.),(103,144),(116,154.6),(121,159),(124.4,163.6),(125.4,168.5),(125.4,173),(132.4,174.5),(132.4,181),(126.6,183),(126.6,191),(124,198),(115,203),(98,207),(78,210),(60,212),(56,216),(56,275),(0,275)]
    b=axrev(h)
    for s in(38,218):q=math.radians(s);b=b.union(cx(at(205)+(U*math.cos(q)+V*math.sin(q))*70,-nF,30,4))
    b=b.cut(cq.Workplane('XY').box(400,200,500).translate((393,709.4,600)))                                              # the rear neck meets the upright wall
    b=b.union(cx(np.array([305.,485.,660.])-nF*34,nF,30,15.5))                                                          # boss of the check valve
    return b
def label():
    """printed type label lying on the cone near the top of the booster"""
    th=math.radians(90-6);ra=U*math.cos(th)+V*math.sin(th);ta=-(U*math.sin(th)-V*math.cos(th));ta=ta/np.linalg.norm(ta)
    ta=ta if ta[0]>0 else -ta;p=at(151.7)+ra*112.6;sl=np.array([13.,10.6]);sl/=np.linalg.norm(sl);dn=ra*sl[0]-nF*sl[1];no=np.cross(ta,dn);no=no if no@nF>0 else -no;return p,ta,no
if __name__=='__main__':
    W=sys.argv[1:] or['res','ring','mc','boo','lab']
    if 'res' in W:t=reservoir();print(t.is_watertight,len(t.faces));save(t,'brake-reservoir',17500,60000)
    if 'ring' in W:
        save(many(ring()),'brake-reservoir-ring',17000,17000);save(many(cap()),'brake-reservoir-cap',9000,9000);save(many(disc()),'brake-reservoir-cap-disc',9000,9000)
    if 'mc' in W:save(many(master()),'brake-master-cylinder',17500,30000)
    if 'boo' in W:save(many(booster(),.04,.06),'brake-booster',17500,40000)
    if 'lab' in W:
        import trimesh as tr
        p,ta,no=label();up=np.cross(no,ta);R1=np.c_[ta,up,no]
        # carry the drawn label and its print over: their own frame from the label's box
        L=tr.load(D+'booster-label.stl');pc=tr.load(D+'booster-label-print.stl');v=L.vertices;c=v.mean(0);w,_,vt=np.linalg.svd(v-c,full_matrices=False);x=vt[0]*np.sign(vt[0][0]);n_=vt[2]*np.sign(-vt[2][1]);y=np.cross(n_,x);R0=np.c_[x,y,n_]
        for t,nm in((L,'booster-label'),(pc,'booster-label-print')):
            q=(t.vertices-c)@R0;t.vertices=q@R1.T+p+no*.45;t.export('work/n45/'+nm+'.stl');t.export('work/n45/fine/'+nm+'.stl');print(nm,t.is_watertight,t.bounds.round(0).tolist())
