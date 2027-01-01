"""4.6: crankcase vent pipe with its quick lock, elbow and bellows, and the ribbed conduit behind the camshaft adjuster.
Center lines solved from four photos (work/sfm/ventc.py, cond.py), master heights + 10. From X 37 to 90 it takes the way of a piece the scan shows (the former oil-line-hose). Hidden: everything after that."""
import numpy as np,trimesh,manifold3d as M,sys
from scipy.interpolate import PchipInterpolator as PC,CubicSpline as CS
N='project/w/s2/t46/n46/';D='project/w/d3/'
def line(P,step=.5):
    P=np.array(P,float)+[0,0,10];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5)];c=CS(d,P);q=c(np.linspace(0,d[-1],6000));s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.linspace(0,s[-1],int(s[-1]/step)+1);return np.c_[[np.interp(u,s,q[:,k]) for k in range(3)]].T,u
def frames(p):
    t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];a=np.array([0,0,1.])-t[0]*t[0,2];a/=np.linalg.norm(a);A=[a]
    for k in range(1,len(p)):a=A[-1]-t[k]*(A[-1]@t[k]);A.append(a/np.linalg.norm(a))
    A=np.array(A);return t,A,np.cross(t,A)
def tube(p,r,n):
    t,A,B=frames(p);w=np.linspace(0,2*np.pi,n,endpoint=False);V=(p[:,None]+r[:,None,None]*(np.cos(w)[None,:,None]*A[:,None]+np.sin(w)[None,:,None]*B[:,None])).reshape(-1,3);m=len(p);F=[]
    i=np.arange(m-1)[:,None]*n+np.arange(n);j=np.arange(m-1)[:,None]*n+(np.arange(n)+1)%n;F=np.vstack([np.c_[i.ravel(),j.ravel(),(j+n).ravel()],np.c_[i.ravel(),(j+n).ravel(),(i+n).ravel()]])
    V=np.vstack([V,p[:1],p[-1:]]);k=np.arange(n);F=np.vstack([F,np.c_[np.full(n,m*n),(k+1)%n,k],np.c_[np.full(n,m*n+1),(m-1)*n+k,(m-1)*n+(k+1)%n]])
    g=trimesh.Trimesh(V,F);g=g if g.volume>0 else trimesh.Trimesh(V,F[:,::-1]);return M.Manifold(M.Mesh(np.asarray(g.vertices,'f4'),np.asarray(g.faces,'u4')))
def near(p,x):return int(np.abs(p[:,0]-x).argmin())
def ribs(u,a,b,pitch,lo,hi):return np.where((u>=a)&(u<=b),lo+(hi-lo)*(.5-.5*np.cos(2*np.pi*(u-a)/pitch))**.8,0)
def out(k,n,cap=17500):
    k=k.simplify(.004)
    for d,c in((N+'light/',60000),(N,cap)):
        e=.006;q=k
        while q.num_tri()>c:q=k.simplify(e);e*=1.25
        g=q.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);m.export(d+n+'.stl');m=trimesh.load(d+n+'.stl');m.export((D+'light/' if 'light' in d else D+'stl/')+n+'.stl');print(n,len(m.faces),m.is_watertight,round(m.volume/1e3,1),len(q.decompose()))
