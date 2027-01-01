"""Steering column covers, upper and lower, as in the black 1999 US M Coupe. Draft 4.8, 2026-12-30.
The owner's loose pair is another version (seam near the column axis, small stalk holes): column_loose.py.
Drawn in the column's own frame of interior draft 12 (origin C0 on the wheel's axis, AX to the wheel). Seam, slot, lock hole, lower edge and wheel end
are read from a photo of the black 1999 M Coupe taken from the passenger seat (camera b01y of the interior thread, col2/ph.py);
the upper cover's outline and length from the owner's photo of the loose pair. The shop photo of the lower cover shows a deeper version that does not match that car."""
from lib import *
import trimesh,numpy as np
from scipy.interpolate import PchipInterpolator as _P
C0=np.array((326.7,1023.2,683.5)); AX=np.array((.0818,.9445,.3181)); AX/=np.linalg.norm(AX)
XL=np.array((1.,0,0)); XL-=AX*(XL@AX); XL/=np.linalg.norm(XL); YU=np.cross(XL,AX); SEAM=44.   # the joint lies 44 below the axis
O=C0-SEAM*YU          # local axes: x to the car's left, z along the column to the driver (called u), v up from the seam
PL=cq.Location(cq.Plane(origin=tuple(O),xDir=tuple(XL),normal=tuple(YU)))
def place(w): return cq.Workplane(cq.Compound.makeCompound([s.moved(PL) for s in w.solids().vals()]))
def loc_(p): d=np.atleast_2d(p)-O; return np.c_[d@XL,d@AX,d@YU]
F=lambda u:183+(u-123)*1.07                        # old length coordinate -> column coordinate
# u, half width, depth of the lower, height of the upper
ST=[(29,74.5,37,66),(78,74.5,36.5,92),(110,74.5,36,103),(156,75,35.5,113),(183,75,35,116),(200,60,27,118)]
_S=np.array(ST,float); _k=len(ST)-1; _f=[_P(_S[:_k,0],_S[:_k,c]) for c in(1,2,3)]
FINE=[(u,*(float(f(u)) for f in _f)) for u in np.linspace(_S[0,0],_S[_k-1,0],33)]+[tuple(ST[-1])]
def body(d,sg,ext=0):
    ws=[]
    for i,(u,a,b,h) in enumerate(FINE):
        if ext and i==len(FINE)-1: k=ext/(u-FINE[-2][0]); a,b,h=[v+(v-w)*k for v,w in zip((a,b,h),FINE[-2][1:])]
        if i==len(FINE)-1 and d: a-=d*.45; b-=d*.35
        a-=d; b=(b if sg<0 else h)-d; n=2.9 if sg<0 else float(np.interp(u,[120,183],[3.6,3.])); uu=u+(-ext if i==0 else ext if i==len(FINE)-1 else 0)
        th=np.linspace(0,np.pi,33); P=[(float(a*np.sign(np.cos(t))*abs(np.cos(t))**(2/n)),float(sg*b*abs(np.sin(t))**(2/n))) for t in th]
        P[0]=(a,0); P[-1]=(-a,0); V3=[V(x,uu,z) for x,z in P]
        ws.append(cq.Wire.assembleEdges([cq.Edge.makeSpline(V3),cq.Edge.makeLine(V3[-1],V3[0])]))
    return cq.Workplane(cq.Solid.makeLoft(ws,True))
T=2.4
# the lock: its ring sits in a round hole of both covers
def lockhole():
    m=trimesh.load('interior/stl/ignition_lock_cylinder.stl'); I_,v=np.linalg.eigh(m.moment_inertia); k=int(np.argmax([abs(I_[k]-np.delete(I_,k).mean())/I_[k] for k in range(3)])); a=v[:,k]; a=a if a@AX>0 else -a
    r=trimesh.load('interior/stl/ignition_lock.stl'); return loc_(m.bounds.mean(0))[0],np.array((a@XL,a@AX,a@YU)),r
