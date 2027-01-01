"""Draft 6.2: left end of the dash to the size of the right end (driver's-seat photo: 0.79-0.82)."""
import numpy as np,trimesh,glob,os
from scipy.interpolate import PchipInterpolator as I
sm=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
fx=I([0,520,545,654,664,700],[0,520,545,634,646,682-4]); fz=I([400,640,654,688,742,796,830,865,1000],[400,652,674,702,747,792,829,865,1000])
def E(X):
    X=np.asarray(X,float).copy(); w=sm((X[:,1]-760)/35); u=sm((X[:,0]-512)/33)
    dx=np.where(X[:,0]>400,fx(np.clip(X[:,0],0,700))-X[:,0],0); dz=fz(np.clip(X[:,2],400,1000))-X[:,2]
    X[:,0]+=w*dx; X[:,2]+=w*u*dz; return X
import shapely
_L=trimesh.load('project/dash/b7/side_vent_left.stl'); _r=np.array(shapely.MultiPoint(E(_L.vertices)[:,:2]).minimum_rotated_rectangle.exterior.coords)[:4]
_e=np.roll(_r,-1,0)-_r; _k=int(np.linalg.norm(_e,axis=1).argmax()); UX=_e[_k]/np.linalg.norm(_e[_k]); UX=-UX*np.sign(UX[0]); _v=E(_L.vertices); _f=np.linalg.svd(_v-_v.mean(0),full_matrices=False)[2]
def _edge(sg):
    # outer/inner edge line u = a z + b, from the four extreme corners
    u=_v[:,:2]@UX*sg; z=_v[:,2]; o=[]
    for lo,hi in((z.min()+3,z.min()+14),(z.max()-14,z.max()-3)):
        k=(z>lo)&(z<hi); i=np.flatnonzero(k)[u[k].argmin()]; o.append((z[i],u[i]*sg))
    (z0,u0),(z1,u1)=o; a=(u1-u0)/(z1-z0); return a,u0-a*z0
OA,OB=_edge(1); IA,IB=_edge(-1); UW=IB-OB+(IA-OA)*_v[:,2].mean()
gu=I(np.array([-60,0,1.2,11,16.3,68,70.4,82.5,87.5,89,150])*1.0,[-60,0,1.2,2.8,4.2,61.8,67.6,81,87.5,89,150])
def V(X):
    e=OA*X[:,2]+OB; W=IA*X[:,2]+IB-e; u=(X[:,:2]@UX-e)*89/W; X=X.copy(); X[:,:2]+=((gu(np.clip(u,-60,150))-np.clip(u,-60,150))*W/89)[:,None]*UX; return X
if __name__=='__main__':
    print('vent axis',UX.round(3),'width',round(UW,1))
    for f in sorted(glob.glob('b7/*.stl')):
        m=trimesh.load(f); w=E(m.vertices); w=np.where((w[:,:1]>400),V(w),w) if os.path.basename(f)[:-4] in('side_vent_left','vent_tabs','vent_wheels','vent_marks') else w; trimesh.Trimesh(w,m.faces,process=False).export('n7/'+os.path.basename(f)); b=trimesh.load('n7/'+os.path.basename(f)); d=np.linalg.norm(E(m.vertices)-m.vertices,axis=1); print(os.path.basename(f),b.is_watertight,'moved max %.1f'%d.max(),b.bounds[1].round())
