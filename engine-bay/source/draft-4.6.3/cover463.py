"""4.6.3: valve cover from vcov63 with its bolts, washers and rubber rings, the mounts of the coil plate, the coil set set down on them, wiring channel, ground strap, two labels. Local axes, writes work/p463"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','project/w/cad3','work']
import numpy as np,trimesh,manifold3d as M
from sdfkit import man,unman,decimate
from lo import lo,L
from headfin_mm import mm
from gask45 import rot
import vcov63 as V
O='work/p463/';DZ=413.-425.6
AX={}
for _n in('camshaft-exhaust','camshaft-intake'):
    _s=lo(_n).section(plane_origin=(-346.,0,0),plane_normal=(1,0,0));_e=min(_s.discrete,key=lambda e:np.ptp(e[:,1]));AX[_n]=(_e[:,1:].min(0)+_e[:,1:].max(0))/2;print(_n,AX[_n].round(2),len(_s.discrete))
from dec63 import good
def put(k,n,c1=17500,c2=40000,say=True):
    t=unman(k)
    for d,c in(('light',c2),('stl',c1)):
        q=t
        if len(t.faces)>c:
            q=decimate(t,c,.25);kk=man(q)
            if kk.status()!=M.Error.NoError or not q.is_watertight:
                for e in(.01,.02,.03,.05,.08,.12):
                    r=k.simplify(e)
                    if r.num_tri()<=c:break
                q=unman(r)
        q.export(O+d+'/'+n+'.stl')
        if say and d=='stl':print(n,len(t.faces),'->',len(q.faces),q.is_watertight,q.bounds.round(1).tolist(),round(q.volume/1e3,2),len(k.decompose()),flush=True)
up=(0,0,1);BOLTS=V.BI+V.BE+V.B5+[V.BF];ZS=V.ZF+1.6
ball=lambda p,r,n=16:M.Manifold.sphere(r,n).translate(tuple(map(float,p)))
def sweep(P,r,n=16):
    P=np.array(P,float);S=[ball(p,r,n) for p in P];k=M.Manifold()
    return M.Manifold.batch_boolean([M.Manifold.batch_hull([a,b]) for a,b in zip(S,S[1:])],M.OpType.Add)
def spline(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(s,P)(np.linspace(0,s[-1],n))
def box(a,b):a,b=np.array(a,float),np.array(b,float);return M.Manifold.cube(tuple(b-a)).translate(tuple(a))
def hexa(c,z0,z1,sw,rot_=0.):return M.Manifold.cylinder(z1-z0,sw/np.sqrt(3),sw/np.sqrt(3),6).rotate((0,0,rot_)).translate((c[0],c[1],z0))
if __name__=='__main__':
    cv=max(man(trimesh.load('work/p463/vcov_raw.stl')).decompose(),key=lambda x:x.volume())
    r_=V.ribs();keep=[];drop=0
    for q in (r_-cv).decompose():                                                   # what would stand inside the hollow cover stays away
        b=q.bounding_box();m=[(b[k]+b[k+3])/2 for k in range(3)];s_=q^box((m[0]-.3,m[1]-.3,0),(m[0]+.3,m[1]+.3,999));zt=s_.bounding_box()[5] if s_.volume()>0 else m[2]
        if (cv^box((m[0]-.1,m[1]-.1,zt+.5),(m[0]+.1,m[1]+.1,zt+140))).volume()>1e-4:drop+=1
        else:keep.append(q)
    print('ribs',r_.num_tri(),'pieces kept',len(keep),'left away inside',drop)
    K_=M.Manifold.batch_boolean(keep,M.OpType.Add);r_=r_^M.Manifold.batch_boolean([K_.translate(d) for d in((0,0,0),(.4,0,0),(-.4,0,0),(0,.4,0),(0,-.4,0),(0,0,.4),(0,0,-.4))],M.OpType.Add)      # with a bite into the wall, so that they join
    cv=cv+r_;cv=max(cv.decompose(),key=lambda x:x.volume())
    cap=mm(lo('oil-filler-cap'));print('cap in cover',round((cap^cv).volume()));cv=cv-cap
    from small63 import OUT
    k=OUT()['vent-pipe'];cv=cv-M.Manifold.batch_boolean([k.translate(tuple(.5*np.array(d))) for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)      # its first sleeve lies close to the corner
    k=mm(lo('lifting-eye-bolt')).translate((-5,.6,-1.));cv=cv-M.Manifold.batch_boolean([k.translate(tuple(.5*np.array(d))) for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,-1))],M.OpType.Add)
    H_=man(trimesh.load('work/h463_raw.stl'))^M.Manifold.cube((700,340,11.)).translate((-400,-170,340.2));cv=cv-M.Manifold.batch_boolean([H_.translate(tuple(.4*np.array(d))) for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0))],M.OpType.Add)
    for n in('camshaft-exhaust','camshaft-intake'):                                                                           # room for the turning camshafts, 1.5 mm
        t=lo(n);b=t.bounds;ce=(b[0]+b[1])[1:]/2
        ce=np.mean([e[:,1:].mean(0) for e in t.section(plane_origin=(b[0][0]+3,0,0),plane_normal=(1,0,0)).discrete],0) if n=='x' else ce
        r=np.hypot(t.vertices[:,1]-AX[n][0],t.vertices[:,2]-AX[n][1]);U=np.arange(b[0][0]-2,b[1][0]+2,2.)
        c=[M.Manifold.cylinder(2.02,x,x,96).rotate((0,90,0)).translate((u,AX[n][0],AX[n][1])) for u in U for w in[r[np.abs(t.vertices[:,0]-u-1)<2.5]] if len(w) for x in[w.max()+1.5]]
        k=M.Manifold.batch_boolean(c,M.OpType.Add);print(n,'takes from the cover',round((cv^k).volume(),1));cv=cv-k
    cv=max(cv.decompose(),key=lambda x:x.volume());t=unman(cv);t.export(O+'valve-cover-full.stl');[good(t,n).export(O+d+'/valve-cover.stl') for n,d in((19800,'stl'),(120000,'light'))]
    B=M.Manifold();W=M.Manifold();R=M.Manifold()
    for i,c in enumerate(BOLTS):
        a=(c[0],c[1],ZS)
        R=R+rot(a,up,[(0,4.3),(0,11.6),(1.9,11.9),(2.3,11.2),(2.3,4.3)],n=72)                                         # rubber ring
        W=W+rot(a,up,[(2.3,3.4),(2.3,12.1),(3.2,12.1),(4.2,10.9),(4.2,3.4)],n=72)                                         # dished washer
        h=(hexa(c,ZS+4.2+1.1,ZS+10.2,10.,17.*i)^rot(a,up,[(5.,0),(5.,6.2),(9.4,6.2),(10.2,5.1),(10.2,0)],n=48))+rot(a,up,[(4.2,0),(4.2,7.2),(5.2,7.2),(5.9,5.4),(5.9,0)],n=60)+rot(a,up,[(-31.,0),(-30.,3.),(4.3,3.),(4.3,0)],n=36);B=B+h
    put(B,'valve-cover-bolts');put(W,'valve-cover-washers');put(R,'valve-cover-bolt-seals')
    # rubber mounts with their studs, two nuts on the plate
    K=M.Manifold();S=M.Manifold()
    for c in V.MOUNT:
        a=(c[0],c[1],V.FLOOR+3.);K=K+rot(a,up,[(0,3.05),(0,10.3),(1.,10.8),(18.,10.8),(18.6,10.3),(18.6,3.05)],n=72);S=S+rot(a,up,[(18.6,0),(18.6,11.3),(20.,11.3),(20.,0)],n=72)+rot(a,up,[(-9.,0),(-9.,2.9),(36.5,2.9),(37.5,2.2),(37.5,0)],n=36)
    put(K,'coil-plate-mounts');put(S,'coil-plate-studs')
    lift=lambda n,s='stl':mm(lo(n,'project/w/d3/%s/'%s)).translate((0,0,DZ))
    for s,f in(('stl',17500),('light',40000)):
        k=lift('coil-plate',s);k=k+M.Manifold.cylinder(2.,9.,9.,60).translate((105.2,-.6,413.))
        for c in V.MOUNT:k=k-M.Manifold.cylinder(9.,3.3,3.3,48).translate((c[0],c[1],410.))
        k=max(k.decompose(),key=lambda x:x.volume());t=unman(k);t.export(O+s+'/coil-plate.stl')
        if s=='stl':print('plate',len(t.faces),t.is_watertight,len(k.decompose()),t.bounds.round(1).tolist())
        n=lo('coil-plate-nuts','project/w/d3/%s/'%s);N=M.Manifold()
        for b in n.split(only_watertight=False):
            c=b.bounds.mean(0);q=mm(b).translate((0,0,DZ))
            if abs(c[0]-105.2)<2:N=N+q.translate((V.MOUNT[0][0]-c[0],V.MOUNT[0][1]-c[1],0))+q.translate((V.MOUNT[1][0]-c[0],V.MOUNT[1][1]-c[1],0))
            else:N=N+q
        for c in V.MOUNT:N=N-M.Manifold.cylinder(40.,2.95,2.95,48).translate((c[0],c[1],400.))
        unman(N).export(O+s+'/coil-plate-nuts.stl')
        for n in('ignition-coils','coil-connectors','coil-latches','coil-looms'):
            t=lo(n,'project/w/d3/%s/'%s);t.apply_translation((0,0,DZ));t.export(O+s+'/%s.stl'%n)
    # wiring channel: the lid seen in the scan, standing on the cover's ledge under its three tabs
    ch=mm(lo('coil-loom-channel')).translate((0,8.1,DZ));b=ch.bounding_box();print('channel lid',np.round(b,1))
    ch=ch^box((-274.,-140,380),(197.,0,440));low=box((-273.,-100.6,V.FLOOR+.3),(196.,-86.4,402.));ch=ch+low
    for x in(143.5,-84.5,-260.8):ch=ch-box((x-5.9,-107,388),(x+5.9,-100.8,403.2))
    ch=ch-box((-270.,-98.9,V.FLOOR+2.),(193.,-88.1,401.))
    wall=cv^box((-280,-120,380),(200,-60,420));g=wall
    for d in((0,-.4,0),(0,.4,0),(0,0,.4)):g=g+wall.translate(d)
    ch=ch-g;ch=max(ch.decompose(),key=lambda x:x.volume());put(ch,'coil-loom-channel')
    # rubber boots end where the lowered coils begin
    for d_ in('stl','light'):
        k=mm(lo('spark-plug-boots','project/w/d3/%s/'%d_));v=k.volume();k=k-mm(trimesh.load(O+'stl/ignition-coils.stl'))-mm(trimesh.load(O+'light/ignition-coils.stl'));K_=M.Manifold.batch_boolean([x for x in k.decompose() if x.volume()>400],M.OpType.Add)
        from dec63 import closed;q=closed(K_);q=q if len(q.faces)<=19400 or d_=='light' else good(q,19400,1);q.export(O+d_+'/spark-plug-boots.stl');print('boots',d_,round(v),round(K_.volume()),len(K_.decompose()),len(q.faces),q.is_watertight)
    # ground strap from the plate to the head
    P=spline([(-284.8,-17.6,417.),(-284.2,-29,418.6),(-285.5,-40,414.),(-292,-43.5,405.),(-308,-38.5,401.),(-330,-31.,398.5),(-346,-17.,396.),(-355.,3.,393.6),(-357.,13.,392.3)]);st=sweep(P,2.6,14)
    for e,z in((( -284.8,-17.6),416.4),((-357.,14.),V.FLOOR+.1)):st=st+M.Manifold.cylinder(1.4,6.6,6.6,40).translate((e[0],e[1],z))-M.Manifold.cylinder(30.,3.3,3.3,40).translate((e[0],e[1],z-10))
    st=st-mm(trimesh.load(O+'stl/coil-plate-nuts.stl'))-mm(trimesh.load(O+'stl/coil-plate.stl'))-mm(trimesh.load(O+'stl/ignition-coils.stl'))-mm(trimesh.load(O+'stl/coil-connectors.stl'));st=max(st.decompose(),key=lambda x:x.volume());put(st,'coil-ground-strap')
    a=(-357.,14.,V.FLOOR+1.5);put(rot(a,up,[(0,0),(0,6.),(1.1,6.),(1.1,0)],n=48)+hexa(a,a[2]+1.,a[2]+5.,10.)+rot(a,up,[(-9.,0),(-9.,2.95),(.1,2.95),(.1,0)],n=36),'coil-ground-screw')
