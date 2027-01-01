from ov3 import *; from scipy.optimize import least_squares
import trimesh,itertools
D=lambda u,v:(u/2.4+60,v/2.4+170)
O='work/w/out/'
rg=[b.bounds.mean(0) for b in trimesh.load(O+'gauge_rings.stl').split(only_watertight=False)]; rg=[r for r in rg]; rg=sorted(rg,key=lambda p:(-round(p[2]/40),-p[0])); print(np.round(rg,1).tolist())
Ru=[D(*p) for p in((1351,170),(1524,231),(1730,303),(1273,425),(1436,507),(1621,603))]
import glob
_SF=[(-161,-5),(-243,9),(-335,24.5),(-350,29),(-381,47),(-392,57)]; kx=lambda x:-136+(x+136)*1.035; sx=np.array([kx(p[0]) for p in _SF])[::-1]; sz=np.array([p[1]*1.035 for p in _SF])[::-1]
def scr(px,py):          # screw in the scan's texture view -> scan frame -> car, draft 12
    y=-46+(px-700)*.3857; t=(700-py)*.3857; x=np.linspace(-400,-150,5001); z=np.interp(x,sx,sz)+2.; k=np.argmin(abs((x+200)*-.937+(z-40)*.349-t)); return [-(y)-46,1565+x[k]+26,482+z[k]-4]
sc=np.array([scr(*p) for p in((590,358),(767,354),(863,461),(847,573),(827,684),(750,766),(648,768),(571,702),(533,591),(500,481))]); print('screws',np.round(sc,1).tolist())
c0=camload('o/b01_fit.npz'); Su=np.array([D(*p) for p in((1107,766),(1281,878),(1236,1051),(1042,1149),(834,1249),(620,1258),(540,1163),(598,1027),(742,906),(876,798))])
hz=trimesh.load(O+'hazard_switch_symbol.stl'); v=hz.vertices; hu=np.array([D(455,1488),D(371,1492),D(403,1551)])
# triangle corners in the car: tip forward? take hull extremes
from scipy.spatial import ConvexHull
h=v[:, :]; ctr=h.mean(0); zt=h[:,2].max(); 
def corners():
    P=h[h[:,2]>zt-1.2]; H=P[ConvexHull(P[:,:2]).vertices]; best=max(itertools.combinations(range(len(H)),3),key=lambda t:abs(np.linalg.det(np.array([H[t[1]][:2]-H[t[0]][:2],H[t[2]][:2]-H[t[0]][:2]])))); return H[list(best)]
HC=corners(); print('hazard',HC.round(1).tolist())
A0=np.array([0,1191.]); Y0=np.radians(3.5)
def turn(P,a):       # stack turned by a (deg) in total; the files hold 3.5
    P=np.array(P,float).copy(); t=np.radians(a)-Y0; c,s=np.cos(t),np.sin(t); q=P[:,:2]-A0; P[:,:2]=A0+np.c_[q[:,0]*c+q[:,1]*s,-q[:,0]*s+q[:,1]*c]; return P
def mk(x): return Cam(x[:3],x[3:6]*100,np.exp(x[6])*929,1210,908,605,454,0)
from scipy.optimize import linear_sum_assignment
def solve(yaw=None,use_h=True):
    x0=np.r_[c0.rv,c0.C/100,0.]; free=yaw is None; x0=np.r_[x0,3.5] if free else x0
    def res(x,full=False):
        q=mk(x); a=x[7] if free else yaw; e1=q.pj(turn(rg,a))-Ru; s=q.pj(sc); d=np.linalg.norm(s[:,None]-Su[None],axis=2); i,j=linear_sum_assignment(d); e2=s[i]-Su[j]; H=q.pj(HC); dh=np.linalg.norm(H[:,None]-hu[None],axis=2); a_,b_=linear_sum_assignment(dh); e3=H[a_]-hu[b_]
        if full: return e1,e2,e3
        return np.r_[e1.ravel(),e2.ravel(),e3.ravel(),[(x[6])/.1]]
    s=least_squares(res,x0,loss='soft_l1',f_scale=1.5,x_scale=np.r_[[.05]*3,[1]*3,.1,[1] if free else []]); e=res(s.x,True); J=s.jac; cv=np.linalg.pinv(J.T@J)*max(1,2*s.cost/(len(s.fun)-len(s.x)))
    print('yaw',(round(s.x[7],2),'+-',round(np.sqrt(cv[7,7]),2)) if free else yaw,'cost',round(s.cost,1),'rms px rings %.2f screws %.2f hazard %.2f'%tuple(np.sqrt((k**2).sum(1).mean()) for k in e),'eye',(s.x[3:6]*100).round(0),'f',round(929*np.exp(s.x[6]))); return mk(s.x),e
solve(0.); solve(3.5); c,e=solve(); print([k.round(1).tolist() for k in e]); c.save('o/b01y_fit.npz')
