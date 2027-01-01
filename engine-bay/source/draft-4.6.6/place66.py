"""arms, bolts, mounts, nuts and heat shield of 4.6.6 into the bay (bay heights = master + 10); writes out66/*.stl (and real STEP files)"""
import sys,os
LIGHT=len(sys.argv)>1
import numpy as np,trimesh,cadquery as cq,manifold3d as M
from armR import *
import mapL,mapR
O='project/w/s6/out66l/' if LIGHT else 'project/w/s6/out66/';OS='work/n466/step/';[os.makedirs(k,exist_ok=True) for k in(O,OS)]
RES={}
def sv(n,t):
    t.merge_vertices();print(n,t.is_watertight,len(t.faces),t.body_count,t.bounds.round(1).tolist());t.export(O+n+'.stl')
def car(v,off): 
    return CARV(uqh(np.atleast_2d(v))+off)
def arm(s,off):
    t=even(trimesh.load(f'work/a7{s}_raw.stl'),36000) if LIGHT else trimesh.load(f'work/a7{s}.stl')
    if LIGHT and s=='L' and os.path.exists('work/a7L_let.stl'):
        t=unman(sorted((man(t)+man(trimesh.load('work/a7L_let.stl'))).decompose(),key=lambda q:-q.volume())[0])
    t=trimesh.Trimesh(car(t.vertices,off),t.faces,process=False)
    if t.volume<0:t.invert()
    return t
sv('engine-mount-arm-left',arm('L',mapL.OFFL));sv('engine-mount-arm-right',arm('R',mapR.OFFN))
TOL=((.03,.16) if LIGHT else (.05,.28))
def pl(p,d,x=None,spin=0.):
    d=np.array(d,float)/np.linalg.norm(d)
    if x is None: x=np.cross([0,0,1.],d) if abs(d[2])<.9 else np.array([1.,0,0])
    x=np.array(x,float);x-=d*(x@d);x/=np.linalg.norm(x);y=np.cross(d,x);c,s=np.cos(spin),np.sin(spin);X=c*x+s*y
    return cq.Location(cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,X)),normal=tuple(map(float,d))))
def put(n,L_,tol=TOL):
    sv(n,unman(M.Manifold.batch_boolean([tm(q,*tol) for q in L_],M.OpType.Add)))
    if not LIGHT:
        q=L_[0] if len(L_)==1 else cq.Compound.makeCompound(L_);q.exportStep(OS+n+'.step');r=cq.importers.importStep(OS+n+'.step').val();print('   STEP',r.isValid(),round(r.Volume()),round(trimesh.load(O+n+'.stl').volume))
# ---- eight M8 x 26 bolts
w=cq.Workplane('XY').circle(8.5).circle(4.3).extrude(1.6).edges('>Z').chamfer(.25)
hd=cq.Workplane('XY').workplane(offset=1.6).polygon(6,13/np.cos(np.pi/6)).extrude(5.3).intersect(cq.Workplane('XY').workplane(offset=1.6).circle(7.45).workplane(offset=5.3).circle(6.35).loft(combine=True).union(cq.Workplane('XY').workplane(offset=1.6).circle(7.45).extrude(4.3)))
BOLT=w.union(hd).union(cq.Workplane('XY').workplane(offset=1.6).circle(3.9).extrude(-26).faces('<Z').chamfer(.8)).val()
C=lambda q:CARV(np.atleast_2d(np.array(q,float)))[0];qd=C([0,1,0])-C([0,0,0]);rng=np.random.default_rng(4);B=[]
for (u,h),l in zip(mapL.B1[:4],(13.5,9.4,9.4,10.2)): B.append(BOLT.moved(pl(C(np.array([u,l,h])+mapL.OFFL),qd,None,rng.uniform(0,1))))
for u in(0,mapR.W):
    for h in(0,mapR.H): B.append(BOLT.moved(pl(C(np.array([u,-13.,h])+mapR.OFFN),-qd,None,rng.uniform(0,1))))
