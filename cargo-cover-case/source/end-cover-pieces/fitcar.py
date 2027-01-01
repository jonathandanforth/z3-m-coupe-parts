import sys,numpy as np,io,contextlib
sys.path.insert(0,'project/w/r');import os;os.chdir('project/w/r')
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
s=open('blk.py').read().split("import pyvista as pv")[0]
g={}
exec(s,g);prb=lambda X:g['pr'](g['v'],X)
import ov;v1=np.load('v1.npy')
prs=lambda X:ov.proj(v1,np.asarray(X,float)) if hasattr(ov,'proj') else ov.pr(v1,np.asarray(X,float))
sil=lambda a,b:(1000+a/3,240+b/3)
L=lambda a,b:(a/2,(b+100)/2);R=lambda a,b:((2700+a-900)/2,(b+20)/2)
# local cover coordinates (outer edge), measured from the pieces
K={'in':(1,-10,-13.5),'pt':(33.5,0,-19.6),'tip':(82,-15,-11),'top':(0,-106,1.5),'step':(22,-5.4,-14.2)}
OBS=[(prs,-1,'in',sil(1270,335)),(prs,-1,'pt',sil(1334,359)),(prs,-1,'tip',sil(1449,326)),(prs,-1,'top',sil(1200,181)),(prs,-1,'step',sil(1322,343)),
(prb,1,'in',L(350,355)),(prb,1,'pt',L(265,385)),(prb,1,'tip',L(131,332)),(prb,1,'top',L(405,163)),
(prb,-1,'in',R(1378,355)),(prb,-1,'pt',R(1470,379)),(prb,-1,'tip',R(1612,312)),(prb,-1,'top',R(1312,150))]
def place(p,X): return Ro.from_euler('xyz',p[3:6],degrees=True).apply(X)+p[:3]
PT=float(sys.argv[1]) if len(sys.argv)>1 else -7.;SG=float(sys.argv[2]) if len(sys.argv)>2 else 2.
IN=np.array([(3,-10,-12),(3,-24.5,-2.6),(3,-39,-.2),(3,-52,.7),(3,-65,1),(3,-88,-.4),(3,-103,-1.8),(3,-116,-4.4),(3,-123,-10),(3,-131,-17.3)])   # inside of the cover at its inner edge
CASE=np.array([(2157,838),(2158.6,846),(2162,848),(2170,855.5),(2199,854.2),(2225,851.9),(2250,847.4),(2270,841.8),(2275,837.6),(2279,823)])
def sec(p):
    q=place(p,IN);return q
def clear(p,full=0):
    q=sec(p)[:,1:];d=[]
    for a in q:   # signed distance to the case outline, wanted 0.5 to 1.5 mm outside
        best=(1e9,0)
        for u,v in zip(CASE,CASE[1:]):
            t=np.clip((a-u)@(v-u)/((v-u)@(v-u)),0,1);c=u+t*(v-u);n=np.array([-(v-u)[1],(v-u)[0]]);n/=np.linalg.norm(n);e=np.linalg.norm(a-c)
            if e<best[0]: best=(e,np.sign((a-c)@n)*e)
        d.append(best[1])
    d=np.array(d);return d if full else np.r_[np.minimum(d-.5,0)*1.5,(d[1:8]-1.5)*.5]
def res(p,full=0):
    r=[]
    for f,sx,k,uv in OBS:
        q=place(p,[K[k]])*[sx,1,1]; o=(f(q)[0]-uv);mm=np.linalg.norm(f(q+[0,0,1])[0]-f(q)[0]);r+=list(o/mm*(1 if full or k!='top' else .25))
    r=np.array(r);return r.reshape(-1,2) if full else np.r_[r,(np.array(p[3:6])-[PT,0,0])/[SG,.7,.7],clear(p)]
o=min((least_squares(res,[533,2284,Z,PT,0,0],loss='soft_l1',f_scale=3) for Z in (845,852,858)),key=lambda q:q.cost)
if __name__=='__main__':
    print('pose',o.x.round(1))
    for a,b in zip(OBS,res(o.x,1)): print(a[2],'silver' if a[0] is prs else 'black',a[1],b.round(1),'mm')
    np.save('project/w/ec/pose.npy',o.x)
    print('gap cover to case',clear(o.x,1).round(1));print(sec(o.x).round(1)[:,1:].tolist())