LC,LA,LRING=lockhole()
HOLE=(101.5,-1.5,27.2)      # u, v, radius seen square on from the side
def lockcut(): return cyl((-40,HOLE[0],HOLE[1]),(-1,0,0),HOLE[2],70)
# slots for the faces of the stalk switches, outlines (u, v) read on the photo
def slot(sg,pts,x0=50,x1=99): return cq.Workplane('YZ',origin=(sg*x0,0,0)).polyline(pts).close().extrude(sg*(x1-x0))
y=lambda q:q+SEAM
SW_=[(139.8,y(27.6)),(183.6,y(27.6)),(183.6,y(-9)),(160.6,y(-8.1)),(158.7,y(-21.6)),(139.8,y(-21.6))]    # turn signal and wiper
CR_=[(139.8,y(-21)),(159,y(-21)),(159,y(-65.7)),(139.8,y(-65.7))]                                         # cruise control, right side only
def cruise(): return slot(-1,CR_).edges('|X and <Z').fillet(6)
SRC='photo of a black 1999 M Coupe from the passenger seat (camera matched), the owner\'s photo of the loose pair, shop photos and parts diagram 00022560'
@part('trim_steering_column_cover_lower','Steering column cover, lower','Interior','one','#1b1c1e','ABS','detailed','trim_steering_column_cover_lower','32311093274: '+SRC+'; right side about 3 mm, the rest about 6 mm','round the column, under the upper cover','steering-column-cover-lower','','32311093274')
def lower():
    o,i=body(0,-1),body(T,-1,3); s=o.cut(i)
    e=lambda k:cq.Workplane(cq.Solid.makeSphere(1,V(0,0,0),V(0,0,1),-90,90,360)).val().transformGeometry(cq.Matrix([[36+k,0,0,4],[0,32+k,0,146],[0,0,15+k,-37]]))
    d=cq.Workplane(e(0)); s=s.cut(d).union(cq.Workplane(e(T)).cut(d).intersect(o))      # finger hollow
    sl=lambda k:box(-19-k,4+k,5 if k==0 else 29,107+k,-60,-14)                            # slot for the column adjuster, folded edge
    s=s.union(sl(2).intersect(o).cut(o.translate((0,0,9)))).cut(sl(0))
    pk=box(-45.5,-24,33,54.5,-60,-24)
    s=s.union(box(-47.6,-21.9,31,56.6,-60,-21.8).intersect(o)).cut(pk).cut(box(-40,-30,38,49,-40,-15))
    s=s.cut(lockcut()).cut(cruise())
    wall=body(.3,-1)
    def fin(x,u,w,t,z0,z1,barb):
        g=1 if x>0 else -1; q=box(min(x,x-g*t),max(x,x-g*t),u-w/2,u+w/2,z0,z1).union(box(*sorted((x-g*t,g*99)),u-w/2,u+w/2,z0,-2).intersect(wall))
        if barb: q=q.union(cq.Workplane('XZ',origin=(x-g*t/2,u+w/2,0)).polyline([(-1.7,z1-.01),(-2.9,z1),(-1.2,z1+7),(1.2,z1+7),(2.9,z1),(1.7,z1-.01)]).close().extrude(w))
        return q
    for p in((68,55,7,3.4,-15,13,1),(-68,55,7,3.4,-15,13,1),(68.5,126,7,3.4,-16,13,1),(-69,67,3.4,1.6,-14,8,0),(69,75,4,1.6,-14,8,0)): s=s.union(fin(*p))
    return cq.Workplane(max(s.solids().vals(),key=lambda q:q.Volume()))
@part('trim_steering_column_cover_upper','Steering column cover, upper','Interior','one','#1b1c1e','ABS','detailed','column_cover_upper','32311091698: '+SRC+'; right side about 3 mm, the rest about 6 mm; left switch slot mirrored from the right','round the column, over the lower cover','steering-column-cover-upper','','32311091698')
def upper():
    o,i=body(0,1),body(T,1,3)
    def sc(e):
        th=np.linspace(0,np.pi,25); Q=[((70.5+e)*np.sign(np.cos(t))*abs(np.cos(t))**(2/2.6),105+(60+e)*np.sin(t)**(2/2.6)) for t in th]; Q[0]=(70.5+e,105); Q[-1]=(-70.5-e,105)
        E=cq.Workplane('XY').moveTo(99,-10).lineTo(99,97).lineTo(*map(float,Q[0])).spline([tuple(map(float,p)) for p in Q[1:]],includeCurrent=True).lineTo(-99,97).lineTo(-99,-10).close().extrude(160)
        c=E.intersect(yz([(-10,70.5-e),(98,70.5-e),(201,84.6-e),(201,150),(-10,150)],-130,130))
        for r in(9,6,3):
            try: return c.edges(cq.selectors.BoxSelector((-120,115,60),(120,175,92))).fillet(r+e)
            except Exception as x: print('fillet',r,str(x)[:40])
        return c
    s=o.cut(sc(0)).cut(i.cut(sc(T)))
    s=s.cut(yz([(-10,-9),(24.6,-9),(24.6+144/.983,135),(-10,135)],-130,130))                                 # flanks run forward and down from the front edge
    s=s.cut(box(11,45,138,152,70,86))                                                     # slot at the foot of the hollow
    s=s.cut(lockcut()).cut(slot(1,SW_)).cut(slot(-1,SW_)).cut(cruise())
    return cq.Workplane(max(s.solids().vals(),key=lambda q:q.Volume()))
# Draft 4.8: front left corner set back behind the dashboard's opening and its spring nut (driver_cover 7.1), car axes, about 1.5 mm clear
DASH=cq.Workplane('YZ',origin=(376,0,0)).polyline([(1070,700.4),(1103.7,700.4),(1103.7,716.5),(1131.2,757),(1131.2,775),(1070,775)]).close().extrude(50)
def trimmed(f):
    def g():
        q=f().cut(cq.Workplane(DASH.val().moved(PL.inverse))); return cq.Workplane(max(q.solids().vals(),key=lambda k:k.Volume()))
    return g
if __name__=='__main__':
    import sys; print('lock',LC.round(1),LA.round(2),'ring',loc_(LRING.vertices).min(0).round(1),loc_(LRING.vertices).max(0).round(1))
    go=lambda w:cq.Workplane(cq.Compound.makeCompound([s for s in place(w).solids().vals()]))
    for r in R: r['fn']=trimmed(r['fn']) if 'upper' in r['name'] else r['fn']
    for r in R: r['_f']=r['fn']; r['fn']=(lambda f:lambda:go(f()))(r['_f'])
    save(sys.argv[1:])
