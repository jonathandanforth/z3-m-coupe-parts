"""The two steering column covers, draft 5.8: builds loc_upper / loc_lower (STEP, STL) in the covers' own frame."""
import sys; sys.path.insert(0,'.')
from col7a import *; from col7a import _WR; import time,os
OUTN=os.environ.get('OUTN','loc'); T0=time.time(); log=lambda *a:print(*a,round(time.time()-T0,1),flush=True)
SLP=.45
def box(x,y,z): return cq.Workplane('XY').box(x[1]-x[0],y[1]-y[0],z[1]-z[0],centered=False).translate((x[0],y[0],z[0]))
def one(w): so=sorted(w.solids().vals(),key=lambda a:-a.Volume()); return cq.Workplane(obj=so[0])
def prism_x(pts,x0,x1): return cq.Workplane('YZ').polyline([(float(a),float(b)) for a,b in pts]).close().extrude(x1-x0).translate((x0,0,0))
def ell(c,r,tilt=0.):
    m=cq.Matrix([[r[0],0,0,0],[0,r[1],0,0],[0,0,r[2],0]]); return cq.Workplane(obj=cq.Workplane('XY').sphere(1).rotate((0,0,0),(0,1,0),90).val().transformGeometry(m)).rotate((0,0,0),(1,0,0),tilt).translate(c)
# ---- what both cars show on the passenger side: u along the column, v up from the left joint
JF,JM=(-28.6,-39.8),(84.4,-35.3)          # joint line, front edge to seam
SEAM=84.4; WIN=(84.4,105.0,-11.0,14.8)    # seam, wiper stalk window
CRU=(84.4,103.6,-26.0,-56.0)              # cruise stalk window in the lower cover
HOL=(52.6,-37.0,24.3)                     # lock hole
LWIN=(79.5,99.5,-13.5,15.8)              # turn signal window, left side
GAP=.3                                    # half the gap between the covers on the passenger side
jl_=lambda u:JF[1]+(JM[1]-JF[1])*(u-JF[0])/(JM[0]-JF[0])
def kl(u): return 0.*np.asarray(u,float)   # the fold stands square to the column, as on the upper cover
def ku(u): return S.kC*smooth((np.asarray(u,float)-86)/(S.uC-86))*np.where(np.asarray(u)>S.uC,1+(S.kR/S.kC-1)*(np.asarray(u)-S.uC)/(S.uR-S.uC),1)
_cr={}
def crest(u): # where the sunken panel meets the two flanks, as shares of the section's length; held behind u=80, where the panel's rear step takes over
    u=round(float(min(u,80.)),3)
    if u not in _cr:
        P=up_pts(u,FINE); f=P[:,2]-S.panel(u,P[:,0]); k=np.where(f>0)[0]; T=top_pts(u,FINE); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(T,axis=0),axis=1))]; _cr[u]=(L[k[0]]/L[-1],L[k[-1]]/L[-1])
    return _cr[u]
def split3(P,u,n=(29,57,29)): # left flank, panel, right flank: each evenly spaced, so the edge of the panel runs along one line of points
    P=P[np.r_[True,np.linalg.norm(np.diff(P,axis=0),axis=1)>1e-7]]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; a,b=(q*L[-1] for q in crest(u)); i=PchipInterpolator(L,P,axis=0); return i(np.r_[np.linspace(0,a,n[0]),np.linspace(a,b,n[1])[1:],np.linspace(b,L[-1],n[2])[1:]])
def sweep_pts(u,ka=0,kb=17): # left joint, over the top, then down the passenger side; every part keeps its own even spacing
    P=split3(top_pts(u,FINE),u) if not ka else even(top_pts(u,FINE),ka); L=low_pts(u); L=L[L[:,0]<0][::-1]; z=-54.*(1-smooth((u-86)/36.))-9.; z=max(z,-.86*float(S.rp(u)[3])); zs=np.linspace(0,z,kb)[1:]; x=np.interp(-zs,-L[:,2],L[:,0]); return np.vstack([P,np.c_[x,np.full(kb-1,u),zs]])
