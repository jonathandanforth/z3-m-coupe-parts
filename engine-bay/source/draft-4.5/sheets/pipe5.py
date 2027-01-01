"""coolant pipe under the intake after the photo of the front of the engine: black tube pressed into the timing case, two bends 67 mm apart, a clip welded on.
How far it is turned round its own socket is not visible: the angle that clears block, head, intake support and starter was taken."""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
from ef2 import W,Fw,Q,H
from scipy.interpolate import PchipInterpolator as PI
def sweep(c,r,n=40):
    """tube along points c with radius r (number or one per point), closed ends"""
    c=np.asarray(c,float);r=np.broadcast_to(np.asarray(r,float),len(c));T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (0,1.,0));v=[]
    for i in range(len(c)):
        N=N-(N@T[i])*T[i];N/=np.linalg.norm(N);B=np.cross(T[i],N);a=np.linspace(0,2*np.pi,n,endpoint=False);v.append(c[i]+r[i]*(np.cos(a)[:,None]*N+np.sin(a)[:,None]*B))
    m=len(c);i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');a=(i*n+j).ravel();b=(i*n+(j+1)%n).ravel();f=np.r_[np.c_[a,b,b+n],np.c_[a,b+n,a+n]];J=np.arange(n);K=m*n
    f=np.r_[f,np.c_[np.full(n,K),(J+1)%n,J],np.c_[np.full(n,K+1),(m-1)*n+J,(m-1)*n+(J+1)%n]];t=trimesh.Trimesh(np.vstack([*v,c[0],c[-1]]),f,process=False);t.invert() if t.volume<0 else None;return t
def lo(n):
    import os;f=f'work/n45/fine/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl';m=trimesh.load(f);m.vertices=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H];m.invert() if m.volume<0 else None;return m
if __name__=='__main__':
    A=np.radians(10.);u=np.array([-337,-300,-250,-200,-150,-100,-65,-27,11,39,56,73,93,115,137,160,182,213.]);o=np.array([0,0,0,0,0,66,67,67,67,67,63.5,54,37,20,6,0,0,0.])
    q=112+o*np.cos(A);h=201+o*np.sin(A);k=u<=-150;q[k]=np.interp(u[k],[-337,-300,-250,-200,-150],[130.7,132.5,141,155,169]);h[k]=np.interp(u[k],[-337,-300,-250,-200,-150],[241.8,239.5,234,226,218.5])
    t=np.linspace(-337,213,260);c=np.c_[t,PI(u,q)(t),PI(u,h)(t)];r=np.interp(t,[-337,-118,-104,213],[8.3,8.3,12.,12.]);k=man(sweep(c,r))-man(sweep(np.r_[[c[0]-(3,0,0)],c,[c[-1]+(3,0,0)]],np.r_[r[0],r,r[-1]]-1.3))
    # clip: a strap round the tube with a holed tab
    i=np.argmin(np.abs(t-104));p=c[i];d=(c[i+3]-c[i-3]);d/=np.linalg.norm(d);n=np.array((0,-.55,-.83));n-=d*(n@d);n/=np.linalg.norm(n);b=np.cross(d,n);T=np.eye(4);T[:3,:3]=np.c_[n,b,d];T[:3,3]=p
    B=lambda x0,x1,y0,y1,z0,z1:M.Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0));cy=lambda x,y,r_,z0,z1:M.Manifold.cylinder(z1-z0,r_,r_,40).translate((x,y,z0))
    st=cy(0,0,14.2,-8,8)-cy(0,0,12.01,-9,9);tab=(B(10,31,-1.2,1.2,-8,8)+M.Manifold.cylinder(2.4,8,8,40).rotate((90,0,0)).translate((31,1.2,0)))-M.Manifold.cylinder(8,3.4,3.4,32).rotate((90,0,0)).translate((31,4,0))-cy(0,0,12.01,-9,9);k=k+(st+tab).transform(T[:3])
    m=big(unman(k));m.export('work/lo_heater-return-pipe.stl');save(tocar(m),'heater-return-pipe',14000,fine=40000)
    b_=man(lo('heater-return-pipe-branch'));b_=b_-man(sweep(c,r+.02));m=big(unman(b_));print('branch',m.bounds.round(0).tolist());m.export('work/lo_heater-return-pipe-branch.stl');save(tocar(m),'heater-return-pipe-branch',8000,fine=12000)
