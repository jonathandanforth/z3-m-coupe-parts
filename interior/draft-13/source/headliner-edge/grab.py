"""Grab handle over the passenger door and the two caps on the driver's side, draft 13.11: place, length and outline read from photos 0442 (handle) and 0484 (caps); both give the same two fastening points within 3 mm."""
import sys; sys.path[:0]=['work/w/build','work/w/b1311']
import numpy as np, trimesh, math, os
from build123d import *; from surfmesh import fmesh
W=trimesh.load('new/headliner_side_edge_t.stl')
def wall(y,x,z):      # point of the trim's cabin face nearest (x,z) at y, and its normal
    o=np.array([[x-60*.69,y,z-60*.724]]); P,i,t=W.ray.intersects_location(o,[[.69,0,.724]],multiple_hits=False); n=W.face_normals[t[0]]; return P[0],n
CAPS=[wall(1583.5,521.3,1168.6),wall(1791.,511.5,1183.2)]; print('caps at',[(p.round(1).tolist(),n.round(2).tolist()) for p,n in CAPS])
def one(s): return max(s.solids(),key=lambda q:q.volume)
def frame(p,n): return Plane(origin=tuple(p),x_dir=(0,1,0) if abs(n[1])<.02 else tuple(np.cross([n[2],0,-n[0]],n)*-1),z_dir=tuple(n)).location
def put(nm,ss):
    c=Compound(children=ss) if len(ss)>1 else ss[0]; export_step(c,'t_.step'); os.system(f'python work/w/build/sharestep.py t_.step new/{nm}.step >/dev/null'); q=import_step(f'new/{nm}.step').solids()
    for a,b in((.05,.2),(.04,.17),(.06,.25),(.03,.15),(.08,.3)):
        m=fmesh(q[0] if len(q)==1 else Compound(children=q),a,b); w=m.copy(); w.merge_vertices(digits_vertex=5)
        if w.is_watertight: break
    m.export(f'new/{nm}.stl'); print(nm,len(q),[k.is_valid for k in q],w.is_watertight,len(m.faces),round(w.volume),w.bounds.round(1).tolist())
cp=[]
for p,n in CAPS:
    n=np.array([n[0],0,n[2]]); n/=np.linalg.norm(n); b=Pos(0,0,-.6)*extrude(RectangleRounded(35.5,27,3.5),4.9); b=fillet(b.faces().sort_by(Axis.Z)[-1].edges(),1.6); cp.append(one(frame(p,n)*b))
put('roof_handle_caps',cp)
# handle: drawn on the left, then mirrored to the passenger's side
n0=(CAPS[0][1]+CAPS[1][1]); n0[1]=0; n0/=np.linalg.norm(n0); a,b=CAPS[0][0],CAPS[1][0]; ax=(b-a)/np.linalg.norm(b-a); 
ya,yb=1560.,1805.; base=lambda y:a+(b-a)*((y-a[1])/(b[1]-a[1]))
from scipy.interpolate import PchipInterpolator as Pc
H=Pc([1560,1566,1583,1607,1640,1684,1728,1768,1791,1799,1805],[13,15,19,24.5,29,31,29,24.5,19,15,13]); WW=Pc([1560,1562,1566,1575,1590,1684,1778,1791,1799,1803,1805],[10,17,21,23.5,24.5,24.5,24.5,23.5,21,17,10]); TT=Pc([1560,1562,1566,1575,1590,1684,1778,1791,1799,1803,1805],[5,8,10,11.5,12,13,12,11.5,10,8,5])
DROP=Pc([1560,1600,1684,1768,1805],[0,1.5,DR,1.5,0]) if (DR:=-1.) else None
side=np.cross(ax,n0); side=side if side[2]<0 else -side
ys=np.r_[1560,1562,1566,1572,1580,np.linspace(1592,1773,13),1785,1793,1799,1803,1805]; S=[]
for y in ys:
    p=base(y)+n0*H(y)+side*DROP(y); d=(base(y+1)+n0*H(y+1 if y<yb else y)+side*DROP(min(y+1,yb)))-(base(y-1)+n0*H(max(y-1,ya))+side*DROP(max(y-1,ya))); d=ax if y in(ya,yb) else d/np.linalg.norm(d); S.append(Plane(origin=tuple(p),x_dir=tuple(side),z_dir=tuple(d))*RectangleRounded(float(WW(y)),float(TT(y)),float(TT(y))*.42))
h=Solid.make_loft([s.face().outer_wire() for s in S]); print('grip',h.is_valid,round(h.volume))
for p,n in CAPS: q=frame(p,n0)*Pos(0,0,-.6)*extrude(RectangleRounded(30,17,4),16); h=h+q
h=one(h); print('with feet',h.is_valid,round(h.volume))
for y in(1607.5,1767.5):      # joints between the hinged ends and the grip
    p=base(y)+n0*H(y)+side*DROP(y); h=one(h-Plane(origin=tuple(p),x_dir=tuple(side),z_dir=tuple(ax))*(extrude(RectangleRounded(40,30,3),.35,both=True)-extrude(RectangleRounded(float(WW(y))-1.6,float(TT(y))-1.6,4),1,both=True)))
print('joints',h.is_valid,round(h.volume)); h=h.mirror(Plane.YZ); put('roof_grab_handle',[one(h)])