put('engine-mount-arm-bolts',B)
# ---- rubber mount, sizes from two shop photos of 11812283798, scale from its M10 threads
# and brought to the spacing of the two holes in the crossmember (33.2 mm), 3 percent smaller
SC=.97;H=72.;ECC=8.35;PIN=33.3
def mount():
    p=[(0,0),(37.4,0),(39.4,.8),(40.3,2.6),(40.4,6.4),(41.6,7.2),(43.2,6.2),(45.6,5.7),(48.4,6.3),(51,8.2),(52.5,11),(53.3,14.4),(53.4,18.1),(53,21.6),(52.2,24.7),(50,27),(48.4,28.6),(47.9,31),(47.7,47.6),(47.2,49.4),(45.8,50.9),(42.6,53.2),(40.2,55.2),(38.9,57),(38.1,59.4),(37.6,62.3),(36.9,63.9),(35.5,64.9),(33.6,65.9),(31.2,68),(28.4,71.2),(26.6,73.1),(25.4,73.9),(24.8,H),(0,H)]
    p=[(u*SC,v if v==H else v*SC) for u,v in p]
    b=cq.Workplane('XZ').polyline(p).close().revolve(360,(0,0,0),(0,1,0))
    for a in(0.,117.):       # two blind holes in the upper plate
        x,y=15.2*np.cos(np.radians(a)),15.2*np.sin(np.radians(a));b=b.cut(cq.Workplane('XY').workplane(offset=H-5).center(x,y).circle(3.4).extrude(9))
    b=b.cut(cq.Workplane('XY').workplane(offset=H-2.2).circle(6.6).extrude(5))
    for s in(-1,1):          # two pressed grooves across the lower plate
        b=b.cut(cq.Workplane('XY').workplane(offset=-1).center(s*17,0).slot2D(58,4.4,90).extrude(2.1))
    b=b.cut(cq.Workplane('XY').workplane(offset=-1).center(-20,24).circle(2.6).extrude(4))
    def st(z0,L_,x,y,d):
        s=cq.Workplane('XY').workplane(offset=z0).center(x,y).circle(4.95).extrude(L_*d);s=(s.faces('>Z') if d>0 else s.faces('<Z')).chamfer(1.1);return s
    up=st(H-4,27.5+4,0,0,1);dn=st(2,21.8+2,0,ECC,-1)
    for k in range(14): up=up.cut(cq.Workplane('XY').workplane(offset=H+7.5+1.3*k).circle(5.6).circle(4.4).extrude(.6))
    for k in range(13): dn=dn.cut(cq.Workplane('XY').workplane(offset=-19.9+1.3*k).center(0,ECC).circle(5.6).circle(4.4).extrude(.6))
    pin=cq.Workplane('XY').workplane(offset=2).center(0,ECC-PIN).circle(5.4).extrude(-3.2).union(cq.Workplane('XY').workplane(offset=0).center(0,ECC-PIN).circle(4.3).extrude(-7).faces('<Z').chamfer(.9))
    return b.union(up).union(dn).union(pin).val()
MNT=mount();print('mount valid',MNT.isValid(),round(MNT.Volume()))
Y_=np.array([.44,.90,0.])            # from the pin to the stud on the left side, seen in plan (measured on the crossmember)
MP={};MO_=[]
for s,mp,off in(('left',mapL,mapL.OFFL),('right',mapR,mapR.OFFN)):
    sg=1 if s=='left' else -1;top=car(mp.SEAT,off)[0];n=car(mp.SEAT+mp.N,off)[0]-top;n/=np.linalg.norm(n);base=top-n*H;y=Y_*[sg,1,1];y=y-n*(n@y);y/=np.linalg.norm(y);x=np.cross(y,n)
    L_=cq.Location(cq.Plane(origin=tuple(map(float,base)),xDir=tuple(map(float,x)),normal=tuple(map(float,n))));MO_.append(MNT.moved(L_));m=np.array([0,0,10.])
    MP[s]=dict(top=top,base=base,n=n,y=y,x=x);print(s,'MASTER: seat center',(top-m).round(1),'foot center',(base-m).round(1),'axis',n.round(3),'lean',np.degrees(np.arccos(n[2])).round(1),'stud hole',(base+y*ECC-m).round(1),'pin hole',(base+y*(ECC-PIN)-m).round(1))
