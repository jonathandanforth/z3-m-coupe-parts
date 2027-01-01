"""Storage net beside the passenger's legs, draft 13.2: rods, elastic and outline of the net traced again in the photo of the passenger's footwell with the corrected camera (solved on the console alone) and laid on the tunnel carpet."""
import sys,os; sys.path[:0]=['work/w/build','interior/source/overlay','m-coupe-master/for-other-threads-2027-01-01/cabin-height']
import numpy as np,trimesh,math,trimesh as _tm; from ov3 import camload; import cabin_height as CH
from base import *
from surfmesh import fmesh
from scipy.interpolate import PchipInterpolator as PI
c=camload('work/w/e1/o/b17t_fit.npz'); A='work/w/c13/all/'; D='work/w/c13/new/'
S=_tm.util.concatenate([_tm.load(A+'tunnel_carpet.stl'),_tm.load(D+'floor_carpet_right.stl') if os.path.exists(D+'floor_carpet_right.stl') else _tm.load(A+'floor_carpet_right.stl')]); R=S.copy(); v=np.array(R.vertices); v[:,2]+=CH.field(v,'f'); R=_tm.Trimesh(v,S.faces,process=False)      # the car's true height for the camera, the file's own height for the part
def P3(u,off):       # place in the file's axes of a photo point that stands `off` mm outside the carpet
    d=np.asarray(c.ray(np.array(u,float))).ravel()[:3]; d/=np.linalg.norm(d); l,_,i=R.ray.intersects_location([c.C],[d]); k=np.linalg.norm(l-c.C,axis=1).argmin(); n=R.face_normals[i[k]]; n=n if n@d<0 else -n; q=l[k]+d*off/(d@n); return q-[0,0,float(CH.field(l[k][None],'f')[0])]
def out(p,o):        # the nearest place at least o mm outside the carpet
    q,_,i=_tm.proximity.closest_point(S,[p]); n=S.face_normals[i[0]]; n=n if n@(c.C-p)>0 else -n; h=(p-q[0])@n; return p if h>=o and np.linalg.norm(p-q[0])>=o else q[0]+n*o
def YZ(u,off):
    d=np.asarray(c.ray(np.array(u,float))).ravel()[:3]; d/=np.linalg.norm(d); l,_,i=R.ray.intersects_location([c.C],[d]); k=np.linalg.norm(l-c.C,axis=1).argmin(); n=R.face_normals[i[k]]; n=n if n@d<0 else -n; q=l[k]+d*off/(d@n); return q[1],q[2]-float(CH.field(l[k][None],'f')[0])
def XT_(y,z,o=0):
    p,_,_=S.ray.intersects_location([[-600.,y,z]],[[1.,0,0]]); return (float(p[:,0].min()) if len(p) else -200.)-o
eyeR,eyeF=YZ((528,281),7.5),YZ((754.5,209.5),7.5); ftR,ftF=YZ((533,363),6.5),YZ((756.5,293),3); print('eyes',np.round(eyeR),np.round(eyeF),'feet',np.round(ftR),np.round(ftF)); _PL=[]
def pmesh(P,r):
    m=[]
    for a,b in zip(P,P[1:]): m.append(_tm.creation.cylinder(r,segment=[np.array(a,float),np.array(b,float)],sections=16))
    for p in P[1:-1]: q=_tm.creation.icosphere(2,r*1.01); q.apply_translation(p); m.append(q)
    return _tm.boolean.union(m,engine='manifold')
def rod(ue,uf,s_):      # straight down the photo's line from the eye to the foot, last 9 mm in the carpet, eye on top
    o=P3(ue,7.5); x,y1,z1=o; L=[P3(np.array(ue)+(np.array(uf)-ue)*t,6.5) for t in(.55,.97)]; f=P3(uf,-6); a=np.array([x,y1,z1-6.2]); P=[f,L[1],L[0],a]; e=[]; r=3.1
    for g in np.linspace(-90,210,13): t=math.radians(g); e.append((x,y1+s_*6.2*math.cos(t),z1+6.2*math.sin(t)))
    _PL.append((P[:-1]+e,r)); s=None; print('rod',np.round(P,1).tolist())
    for a,b in zip(P,P[1:]):
        a,b=Vector(*a),Vector(*b); q=Plane(origin=a,z_dir=(b-a).normalized()).location*Cylinder(r,(b-a).length,align=(Align.CENTER,Align.CENTER,Align.MIN)); s=q if s is None else s+q
    for p in P[1:]: s=s+Pos(*p)*Sphere(r)
    return one(s+Solid.revolve(Face(Wire.make_circle(r,Plane(origin=(x,y1,z1-6.2),z_dir=(0,1,0)))),300 if s_>0 else -300,Axis((x,y1,z1),(1,0,0))))
