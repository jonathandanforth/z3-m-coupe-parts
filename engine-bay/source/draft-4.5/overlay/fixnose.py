import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import trimesh,numpy as np,manifold3d as M,shutil,os
from sdfkit import unman
from ef2 import W,Fw,Q,H,loc
N='work/n45/'
def man(f):
    m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();g=M.Manifold(q)
    if g.volume()<=0 or g.status()!=M.Error.NoError:print('??',f,g.status())
    return g
T=np.eye(4);T[:3,:3]=np.c_[Q,H,Fw];T[:3,3]=W(0.,0,0)
cyl=lambda r,a,b:M.Manifold.cylinder(b-a,r,r,120).translate((0,0,a)).transform(T[:3])
if not os.path.exists('work/nose_crank-hub.stl'):
    for k in('','fine/'):shutil.copy(N+k+'crank-hub.stl','work/nose_'+k.replace('/','_')+'crank-hub.stl')
for n in('crankshaft-sprocket','crankshaft','crank-hub'):
    for k in('','fine/'):
        g=man('work/nose_'+k.replace('/','_')+n+'.stl');v=g.volume();b=loc(np.asarray(g.to_mesh().vert_properties)[:,:3])[:,0];a,c=b.min(),b.max()
        if n=='crankshaft-sprocket':g=(g+(cyl(22.4,a+.05,c-.05)))-cyl(16.05,a-2,c+2);print('u',a.round(1),c.round(1))
        elif n=='crankshaft':g=g-(cyl(40,199.9,c+2)-cyl(15.95,199,c+3))
        else:
            r=np.hypot(*(loc(np.asarray(g.to_mesh().vert_properties)[:,:3])[:,1:].T));print('hub u',a.round(1),c.round(1),'r',r.min().round(1));g=g+(cyl(19.2,a+.02,c-.02)-cyl(16.05,a-1,c+1))
        for e in(0,.003,.01,.02,.04):
            d=unman(g.simplify(e) if e else g)
            if k or len(d.faces)<19500:break
        d.export(N+k+n+'.stl');d=trimesh.load(N+k+n+'.stl');print(n,k,round(v/1e3,1),round(d.volume/1e3,1),d.is_watertight,len(d.faces),d.body_count)
