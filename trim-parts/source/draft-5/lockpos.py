import sys; sys.path[:0]=['project/w/n9']
from rb import *
import trimesh,glob
v,s,q=load('project/w/n9/p6.npy'); M=np.load('project/w/n9/cad/place.npy'); toc=lambda P:np.asarray(P)@M[:3,:3].T+M[:3,3]; tol=lambda P:(np.asarray(P)-M[:3,3])@M[:3,:3]
H=np.array([-float(s.WR(52.6))-3.1,52.6,-43.3])
bx=BK0+v[m+28:m+35]*BSD; R=rot(bx[:3]); C=bx[3:6]; f=bx[6]
def ray(px): x=(np.array(px)/BKK+np.array((BX,0))-np.array((605,454.)))/f; d=R.T@np.array((x[0],x[1],1)); return tol(C),(M[:3,:3].T@d)/np.linalg.norm(d)
if __name__=='__main__':
    print('hole centre cover frame',H.round(1),'car',toc(H).round(1),'outward normal car',(M[:3,:3]@np.array([-1,0,0])).round(3))
    o,d=ray((583,388)); print('eye',o.round(0),'dir',d.round(3))
    for h in(0,5,10,15,20,25,30): t=(H[0]-h-o[0])/d[0]; print(h,(o+d*t).round(1),'dist',round(t),'ring radius mm',(106/BKK/f*t).round(1),(97.5/BKK/f*t).round(1))
    I='interior/'
    print(sorted(os.listdir(I+'draft13'))[:60])
    for n in('ignition_lock_cylinder','ignition_lock','ignition_ring_antenna','ignition_switch'):
        for p in(I+'stl/'+n+'.stl',I+'draft13/'+n+'.stl',I+'draft13/stl/'+n+'.stl'):
            if os.path.exists(p): X=tol(trimesh.load(p).vertices); print(n,p[-45:],X.min(0).round(1),X.max(0).round(1))
