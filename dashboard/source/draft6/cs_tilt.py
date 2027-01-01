from ovl import *
from scipy.optimize import least_squares
d=json.load(open('interior/source/overlay/cam-stripped-console.json')); p=np.r_[d['rotation_vector'],d['eye_mm'],d['focal_px'],d['cx'],d['cy'],d['k1']]
F=np.array([(805,800),(725,890),(900,1080),(978,987)],float); P0=p[3:6]
print('ring check', proj(p,[(0,1150.2,570.5),(65.2,1150.2,570.5),(-65.2,1150.2,570.5)]).round())
def f(q):
    t=q[0]; n=np.array([0,np.cos(t),np.sin(t)]); o=np.array([0,1163.,543.]); v=np.array([0,-np.sin(t),np.cos(t)]); D=ray(p,F); X=P0+D*(((o-P0)@n)/(D@n))[:,None]; return X,v
def r(q):
    X,v=f(q); a=X[:,0]; b=(X-X.mean(0))@v; return [a[0]-a[3],a[1]-a[2],b[0]-b[1],b[3]-b[2]] if abs(b[0]-b[1])<abs(b[0]-b[3]) else [a[0]-a[1],a[2]-a[3],b[0]-b[3],b[1]-b[2]]
for t in np.radians([30,38,45,55,65,72]): X,v=f([t]); print(round(np.degrees(t)),np.array(r([t])).round(1),[np.linalg.norm(X[i]-X[(i+1)%4]).round(1) for i in range(4)],X.mean(0).round(1))