# ---- vent pipe
P=[(-95,-158,758.5),(-76,-155.2,758.6),(-57,-152.6,758.6),(-42,-151.6,757.9),(-29,-151,755.2),(-17.9,-148.6,749.6),(-8.2,-144.4,741.8),(1.4,-137.9,731.8),(11.1,-130,719.9),(20.7,-121,706.8),(30.4,-111.5,692.9),(40,-102,679),(51,-91,668),(63,-77,657.5),(74,-58,649),(81,-34,640),(85,0,632),(88,50,624),(88.5,112,619)]
p,u=line(P);S=lambda x:u[near(p,x)]
r=PC([0,S(-62),S(-61.5),S(-57),S(-56.5),S(-35),S(-32.5),S(-30.5),S(-29),S(-27),S(-25),S(-23),S(-21),u[-1]-26,u[-1]-24,u[-1]],[9.6,9.6,12.4,12.4,11.1,11.1,10.2,10.2,9.4,10.1,9.2,9.8,8.5,8.5,9.8,9.8])(u)
b=S(1.4);r=np.maximum(r,ribs(u,b-9,b+9,3.6,8.5,10.8));e=u[-1]-60;r=np.maximum(r,ribs(u,e-9,e+9,3.6,8.5,10.8))
o=tube(p,r,72);i=tube(np.vstack([p[0]-(p[1]-p[0]),p,p[-1]+(p[-1]-p[-2])]),np.r_[r[0]-2.2,np.maximum(np.minimum(r-1.8,8.),6.6),r[-1]-2.2],48);k=o-i
t,A,B=frames(p);j=near(p,-52)
for w in(35,215):                                                            # two snap arms of the quick lock with their catches
    w=np.radians(w)
    for L,h,wd,c in((16,2.2,8,0),(3,3.4,8,6.5)):
        R=np.eye(4);d=np.cos(w)*A[j]+np.sin(w)*B[j];R[:3,0]=t[j];R[:3,1]=np.cross(d,t[j]);R[:3,2]=d;R[:3,3]=p[j]+d*(10.9+h/2)+t[j]*(c-1);q=trimesh.creation.box((L,wd,h),transform=R);k=k+M.Manifold(M.Mesh(np.asarray(q.vertices,'f4'),np.asarray(q.faces,'u4')))
out(k,'vent-pipe')
# ---- ribbed conduit out of the injector channel
Q=[(-58,-133,741),(-52,-131.8,729),(-45,-133,717.4),(-37.5,-133.6,705.9),(-30,-129,689.6),(-23.5,-120.5,670),(-20,-116.5,654)]
p,u=line(Q);r=np.maximum(np.full(len(u),5.4),ribs(u,4,u[-1]-4,3.4,5.4,6.5));out(tube(p,r,48)-tube(np.vstack([p[0]-(p[1]-p[0]),p,p[-1]+(p[-1]-p[-2])]),np.full(len(p)+2,4.4),32),'front-conduit')

# ---- the oil line's last piece: from its nut straight to the hose that comes round the filter (was led up to the head by guess)
import sys;sys.path.insert(0,'project/w/s2/t46');_a=sys.argv;sys.argv=['x'];from field46 import TE;sys.argv=_a
h=trimesh.load('project/w/d3_451/stl/oil-line-hose.stl');H=TE(np.asarray(h.vertices))-[0,0,10];l=trimesh.load(D+'stl/cam-adjuster-line.stl').vertices-[0,0,10]
t=trimesh.load(D+'stl/oil-line-nut.stl').vertices-[0,0,10];c0=t.mean(0);w=np.linalg.svd(t-c0,full_matrices=False)[2][0];w=w if w[2]>0 else -w;a=(t-c0)@w;A=c0+w*a.max()
e=l[l[:,0]>l[:,0].max()-1.5];Bp=(e.min(0)+e.max(0))/2;f=l[(l[:,0]<l[:,0].max()-9)&(l[:,0]>l[:,0].max()-11)];g=(f.min(0)+f.max(0))/2;v=(Bp-g)/np.linalg.norm(Bp-g);print('nut end',A.round(1),'dir',w.round(2),'line end',Bp.round(1),'dir',v.round(2),'nut radius',np.linalg.norm((t-c0)-np.outer(a,w),axis=1).max().round(1))
L=np.linalg.norm(A-Bp);q=np.linspace(0,1,40)[:,None];P0,P1,P2,P3=A-w*4,A+w*L*.45,Bp+v*L*.45,Bp-v*3;C=(1-q)**3*P0+3*(1-q)**2*q*P1+3*(1-q)*q*q*P2+q**3*P3
p,u=line(C[::4]);out(tube(p,np.full(len(u),7.4),64)-tube(np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]),np.full(len(p)+2,4.4),48),'oil-line-hose')