def knots(G): Q=np.asarray(G)[:,::2]; p=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=1),axis=2).mean(0))]); return (p/p[-1]).tolist() # one set of knots for all sections
def solid2(G,kf,par,ruled=False,lo=-72.): # closed sections whose passenger side hangs lower than the left joint
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
    L=BRepOffsetAPI_ThruSections(True,ruled,1e-5); L.CheckCompatibility(False); v=lambda p:cq.Vector(*map(float,p))
    for P in G:
        P=P[::2].copy(); P[0,2]=0; u=P[0,1]; k=float(kf(u)); P[:,1]=u+k*P[:,2]; a,b=P[0],P[-1]; c=(b[0],u+k*lo,lo); d=(a[0],u+k*lo,lo)
        L.AddWire(cq.Wire.assembleEdges([cq.Edge.makeSpline([v(p) for p in P],parameters=par,tol=1e-5),cq.Edge.makeLine(v(b),v(c)),cq.Edge.makeLine(v(c),v(d)),cq.Edge.makeLine(v(d),v(a))]).wrapped)
    L.Build(); F=ShapeFix_Shape(L.Shape()); F.Perform(); r=cq.Shape.cast(F.Shape()); r=r if isinstance(r,cq.Solid) else r.Solids()[0]; assert r.isValid(); return cq.Workplane(obj=r if r.Volume()>0 else cq.Shape.cast(r.wrapped.Reversed()))
def inner(us,t,ka=89,kb=17): # the inside: everywhere t from the outside, measured square to it, found by walking out from a middle line
    from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter
    ud=np.arange(S.uFu-16,S.uR+6,.8); C=[]
    for u in ud:
        q=even(sweep_pts(min(u,S.uR),361,61),561); q[:,1]=u
        if u>S.uR: f=even(sweep_pts(S.uC,361,61),561); q[:,(0,2)]+=(q[:,(0,2)]-f[:,(0,2)])*(u-S.uR)/(S.uR-S.uC)
        C.append(q)
    T=cKDTree(np.vstack(C)); c0=-4.; th=np.linspace(0,np.pi,241); dx,dz=np.cos(th),np.sin(th); R=np.zeros((len(us),len(th))); X=np.zeros((len(us),kb-1)); zz=[]
    def walk(f,lo,hi):
        for _ in range(16): m_=(lo+hi)/2; g=T.query(f(m_))[0]>=t; lo=np.where(g,m_,lo); hi=np.where(g,hi,m_)
        return lo
    for i,u in enumerate(us):
        o=even(sweep_pts(min(u,S.uR),361,61),561); top=o[o[:,2]>=-1e-6]; a=np.arctan2(top[:,2],top[:,0]-c0); k=np.argsort(a); far=np.interp(th,a[k],np.hypot(top[:,0]-c0,top[:,2])[k]); uu=np.full(len(th),u)
        R[i]=walk(lambda r:np.c_[c0+r*dx,uu,r*dz],np.full(len(th),15.),far.copy()); zs=np.linspace(0,o[-1,2],kb)[1:]; zz.append(zs); lw=o[o[:,2]<1e-6]
        X[i]=walk(lambda r:np.c_[-r,np.full(kb-1,u),zs],np.full(kb-1,30.),np.interp(-zs,-lw[:,2],-lw[:,0]))
    R=gaussian_filter(R,(0,1.2),mode='nearest'); G=[]
    for i,u in enumerate(us): P=split3(np.c_[c0+R[i]*dx,np.full(len(th),u),R[i]*dz],u); P[0,2]=0; P[-1,2]=0; G.append(np.vstack([P,np.c_[-X[i],np.full(kb-1,u),zz[i]]]))
    return np.array(G)
def hull(): # outer and inner body of the upper cover, passenger side included
    us=np.r_[np.linspace(S.uFu-10,48,10),np.linspace(53,80,8),np.linspace(81.6,97.2,14),np.linspace(99.,UB,3),np.linspace(UB,S.uC,7)[1:]]; kB=int(np.argmin(abs(us-UB))); G1=np.array([sweep_pts(u) for u in us]); G2=np.array([sweep_pts(u) for u in(S.uC,S.uR)]); I=inner(np.r_[S.uFu-11.5,us[1:],S.uR+1.5],TH); log('inside found')
    p,pi=knots(G1),knots(I[:-1]); return solid2(G1[:kB+1],ku,p).union(solid2(G1[kB:],ku,p)).union(solid2(G2,ku,p,True)),(solid2(I[:-1],ku,pi,False,-80.),solid2(I[-2:],ku,pi,True,-80.))
