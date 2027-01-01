# Height maps of both faces of the holder, in the mould's draw axes (u along, v across, w = out of the back), mm
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,json
from scipy.interpolate import BSpline,splprep,splev
from scipy.ndimage import grey_dilation,grey_erosion,gaussian_filter,distance_transform_edt as edt,binary_fill_holes,binary_opening,label
from scipy.spatial import cKDTree
from matplotlib.path import Path
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,cv2
T=np.load('T.npz');Tb=T['Tb'];B=Tb.mean(1);n=np.cross(Tb[:,1]-Tb[:,0],Tb[:,2]-Tb[:,0]);a=np.linalg.norm(n,axis=1)/2;N=n/(2*a[:,None]+1e-12)
D=np.array([-.42,.57,.707]);D/=np.linalg.norm(D)
E1=np.array([1,0,0.])-D[0]*D;E1/=np.linalg.norm(E1);E2=np.cross(D,E1);G=np.array([E1,E2,D])   # part frame -> skin frame
q=B@G.T
# --- outline in the skin frame
h0=.4;ix=((q[:,:2]-[-90,-60])/h0).astype(int);M=np.zeros((320,450),bool)
Vq=(Tb.reshape(-1,3)@G.T).reshape(-1,3,3)[(N@D)>.05]
img=np.zeros(M.shape,np.uint8);pts=np.round((Vq[:,:,:2]-[-90,-60])/h0*16).astype(np.int32)
for p in pts: cv2.fillConvexPoly(img,p,1,shift=4)
M=binary_opening(binary_fill_holes(img>0),iterations=4);l,k=label(M);M=l==np.bincount(l.ravel())[1:].argmax()+1
c=max(cv2.findContours(M.astype(np.uint8),0,1)[0],key=len)[:,0]*h0+[-90,-60]
s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];c=np.c_[np.interp(np.arange(0,s[-1],.8),s,c[:,0]),np.interp(np.arange(0,s[-1],.8),s,c[:,1])]
tck,_=splprep(np.r_[c,c[:1]].T,s=len(c)*.32**2,per=1);OL=np.array(splev(np.linspace(0,1,241)[:-1],tck)).T
np.save('outline.npy',OL);print('outline ext',np.ptp(OL,axis=0),'dev',np.percentile(cKDTree(np.array(splev(np.linspace(0,1,3000),tck)).T).query(c)[0],[50,95,100]))
# --- skin fit
uv=B[:,:2]
pk=Path([(-21,-3),(-20,8),(-16,18),(-5,25),(8,28),(25,27.5),(40,25),(55,18),(55,5),(42,-1),(32,-3),(20,-6),(9,-13),(0,-17),(-9,-15),(-17,-10)])
ex=pk.contains_points(uv)|(np.hypot(uv[:,0]+25,uv[:,1]-8.5)<7.5)|(np.hypot(uv[:,0]-30,uv[:,1]-9)<9)
ed=Path(OL);de=cKDTree(np.array(splev(np.linspace(0,1,3000),tck)).T).query(q[:,:2])[0]
ok=(~ex)&(N@D>.35)&(de>2.5);X=q[ok];w=np.sqrt(a[ok])
# under the recess step the back is hidden: use the two front scans there, moved in by the wall thickness
for Q_ in (np.load('Tc.npy'),T['Ta']):
  c_=Q_.mean(1);n_=np.cross(Q_[:,1]-Q_[:,0],Q_[:,2]-Q_[:,0]);A_=np.linalg.norm(n_,axis=1)/2;n_/=2*A_[:,None]+1e-12
  g_=(c_[:,0]>8.5)&(c_[:,0]<38)&(c_[:,1]>-9)&(c_[:,1]<2.2)&(n_@D<-.5)&(c_[:,2]<20);print('front pts',g_.sum())
  X=np.r_[X,(c_[g_]-n_[g_]*2.5)@G.T];w=np.r_[w,.8*np.sqrt(A_[g_])]
