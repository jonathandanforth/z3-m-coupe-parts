"""Steering column covers, upper and lower, drawn round the column, lock and stalks in the car model."""
from lib import *
import trimesh,numpy as np,glob
NB='project/w/nb3/steering-and-pedals__'
_t=np.radians(18.4); U=np.array((0,np.cos(_t),np.sin(_t))); W=np.array((0,-np.sin(_t),np.cos(_t))); DV=24. # the covers' joint lies this far below the column axis: their wheel-end opening is centred on the hub
O=np.array((320,1152,749.5))-U*34-W*DV
# local axes: x = car X from the column centre, u along the column toward the driver, v up
PL=cq.Location(cq.Plane(origin=tuple(O),xDir=(1,0,0),normal=tuple(W)))
def place(w): return cq.Workplane(cq.Compound.makeCompound([s.moved(PL) for s in w.solids().vals()]))
def loc_(p): d=np.asarray(p)-O; return np.array((d[0],d@U,d@W)) if d.ndim==1 else np.c_[d[:,0],d@U,d@W]
# u, half width, depth of the lower, height of the upper. Worked out 2026-12-29 from four photos with matched cameras (owner's photo, three part photos); u runs from the stalks
ST=[(-21,76,42,50),(25,74.5,55,61),(55,73.8,59,73),(98,73.3,64,84),(123,73,58,87),(139,57.5,43,90)]
from scipy.interpolate import PchipInterpolator as _P
_S=np.array(ST,float); _k=len(ST)-1; _f=[_P(_S[:_k,0],_S[:_k,c]) for c in(1,2,3)]
US=list(np.linspace(_S[0,0],_S[_k-1,0],33)); FINE=[(u,*(float(f(u)) for f in _f)) for u in US]+[tuple(ST[-1])]   # smooth to the crease, then the straight turned-in lip
def body(d,sg,ext=0):
    ws=[]
    for i,(u,a,b,h) in enumerate(FINE):
        if ext and i==len(FINE)-1: k=ext/(u-FINE[-2][0]); a,b,h=[v+(v-w)*k for v,w in zip((a,b,h),FINE[-2][1:])]
        if i==len(FINE)-1 and d: a-=d*.45; b-=d*.35; h-=0
        a-=d; b=(b if sg<0 else h)-d; n=2.9; uu=u+(-ext if i==0 else ext if i==len(FINE)-1 else 0)
        th=np.linspace(0,np.pi,33); P=[(float(a*np.sign(np.cos(t))*abs(np.cos(t))**(2/n)),float(sg*b*abs(np.sin(t))**(2/n))) for t in th]
        P[0]=(a,0); P[-1]=(-a,0); V3=[V(x,uu,z) for x,z in P]
        ws.append(cq.Wire.assembleEdges([cq.Edge.makeSpline(V3),cq.Edge.makeLine(V3[-1],V3[0])]))
    return cq.Workplane(cq.Solid.makeLoft(ws,True))
T=2.4
# neighbours the covers must clear
def axis_lock():
    m=trimesh.load(NB+'Ignition_lock_cylinder.stl'); I,v=np.linalg.eigh(m.moment_inertia); a=v[:,int(np.argmax([abs(I[k]-np.delete(I,k).mean()) for k in range(3)]))]
    a=a if a[1]>0 else -a; L=trimesh.load(NB+'Ignition_lock.stl'); c=m.vertices.mean(0); d=L.vertices-c; r=np.linalg.norm(d-np.outer(d@a,a),axis=1).max(); global LB; LB=(d@a).min()-9; return c,a,r
LC,LA,LR=axis_lock()
def lockcut(e):
    o=loc_(LC+LA*LB); ax=np.array((LA[0],LA@U,LA@W)); return cyl(tuple(o),tuple(ax),LR+e,170)
def stalk(n):
    m=trimesh.load(NB+n+'.stl'); return loc_(m.vertices)
def stalkcut(n,side): # where the stalk passes the flank
    p=stalk(n); q=p[(abs(p[:,0])>70)&(abs(p[:,0])<88)&(np.sign(p[:,0])==side)]; 
    if len(q)<3: q=p[np.argsort(abs(abs(p[:,0])-80))[:40]]
    return q.min(0),q.max(0)
