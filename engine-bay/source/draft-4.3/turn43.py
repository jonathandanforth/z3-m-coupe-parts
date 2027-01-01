"""4.3: turn the engine from 4 to 2.27 degrees (BMW manual example 2 deg 16 min), files in d3 -> d4.
E = bolted to the engine, turned as one; F = hose, cable or mount between engine and body, sheared so that its engine end follows and its body end stays."""
import json,os,sys,fnmatch,numpy as np,trimesh,shutil
from scipy.spatial import cKDTree as KD
D3='/home/user/w/d3_42/';D4='/home/user/w/d3/';R=json.load(open('/home/user/w/s2/R42.json'))
A=np.radians(4-2.27);PV=np.array([0,75.,690.]);TR=np.array([0,-3.,-.7])
M=np.array([[1,0,0],[0,np.cos(A),-np.sin(A)],[0,np.sin(A),np.cos(A)]])
T=lambda p:(np.asarray(p)-PV)@M.T+PV+TR
like=lambda n,s:any(fnmatch.fnmatch(n,k) for k in s.split())
FLEX='''engine-mount upper-radiator-hose lower-radiator-hose lower-hose-clamps expansion-tank-return-hose expansion-tank-return-hose-clamps
 heater-hose-in heater-hose-return heater-hose-clamps ac-hose-condenser ac-line-hose intake-boot throttle-cable throttle-sensor-cable servo-hose servo-hose-tie'''
BODY='''secondary-air-pump* air-pump-* control-box-hose woven-hose woven-hose-clamp'''
ENG='''fuel-lines water-pump* thermostat* engine-fan upper-hose-clamp-engine heater-outlet heater-return-pipe heater-return-pipe-branch throttle-* traction-* intake-manifold manifold-nuts idle-valve* boot-clamp-rear engine-loom-sleeve engine-loom-conduit
 servo-hose-clamp crank-sensor* knock-sensor* camshaft-sensor* coolant-sensor oil-pressure-switch oil-temperature-sensor front-cover-cable intake-air-sensor intake-wire-clip loom-tab dipstick dipstick-tube'''
def kind(n):
    if n=='throttle-sensor-cable':return 'E'
    a=R[n]['area']
    if like(n,FLEX):return 'F'
    if like(n,BODY):return 'B'
    if a in('Engine','Engine, inside','Charging and belts') or like(n,ENG):return 'E'
    return 'B'
K={n:kind(n) for n in R}
AB={'intake-boot':((320,150,702),(340,30,703)),'upper-radiator-hose':((24,-270,623),(317,-355,657)),'throttle-sensor-cable':((413,133,770),(396,202,742)),'throttle-cable':((386,164,743),(448,177,636)),
 'servo-hose':((218,233,722),(296,426,664)),'fuel-lines':((-10,260,742),(-18,361,752)),'lower-radiator-hose':((-127,-230,555),(-295,-320,415)),'engine-mount':((258,24,330),(258,24,245)),
 'heater-hose-in':((-33,400,632),(167,467,657)),'heater-hose-return':((-17,372,586),(225,546,614)),'heater-hose-clamps':((-27,388,610),(180,490,640)),'ac-line-hose':((-275,-178,412),(-338,289,633)),
 'ac-hose-condenser':((-276,-205,418),(-300,-460,640)),'expansion-tank-return-hose':((-13,-146,586),(-294,-286,451))}
for a,b in(('servo-hose-tie','servo-hose'),('lower-hose-clamps','lower-radiator-hose'),('expansion-tank-return-hose-clamps','expansion-tank-return-hose')):AB[a]=AB[b]
def spin(c,d0):
    """turned with the engine, then its shaft (direction d0, along +Y in draft 4.2) set parallel to the crankshaft about point c"""
    d=np.array([0,np.cos(np.radians(2.27)),-np.sin(np.radians(2.27))]);d0=np.array(d0,float)/np.linalg.norm(d0);v=np.cross(d0,d);k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);Q=np.eye(3)+k+k@k/(1+d0@d);return Q
PUMP=np.array([-10.5,-249.6,520.5])+np.array([0,-.99756,.06976])*31.5                                   # water pump axis at the fan seat
# drawn level or in the scan's frame in 4.2, although they turn with the crankshaft: (old point, old direction, new point)
SP={'engine-fan':((-10.45,-281.3,518.5),(-.017,1,.014),T(PUMP+np.array([0,-.99756,.06976])*10)),**{n:((222,-243.2,499.6),(0,1,0),T((222,-243.2,499.6))) for n in R if n.startswith('alternator')}}
_b=trimesh.load(D3+'stl/tensioner-splash-disc.stl').bounds.mean(0);SP.update({n:(_b,(0,1,0),T(_b)) for n in('tensioner-splash-disc','tensioner-bolt-cap')})
def mat(n):
    """3x4 matrix of a part's move"""
    if n in SP:c,d,q=SP[n];Q=spin(c,d);return np.c_[Q,np.asarray(q)-Q@np.asarray(c,float)]
    if K[n]=='E':return np.c_[M,PV+TR-M@PV]
    a,b=np.array(AB[n],float);g=(a-b)/((a-b)@(a-b));d=T(a)-a;return np.c_[np.eye(3)+np.outer(d,g),-d*(g@b)]