# ---- lower cover, passenger side near the wheel: a flat plate beside the stalk windows; its rear edge runs from the rim's corner at the joint down and forward to (-73.9, 117, -36.8)
UP0,UP1,UK,ZK=84.4,104.8,117.,36.8
def plate(u): return 73.9+.473*(UK-u)
def vlev(u): return (S.vj+(ZK-S.vj)*float(smooth((u-UP0)/(UP1-UP0)))) if u<=UK else max(.8,ZK*(S.uR-u)/(S.uR-UK))
def byturn(P,k,wa=.3): # points spaced by how far the curve has turned (and a little by its length), so facing points of two sections look the same way
    d=np.diff(P[:,(0,2)],axis=0); L=np.linalg.norm(d,axis=1); ok=np.r_[True,L>1e-7]; P=P[ok]; d=np.diff(P[:,(0,2)],axis=0); L=np.linalg.norm(d,axis=1); a=np.unwrap(np.arctan2(d[:,1],d[:,0])); a=np.r_[a[0],(a[1:]+a[:-1])/2,a[-1]]; t=np.maximum.accumulate(np.abs(a-a[0])); s=wa*np.r_[0,np.cumsum(L)]/L.sum()+(1-wa)*t/t[-1]; s=s+1e-9*np.arange(len(s)); i=PchipInterpolator(s,P,axis=0); return i(np.linspace(0,s[-1],k))
def right_pts(u,kn,kp): # bottom middle to the plate's lower edge (kn points), then up the plate to the joint (kp points)
    D=float(S.dd(u)); d=lambda x:D-float(a_(u))*smooth((SL[1]-x)/(SL[1]-SL[0])); t=float(smooth((u-UP0)/(UP1-UP0))); f=S.rp(u)[1]; nr=S.rp(u)[2]; V=vlev(u); top=float(S.WR(u)); g=min(1.,max(0.,S.uR-u)/(S.uR-UK)); w=(1-t)*(float(_WR(u))+S.fl*f*f)+t*(top+(plate(u)-top)*(1. if u<=UK else g))
    q=np.linspace(np.pi/2,0,721); c,a=np.cos(q),np.sin(q); x=-w*c**(2/nr); R=np.c_[x,np.full(len(q),u),-(V+(d(x)-V)*a**(2/nr))]; b_=np.linspace(V,0,kp); U=np.c_[-(top+(w-top)*(1-np.cos(np.pi*b_/max(V,1e-6)))/2),np.full(kp,u),-b_]
    return byturn(R,kn,1-.65*float(smooth((u-60)/(UP1-60)))),U
def left_pts(u,kn): n=float(S.nn(u)); D=float(S.dd(u)); d=lambda x:D-float(a_(u))*smooth((SL[1]-x)/(SL[1]-SL[0])); q=np.linspace(0,np.pi/2,721); x=S.W(u)*np.cos(q)**(2/n); return even(np.c_[x,np.full(len(q),u),-d(x)*np.sin(q)**(2/n)],kn)
def lsec(u,ka=33,kb=65,kp=17): # one section: left joint, bottom, plate's lower edge | plate
    L=left_pts(u,ka); R,U=right_pts(u,kb,kp); return np.vstack([L,R[1:]]),U
def mix(s,t,f): return tuple(a+(b-a)*f for a,b in zip(s,t))
def lpar(Q):
    o=[]
    for i in(0,1): G=np.array([q[i] for q in Q])[:,::2]; p=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=1),axis=2).mean(0))]; o.append((p/p[-1]).tolist())
    return o
def lsolid(Q,e,ruled,par): # loft with the edge along the plate's foot kept
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
    L=BRepOffsetAPI_ThruSections(True,ruled,1e-5); L.CheckCompatibility(False); v=lambda p:cq.Vector(*map(float,p))
    for A,B in Q:
        A=A.copy();B=B.copy();A[0,2]=0;B[-1,2]=0;u=A[0,1]; 
        for P in(A,B): P[:,1]=u+float(kl(u))*P[:,2]
        a,b=A[0],B[-1]; up=np.array([0,float(kl(u))*e,e]); L.AddWire(cq.Wire.assembleEdges([cq.Edge.makeSpline([v(p) for p in A[::2]],parameters=par[0],tol=1e-5),cq.Edge.makeSpline([v(p) for p in B[::2]],parameters=par[1],tol=1e-5),cq.Edge.makeLine(v(b),v(b+up)),cq.Edge.makeLine(v(b+up),v(a+up)),cq.Edge.makeLine(v(a+up),v(a))]).wrapped)
    L.Build(); F=ShapeFix_Shape(L.Shape()); F.Perform(); r=cq.Shape.cast(F.Shape()); r=r if isinstance(r,cq.Solid) else r.Solids()[0]; assert r.isValid(); return cq.Workplane(obj=r if r.Volume()>0 else cq.Shape.cast(r.wrapped.Reversed()))