import pickle;pickle.dump(MP,open('project/w/s6/mounts66.pkl','wb'))
# mount and nuts are stored once, for the left side; the right one is the mirror image about the center line
put('engine-mount',MO_[:1],((.04,.13) if LIGHT else (.07,.24)))
# ---- nuts M10: 7 mm above the seat, and below the crossmember's ear
NUT=cq.Workplane('XY').circle(10.5).extrude(1.9).edges('>Z').chamfer(.4).union(cq.Workplane('XY').workplane(offset=1.5).polygon(6,15/np.cos(np.pi/6)).extrude(8.5).intersect(cq.Workplane('XY').circle(8.55).extrude(9).faces('>Z').workplane().circle(8.55).workplane(offset=1.1).circle(7.4).loft(combine=True))).cut(cq.Workplane('XY').circle(4.97).extrude(12)).val()
SH=3.5;NU=[]
for s in MP:
    q=MP[s];NU.append([NUT.moved(pl(q['top']+q['n']*7.05,q['n'],q['x'],.3)),NUT.moved(pl(q['base']+q['y']*ECC-q['n']*(SH+.05),-q['n'],q['x'],.3))])
put('engine-mount-nuts',NU[0],(.04,.12))
# ---- heat shield between mount and arm on the right
def shield(t=1.05,R=50.,w=39.):
    k=1.16;ya,yb=-36.,16.
    a=np.linspace(0,np.pi/2*.97,26)
    o=np.array([(ya,t)]+[(yb+R*np.sin(q),t-R*(1-np.cos(q))) for q in a]);i=np.array([(ya,0)]+[(yb+(R-t)*np.sin(q),-(R-t)*(1-np.cos(q))) for q in a])
    b=side(np.r_[o,i[::-1]].tolist(),-w,w);L=lambda pts,h0,h1:polyz(h0,pts,h1-h0)
    tongue=L([(w+1,ya-1),(w+1,ya+13),(w-.01,ya+13)]+[(w-13+13*np.cos(q),ya+13-13*np.sin(q)) for q in np.linspace(0,np.pi/2,9)]+[(w-13,ya-1)],-5,5)+L([(-w-1,ya-1),(-w-1,ya+6),(-w+.01,ya+6)]+[(-w+6-6*np.cos(q),ya+6-6*np.sin(q)) for q in np.linspace(0,np.pi/2,7)]+[(-w+6,ya-1)],-5,5)
    notch=L([(w+1,yb+1),(w-5,yb+1),(w-6.5,yb+3),(w-5.5,yb+6),(w-3,yb+9),(w+1,yb+9)],-20,5)
    b=b-tongue-notch-tm(cq.Workplane('XY').workplane(offset=-5).slot2D(17,11.4,90).extrude(12).val())-tm(cq.Workplane('XY').workplane(offset=-15).center(-9,yb+17).slot2D(19,6.6,0).extrude(30).val())
    f=lambda x,q:(x,yb+(R+.1)*np.sin(q),t-(R+.1)*(1-np.cos(q)));pa=[f(-24+2.5*q,(8+5.5*np.sin(q/11*np.pi)+17)/R*1.05) for q in range(12)];S_=[M.Manifold.sphere(1.15,14).translate(list(p)) for p in pa]
    return b+M.Manifold.batch_boolean([M.Manifold.batch_hull([S_[q],S_[q+1]]) for q in range(11)],M.OpType.Add)
q=MP['right'];y=np.array([0,1.,0]);y-=q['n']*(q['n']@y);y/=np.linalg.norm(y);x=np.cross(y,q['n']);sv('engine-mount-heat-shield',unman(shield().transform(np.c_[x,y,q['n'],q['top']+q['n']*.02])))
