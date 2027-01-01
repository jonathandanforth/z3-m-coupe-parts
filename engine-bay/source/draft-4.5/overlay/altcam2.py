import sys;sys.path.insert(0,'work')
import numpy as np,trimesh
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
D='project/w/d3/light/'
a=trimesh.load(D+'alternator.stl').vertices;m=(a[:,0]<150);print('ear',a[m].min(0).round(1),a[m].max(0).round(1))
for n in('alternator-pivot-spacer','alternator-bolt','alternator-pulley','belt-idler','belt-idler-cap','belt-idler-bolt','oil-filter-cap-bolt'):
    b=trimesh.load(D+n+'.stl').bounds;print(n,b.round(1).tolist(),b.mean(0).round(1))
W,H=1536,2048
from altcam import pj
# lid rim circle from the mesh: widest ring
v=trimesh.load(D+'oil-filter-cap.stl').vertices
ax=trimesh.load(D+'oil-filter-cap-bolt.stl').vertices;u,s,w=np.linalg.svd(v-v.mean(0));n=w[2]*np.sign(w[2][2]);print('lid axis',n.round(3))
c=v.mean(0);r=np.linalg.norm(np.cross(v-c,n),axis=1);k=r>r.max()-1;h=(v-c)@n;print('rim r',r.max().round(1),'h',h[k].min().round(1),h[k].max().round(1),h.min().round(1),h.max().round(1))
e1=np.cross(n,(0,1,0));e1/=np.linalg.norm(e1);e2=np.cross(n,e1);t=np.linspace(0,2*np.pi,721)
def ring(rr,hh):return c+hh*n+rr*(np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2)
RIM=ring(r.max(),h[k].mean())
rimpx=np.array([(389,745),(376,650),(376,835),(330,935),(250,1010),(170,1045),(85,1061),(85,446),(200,480),(260,520)],float)  # outer lip of the lid
import sys as _s
def res(q,full=False):
    p=pj(q,RIM);d=p-pj(q,[c+h[k].mean()*n]);o=[]
    for u in rimpx:
        dd=p-u;i=np.argmin((dd**2).sum(1));o.append(np.linalg.norm(dd[i])*np.sign(np.dot(dd[i],d[i])))
    S=[((133,-233.5,528),(602,None)),((222,-250,490),(904,None)),((182.5,-246,528.5),(771,None)),((102.5,-246,528.5),(477,None)),((142.5,-260.3,528.5),(None,1191)),((142.5,-232.3,528.5),(None,1095)),((222,-264,490),(None,1191))]
    P=pj(q,[s[0] for s in S])
    for s,x in zip(S,P):o.append((x[0]-s[1][0]) if s[1][0] is not None else x[1]-s[1][1])
    return np.r_[o,(q[0]-1550)/20] if not full else (o[:len(rimpx)],[(s,round(z,1)) for s,z in zip(S,o[len(rimpx):])])
if __name__=='__main__':
    q0=np.load('work/camalt0.npy')[:7];q0=np.r_[1550,q0[1:4],150,-215,964];b=None
    for d in np.random.default_rng(1).normal(0,.06,(24,3)):
        s=least_squares(res,q0+np.r_[0,d,0,0,0],x_scale=[100,.1,.1,.1,30,30,50],loss='soft_l1',f_scale=5)
        if b is None or s.cost<b.cost:b=s
    q=b.x;print(b.cost.round(1),q.round(3));A,B=res(q,1);print(np.round(A,1));[print(x) for x in B];np.save('work/camalt1.npy',np.r_[q,0])