def thin(s,t,grow=0.): # the same section, t further in, square to the surface in its own plane
    A,B=s; P=np.vstack([A,B[1:]]); T=np.gradient(P[:,(0,2)],axis=0); n=np.c_[T[:,1],-T[:,0]]; n/=np.linalg.norm(n,axis=1)[:,None]; c=np.array([0,-25.]); n*=np.sign(((P[:,(0,2)]-c)*n).sum(1))[:,None]; n[(0,-1),1]=0; n/=np.linalg.norm(n,axis=1)[:,None]; P=P.copy(); P[:,(0,2)]-=t*n; return P[:len(A)],P[len(A)-1:]
def lower_bodies():
    S0=lambda u:lsec(u); us=np.r_[np.linspace(S.uF,66,9),np.linspace(70,UP1,15)]; A=[S0(u) for u in us]; B=[S0(u) for u in np.linspace(UP1,S.uC,4)]; c,r=S0(S.uC),S0(S.uR); k=S0(UK); fk=(UK-S.uC)/(S.uR-S.uC); kk=mix(c,r,fk); nA=33
    f_=np.linspace(1,0,len(k[0])-nA+1)[:,None]; kk=(np.vstack([kk[0][:nA],k[0][nA:]+(kk[0][nA-1]-k[0][nA-1])*f_[1:]]),k[1])   # left half runs straight from the fold to the rim; the right half has the plate's corner
    join=lambda P: (lambda f:f(f,P))(lambda f,P:P[0] if len(P)==1 else f(f,[P[0].union(P[1])]+P[2:]))
    pr=lpar(A+B+[kk]); o=join([lsolid(A,4,False,pr),lsolid(B,4,False,pr),lsolid([c,kk],4,True,pr),lsolid([kk,r],4,True,pr)]); log('outside',o.val().isValid())
    ti=lambda s,t=TH:thin(s,t); f0=(A[0][0]-[0,1.5,0],A[0][1]-[0,1.5,0]); e1=(r[0]+[0,1.5,0],r[1]+[0,1.5,0]); I1=[ti(f0)]+[ti(s) for s in A]; I2=[I1[-1]]+[ti(s) for s in B[1:-1]]+[ti(c,TH*1.1)]; k2=ti(kk,TH*1.25); r2=ti(r,TH*1.25); pi=lpar(I1+I2)
    i=join([lsolid(I1,8,False,pi),lsolid(I2,8,False,pi),lsolid([I2[-1],k2],8,True,pi),lsolid([k2,r2],8,True,pi),lsolid([r2,ti(e1,TH*1.25)],8,True,pi)]); log('inside',i.val().isValid()); return o,i
