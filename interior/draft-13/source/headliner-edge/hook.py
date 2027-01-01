"""Coat hook on the headliner side edge, draft 13.11: outline, pocket and knob read from photo 0442 (camera solved on the roof edges), confirmed in 0484."""
import sys; sys.path[:0]=['work/w/build','work/w/b1311']
import numpy as np, trimesh, math
from build123d import *; from surfmesh import fmesh
c=Vector(498.1,2218.8,1168.8); n=Vector(-.66,-.079,-.747).normalized(); u=Vector(-.075,.996,-.038); _W=trimesh.load('new/headliner_side_edge_t.stl'); _o=np.array([[c.X,c.Y+10,c.Z]])+30*np.array([[n.X,n.Y,n.Z]]); _p,_i,_t=_W.ray.intersects_location(_o,[[-n.X,-n.Y,-n.Z]],multiple_hits=False); n=Vector(*map(float,_W.face_normals[_t[0]])); c=Vector(*map(float,_p[0])); u=(u-n*u.dot(n)).normalized(); print('hook at',c,n)      # halfway between photos 0442 and 0484, flat on the trim
P=Plane(origin=c,x_dir=u,z_dir=n).location      # x rearward, z into the cabin
def one(s): return max(s.solids(),key=lambda q:q.volume)
def arcs(pts,rad):   # closed outline of straight lines with rounded corners
    f=make_face(Polyline(*pts,close=True)); vs=f.vertices()
    for p,r in zip(pts,rad):
        v=min(f.vertices(),key=lambda q:math.hypot(q.X-p[0],q.Y-p[1])); f=fillet(v,r)
    return f
# y of the local frame: which way is it? down the slope or up
yd=n.cross(u); sy=1 if yd.Z<0 else -1        # local +y*sy runs down toward the window
q=lambda L:[(a,b*sy) for a,b in L]
OUT=arcs(q([(-52,-14),(-27,-26.5),(33,-26.5),(37,28.5),(-27,28.5),(-52,16)]),(11,14,9,11,14,11)); PK=arcs(q([(-15,-15.5),(24.5,-16),(28,21.5),(-20,21.5),(-20.5,2)]),(7,5,6,6,5)); CUP=Pos(-38.5,1.*sy,0)
T0,T1=-4.,2.4
pl=Pos(0,0,T0)*extrude(OUT,T1-T0); top=pl.faces().sort_by(Axis.Z)[-1]; pl=fillet(top.edges(),1.8)
def inset(f,d): return offset(f,d,kind=Kind.ARC)
bk=Pos(0,0,-13)*extrude(inset(PK,2.),12)+CUP*Pos(0,0,-12)*Cylinder(13.2,11,align=(Align.CENTER,Align.CENTER,Align.MIN))          # pocket and cup behind the plate
b=one(pl+bk); b-=Pos(0,0,-11)*extrude(PK,20); b-=CUP*Pos(0,0,-10)*Cylinder(11.2,20,align=(Align.CENTER,Align.CENTER,Align.MIN)); b=one(b)
ed=[e for e in b.edges() if abs((e@.5).Z-T1)<.02]; 
for r in(.8,.6,.5,.4):
    try: b=one(fillet(ed,r)); print('inner edges rounded',r); break
    except Exception as e: pass
kn=CUP*(Pos(0,0,-10.5)*Cylinder(4.5,9,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(0,0,-3)*Cylinder(8.2,7,align=(Align.CENTER,Align.CENTER,Align.MIN))); kn=one(kn); kn=one(fillet(kn.faces().sort_by(Axis.Z)[-1].edges(),3.)); kn=one(fillet([e for e in kn.edges() if abs((e@.5).Z+3)<.02 and e.length>40],1.5))
b=one(b+kn); s=P*b; s=s.solids()[0]; hole=P*(Pos(0,0,-20)*extrude(inset(PK,2.6),60)+CUP*Pos(0,0,-20)*Cylinder(13.8,60,align=(Align.CENTER,Align.CENTER,Align.MIN)))
if __name__=='__main__':
    print('hook',s.is_valid,round(s.volume),s.bounding_box()); e=import_step('sidedge0.step').solids()[0]; pr=P*(Pos(0,0,-4.2)*extrude(inset(OUT,.15),40)); k=one(e-hole); print('hole',k.is_valid,round(e.volume),round(k.volume)); k=one(k-s); cc=import_step('new/roof_handle_caps.step').solids(); k=one(one(k-cc[0])-cc[1]); print('less the plate',k.is_valid,round(k.volume))
    for nm,z in(('coat_hook',s),('headliner_side_edge',k)):
        export_step(z,'t_.step'); import os; os.system(f'python work/w/build/sharestep.py t_.step new/{nm}.step'); z=import_step(f'new/{nm}.step').solids()[0]
        for a,b_ in((.04,.17),(.05,.2),(.06,.25),(.03,.15)):
            m=fmesh(z,a,b_); w=m.copy(); w.merge_vertices(digits_vertex=5)
            if w.is_watertight: break
        m.export(f'new/{nm}.stl'); print(nm,z.is_valid,w.is_watertight,len(m.faces),round(w.volume),w.bounds.round(1).tolist())
