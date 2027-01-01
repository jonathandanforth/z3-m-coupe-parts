from tun_view import *
from shapely.geometry import Polygon,Point,LineString
from scipy.signal import savgol_filter
m=trimesh.load('dashboard/stl/instrument_tunnel.stl'); m.merge_vertices(digits_vertex=4)
O=np.array([326.,1058.,837.]); n=np.array([0,1,.1]); n/=np.linalg.norm(n); U=np.array([-1.,0,0]); V=np.array([0,-n[2],n[1]])
s=m.section(plane_normal=n,plane_origin=O-n*20); L2=max(s.discrete,key=lambda q:np.ptp(q[:,0])*np.ptp(q[:,2])); q=np.c_[(L2-O)@U,(L2-O)@V]; pg=Polygon(q); print(pg.bounds)
ring=pg.exterior; N=240; S=np.linspace(0,ring.length,N,endpoint=False); P=np.array([ring.interpolate(t).coords[0] for t in S])
v=np.asarray(m.vertices); w=np.c_[(v-O)@U,(v-O)@V,(v-O)@n]
sm=m.subdivide_to_size(3.,max_iter=20) if False else None
z=np.full(N,-99.)
import itertools
E=m.edges_unique; A,B=w[E[:,0]],w[E[:,1]]; pts=np.vstack([A+(B-A)*t for t in np.linspace(0,1,12)])
from scipy.spatial import cKDTree
T=cKDTree(P); d,i=T.query(pts[:,:2]); ok=d<2.6
np.maximum.at(z,i[ok],pts[ok,2])
for k in range(3): z=np.array([np.median(np.r_[z[(j-2)%N],z[(j-1)%N],z[j],z[(j+1)%N],z[(j+2)%N]]) for j in range(N)])
z3=np.r_[z,z,z]; z=savgol_filter(z3,15,2)[N:2*N]
R=O+P[:,:1]*U+P[:,1:]*V+z[:,None]*n; W=L(R); np.save('work/ov/front_ring.npy',W); print(W.min(0).round(),W.max(0).round()); print(np.c_[P,z,W][::16].round(1))
R=O+P[:,:1]*U+P[:,1:]*V+41*n; W=L(R); np.save('work/ov/front_ring.npy',W); np.save('work/ov/front_ring0.npy',L(O+P[:,:1]*U+P[:,1:]*V+0*n))
from ovl import proj
C=pickle.load(open('work/ov/ba_final.pkl','rb'))[0]; p=C['ri'].copy(); p[3:6]+=[0,26,-4.]; im=cv2.imread('work/ov/riycz7.png'); big=cv2.copyMakeBorder(im,200,150,300,300,cv2.BORDER_CONSTANT)
H=np.array([(0,62),(50,57),(100,39),(140,17),(158,-1),(166,-20),(163,-38),(150,-50),(125,-56),(0,-56)]); H=np.vstack([H,H[::-1]*[-1,1]]); M=np.c_[335.5-H[:,0],1056-.1*H[:,1],813+H[:,1]]
E=np.load('work/ov/open_edge.npy')
for X,c in((W,(0,255,0)),(np.load('work/ov/front_ring0.npy'),(255,160,0)),(M,(0,140,255)),(E,(255,0,255))): cv2.polylines(big,[(proj(p,X)+[300,200]).astype(int)],True,c,2)
cv2.imwrite('work/ov/tun.png',big)
