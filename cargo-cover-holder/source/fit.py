import numpy as np,trimesh
from scipy.optimize import minimize
from scipy.interpolate import griddata
from scipy.spatial.transform import Rotation as Ro
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as p
T=trimesh.load('trims.stl');ys=np.arange(2560,3010,4.);zs=np.arange(752,1100,4.);Y,Z=np.meshgrid(ys,zs)
o=np.c_[np.full(Y.size,300.),Y.ravel(),Z.ravel()];d=np.tile([1.,0,0],(len(o),1))
l,ri,_=T.ray.intersects_location(o,d,multiple_hits=False);X=np.full(Y.size,np.nan);X[ri]=l[:,0];X=X.reshape(Y.shape)
ok=np.isfinite(X);Xf=griddata((Y[ok],Z[ok]),X[ok],(Y,Z));nn=griddata((Y[ok],Z[ok]),X[ok],(Y,Z),'nearest');Xf=np.where(np.isfinite(Xf),Xf,nn)
from scipy.interpolate import RegularGridInterpolator as RG
S=RG((zs,ys),Xf,bounds_error=False,fill_value=None)
P=trimesh.load('body1.stl');v=P.vertices*[-1,1,1]      # left hand part, u rearward positive after mirror
z=np.load('h1.npz');OL=np.load('outline.npy');G=z['G'];L0=OL@G[:2] if OL.shape[1]==2 else OL
# rim points of the back face
import pickle
from scipy.interpolate import RectBivariateSpline
sp=RectBivariateSpline(z['x'],z['y'],z['HB'].T);A,B=np.array(G[0]),np.array(G[1]);n=np.array(G[2])
rim=[]
for q in OL[::4]:
  b=q[0]*A+q[1]*B;t=np.linspace(-90,120,1500);r=b+t[:,None]*n;e=r[:,2]-sp.ev(np.clip(r[:,0],z['x'][0],z['x'][-1]),np.clip(r[:,1],z['y'][0],z['y'][-1]));i=np.argmin(abs(e));rim.append(r[i])
rim=np.array(rim)*[-1,1,1];print(rim.min(0),rim.max(0))
B0=np.array([[0,0,1.],[1,0,0],[0,1,0]])   # columns: u->Y, v->Z, w->X
def pose(q): return Ro.from_rotvec(q[:3]).as_matrix()@B0,q[3:]
def cost(q,c):
  M,t=pose(q);r=rim@M.T+t;g=S((r[:,2],r[:,1]))-r[:,0]   # >0: rim stands inside the car from trim
  bc=np.array([2.,4.2,0])@M.T+t
  e=M@np.array([-1.,0,0]);f=M@np.array([0,1.,0]);k=np.degrees(np.arctan2(e[2],-e[1]));pen=max(0,8-k)**2+max(0,k-32)**2+(1e3 if e[1]>0 or f[2]<0 else 0)
  return .05*pen+np.mean(np.where(g<0,3,1)*np.minimum(abs(g-.5),25)**1.5)+.02*((bc[1]-c[0])**2+(bc[2]-c[1])**2)
best=[]
for y0 in(2815,2835,2855):
  for z0 in(872,884):
    for roll in(.1,.4):
      for yaw in(-.6,-.2,.2):
        r=(Ro.from_euler('z',yaw)*Ro.from_euler('x',-roll)).as_rotvec();q=np.r_[r,560,y0,z0];M,t=pose(q);
        s=minimize(cost,q,args=((y0,z0),),method='Powell',options=dict(maxiter=5,xtol=1e-2,ftol=1e-3));best.append((s.fun,y0,z0,roll,yaw,s.x))
best.sort(key=lambda b:b[0])
for b in best[:8]: print(round(b[0],2),b[1:5],np.round(b[5],2))
np.savez('pose.npz',q=best[0][5]);pickle.dump(best,open('pose.pkl','wb'))
p.figure(figsize=(12,8));p.imshow(X,origin='lower',extent=[ys[0],ys[-1],zs[0],zs[-1]]);p.colorbar()
for k,c in zip(range(3),'rwk'):
  M,t=pose(best[k][5]);r=rim@M.T+t;p.plot(r[:,1],r[:,2],c)
  bc=np.array([[2.,4.2,0],[-75,-5,40]])@M.T+t;p.plot(bc[:,1],bc[:,2],c+'o-')
p.gca().invert_xaxis();p.savefig('fit.png')