def holecut(r,x0=-120,x1=-52): return cq.Workplane('YZ',origin=(x0,0,0)).center(HOL[0],HOL[1]).circle(r).extrude(x1-x0)
def side(pts): return prism_x(pts,-125,-45)
def lower():
    o,i=lower_bodies(); log('bodies')
    def scoop(t): # finger scoop: oval, crisp across the front, running out softly toward the wheel
        zs=-68.9; e=ell((4.,76.,zs-7.),(39.5+t,34.5+t,21.+t),-3.); return e.intersect(box((-80,80),(54.-t,130),(-120,0)).rotate((0,54.-t,zs),(1,54.-t,zs),-14.)).faces('%PLANE').edges().fillet(4.4+t)
    o=o.cut(scoop(0)); i=i.cut(scoop(TH)); i_=i; w=o.cut(i).cut(box((-120,120),(-90,170),(0,40))); log('scoop',w.solids().size())
    # passenger side: joint, seam, windows, lock hole
    g=GAP; w=w.cut(side([(-60,jl_(-60)-g),(SEAM+g,jl_(SEAM)-g),(SEAM+g,WIN[2]),(WIN[1],WIN[2]),(WIN[1],9),(-60,9)])); log('joint')
    w=w.cut(side([(CRU[0]+g,CRU[2]),(CRU[1],CRU[2]),(CRU[1],CRU[3]),(CRU[0]+g,CRU[3])]).edges('|X and <Z').fillet(6.5).edges('|X and >Z').fillet(1.2)) if 0 else w.cut(side([(CRU[0]+g,CRU[2]),(CRU[1],CRU[2]),(CRU[1],CRU[3]),(CRU[0]+g,CRU[3])]).edges('|X and <Z').fillet(6.5)); log('cruise')
    col=holecut(HOL[2]+1.7,-120,-69.).cut(holecut(HOL[2],-120,-69.)).intersect(i_).intersect(box((-100,-72),(-60,160),(-90,jl_(HOL[0])-g-1.))).cut(side([(-60,jl_(-60)-g),(140,jl_(140)-g),(140,20),(-60,20)])); w=w.union(col); w=w.cut(holecut(HOL[2],-120,-69.))
    w=one(w.cut(cq.Workplane('XY',origin=(0,0,-92)).polyline([(-100.,68.5),(-80.,62.8),(-52.,54.5),(-52.,36.),(-100.,36.)]).close().extrude(41.).edges('|Z').edges('>X').fillet(1.5))); log('lock hole and the notch below it',w.solids().size())
    # room for the lock's barrel behind the hole: round channel along the lock's axis, rim middle and axis from interior draft 13.11
    q_=np.array((-86.5,49.,-38.1)); e_=np.array((-.709,.706,.003)); e_/=np.linalg.norm(e_)   # rim middle and axis in the covers' own frame
    w=one(w.cut(cq.Workplane(obj=cq.Solid.makeCylinder(12.3,24.,cq.Vector(*map(float,q_-31.*e_)),cq.Vector(*map(float,e_)))))); log('room for the lock barrel',w.solids().size())
    # front slot with a wall round it
    x0,x1,ue=-17.,8.,42.; fr=S.uF-15
    wall=box((x0-2.2,x1+2.2),(fr,ue+2.2),(-85,-57.5)).edges('|Z and >Y').fillet(4).intersect(o).cut(box((-90,90),(-90,S.uF),(-90,0))); w=w.union(wall.intersect(i_.union(w)))
    w=w.cut(box((x0,x1),(fr-10,ue),(-95,-48)).edges('|Z and >Y').fillet(2.2)); log('slot')
    # screw pocket beside the slot
    px,pu=(-52.5,-26.5),(-23.,-.5); pz=-50.5
    w=w.union(box((px[0]-2,px[1]+2),(pu[0]-2,pu[1]+2),(-85,pz+2)).edges('|Z').fillet(2.5).intersect(o)); w=w.cut(box(px,pu,(-90,pz)).edges('|Z').fillet(1.5)); w=w.cut(box((-37.5,-31.),(-9.5,1.-.9),(pz-3,pz+6)).edges('|Z').fillet(2.5)) if 0 else w.cut(box((-38.,-31.5),(-10.5,-3.),(pz-3,pz+6)).edges('|Z').fillet(2.5)); log('pocket')
    # turn signal window, left side
    w=w.cut(prism_x([(LWIN[0],5),(LWIN[0],LWIN[2]),(LWIN[1],LWIN[2]),(LWIN[1],5)],45,110).edges('|X and <Z').fillet(1.5))
    # catches and locating pins behind the upper cover
    for sx,L in((1,((-16.,2.,6.,1.6),(-8.,2.,6.,1.6),(6.,7.,11.,2.),(24.,2.,6.,1.6))),(-1,((-8.,7.,11.,2.),(12.,2.,6.,1.6)))):
        for u,l,h,th in L:
            v0=0. if sx>0 else float(jl_(u))-g; zz=np.linspace(max(v0,0.),v0+h,7) if sx>0 else np.linspace(v0,v0+h,7)
            Q=up_pts(u,FINE); Q=Q[Q[:,0]*sx>0]; Q=Q[np.argsort(Q[:,2])]; wall=lambda z:float(np.interp(z,Q[:,2],np.abs(Q[:,0]))) if z>=0 else float(S.xr(u,z))
            xw=min(wall(z) for z in zz)-TH-.25; lo=v0-11.
            b=box((xw-th,xw),(u-l/2,u+l/2),(lo,v0+h-(5.5 if l>5 else 0.))); foot=box((xw-th,xw+2.6),(u-l/2,u+l/2),(lo,v0-1.)); b=b.union(foot)
            if l>5: b=b.union(cq.Workplane('YZ',origin=(xw-th,0,0)).polyline([(u-l/2,v0+h-5.5),(u-l/2-1.2,v0+h-5.5),(u-l/4,v0+h),(u+l/4,v0+h),(u+l/2+1.2,v0+h-5.5),(u+l/2,v0+h-5.5)]).close().extrude(th)) # arrow-shaped head, as in the shop picture
            if sx>0: b=b.intersect(o.union(box((40,xw+.01),(-60,120),(-.5,40)))) 
            w=w.union(b if sx>0 else b.mirror('YZ').intersect(o))
    n=w.solids().size(); w=one(w); log('lower',n,w.val().isValid(),round(w.val().Volume()/1000,1),'cm3'); return w
