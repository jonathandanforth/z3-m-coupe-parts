from stereo import *
import pyvista as pv,trimesh
from car import TA as _T,Q as QQ
from scipy.spatial.transform import Rotation as Ro
z=np.load('W.npz');W,c,o=z['W'],z['c'],z['o'];q=np.load('Qa.npy',allow_pickle=True).item()['E'];RE=Ro.from_rotvec(q[:3]).as_matrix()
def back(L):
    r=(L+o)@W+c; P=np.c_[r[:,1],r[:,0],-r[:,2]]   # raw is (y,x,-z)
    return (P-q[3:])@RE
t=np.random.rand(5,3)*50;assert np.allclose(back(f('E',t)),t,atol=1e-6)
im1=cv2.imread('private/261d5cf8-IMG_0933.jpeg');im2=cv2.imread('private/217d18f7-20261230_010033.jpeg')
br=lambda i:np.clip((i/255.*1.8)**.65*255,0,255).astype('u1')
im1,im2=br(im1),br(im2);Hi=np.linalg.inv(H)
def P1(X):
    k_=1/(1-X[:,2]/Cq[2]) ;s=Cq[:2]+(X[:,:2]-Cq[:2])*k_[:,None];return cv2.perspectiveTransform(s[None],Hi)[0]
def P2(X): return proj(p,X)*1.288
m=pv.read('cover_local.stl').clean();e=m.extract_feature_edges(28,boundary_edges=False,non_manifold_edges=False)
V=back(np.asarray(e.points));L=e.lines.reshape(-1,3)[:,1:];loc=np.asarray(e.points)
keep=(loc[:,0]>1)&(loc[:,0]<93)&(loc[:,1]>-131)&(loc[:,1]<-46)
for im,P,n,b in((im1,P1,'v1',(70,1240,890,1910)),(im2,P2,'v2',(150,60,1720,1810))):
    u=P(V);a=im.copy()
    for i,j in L:
        if keep[i] and keep[j]: cv2.line(a,tuple(int(v*8) for v in u[i]),tuple(int(v*8) for v in u[j]),(0,60,255),1,cv2.LINE_AA,3)
    a=a[b[1]:b[3],b[0]:b[2]];a0=im[b[1]:b[3],b[0]:b[2]];s=1400/a.shape[1];cv2.imwrite('work/'+n+'.png',cv2.resize(np.vstack([a,a0]) if n=='v1' else np.hstack([a,a0]),None,fx=s if n=='v1' else .65,fy=s if n=='v1' else .65,interpolation=cv2.INTER_CUBIC))
