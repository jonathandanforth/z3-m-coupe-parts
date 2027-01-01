"""front edge of the cover under the windshield: a thin lip runs up under the rubber seal wherever a gap was left; the flange of the panel below ends under the seal.  lip46.py [go]"""
import sys;sys.path[:0]=['work','project/w/s2','project/w/cad3/sheets','project/w/s2/t46']
import numpy as np,trimesh,cv2,manifold3d as M
from scipy.ndimage import gaussian_filter1d
D='project/w/d3/';x0,y0=-720,420;W,H=1441,300
def mask(ms):
    I=np.zeros((H*4,W*4),np.uint8)
    for m in ms:
        for t in m.triangles[:,:,:2]:cv2.fillConvexPoly(I,np.round((t-[x0,y0])*4).astype(np.int32),255)
    return cv2.resize(I,(W,H),interpolation=cv2.INTER_AREA)>100
def man(t):t.merge_vertices();return M.Manifold(M.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4')))
def un(k):q=k.to_mesh();return trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts)
def prism(mask_,z0,z1):
    c,h=cv2.findContours(mask_.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);P=[]
    for q in c:
        q=q[:,0].astype(float)
        if len(q)<30:continue
        q=np.c_[gaussian_filter1d(q[:,0],3,mode='wrap'),gaussian_filter1d(q[:,1],3,mode='wrap')][::3]+[x0,y0];P.append(q)
    return M.Manifold.extrude(M.CrossSection(P),z1-z0).translate([0,0,z0])
S=trimesh.load(D+'stl/cowl-seal.stl');C=trimesh.load('project/w/s2/t46/old46/light/cowl-cover.stl');import move46;C.vertices=np.asarray(C.vertices)+move46.disp('cowl-cover',np.asarray(C.vertices));print('cover',C.bounds.round(1).tolist());s=mask([S]);
sc=cv2.morphologyEx(s.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))
ys,xs=np.nonzero(sc);print('seal X',xs.min()+x0,xs.max()+x0)
for e,r in((xs.min(),slice(0,xs.min()+3)),(xs.max(),slice(xs.max()-2,W))):y=int(ys[abs(xs-e)<3].mean());sc[y-1:y+2,r]=1
n,L=cv2.connectedComponents((sc==0).astype(np.uint8),connectivity=4);inside=L==L[650-y0,0-x0];print('inside mm2',inside.sum())
# rear edge of the seal as a curve, from its middle to both ends
c,_=cv2.findContours(inside.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=len)[:,0]+[x0,y0]
near=cv2.dilate(sc,np.ones((5,5)))[c[:,1]-y0,c[:,0]-x0]>0;E=c[near].astype(float);E=E[np.argsort(E[:,0])];E=E[(abs(E[:,0])<640)]
from scipy.spatial import cKDTree
# order along the curve
o=[int(np.argmin(E[:,0]))];left=set(range(len(E)))-{o[0]};T=cKDTree(E)
while left:
    q=[j for j in T.query_ball_point(E[o[-1]],6) if j in left]
    if not q:break
    j=min(q,key=lambda j:np.hypot(*(E[j]-E[o[-1]])));o.append(j);left.discard(j)
