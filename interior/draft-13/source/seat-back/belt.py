"""Draft 13.9: seat belt webbing. Seen from the side it follows the three photos as one smooth curve (within about 1 cm); seen from the front it runs tight from the upper guide to the lower anchor and only bends where it leans on the seat's side. Before, the band snaked by 1 to 2 cm. Safety part, display only."""
import sys; sys.path.insert(0,'work/w/build')
from base import *; from organic import *; import trimesh, numpy as np; from surfmesh import fmesh
from build123d import *
A='work/w/c13/all/'; D='work/w/c13/new/'; bp=np.load('work/w/raw/belt_path.npy'); old=trimesh.load('work/w/c13/out138/seat_belt_webbing.stl')
V=np.array(old.vertices); def_=lambda p,n:V[np.abs((V-p)@n)<3]
t0=(bp[1]-bp[0])/np.linalg.norm(bp[1]-bp[0]); t1=(bp[-1]-bp[-2])/np.linalg.norm(bp[-1]-bp[-2])
def wid(p,t): q=V[np.linalg.norm(V-p,axis=1)<26]; q=q[np.abs((q-p)@t)<4]; w=np.linalg.svd(q-q.mean(0))[2][0]; return w
q_=old.section([0,0,1],[0,0,880]).vertices; w0=np.linalg.svd(q_-q_.mean(0))[2][0]; w0*=np.sign(w0[1]); w1=wid(bp[-1],t1); w1*=np.sign(w1[1]); print('ends',bp[0].round(1),bp[-1].round(1),'width',w0.round(2),w1.round(2))
# first 30 mm: out of the guide as before, then straight
S=[trimesh.load(A+n+'.stl') for n in('seat_backrest','seat_cushion','seat_side_cover_outer','seat_side_cover_lower')]
p0,p1=bp[0],bp[-1]; N=61; f=np.linspace(0,1,N); C=p0+(p1-p0)*f[:,None]
Q=np.array([(1938,800),(1920,740),(1870,675),(1828,606),(1794,553),(1757,497),(1725,439),(1708,398)],float)           # side view: places read from the photos
zq=(p0[2]-Q[:,1])/(p0[2]-p1[2]); B=np.c_[zq*(1-zq),zq*(1-zq)*(1-2*zq),zq**2*(1-zq)**2]; r=Q[:,0]-(p0[1]+(p1[1]-p0[1])*zq); k_=np.linalg.lstsq(B,r,rcond=None)[0]; print('side view against the photo places',(B@k_-r).round(1))
C[:,1]+=np.c_[f*(1-f),f*(1-f)*(1-2*f),f**2*(1-f)**2]@k_
def outer(p,w):          # how far out the seat reaches across the band's width here
    x=-1e9
    for a in(-23,-12,0,12,23):
        q=p+w*a
        for m in S:
            l,_,_=m.ray.intersects_location([[800.,q[1],q[2]]],[[-1.,0,0]])
            if len(l): x=max(x,l[:,0].max()-w[0]*a)
    return x
sm=lambda q:q*q*(3-2*q); W=[]
for k in range(N): tw=sm(max(f[k]-.15,0)/.85); w=w0*(1-tw)+w1*tw; t=C[min(k+1,N-1)]-C[max(k-1,0)]; t/=np.linalg.norm(t); w-=t*(w@t); W.append(w/np.linalg.norm(w))
ob=np.array([outer(C[k],W[k]) for k in range(N)])+2.5; ob[[0,-1]]=-1e9; L=np.linalg.norm(p1-p0)*f
H=[(L[0],C[0,0])]                       # the first 10 cm hang straight down, clear of the pillar trim's edge; then a tight string over the seat: upper hull of both ends and the seat's side
K0=10; P=[(L[K0],C[0,0]-1.)]+[(L[k],ob[k]) for k in range(K0+1,N-1) if ob[k]>0]+[(L[-1],C[-1,0])]; H=[]
for q in P:
    while len(H)>1 and (H[-1][0]-H[-2][0])*(q[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(q[0]-H[-2][0])>=0: H.pop()
    H.append(q)
H=np.array([(L[0],C[0,0])]+H); print('bends at',[(round(a),round(b,1)) for a,b in H],'straight line there',np.interp(H[:,0],L,C[:,0]).round(1)); x=np.interp(L,H[:,0],H[:,1])
from scipy.ndimage import gaussian_filter1d as g1
e=x-C[:,0]; e=g1(np.pad(e,12,mode='reflect',reflect_type='odd'),2.)[12:-12]; C[:,0]+=e; C[0],C[-1]=p0,p1
R=[]; 
for k in range(0,N,3):
    t=C[min(k+1,N-1)]-C[max(k-1,0)]; t/=np.linalg.norm(t); w=W[k]-t*(W[k]@t); w/=np.linalg.norm(w); n=np.cross(t,w); R.append([C[k]+w*a+n*b for a,b in((-23,-.7),(23,-.7),(23,.7),(-23,.7))])
R=np.array(R); e4=[Edge.make_spline([Vector(*map(float,p)) for p in R[:,j]]) for j in range(4)]; F=[]
for j in range(4): F.append(Face.make_surface_from_curves(e4[j],e4[(j+1)%4]) if hasattr(Face,'make_surface_from_curves') else Shell.make_loft([e4[j],e4[(j+1)%4]],True).faces()[0])
F+=[Face(Wire.make_polygon([Vector(*map(float,p)) for p in R[i]],close=True)) for i in(0,-1)]
s=Solid(Shell(F)); s=s if s.volume>0 else Solid(Shell([-q for q in F])); g=import_step(A+'belt_guide.step').solids(); print('solid',s.is_valid,round(s.volume)); 
c=s
for q in g: c=c-q
c=max(c.solids(),key=lambda q:q.volume); print('cut at the guide',c.is_valid,round(c.volume)); n='seat_belt_webbing'; c.label=n; export_step(c,D+n+'.step'); b=import_step(D+n+'.step'); m=fmesh(b,.05,.15); m.export(D+n+'.stl'); print(n,[q.is_valid for q in b.solids()],m.is_watertight,len(m.faces),round(m.volume),m.bounds.round(1).tolist()); np.save('work/w/b139/belt_path.npy',C)
