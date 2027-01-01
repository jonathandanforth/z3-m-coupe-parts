"""4.6: rim of the control unit box raised to the seal line measured in four photos (boxfit.py). After move46/trim46; works on d3 in place, originals kept in box0/"""
import sys,os,shutil,json,numpy as np,trimesh
from scipy.spatial import cKDTree
D='project/w/d3/';B='project/w/s2/t46/box0/';z=np.load('project/w/s2/t46/boxfit.npz');S,K=z['S'],z['K']
s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S,axis=0),axis=1))]
T=np.gradient(S[:,:2],axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
# offset at each old point: on the legs at the same y, on the front run at the same x, blended by direction
i0=int(np.argmin(S[:,0]+S[:,1]*.9+(S[:,0]>-600)*999));legR=slice(0,i0);mid=int(np.argmin(abs(S[:,0]+470)+(S[:,1]>260)*999))
k0=int(np.argmin(K[:,0]+K[:,1]*.9+(K[:,0]>-600)*999));km=int(np.argmin(abs(K[:,0]+470)+(K[:,1]>260)*999))
def at(P,ax,v):o=np.argsort(P[:,ax]);return np.c_[[np.interp(v,P[o,ax],P[o,k]) for k in range(3)]].T
O=np.zeros_like(S);a=at(K[:k0+1],1,S[:,1]);b=at(K[k0:],0,S[:,0]) ;c=at(K[km:],1,S[:,1])
for i in range(len(S)):
    if i<=i0:w=np.clip((S[i,1]-S[i0,1])/45,0,1);O[i]=w*(a[i]-S[i])+(1-w)*(K[k0]-S[i0])
    elif i<=mid:w=np.clip(s[i]-s[i0],0,45)/45;O[i]=w*(b[i]-S[i])+(1-w)*(K[k0]-S[i0])
    else:
        w=np.clip((s[i]-s[mid])/110,0,1);O[i]=w*(c[i]-S[i])+(1-w)*(b[i]-S[i])
e=S[:,1];f=np.ones(len(S));m=np.arange(len(S))>mid;f[m]=np.clip((520-e[m])/110,0,1);q=np.arange(len(S))<i0;f[q]=np.clip((555-e[q])/90,0,1);O*=f[:,None]
from scipy.ndimage import gaussian_filter1d as g1
O=np.c_[[g1(O[:,k],5,mode='nearest') for k in range(3)]].T;t=cKDTree(S[:,:2])
if '-v' in sys.argv:
    for i in range(0,260,13):print(S[i].round(0),O[i].round(1))
def field(V,deep,ex=None):
    """V in my frame; deep = how far below the rim the move fades out"""
    P=V-[0,0,10];d,i=t.query(P[:,:2],k=6);w=1/(d+2)**2;w/=w.sum(1)[:,None];o=(O[i]*w[...,None]).sum(1);zr=(S[i,2]*w).sum(1);d=d[:,0]
    a=np.clip(1-(d-14)/36,0,1);a=a*a*(3-2*a);h=np.clip(1-(zr-6-P[:,2])/deep,0,1);h=h*h*(3-2*h);return (o if ex is None else o+ex)*(a*h)[:,None]
N={'control-box-seal':1e6,'control-box':190,'control-box-liner':190,'fender-side-wall-right':110,'control-box-connectors':1e6}
X={'control-box-connectors':(-7.,0,-2.)}
if __name__=='__main__':
    for n,deep in N.items():
        for k in('stl/','light/'):
            os.makedirs(B+k,exist_ok=True);f=B+k+n+'.stl'
            if not os.path.exists(f):shutil.copyfile(D+k+n+'.stl',f)
            m=trimesh.load(f);V=np.asarray(m.vertices);u=field(V,deep,np.array([-6.,0,0]) if n=='control-box-liner' else None)+X.get(n,(0,0,0));m.vertices=V+u;m.export(D+k+n+'.stl');w=trimesh.load(D+k+n+'.stl');print(n,k,'moved',(np.linalg.norm(u,axis=1)>.5).sum(),'of',len(V),'max',np.abs(u).max(0).round(1),w.is_watertight,len(w.faces))

    # relay box 5 mm further in, as its lid lies in the photo from the front right; everything that sits in it goes along
    names=[f[:-4] for f in os.listdir(D+'stl') if f.endswith('.stl')];b=trimesh.load((B if os.path.exists(B+'stl/relay-box.stl') else D)+'stl/relay-box.stl').bounds;L=['relay-box','relay-latch']
    for n in names:
        q=trimesh.load((B if os.path.exists(B+'stl/'+n+'.stl') else D)+'stl/'+n+'.stl').bounds
        if n not in L and (q[0]>b[0]-[3,3,25]).all() and (q[1]<b[1]+[3,3,8]).all():L.append(n)
    L.append('washer-hose-main');print(L)
    for n in L:
        for k in('stl/','light/'):
            f=B+k+n+'.stl'
            if not os.path.exists(f):shutil.copyfile(D+k+n+'.stl',f)
            m=trimesh.load(f);V=np.asarray(m.vertices)
            if n=='washer-hose-main':d=np.linalg.norm(V-[-699,219,765],axis=1);V=V+np.exp(-(d/42)**2)[:,None]*[-15,-9,0]
            else:V=V+[5,0,0]
            m.vertices=V;m.export(D+k+n+'.stl')
    # skirt and wall leave room for what passes through or lies against them
    sys.argv=['x','12'];sys.path.insert(0,'project/w/s2/t46');import trim46,manifold3d as M
    for n,c in(('control-box-seal',['duct-bellows','duct-hose']),('control-box',['duct-bellows','ac-liquid-hose']),('control-unit-bracket',['fender-side-wall-right','control-box-seal'])):
        for k in('stl/','light/'):
            f=B+k+n+'.stl'
            if not os.path.exists(f):shutil.copyfile(D+k+n+'.stl',f)
            a=trim46.load(D+k+n+'.stl')[0];v=a.volume();nc=len(a.decompose())
            for q in c:a=a-trim46.grow(trim46.load(D+'light/'+q+'.stl')[0])
            r=sorted(a.decompose(),key=lambda x:-x.volume());a=M.Manifold.batch_boolean([x for x in r if x.volume()>30][:max(nc,1)],M.OpType.Add).simplify(.004);e=.006
            while True:
                g=a.to_mesh();trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts).export(D+k+n+'.stl');m=trimesh.load(D+k+n+'.stl')
                if m.is_watertight and (k!='stl/' or len(m.faces)<19500) or e>.2:break
                a=a.simplify(e);e*=1.3
            print(n,k,'cut',round(v-a.volume()),'pieces',nc,len(r),len(m.faces),m.is_watertight)
