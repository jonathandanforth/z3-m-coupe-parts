"""where each kept draft 2.1 part goes in the new frame, as a 3x4 matrix on base-moved coordinates"""
import numpy as np,trimesh,os,json,sys
sys.path.insert(0,'/home/user/w/s2')
from lm import W
from cmp import reg
B=np.load('/home/user/w/s2/base.npz');BR,Bt=B['R'],B['t'];CAR='/home/user/w/cad/car/'
_m={}
def old(n):
    if n not in _m:m=trimesh.load(CAR+n+'.stl');m.vertices=m.vertices@BR.T+Bt;_m[n]=m
    return _m[n]
SHEET='''camber-* strut-* hood-stop headlight-* fender-knob panel-bushing panel-plug-* panel-bolt panel-bolt-front panel-clip-* latch-pad ground-stud ground-wire ground-terminal warning-label* paint-plate*
 fender-harness fender-cable fender-branch harness-* lamp-cable fog-cables apron-nut airbox-tab'''.split()
RIGHT='paint-plate*'.split()       # sits on the right half: mirror the warp
def hit(m,x,y,z0=1200):
    l,_,_=m.ray.intersects_location(np.c_[x,y,np.full(len(x),z0)],np.tile([0,0,-1.],(len(x),1)),multiple_hits=False) if 0 else (None,None,None)
def top(m,x,y):
    """upper surface height of a sheet mesh at plan points"""
    from scipy.interpolate import LinearNDInterpolator as LI
    if not hasattr(m,'_li'):
        k=m.face_normals[:,2]>.05;i=np.unique(m.faces[k]);m._li=LI(m.vertices[i,:2],m.vertices[i,2])
    return m._li(np.c_[x,y])
def like(n,L):return any(n==p or (p.endswith('*') and n.startswith(p[:-1])) for p in L)
def warp(p,right=False):
    q=p.copy()
    if right:q[:,0]*=-1
    r=W(q);oa,op=old('front-apron'),old('front-panel');na=trimesh.load('/home/user/w/cad3/out/front-apron.stl') if 'na' not in _m else _m['na'];np_=trimesh.load('/home/user/w/cad3/out/front-panel.stl') if 'np' not in _m else _m['np'];_m['na'],_m['np']=na,np_
    a=top(na,r[:,0],r[:,1])-top(oa,q[:,0],q[:,1]);b=top(np_,r[:,0],r[:,1])-top(op,q[:,0],q[:,1]);d=np.where(np.isfinite(b)&(q[:,1]<-300),b,a);o=np.c_[r,d]
    if right:o[:,0]*=-1
    return o
def fit(p,q,kind):
    a,b=p.mean(0),q.mean(0)
    if kind=='t':M=np.eye(3)
    elif kind=='r':
        U,_,V=np.linalg.svd((p-a).T@(q-b));M=(V.T@np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))])@U.T)
    else:M=np.linalg.lstsq(np.c_[p-a],q-b,rcond=None)[0].T
    return np.c_[M,b-M@a]
HAND={}   # name or prefix*: (dx,dy,dz)
exec(open('/home/user/w/s2/hand.py').read()) if os.path.exists('/home/user/w/s2/hand.py') else None
def move(n):
    for k,v in HAND.items():
        if like(n,[k]):
            if len(v)==3:return np.c_[np.eye(3),np.array(v,float)]
            a=np.radians(v[3]);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);c=np.array([v[4],v[5],0.]);return np.c_[R,c-R@c+np.array(v[:3],float)]
    if like(n,SHEET):
        m=old(n);p=m.vertices;p=p[np.random.default_rng(1).permutation(len(p))[:400]];o=warp(p,False);k=np.isfinite(o[:,2]);sz=np.ptp(m.vertices,0).max()
        if k.sum()<8:
            c=np.array([m.bounds.mean(0)]);c=np.repeat(c,8,0)+np.random.default_rng(0).normal(0,14,(8,3));o=warp(c,False);k=np.isfinite(o[:,2]);dz=np.median(o[k,2]) if k.any() else 0;return np.c_[np.eye(3),np.r_[np.median(o[:,:2]-c[:,:2],0),dz]]
        q=np.c_[o[:,:2],p[:,2]+np.where(k,o[:,2],0)];md=np.median(o[k,2]);q[:,2]=p[:,2]+np.where(k,np.clip(o[:,2],md-12,md+12),md)
        if n in('fender-harness','fender-branch','fender-cable'):q[:,2]+=3.5
        return fit(p,q,'t' if sz<75 else 'r' if sz<160 or 'headlight-h' in n else 'a')
    return None
if __name__=='__main__':
    for n in reg():
        M=move(n)
        if M is not None:c=old(n).bounds.mean(0);print(f'{n:28s}',(M[:,:3]@c+M[:,3]-c).round(1),c.round())