h=3.;x0,y0=-84,-54;nx=int(170/h)+3;ny=int(110/h)+3
def bas(t,o,m):
  k=o+h*np.arange(-3,m+1);return BSpline.design_matrix(np.clip(t,k[3],k[m]-1e-6),k,3).tocsr()
def DM(x,y):
  a1,b1=bas(x,x0,nx),bas(y,y0,ny);r=np.repeat(np.arange(len(x)),16);i=np.repeat(a1.indices.reshape(-1,4),4,1).ravel();j=np.tile(b1.indices.reshape(-1,4),(1,4)).ravel()
  return sp.csr_matrix(((np.repeat(a1.data.reshape(-1,4),4,1)*np.tile(b1.data.reshape(-1,4),(1,4))).ravel(),(r,i*ny+j)),shape=(len(x),nx*ny))
A=DM(X[:,0],X[:,1]);d2=lambda m:sp.diags([1.,-2.,1.],[0,1,2],shape=(m-2,m));d1=lambda m:sp.diags([-1.,1.],[0,1],shape=(m-1,m))
P=sp.vstack([sp.kron(d2(nx),sp.eye(ny)),sp.kron(sp.eye(nx),d2(ny)),1.414*sp.kron(d1(nx),d1(ny))]);R=(P.T@P);ww=w.copy()
for it in range(8):
  Wt=sp.diags(ww**2);cf=sl.spsolve((A.T@Wt@A+5.*R).tocsc(),A.T@(ww**2*X[:,2]));r=A@cf-X[:,2];ww=w/np.sqrt(1+(r/.6)**2)
print('skin fit |err| 50/90/98%',np.percentile(abs(r),[50,90,98]).round(2))
# --- resample to draw axes
hs=.25;x=np.arange(-66,88,hs);y=np.arange(-44,44,hs);XX,YY=np.meshgrid(x,y)
gx=np.arange(-84,86-1,.5);gy=np.arange(-54,55,.5);GX,GY=np.meshgrid(gx,gy);GZ=(DM(GX.ravel(),GY.ravel())@cf)
Pp=np.c_[GX.ravel(),GY.ravel(),GZ]@G
# solve w on (u,v) grid: skinframe z(q)=f(qx,qy): Newton/bisect along w
W=np.interp(XX,[-60,80],[-26,40]).astype(float)
def fz(w): Q=np.c_[XX.ravel(),YY.ravel(),w.ravel()]@G.T;return Q[:,2]-DM(Q[:,0],Q[:,1])@cf
lo=np.full(XX.shape,-70.);hi=np.full(XX.shape,95.)
for _ in range(26):
  mid=(lo+hi)/2;f=fz(mid).reshape(XX.shape);hi=np.where(f>0,mid,hi);lo=np.where(f>0,lo,mid)
HS=(lo+hi)/2
Q=np.c_[XX.ravel(),YY.ravel(),HS.ravel()]@G.T
pdist=cv2.pointPolygonTest
DO=np.array([pdist(OL.astype(np.float32).reshape(-1,1,2),(float(p[0]),float(p[1])),True) for p in Q[::4]]) if 0 else None
den=np.array(splev(np.linspace(0,1,4000),tck)).T;dd=cKDTree(den).query(Q[:,:2])[0];DO=np.where(Path(den).contains_points(Q[:,:2]),dd,-dd).reshape(XX.shape)
def ball(r):
  m=int(np.ceil(r/hs));g=np.arange(-m,m+1)*hs;d=r*r-g[:,None]**2-g**2;return d>=0,np.sqrt(np.maximum(d,0))
def dil(H,r): f,s=ball(r);return grey_dilation(H,footprint=f,structure=s)
def ero(H,r): f,s=ball(r);return grey_erosion(H,footprint=f,structure=s)
def close(H,r): return ero(dil(H,r),r)   # rounds inside corners
def opn(H,r): return dil(ero(H,r),r)     # rounds outside corners
def sd(poly):
  P=np.array(poly,float);t,_=splprep(np.r_[P,P[:1]].T,s=0,per=1,k=1);d=np.array(splev(np.linspace(0,1,4000),t)).T
  k=cKDTree(d).query(np.c_[XX.ravel(),YY.ravel()])[0];return np.where(Path(d).contains_points(np.c_[XX.ravel(),YY.ravel()]),k,-k).reshape(XX.shape)