STK=[('Turn_signal_and_high_beam_stalk',1),('Wiper_stalk',-1),('Cruise_control_stalk',-1)]
SRC='photos of the BMW part on bmwpartsdeal.com and parts diagram 00022560'
@part('trim_steering_column_cover_lower','Steering column cover, lower','Interior','one','#1b1c1e','ABS','detailed','trim_steering_column_cover_lower','32311093274: '+SRC+'; shape from four photos with matched cameras, about 4 mm','round the column, under the upper cover; lock and stalk openings cut from the parts in the car model','steering-column-cover-lower','','32311093274')
def lower():
    o,i=body(0,-1),body(T,-1,3); s=o.cut(i)
    e=lambda k:cq.Workplane(cq.Solid.makeSphere(1,V(0,0,0),V(0,0,1),-90,90,360)).val().transformGeometry(cq.Matrix([[38+k,0,0,-4],[0,32+k,0,86],[0,0,21+k,-61]]))
    d=cq.Workplane(e(0)); s=s.cut(d).union(cq.Workplane(e(T)).cut(d).intersect(o))      # finger hollow
    sl=lambda k:box(-19-k,4+k,-40 if k==0 else -21,52+k,-90,-20)                           # slot for the column adjuster, folded edge
    s=s.union(sl(2).intersect(o).cut(o.translate((0,0,9))).cut(box(-99,99,-60,0,-99,9).cut(box(-99,99,-20,0,-99,9)))).cut(sl(0))
    pk=box(-45.5,-24,-17,3,-90,-29)
    s=s.union(box(-47.6,-21.9,-19.1,5.1,-90,-26.8).intersect(o)).cut(pk).cut(box(-40,-30,-12,-2,-60,-15))
    # opening for the ignition lock and the cruise stalk, from the photo
    q=[(50.5,3),(51.5,-16),(56,-25),(61,-30),(47,-41),(60,-52),(80,-39),(84,-26),(107,-19),(107,3)]
    s=s.cut(yz(q,-120,-40))
    wall=body(.3,-1)
    def fin(x,u,w,t,z0,z1,barb):
        g=1 if x>0 else -1; q=box(min(x,x-g*t),max(x,x-g*t),u-w/2,u+w/2,z0,z1).union(box(*sorted((x-g*t,g*99)),u-w/2,u+w/2,z0,-2).intersect(wall))
        if barb: q=q.union(cq.Workplane('XZ',origin=(x-g*t/2,u+w/2,0)).polyline([(-1.7,z1-.01),(-2.9,z1),(-1.2,z1+7),(1.2,z1+7),(2.9,z1),(1.7,z1-.01)]).close().extrude(w))
        return q
    for p in((68,3,7,3.4,-24,13,1),(-68,3,7,3.4,-24,13,1),(68.5,70,7,3.4,-28,13,1),(-69,22,4,1.6,-22,8,0),(69,22,4,1.6,-22,8,0)): s=s.union(fin(*p))
    return cq.Workplane(max(s.solids().vals(),key=lambda q:q.Volume()))
@part('trim_steering_column_cover_upper','Steering column cover, upper','Interior','one','#1b1c1e','ABS','detailed','column_cover_upper','32311091698: the owner\'s photo of the loose piece (camera matched, about 4 mm) and '+SRC,'round the column, over the lower cover','steering-column-cover-upper','','32311091698')
def upper():
    o,i=body(0,1),body(T,1,3)
    def sc(e): # the hollow under the gauges: floor rising to the rear, wall curved round in plan
        E=cq.Workplane('XY',origin=(0,25,0)).ellipse(84+e,76+e).extrude(140).union(box(-99,99,-60,25,0,140))
        c=E.intersect(yz([(-60,35-e),(25,35-e),(60,42-e),(140,49-e),(140,140),(-60,140)],-130,130))
        for r in(9,6,3):
            try: return c.edges(cq.selectors.BoxSelector((-120,70,30),(120,110,56))).fillet(r+e)
            except Exception as x: print('fillet',r,str(x)[:40])
        return c
    s=o.cut(sc(0)).cut(i.cut(sc(T)))
    s=s.cut(yz([(-60,-9),(-13-9*38/35,-9),(25+20*38/35,55),(-60,55)],-130,130))              # flanks run forward and down from the front edge
    s=s.cut(box(11,45,72,86,40,60))                                                           # slot at the foot of the hollow
    for sd in(1,-1): s=s.cut(box(*sorted((sd*55,sd*99)),85,107,-9,18.5))                      # stalk notches, measured
    return cq.Workplane(max(s.solids().vals(),key=lambda q:q.Volume()))
if __name__=='__main__':
    import sys; print('lock',loc_(LC).round(1),LA.round(2),round(LR,1)); [print(n,*[v.round(0) for v in stalkcut(n,s)]) for n,s in STK]
    # 2026-12-30: the interior thread moved the wheel and column (four matched photos) and turned them 5 degrees; the covers go along
    from scipy.spatial.transform import Rotation as _Ro
    _v=_Ro.from_matrix([[0.99814,0.05756,0.01986],[-0.0577,0.99831,0.00674],[-0.01943,-0.00788,0.99978]]).as_rotvec(); _an=float(np.linalg.norm(_v)); _ax=tuple(float(q) for q in _v/_an)
    MV=lambda s:s.rotate(V(0,0,0),V(*_ax),float(np.degrees(_an))).translate(V(-63.73212,-1.52135,-13.94209))
    go=lambda w:cq.Workplane(cq.Compound.makeCompound([MV(s) for s in place(w).solids().vals()]))
    for r in R: r['_f']=r['fn']; r['fn']=(lambda f:lambda:go(f()))(r['_f'])
    save(sys.argv[1:])