def panel_face(dz=0,n=25):
    a=TColgp_HArray2OfPnt(1,n,1,n)
    for i,x in enumerate(np.linspace(-95,95,n)):
        for j,u in enumerate(np.linspace(-60,125,n)): a.SetValue(i+1,j+1,gp_Pnt(float(x),float(u),float(S.panel(u,x)+dz)))
    s=GeomAPI_PointsToBSplineSurface(); s.Init(a,3,5,GeomAbs_C2,.01); return cq.Face(BRepBuilderAPI_MakeFace(s.Surface(),1e-6).Face())
def upper():
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    o,i=hull(); log('bodies',o.solids().size())
    a,b=(S.uF,0.),(S.uP,float(S.panel(S.uP,S.xP))); d=np.subtract(b,a)/np.hypot(*np.subtract(b,a))
    w=o.cut(box((-40,120),(-90,170),(-90,0))).cut(side([(-60,jl_(-60)+GAP),(SEAM-GAP,jl_(SEAM)+GAP),(SEAM-GAP,0),(170,0),(170,-95),(-60,-95)])); log('trimmed',w.val().Volume(),o.val().Volume())
    w=w.cut(i[0]); log('shell 1',w.solids().size(),w.val().Volume()); w=w.cut(i[1]); log('shell',w.solids().size(),w.val().Volume()); w=w.cut(prism_x([(-90,-90),(S.uF,-90),(S.uF,0.),tuple(b),(b[0],120),(-90,120)],-120,120)); log('front',w.solids().size(),w.val().isValid())
    w=w.cut(holecut(HOL[2])); log('hole')
    w=w.cut(prism_x([(LWIN[0]-1.,-5),(LWIN[0],LWIN[3]),(LWIN[1],LWIN[3]),(LWIN[1],-5)],45,110).edges('|X and >Z').fillet(1.5))
    w=w.cut(side([(SEAM-GAP,-5),(SEAM-GAP,WIN[3]),(WIN[1],WIN[3]),(WIN[1],-5)]).edges('|X and >Z').fillet(1.5)); log('windows',w.solids().size())
    f=panel_face(-14); below=cq.Workplane(obj=cq.Shape.cast(BRepPrimAPI_MakePrism(f.wrapped,cq.Vector(0,0,200).wrapped).Shape()))
    w=w.cut(box((-18.,8.5),(83.5,S.uP+S.bU+2.5),(38,95)).edges('|Z').fillet(2.).intersect(below)); log('opening behind the panel',w.solids().size(),w.val().Volume())
    for sx in(-1,1): # catches near the wheel
        u=110.; x=float(S.WR(u) if sx<0 else S.W(u))-TH; m=(lambda q:q) if sx>0 else (lambda q:q.mirror('YZ'))
        P=up_pts(u,FINE); P=P[P[:,0]*sx>0]; P=P[np.argsort(P[:,2])]; mid=lambda z:float(np.interp(z,P[:,2],np.abs(P[:,0])))-1.1
        rib=cq.Workplane('XZ').polyline([(x-6.,0.),(mid(0),0.),(mid(6),6.),(mid(12),12.),(mid(18),18.),(mid(23),23.),(x-6.,26.)]).close().extrude(1.,both=True).translate((0,u,0))
        w=w.union(m(rib.union(box((x-6.,x-4.2),(u-4.,u+4.),(-7.,24.)))))
    log([(round(q.Volume()),q.isValid()) for q in w.solids().vals()]); n=w.solids().size(); w=one(w); log('upper',n,w.val().isValid(),round(w.val().Volume()/1000,1),'cm3'); return w
if __name__=='__main__':
    import trimesh
    for k in sys.argv[1:]:
        w=dict(lower=lower,upper=upper)[k](); cq.exporters.export(w,f'{OUTN}_{k}.step'); cq.exporters.export(w,f'{OUTN}_{k}.stl',tolerance=.04,angularTolerance=.12); m=trimesh.load(f'{OUTN}_{k}.stl'); m.merge_vertices(); print(k,'closed',m.is_watertight,round(m.volume/1000,2),m.bounds.round(1).tolist())
