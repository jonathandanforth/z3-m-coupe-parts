"""Camera in car axes, from the symmetric fit; triangulate left/right mirrored curves."""
import numpy as np,cv2
from scipy.interpolate import interp1d
B=np.load('project/dash/symcam.npy'); F=1612.; W=1310.; S=W/1340
TH=np.radians(28); RX=np.array([[1,0,0],[0,np.cos(TH),-np.sin(TH)],[0,np.sin(TH),np.cos(TH)]])  # dash->car tilt
T0=np.array([0,922.,772.])   # car position of the dash origin (front top corner of the ends, on the centreline)
R=cv2.Rodrigues(B[:3])[0]; tv=B[3:6]*S
# Xc = R Xd S + tv ; Xcar = RX (S Xd) + T0
def tocar(X): return (np.asarray(X)*S)@RX.T+T0
Rc=R@RX.T; C=T0-RX@R.T@tv
def proj(P): c=(np.asarray(P,float)-C)@Rc.T; return np.stack([F*c[...,0]/c[...,2]+1024,F*c[...,1]/c[...,2]+768],-1)
def ray(uv): uv=np.asarray(uv,float); d=np.stack([(uv[...,0]-1024)/F,(uv[...,1]-768)/F,np.ones(uv.shape[:-1])],-1)@Rc; return d/np.linalg.norm(d,axis=-1,keepdims=True)
def on(uv,**k): # intersect ray with plane x=,y=,z=
    a,v=next(iter(k.items())); i='xyz'.index(a); d=ray(uv); return C+d*((np.asarray(v,float)-C[i])/d[...,i])[...,None]
def dens(p,n=200): p=np.array(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; k='cubic' if len(p)>3 else 'linear'; return interp1d(s,p,axis=0,kind=k)(np.linspace(0,s[-1],n))
def tri(L,Rt,n=200):
    """L: curve on the car's left (image left); Rt: the mirrored curve. Returns 3D points on the left side."""
    L=dens(L,n);Q=dens(Rt,4*n); d1=ray(L); C2=C*[-1,1,1]; d2=ray(Q)*[-1,1,1]; out=[];gap=[]
    for d in d1:
        w=C-C2; a=1.;b=d2@d;c=1.;D=d@w;E=d2@w; den=a*c-b*b; s=(b*E-c*D)/den; t=(a*E-b*D)/den
        p=C+s[:,None]*d; q=C2+t[:,None]*d2; g=np.linalg.norm(p-q,axis=1); i=g.argmin(); out.append((p[i]+q[i])/2);gap.append(g[i])
    return np.array(out),np.array(gap)
SEAM_L=[(942,697),(936,672),(927,648),(915,624),(901,600),(885,580),(866,562),(845,548),(818,537),(785,529),(750,524),(715,521.5),(680,521),(650,521.5)]
SEAM_R=[(1238,690),(1232,660),(1231.5,630),(1234,600),(1241,575),(1253,553),(1272,535),(1300,521),(1335,512),(1375,508),(1420,506.5),(1470,508),(1520,511.5),(1570,518),(1620,528),(1670,540),(1700,548)]
BACK_L=[(152,632),(200,610),(250,588),(300,563),(350,548),(400,537),(450,528),(500,519),(560,511),(610,506),(655,502),(720,496),(800,490),(880,486),(960,484)]
BACK_R=[(1775,580),(1740,562),(1700,548),(1650,535),(1600,525),(1550,516),(1500,508),(1450,502),(1400,495),(1350,488),(1319,484),(1250,482),(1165,482),(1080,481.5),(985,483)]
if __name__=='__main__':
    X=B[6:].reshape(-1,3); print('cam',C.round())
    from sym import n
    for k,x in zip(n,tocar(X)): print(k,x.round())
    for nm,a,b in(('seam',SEAM_L,SEAM_R),('back',BACK_L,BACK_R)):
        P,g=tri(a,b,16); print(nm); [print(p.round(),round(v,1)) for p,v in zip(P,g)]