E=E[o];E=np.c_[gaussian_filter1d(E[:,0],4),gaussian_filter1d(E[:,1],4)][::4];print('edge',len(E),E[0],E[-1])
t=np.gradient(E,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nr=np.c_[-t[:,1],t[:,0]];nr*=np.sign(nr[:,1])[:,None]   # points to the rear
# height of the cover along rays from the seal to the rear, height of the seal's underside
def top(P,m):
    l,r,_=m.ray.intersects_location(np.c_[P,np.full(len(P),1300.)],np.tile([0,0,-1.],(len(P),1)));z=np.full(len(P),np.nan)
    for i,p in zip(r,l):z[i]=np.nanmax([z[i],p[2]])
    return z
k=np.arange(-6,30,1.);Z=np.stack([top(E+nr*a,C) for a in k],1);first=np.where(np.isnan(Z),99,k[None]).min(1);gap=first>-1.5;print('gap over',gap.sum()*4,'mm; widest',first[first<99].max(),[tuple(e.round()) for e in E[gap][::6]])
np.savez('work/lip.npz',E=E,nr=nr,Z=Z,first=first)
l,r,_=S.ray.intersects_location(np.c_[E-nr*2.5,np.full(len(E),700.)],np.tile([0,0,1.],(len(E),1)));sb=np.full(len(E),np.nan)
for i,p in zip(r,l):sb[i]=np.nanmin([sb[i],p[2]])
print('seal underside',np.nanmin(sb).round(1),np.nanmax(sb).round(1),'cover at first',np.round([Z[i][list(k).index(first[i])] if first[i]<99 else np.nan for i in range(0,len(E),12)],0),'seal',sb[::12].round(0))
def grow(k,e=.12):
    """thin clearance: union of six small shifts"""
    return M.Manifold.batch_boolean([k]+[k.translate(tuple(e*np.array(d))) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],M.OpType.Add)
def sheet(C,t):
    """closed sheet: C (stations, points, 3), thickness t along the normal in each station's own plane"""
    n,k,_=C.shape;a=np.gradient(C,axis=0);b=np.gradient(C,axis=1);N=np.cross(a,b);N/=np.linalg.norm(N,axis=2)[...,None];A=C+N*t/2;B=C-N*t/2;V=np.r_[A.reshape(-1,3),B.reshape(-1,3)];I=lambda i,j,s:s*n*k+i*k+j;F=[]
    for i in range(n-1):
        for j in range(k-1):
            F+=[(I(i,j,0),I(i+1,j,0),I(i+1,j+1,0)),(I(i,j,0),I(i+1,j+1,0),I(i,j+1,0)),(I(i,j,1),I(i+1,j+1,1),I(i+1,j,1)),(I(i,j,1),I(i,j+1,1),I(i+1,j+1,1))]
        for j,s in((0,1),(k-1,0)):
            q=(I(i,j,0),I(i+1,j,0),I(i+1,j,1),I(i,j,1));q=q if s==0 else q[::-1];F+=[(q[0],q[1],q[2])[::-1],(q[0],q[2],q[3])[::-1]]
    for j in range(k-1):
        for i,s in((0,0),(n-1,1)):
            q=(I(i,j,0),I(i,j+1,0),I(i,j+1,1),I(i,j,1));q=q if s==0 else q[::-1];F+=[(q[0],q[1],q[2])[::-1],(q[0],q[2],q[3])[::-1]]
    m=trimesh.Trimesh(V,F,process=False);m.fix_normals();assert m.is_watertight;return m
G=lambda a,s=2.:gaussian_filter1d(a,s,axis=0,mode='nearest')
leg=np.nanmedian(np.load('work/lipU.npy')[:,11:17],1);leg=G(np.interp(np.arange(len(E)),np.where(~np.isnan(leg))[0],leg[~np.isnan(leg)]))
f=np.where(first<99,first,np.nan);i=np.arange(len(E));f=np.interp(i,i[~np.isnan(f)],f[~np.isnan(f)]);f=np.maximum.reduce([np.roll(f,s) for s in(-1,0,1)])
za=np.array([np.interp(f[q]+3.,k,np.where(np.isnan(Z[q]),np.nanmin(Z[q]),Z[q])) for q in i])-1.3;zb_=np.array([np.interp(f[q]+.5,k,np.where(np.isnan(Z[q]),np.nanmin(Z[q]),Z[q])) for q in i])-1.3
f=G(f,1.5);za=G(za,1.5);zb_=G(zb_,1.5);P=lambda d,z:np.c_[E+nr*np.asarray(d)[:,None],z]
top_=leg-.8;A=np.stack([P(f+3.,za),P(f+.6,zb_),P(np.minimum(f-1.2,-4.6),np.minimum(zb_+3.5,top_-2)),P(np.minimum(f-2.6,-5.2),(np.minimum(zb_+3.5,top_-2)+top_)/2),P(0*f-5.5,top_)],1)
from scipy.interpolate import PchipInterpolator as PC
def fine(A,m=9):
    s=np.r_[0,1,2,3,4.];return np.stack([PC(s,A[q])(np.linspace(0,4,m)) for q in range(len(A))])
lip=sheet(fine(A),2.2);old=trimesh.load('project/w/s2/t46/old46/stl/cowl-panel.stl') if __import__('os').path.exists('project/w/s2/t46/old46/stl/cowl-panel.stl') else trimesh.load(D+'stl/cowl-panel.stl')
j=(E[:,0]>-309)&(E[:,0]<366);fw=trimesh.load(D+'stl/firewall.stl');v=fw.vertices;T=cKDTree(v[:,:2]);ft=np.array([max([v[q][2] for q in T.query_ball_point(e,9)] or [np.nan]) for e in E-nr*10.5]);ft=np.interp(i,i[~np.isnan(ft)],ft[~np.isnan(ft)]);lo=np.minimum(G(np.clip(ft,785,830),3)-7,leg-26)
pan=sheet(np.stack([P(0*f-10.,lo+(leg+11.8-lo)*q) for q in np.linspace(0,1,8)],1)[j],1.5);print('panel',pan.bounds.round(0).tolist(),'firewall top',np.nanmin(ft[j]).round(),np.nanmax(ft[j]).round())
c=man(C)+man(lip);c=max(c.decompose(),key=lambda d:d.volume());print('cover',round(man(C).volume()/1e3,1),'->',round(c.volume()/1e3,1),'lip',round(lip.volume/1e3,1),c.num_tri())
if 'go' in sys.argv:
    pass
    def body(n):w=trimesh.load(f'work/body/{n}.stl');w.vertices=w.vertices+[0,0,10];return man(w)
    g=grow(body('windshield'),.3);c=c-g;h=body('hood')^M.Manifold.cube([1500,160,120],False).translate([-750,730,780]);c=c-M.Manifold.batch_boolean([h.translate(t) for t in((0,0,0),(0,0,-1.5),(0,0,-3),(0,3,-1.5),(0,3,0))],M.OpType.Add)
    c=max(c.decompose(),key=lambda d:d.volume()).simplify(.003);from sdfkit import save
    O='work/lip/';save(un(c),'cowl-cover',19400,fine=52000,out=O);pan.export(O+'cowl-panel.stl');pan.export(O+'fine/cowl-panel.stl')