def step(n,W):
    import cadquery as cq
    from OCP.gp import gp_Trsf,gp_GTrsf,gp_Mat,gp_XYZ,gp_Vec,gp_Ax1,gp_Pnt,gp_Dir
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_GTransform
    from OCP.Interface import Interface_Static as IS
    from OCP.STEPControl import STEPControl_Writer;STEPControl_Writer();IS.SetIVal_s('write.surfacecurve.mode',0)
    w=cq.importers.importStep(D3+f'step/{n}.step');sh=w.val() if w.size()==1 else cq.Compound.makeCompound(w.vals())
    if K[n]=='E':
        t=gp_Trsf();t.SetValues(*W.ravel());r=cq.Shape.cast(BRepBuilderAPI_Transform(sh.wrapped,t,True).Shape())
    else:
        t=gp_GTrsf(gp_Mat(*W[:,:3].ravel()),gp_XYZ(*W[:,3]));r=cq.Shape.cast(BRepBuilderAPI_GTransform(sh.wrapped,t,True).Shape())
    if not r.isValid():
        from OCP.ShapeFix import ShapeFix_Shape,ShapeFix_ShapeTolerance
        f=ShapeFix_Shape(r.wrapped);f.SetPrecision(1e-4);f.SetMaxTolerance(.05);f.Perform();r=cq.Shape.cast(f.Shape())
    cq.exporters.export(cq.Workplane(obj=r),D4+f'step/{n}.step');v=sh.Volume();return r.isValid(),abs(r.Volume()/v-1)
PIECES='heater-hose-clamps lower-hose-clamps expansion-tank-return-hose-clamps'.split()          # every clamp keeps its shape and follows the hose under it
def pieces(n):
    import cadquery as cq
    a,b=np.array(AB[n],float);d=T(a)-a;f=lambda c:float(np.clip((c-b)@(a-b)/((a-b)@(a-b)),0,1))
    for k in('stl','light'):
        q=[]
        for m in trimesh.load(D3+f'{k}/{n}.stl').split(only_watertight=False):q.append(m);m.apply_translation(d*f(m.bounds.mean(0)))
        trimesh.util.concatenate(q).export(D4+f'{k}/{n}.stl')
    o=[]
    for x in cq.importers.importStep(D3+f'step/{n}.step').solids().vals():c=x.BoundingBox().center;o.append(x.translate(cq.Vector(*(d*f(np.array(c.toTuple()))))))
    r=cq.Compound.makeCompound(o);cq.exporters.export(cq.Workplane(obj=r),D4+f'step/{n}.step');return n,r.isValid(),len(o),0
def hose():
    sys.path.insert(0,'/home/user/w/cad3');import p3_zr as z,cadquery as cq
    P=[(-276.6,-211,418.2),(-279,-211.8,428),(-300,-236,428),(-331,-250,400),(-334,-262,278),(-333,-330,261),(-330,-410,261),(-314,-446,330),(-314,-456.5,560),(-314,-456.5,640),(-274,-456.5,640)]
    P=[tuple(T(p)) if i<3 else p for i,p in enumerate(P)];n='ac-hose-condenser';w=z.big(z.fuse(z.tb(P,7.2,22),z.cyl((-273.6,-456.5,640),(-1,0,0),14,10),z.cyl(tuple(T((-276.4,-210.9,417.4))),tuple(M@np.array((-.276,.067,.959))),12,10.6)))
    cq.exporters.export(w,D4+f'step/{n}.step')
    for k,a,b in(('stl',.05,.25),('light',.4,.6)):cq.exporters.export(w,D4+f'{k}/{n}.stl',tolerance=a,angularTolerance=b);m=trimesh.load(D4+f'{k}/{n}.stl');print(n,k,len(m.faces),m.is_watertight)
    return n,w.val().isValid(),0,0
def do(n):
    try:
        if n in PIECES:return pieces(n)
        if n=='ac-hose-condenser':return hose()
        W=mat(n);dv=0
        for k in('stl','light'):
            m=trimesh.load(D3+f'{k}/{n}.stl');v=m.volume;m.apply_transform(np.r_[W,[[0,0,0,1]]]);m.export(D4+f'{k}/{n}.stl');dv=max(dv,abs(m.volume/v-1))
        ok,ds=step(n,W);return n,ok and ds<.05 and dv<.05,round(ds,3),round(dv,3)
    except Exception as e:return n,False,repr(e)[:200],0
if __name__=='__main__':
    from multiprocessing import Pool
    if not os.path.exists(D4):shutil.copytree(D3,D4)
    N=sys.argv[1:] or [n for n in K if K[n]!='B'];N.sort(key=lambda n:-os.path.getsize(D3+f'step/{n}.step'))
    with Pool(4) as p:
        r=list(p.imap_unordered(do,N,chunksize=1))
    print(len(r),'bad',[x for x in r if not x[1]]);json.dump(K,open('/home/user/w/s2/kind43.json','w'))
