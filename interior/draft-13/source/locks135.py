"""Turn locks of the floor mats, draft 13.5: outer pair 24 mm further back with the mats, and the inner pair that the photos through the open doors show."""
import sys; sys.path.insert(0,'work/w/build')
from build123d import *; import trimesh,numpy as np; from surfmesh import fmesh
A='work/w/c13/out133/'; D='work/w/c13/new/'
def ring(m,x,y):      # mean height of the mat round a hole
    a=np.linspace(0,2*np.pi,24,endpoint=False); o=np.c_[x+21*np.cos(a),y+21*np.sin(a),np.full(24,500.)]; l,i,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(24,1)),multiple_hits=False); return l
mo={1:trimesh.load(A+'floor_mat.stl'),-1:trimesh.load(A+'floor_mat_right.stl')}; mn={1:trimesh.load(D+'floor_mat.stl'),-1:trimesh.load(D+'floor_mat_right.stl')}
T=[]; tilt={}
for sg,X in((1,(583.6,269.)),(-1,(-583.6,-214.))):
    z0=ring(mo[sg],sg*589.6,1176.)[:,2].mean()
    for k,x in enumerate(X):
        l=ring(mn[sg],x,1200.); c,r,*_=np.linalg.lstsq(np.c_[l[:,:2]-[x,1200],np.ones(len(l))],l[:,2],rcond=None); tilt[(sg,x)]=(float(c[0]),float(c[1]),float(c[2])) if k else None; dz=l[:,2].mean()-z0; print('slope',sg,x,np.degrees(np.arctan(c[:2])).round(2),'left over',np.abs(np.c_[l[:,:2]-[x,1200],np.ones(len(l))]@c-l[:,2]).max().round(2))
        T.append((sg,x-sg*589.6,24.,dz)); print('lock at',x,1200,'rises',round(dz,2))
for n in('floor_mat_locks','floor_mat_lock_rings'):
    S=import_step(A+n+'.step').solids(); o=[]
    for sg,dx,dy,dz in T: 
        q=[Pos(dx,dy,float(dz))*s for s in S if s.center().X*sg>0]; x=dx+sg*589.6; t=tilt[min(tilt,key=lambda k:(k[0]!=sg,abs(k[1]-x)))]      # the inner pair lies on the slope beside the tunnel: turned with the mat
        if t: z=Vector(-t[0],-t[1],1).normalized(); pv=Plane(origin=(x,1200,t[2]),z_dir=z,x_dir=(Vector(1,0,t[0])).normalized()); b=Plane(origin=(x,1200,t[2])); q=[pv.location*(b.location.inverse()*s) for s in q]
        o+=q
    c=Compound(children=o); export_step(c,D+n+'.step'); m=fmesh(c,.03,.25); m.export(D+n+'.stl'); print(n,len(S),'->',len(o),m.is_watertight,m.bounds.round(1).tolist())