frm=[rod((528,281),(533,366),-1),rod((754.5,209.5),(756.5,293),1)]
tp=[eyeR]+[YZ(u,9) for u in((565,276),(600,268.5),(651,257),(672,249.5),(693,240.5),(717,229))]+[eyeF]; tc=[tuple(P3((528,281),9))]+[tuple(P3(u,9)) for u in((565,276),(600,268.5),(651,257),(672,249.5),(693,240.5),(717,229))]+[tuple(P3((754.5,209.5),9))]; frm.append(one(tube(tc,1.6))); _PL.append((tc,1.6)); mf_=_tm.util.concatenate([pmesh(*q) for q in _PL]); print('frame mesh',len(mf_.faces),mf_.is_watertight,np.round(tc).tolist())
U=[((525,300),7),((546,311),9),((563,321),10),((583,317),12),((602,308),12),((622,291),11),((638,272),10),((651,258.5),10),((672,251),10),((693,242),10),((716,231),10),((725,264),9),((734,283),8),((747,295),7)]
B=[((526,304),7),((538,322),9),((548,339),12),((546,364),17),((575,372),22),((605,370),24),((634,361),24),((662,349),24),((686,332),22),((706,319),18),((724,311),14),((735,306),11),((743,301),9),((748,297),7)]
f=lambda L:np.array([(*P3(u,o),o) for u,o in L]); u_,l_=f(U),f(B)
s=np.linspace(0,1,len(U)); FU,FL_=PI(s,u_),PI(s,l_); NI,NJ=20,6
_c={}
def np_(i,j):
    if i in(0,NI): j=NJ/2
    if (i,j) in _c: return _c[i,j]
    a,b=FU(i/NI),FL_(i/NI); v=j/NJ; q=a+(b-a)*v; _c[i,j]=out(q[:3],q[3]+12*math.sin(math.pi*v)*math.sin(math.pi*i/NI)); return _c[i,j]
C=[]
for i in range(NI+1):
    for j in range(NJ):
        for di in(1,-1):
            if (i+j)%2==0 and 0<=i+di<=NI: C.append((np_(i,j),np_(i+di,j+1)))
for i in range(NI): C.append((np_(i,NJ),np_(i+1,NJ))); C.append((np_(i,0),np_(i+1,0)))
C=list({tuple(sorted((tuple(np.round(a,3)),tuple(np.round(b,3))))):(a,b) for a,b in C}.values()); C=[(np.array(a),np.array(b)) for a,b in C if np.linalg.norm(np.array(a)-b)>.5]
# cords and knots as plain touching bodies: fused into one they come back damaged from a STEP file
RK,RR=2.9,1.5; key=lambda q:tuple(np.round(q,4)); KN=[np.array(k) for k in {key(q) for e in C for q in e}]; BD=[Pos(*p)*Sphere(RK) for p in KN]
for a,b in C:
    L=float(np.linalg.norm(b-a))
    if L>2*RK+.5: BD.append(one(Plane(origin=tuple(a),z_dir=tuple((b-a)/L)).location*(Pos(0,0,2)*Cylinder(RR,L-4,align=(Align.CENTER,Align.CENTER,Align.MIN))-Sphere(RK)-Pos(0,0,L)*Sphere(RK))))
NT=Compound([x.solids()[0] for x in BD]); print('bodies',len(BD),'knots',len(KN))
ms=[_tm.creation.cylinder(RR*1.02,segment=[a,b],sections=12) for a,b in C]
for p in KN: q=_tm.creation.icosphere(2,RK*1.01); q.apply_translation(p); ms.append(q)
mu=_tm.boolean.union(ms,engine='manifold'); print('net mesh',len(mu.faces),mu.is_watertight,'valid',NT.is_valid,[q.is_valid for q in frm],mu.bounds.round().tolist())
export_step(NT,D+'footwell_net.step'); mu.export(D+'footwell_net.stl'); export_step(Compound(frm),D+'footwell_net_frame.step'); mf_.export(D+'footwell_net_frame.stl')
from build123d import import_step
for n in('footwell_net','footwell_net_frame'): r=import_step(D+n+'.step'); m=_tm.load(D+n+'.stl'); print(n,'read back',r.is_valid,len(r.solids()),all(q.is_valid for q in r.solids()),round(r.volume),'mesh',round(m.volume),m.is_watertight)
