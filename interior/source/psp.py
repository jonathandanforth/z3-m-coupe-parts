# smooth mirrored surface n(x,u) from the scan; u = up the panel. Saves a grid with the opening bridged and the rim extended.
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
from scipy.interpolate import BSpline
from shapely.geometry import Polygon,Point
import shapely
w=np.load('work/w/s10/wing.npz'); H=w['H'];X=w['X'];U=-w['Y']
OUT=[(338,-22),(262,-22),(225,-23),(205,-26),(180,-32),(158,-41),(140,-51),(125,-64),(112,-80),(103,-96),(96,-112),(90,-130),(86,-146),(83,-160),(81,-172),(78,-180)]
poly=Polygon([(0,238),(338,238)]+OUT+[(0,-180)]).union(Polygon([(0,238),(-338,238)]+[(-a,b) for a,b in OUT]+[(0,-180)]))
OP=[(80,19),(119,37),(122,44),(122,130),(112,144)]; opn=Polygon(OP+[(-a,b) for a,b in OP[::-1]])
XX,UU=np.meshgrid(X,U); inside=shapely.contains_xy(poly.buffer(-5),XX,UU)&~shapely.contains_xy(opn.buffer(4),XX,UU)&np.isfinite(H)&(np.hypot(np.abs(XX)-301,UU)>13)&(H>-6)
y=H.copy(); x_,u_,z_=XX[inside],UU[inside],y[inside]
# flat wings are flat: common sense over scan noise
def kn(a,b,s): k=np.arange(a-3*s,b+3.01*s,s); return k
kx=kn(-352,352,8.);ku=kn(-216,264,8.); Bx=BSpline.design_matrix(x_,kx,3);Bu=BSpline.design_matrix(u_,ku,3); nx,nu=Bx.shape[1],Bu.shape[1]
# row-wise kronecker
Bx=Bx.tocsr();Bu=Bu.tocsr(); r=[];
A=sp.csr_matrix((np.einsum('ij,ik->ijk',Bu.data.reshape(-1,4),Bx.data.reshape(-1,4)).ravel(),(Bu.indices.reshape(-1,4)[:,:,None]*nx+Bx.indices.reshape(-1,4)[:,None,:]).ravel(),np.arange(0,16*len(x_)+1,16)),shape=(len(x_),nx*nu))
D2=lambda m:sp.diags([1,-2,1],[0,1,2],shape=(m-2,m)); L=sp.vstack([sp.kron(D2(nu),sp.eye(nx)),sp.kron(sp.eye(nu),D2(nx)),1.4*sp.kron(sp.diags([-1,1],[0,1],shape=(nu-1,nu)),sp.diags([-1,1],[0,1],shape=(nx-1,nx)))])
lam=1.6; M=(A.T@A+lam*L.T@L).tocsc(); c=sl.spsolve(M,A.T@z_); print('fit rms',np.std(A@c-z_),'p95',np.percentile(np.abs(A@c-z_),95))
xs=np.arange(-346,347,6.0);us=np.arange(-196,253,6.0); C=c.reshape(nu,nx); G=BSpline.design_matrix(us,ku,3)@C@BSpline.design_matrix(xs,kx,3).T.toarray(); G=(G+G[:,::-1])/2
W=np.clip((np.abs(xs)-215)/45,0,1); W=W*W*(3-2*W); top=np.clip((us-212)/16,0,1)[:,None]; G=G*(1-W)[None]; 
np.savez('work/w/build/partition_surface.npz',x=xs,u=us,n=G); print(G.shape,G.min(),G.max())
