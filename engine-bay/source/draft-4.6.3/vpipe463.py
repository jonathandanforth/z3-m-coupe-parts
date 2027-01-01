"""steel vacuum pipe led round the head's redrawn front corner and over its coolant elbow; same diameter, same ends"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from scipy.sparse.csgraph import dijkstra
from scipy.interpolate import splprep,splev
from scipy.ndimage import gaussian_filter1d as gf
from lo import lo
from headfin_mm import mm
from sdfkit import man,unman,decimate
t=lo('vacuum-pipe');t.merge_vertices();V=t.vertices
i0=int(np.argmax(V[:,2]));G=t.edges_sparse.tocsr().astype(float);e=t.edges_unique;import scipy.sparse as sp
w=np.linalg.norm(V[e[:,0]]-V[e[:,1]],axis=1);G=sp.coo_matrix((w,(e[:,0],e[:,1])),(len(V),)*2).tocsr();G=G+G.T
d=dijkstra(G,indices=i0);i1=int(np.argmax(np.where(np.isfinite(d),d,0)));d=dijkstra(G,indices=i1);L=d.max()
C=np.array([V[abs(d-s)<4].mean(0) for s in np.arange(6,L-5,6)]);r=np.median([np.linalg.norm(V[abs(d-s)<1.5]-V[abs(d-s)<1.5].mean(0),axis=1).mean() for s in np.arange(20,L-20,15)])
print('length',round(L),'r',r.round(2));np.set_printoptions(suppress=True,linewidth=200)
H=trimesh.load('work/p463/head_full.stl');h=man(H)
# new route, by hand: over the coolant elbow on the intake side, round the tower on the exhaust side (u, q, h)
j0=int(np.argmin(np.linalg.norm(C-(288,125,290),axis=1)));k0=int(np.argmin(np.linalg.norm(C-(312,-52,318),axis=1)));k1=int(np.argmin(np.linalg.norm(C-(192,-151,330),axis=1)))
A_=[(188,147.5,252.5),(197,144,256),(210,140.5,260),(228,139,265),(246,139.5,272),(260,139,280),(273,134,286)];B_=[(305.5,-68,301),(298,-86,290),(288,-106,283),(277,-126,279),(264,-139,277),(248,-143.5,277.5),(231,-144,283),(217,-145.5,294),(204,-148.5,311)]
C=np.vstack([A_,C[j0:k0+1],B_,C[k1:]])
C=np.vstack([C,V[abs(d-L)<1.5].mean(0)[None]])
tck,_=splprep(C.T,s=len(C)*.25);P=np.array(splev(np.linspace(0,1,260),tck)).T
T_=np.gradient(P,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];u=np.cross(T_[0],[0,0,1.]);u/=np.linalg.norm(u);R=[]
N=28
for p,a in zip(P,T_):
    u=u-a*(u@a);u/=np.linalg.norm(u);v=np.cross(a,u);an=np.linspace(0,2*np.pi,N,endpoint=False);R.append(p+r*(np.cos(an)[:,None]*u+np.sin(an)[:,None]*v))
R=np.array(R);m=len(P);F=[]
for i in range(m-1):
    for k in range(N):a,b=i*N+k,i*N+(k+1)%N;F+=[(a,b,b+N),(a,b+N,a+N)]
A=np.vstack([R.reshape(-1,3),P[:1],P[-1:]]);n0=m*N
for k in range(N):F+=[(n0,(k+1)%N,k),(n0+1,(m-1)*N+k,(m-1)*N+(k+1)%N)]
q=trimesh.Trimesh(A,F,process=False);q=q if q.volume>0 else trimesh.Trimesh(A,np.array(F)[:,::-1],process=False)
print(q.is_watertight,len(q.faces),q.bounds.round(0).tolist(),'head',round((man(q)^h).volume(),1))
q.export('work/p463/light/vacuum-pipe.stl');q.export('work/p463/stl/vacuum-pipe.stl');np.save('work/p463/vpipe.npy',P)
K=man(q)
# last piece of the vacuum hose follows the pipe's new end
y=lo('vacuum-hoses');W=y.vertices;k=(W[:,0]>128)&(W[:,2]<262)&(W[:,1]<175)
OC=np.array([(128,173,226),(145,162,226),(173,141.7,224),(199,131.7,221)],float);NC=np.array([(128,173,226),(145,164,230),(170,156,243),(192,146,254)],float)
tt=np.interp(W[k,0],OC[:,0],[0,1,2,3]);W[k]+=np.array([np.interp(tt,[0,1,2,3],gg) for gg in (NC-OC).T]).T
for d_ in('stl','light'):
    y=trimesh.load('project/w/d3/%s/vacuum-hoses.stl'%d_);from lo import L;y.vertices=L(y.vertices);W=y.vertices.copy();k=(W[:,0]>128)&(W[:,2]<262)&(W[:,1]<175)
    c=np.array([np.interp(W[k,0],OC[:,0],OC[:,i]) for i in range(3)]).T;tt=np.interp(W[k,0],OC[:,0],[0,1,2,3]);n_=np.array([np.interp(tt,[0,1,2,3],NC[:,i]) for i in range(3)]).T;dv=W[k]-c
    def tang(Q,t):
        g=np.gradient(Q,axis=0);g/=np.linalg.norm(g,axis=1)[:,None];g=np.array([np.interp(t,[0,1,2,3],g[:,i]) for i in range(3)]).T;return g/np.linalg.norm(g,axis=1)[:,None]
    a_,b_=tang(OC,tt),tang(NC,tt);x_=np.cross(a_,b_);co=(a_*b_).sum(1)[:,None];W[k]=n_+dv*co+np.cross(x_,dv)+x_*(x_*dv).sum(1)[:,None]/(1+co)
    z=trimesh.Trimesh(W,y.faces,process=False);print('hoses',d_,k.sum(),z.is_watertight,round(y.volume),round(z.volume),'pipe',round((mm(z)^K).volume()),'head',round((mm(z)^h).volume()));z.export('work/p463/%s/vacuum-hoses.stl'%d_)
for n in sorted(f[:-4] for f in os.listdir('project/w/d3/stl')):
    if n in('vacuum-pipe','cylinder-head'):continue
    f='work/p463/stl/%s.stl'%n
    try:x=trimesh.load(f) if os.path.exists(f) else lo(n)
    except Exception:continue
    if (x.bounds[0]>q.bounds[1]).any() or (x.bounds[1]<q.bounds[0]).any():continue
    try:v=(mm(x)^K).volume()
    except Exception as ex:print(n,ex);continue
    if v>.5:print('  hits',n,round(v,1))