t=2.5;C=(-2.,4.2);sl_=1/np.tan(np.radians(6.5))
fp=[(-10.3,8),(-10.3,3),(-8.5,-1.5),(-5,-4.6),(0,-5.5),(4,-4),(6.5,-1),(7.6,3.4),(20,3.2),(34,3.2),(62,3.2),(62,14),(46,15.3),(30,16.8),(20,18.2),(10,18.8),(1,17),(-6,13.2)]
arc=[fp[7],fp[6],fp[5],fp[4],fp[3],fp[2],fp[1],fp[0],fp[17],fp[16],fp[15],fp[14],fp[13],fp[12],fp[11]]
_t,_=splprep(np.array(arc,float).T,s=1.5,k=3);fp=np.r_[np.array(splev(np.linspace(0,1,400),_t)).T,[fp[10],fp[9],fp[8]]]
dF=sd(fp)
roofB=14.7-.0*XX-.012*np.maximum(YY-12,0)**2;roofF=roofB-4.
bul=np.minimum(roofB,-1+(dF+t)*sl_)
rB=np.hypot(XX-C[0],YY-C[1])
HB=np.maximum(HS,opn(bul,3.));
HB=close(HB,3.);HB=opn(HB,2.)
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
rim=.9*sm((3.1-DO)/.9)*sm((30-HS)/8);HB=HB+rim
PIN=[(-25.,8.5),(30.,9.)]
for p_ in PIN: HB=HB-1.2*sm((6.1-np.hypot(XX-p_[0],YY-p_[1]))/.6)
S0=ero(HS,t)
cav=np.minimum(roofF,-1+dF*sl_);cav=opn(np.maximum(cav,-60),2.)
well=np.where(rB<7.4,18.,-60.);well=np.minimum(18.,18+(7.2-rB)*30)
HFr=np.maximum(S0,cav)
sharp=close(HFr,1.);soft=close(HFr,5.5)
wt=np.clip((YY-6)/6,0,1);wt=np.maximum(wt,np.clip((-5-XX)/5,0,1)*np.clip((YY+3)/6,0,1));wt=wt*wt*(3-2*wt)
HF=sharp*(1-wt)+soft*wt
g1,g2=np.gradient(HS,hs);cosf=np.minimum(np.sqrt(1+g1**2+g2**2),2.5)
re=2.2;dc=np.clip(DO,0,re);HF=HF+(re-np.sqrt(re*re-(re-dc)**2))*.75*cosf
HF=np.minimum(HF,HB-1.)
np.savez('h1.npz',x=x,y=y,HS=HS,DO=DO,HB=HB,HF=HF,S0=S0,dF=dF,rB=rB,G=G)
fig,ax=plt.subplots(2,2,figsize=(26,18));ax=ax.ravel()
o=ax[0].scatter(X[:,0],X[:,1],c=-r,s=3,vmin=-1.5,vmax=1.5,cmap='RdBu');ax[0].plot(*OL.T,'k');ax[0].set_aspect('equal');ax[0].grid();plt.colorbar(o)
for A_,H,nm in ((ax[1],HS,'skin'),(ax[2],HB,'back'),(ax[3],HF,'front')):
  H=np.where(DO>0,H,np.nan);g1,g2=np.gradient(H,hs);A_.imshow((1+.5*g2+.7*g1)/np.sqrt(1+g1**2+g2**2),origin='lower',extent=(x[0],x[-1],y[0],y[-1]),cmap='gray');A_.contour(x,y,H,range(-30,60,2),linewidths=.7,cmap='nipy_spectral');A_.set_title(nm)
plt.tight_layout();plt.savefig('b1.png',dpi=55)
