"""Steering column covers, upper and lower, drawn round the column, lock and stalks in the car model."""
from lib import *
import trimesh,numpy as np,glob
NB='/home/user/w/nb3/steering-and-pedals__'
_t=np.radians(18.4); U=np.array((0,np.cos(_t),np.sin(_t))); W=np.array((0,-np.sin(_t),np.cos(_t))); O=np.array((320,1152,749.5))-U*34
# local axes: x = car X from the column centre, u along the column toward the driver, v up
PL=cq.Location(cq.Plane(origin=tuple(O),xDir=(1,0,0),normal=tuple(W)))
def place(w): return cq.Workplane(cq.Compound.makeCompound([s.moved(PL) for s in w.solids().vals()]))
def loc_(p): d=np.asarray(p)-O; return np.array((d[0],d@U,d@W)) if d.ndim==1 else np.c_[d[:,0],d@U,d@W]
ST=[(0,72,56,44),(45,74.5,59,47),(95,79,62,50),(124,81,63,51.5),(131,78.5,60.5,49)] # u, half width, depth of the lower, height of the upper
def body(d,sg,ext=0): # half shell volume, inset by d
    ws=[]
    for i,(u,a,b,h) in enumerate(ST):
        a-=d; b=(b if sg<0 else h)-d; n=2.7; uu=u+(-ext if i==0 else ext if i==len(ST)-1 else 0)
        th=np.linspace(0,np.pi,25); P=[(float(a*np.sign(np.cos(t))*abs(np.cos(t))**(2/n)),float(sg*b*abs(np.sin(t))**(2/n))) for t in th]
        P[0]=(a,0); P[-1]=(-a,0)
        V3=[V(x,uu,z) for x,z in P]
        ws.append(cq.Wire.assembleEdges([cq.Edge.makeSpline(V3),cq.Edge.makeLine(V3[-1],V3[0])]))
    return cq.Workplane(cq.Solid.makeLoft(ws,False))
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
@part('trim_steering_column_cover_lower','Steering column cover, lower','Interior','one','#1b1c1e','ABS','detailed','trim_steering_column_cover_lower','32311093274: '+SRC+'; width from the upper cover, depth about 1 cm','round the column, under the upper cover; lock and stalk openings cut from the parts in the car model','steering-column-cover-lower','','32311093274')
def lower():
    o,i=body(0,-1),body(T,-1,3); s=o.cut(i)
    # smooth hollow in the belly by the wheel end
    e=lambda k:cq.Workplane(cq.Solid.makeSphere(1,V(0,0,0),V(0,0,1),-90,90,360)).val().transformGeometry(cq.Matrix([[35+k,0,0,-2],[0,27+k,0,92],[0,0,17+k,-66]]))
    d=cq.Workplane(e(0)); s=s.cut(d).union(cq.Workplane(e(T)).cut(d).intersect(o))
    # slot for the column's adjuster, with a folded edge
    sl=lambda k:box(-1-11-k,-1+11+k,-9 if k==0 else -2,70.3+k,-90,-20)
    s=s.union(sl(2).intersect(o).cut(o.translate((0,0,11))).cut(box(-99,99,-9,0,-99,9))).cut(sl(0))
    # clip pocket beside the slot
    pk=box(-44,-19,4,28,-90,-41); s=s.union(box(-46.2,-16.8,1.8,30.2,-90,-38.8).intersect(o)).cut(pk).cut(box(-36,-27,12,21,-60,-30))
    # ignition lock opening, open to the parting edge
    c=loc_(LC); s=s.cut(lockcut(1.6).intersect(box(-140,-49,-50,200,-120,60)))
    ax=np.array((LA[0],LA@U,LA@W)); k=(-80-c[0])/ax[0]; yu=c[1]+ax[1]*k*.6
    s=s.cut(box(-95,-55,c[1]-6,c[1]+LR*1.25,c[2],9))
    for n,sd in STK:
        a,b=stalkcut(n,sd)
        if a[2]<3: s=s.cut(box(*sorted((sd*55,sd*99)),a[1]-3.5,b[1]+3.5,min(a[2]-3.5,-3),9))
    # upright pins with a barb, and thin guide blades
    wall=body(.3,-1)
    def fin(x,u,w,t,z0,z1,barb): # stands on the inside of the flank and reaches past the parting edge
        g=1 if x>0 else -1; q=box(min(x,x-g*t),max(x,x-g*t),u-w/2,u+w/2,z0,z1).union(box(*sorted((x-g*t,g*99)),u-w/2,u+w/2,z0,-2).intersect(wall))
        if barb: q=q.union(cq.Workplane('XZ',origin=(x-g*t/2,u+w/2,0)).polyline([(-1.7,z1-.01),(-2.9,z1),(-1.2,z1+7),(1.2,z1+7),(2.9,z1),(1.7,z1-.01)]).close().extrude(w))
        return q
    for p in((67,16,7,3.4,-30,13,1),(-67,8,7,3.4,-24,13,1),(70,64,7,3.4,-30,13,1),(68.5,38,4,1.6,-24,8,0)): s=s.union(fin(*p))
    return cq.Workplane(max(s.solids().vals(),key=lambda q:q.Volume()))
@part('trim_steering_column_cover_upper','Steering column cover, upper','Interior','one','#1b1c1e','ABS','detailed','column_cover_upper','32311091698: the owner\'s photo of the loose piece (scaled from the floor tiles, about 4%) and '+SRC,'round the column, over the lower cover','steering-column-cover-upper','','32311091698')
def upper():
    o,i=body(0,1),body(T,1,3)
    sc=lambda e:cq.Workplane('YZ',origin=(-120,0,0)).moveTo(-9,90).lineTo(-9,28.5-e).lineTo(58,31-e).threePointArc((93+e*.4,37.5-e*.9),(117+e,56)).lineTo(117+e,90).close().extrude(240)
    s=o.cut(sc(0)).cut(i.cut(sc(T)))
    s=s.cut(box(9,33,84,93,20,60))                                     # slot at the foot of the hollow
    s=s.union(box(7,35,82.4,95,18,40).cut(box(9,33,84,93,10,60)).intersect(o.cut(sc(0))))
    s=s.cut(lockcut(1.6).intersect(box(-140,-30,-50,200,-60,99)))
    for n,sd in STK:
        a,b=stalkcut(n,sd)
        if b[2]>-3: s=s.cut(box(*sorted((sd*50,sd*99)),a[1]-3.5,b[1]+3.5,-9,max(b[2]+3.5,3)))
    for x in(-52,-41,-30,30,43): s=s.union(box(x-.9,x+.9,.5,34,12,30).intersect(o.cut(sc(.5))))  # ribs under the front edge, seen in the photo
    return s
if __name__=='__main__':
    import sys; print('lock',loc_(LC).round(1),LA.round(2),round(LR,1)); [print(n,*[v.round(0) for v in stalkcut(n,s)]) for n,s in STK]
    for r in R: r['_f']=r['fn']; r['fn']=(lambda f:lambda:place(f()))(r['_f'])
    save(sys.argv[1:])
