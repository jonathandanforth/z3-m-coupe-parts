import trimesh,numpy as np,os
from und import seg
D='/home/user/w/d3/stl/'
S={n:trimesh.load(D+n+'.stl') for n in 'front-apron front-apron-right front-panel firewall fender-side-wall fender-side-wall-right rear-inner-fender rear-inner-fender-right left-frame-rail control-box'.split()}
SM=trimesh.util.concatenate(list(S.values()))
C='fender-harness right-harness engine-loom second-loom rail-hose fog-cables front-loom lamp-cable brake-pipe-front-left brake-pipe-front-right brake-pipe-rear-left brake-pipe-rear-right brake-pipe-master-front ac-line ac-line-hose fuel-hose fuel-pipe servo-hose charge-cable purge-valve-hose abs-loom rear-conduit cruise-cable fuse-box-loom control-loom jump-start-cable throttle-cable idle-valve-cable radiator-vent-hose oil-line-hose engine-loom-right right-ribbed-cable right-sensor-branch fender-branch fender-cable ground-wire ground-wire-right secondary-air-hose right-headlight-wires control-box-hose woven-hose'.split()
def loops(m,p,n):
    s=m.section(plane_normal=n,plane_origin=p);return [] if s is None else [np.asarray(e) for e in s.discrete]
def at(m,p,n):
    L=loops(m,p,n);
    if not L:return None
    c=[q[:-1].mean(0) for q in L];e=[np.linalg.norm(k-p) for k in c];i=max([j for j in range(len(L)) if e[j]<min(e)+3],key=lambda j:np.linalg.norm(L[j]-c[j],axis=1).mean());r=np.linalg.norm(L[i]-c[i],axis=1);return c[i],r.mean(),r.min(),r.max()
def grab(name,ax,val,near=None):
    """centre, direction and radius of a cable where it crosses a plane"""
    m=trimesh.load(D+name+'.stl');n=np.zeros(3);n[ax]=1.;p=np.zeros(3);p[ax]=val
    L=loops(m,p,n);c=[q[:-1].mean(0) for q in L]
    if not c:return None
    p=c[0] if near is None else min(c,key=lambda k:np.linalg.norm(k-np.array(near)))
    for _ in range(3):
        a=at(m,p+n*2,n);b=at(m,p-n*2,n)
        if a is None or b is None:break
        d=a[0]-b[0];d/=np.linalg.norm(d);n=d;p=at(m,p,n)[0]
    r=at(m,p,n);return p,n,r[1],r[2],r[3]
def wall(p):
    q,d,t=trimesh.proximity.closest_point(SM,[p]);return q[0],float(d[0]),SM.face_normals[t[0]]
if __name__=='__main__':
    for n in C:
        if not os.path.exists(D+n+'.stl'):print(n,'none');continue
        m=trimesh.load(D+n+'.stl');b=m.bounds;ax=int(np.argmax(b[1]-b[0]));o=[]
        for t in(.2,.5,.8):
            g=grab(n,ax,b[0][ax]+(b[1]-b[0])[ax]*t)
            if g is None:continue
            q,d,_=wall(g[0]);o.append(f"{'xyz'[ax]}={b[0][ax]+(b[1]-b[0])[ax]*t:.0f} c{g[0].round().astype(int).tolist()} r{g[2]:.1f}({g[3]:.1f}-{g[4]:.1f}) wall {d:.0f}")
        print(n,' | '.join(o))
