"""Both exhaust manifolds 4.6.2, redrawn from photos of the genuine BMW parts 11 62 1 744 250 (front) and 251 (rear).
Cameras solved on the 12 stud holes (91 mm port spacing, 64 x 34 mm pattern); tube paths fitted to the outlines in two and three views, about 1 mm.
Coordinates: u forward, q to the intake side, h up the bores (mm)."""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,time
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from sdfkit import *
import manifold3d as M,trimesh
B=[143.4-91*i for i in range(6)];HP=252.9;QS=-82.9;TF=11.;QF=QS-TF
RB_=44.;TO=15.;RC=9.;RD=35.                                                 # outlet: bolt circle radius, plate thickness
PATH={'front':dict(c=(1,2,3),trunk=[(143.7,-129.9,255.6),(127.9,-156.7,207.5),(32.1,-180.5,180.8),(-57.6,-153.5,139.2),(-126,-149.,84.6),(-178.6,-149.,26.)],branch=[[[(52.4,-129.6,258),(38.2,-152,216.9)],.488],[[(-39.3,-152,248.5),(-42.5,-154.,203.)],.701]],d=(-.523,-.551,-.65),th=-.03,r=[21.4,21.4,22.,23.8,24.5,24.5]),
 'rear':dict(c=(4,5,6),trunk=[(-129.6,-127.5,231.4),(-146.9,-140.1,201.6),(-190.4,-144.4,184.6),(-234.7,-138.5,168.9),(-287.1,-146.3,158.8),(-338.4,-183.9,95.7)],branch=[[[(-222.3,-122.3,235.7),(-229.5,-142.6,203.8)],.611],[[(-312,-126.3,242.1),(-310.8,-145.7,198.3)],.825]],d=(-.498,-.439,-.748),th=1.8,r=[20.7,20.9,23.,24.2,24.5,24.9])}
WALL=2.2
def spline(pts,t0,t1=None,step=.6):
    pts=np.array(pts,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    c=CubicSpline(s,pts,bc_type=((1,np.array(t0,float)),(1,np.array(t1,float)) if t1 is not None else (2,np.zeros(3))));t=np.linspace(0,s[-1],int(s[-1]/step)+1);return c(t),t,s
def paths(k):
    D=PATH[k];P0=lambda c:(B[c-1],QF,HP);N=(0,-1,0);d=np.array(D['d']);d/=np.linalg.norm(d)
    A,t,s=spline([P0(D['c'][0])]+D['trunk'],N,d);out=[(A,np.interp(t,s,[21.3]+D['r']))]
    for (m,f),c in zip(D['branch'],D['c'][1:]):
        e=np.array([np.interp(f*(len(A)-1),np.arange(len(A)),A[:,i]) for i in range(3)]);X,t,s=spline([P0(c)]+m+[e],N);out.append((X,np.full(len(X),21.3)))
    return out,d
def tube(X,path,off=0.,rim=60.):
    """signed distance to a tube that starts as a flat oval 47 x 33 at the flange and is round 32 mm further on"""
    C,R=path;Cx=np.vstack([C[0]+np.array([(0,QS+6-QF-.6*i,0) for i in range(int((QS+6-QF)/.6)+1)]),C[1:]]);n0=len(Cx)-len(C)+1;Rx=np.r_[np.full(n0-1,R[0]),R]
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Cx,axis=0),axis=1))]-np.linalg.norm(Cx[n0-1]-Cx[0]);w=np.clip((L-4)/28,0,1);w=w*w*(3-2*w);a=23.5*(1-w)+Rx*w;b=16.8*(1-w)+Rx*w
    T=np.gradient(Cx,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];U=np.array((1.,0,0))-T*T[:,:1];U/=np.linalg.norm(U,axis=1)[:,None]
    dd,i=cKDTree(Cx).query(X,distance_upper_bound=rim,workers=4);o=np.full(len(X),rim-20,'f4');g=np.isfinite(dd);i=i[g];e=X[g]-Cx[i];tt=(e*T[i]).sum(1);e-=tt[:,None]*T[i];tt*=(i==0)|(i==len(Cx)-1);du=np.abs((e*U[i]).sum(1));dn=np.sqrt(np.maximum((e*e).sum(1)-du**2,0))
    r=np.minimum(a,b)[i]-off;s=(a-np.minimum(a,b))[i];s2=(b-np.minimum(a,b))[i]
    o[g]=np.sqrt(np.maximum(du-s,0)**2+np.maximum(dn-s2,0)**2+tt**2)-r;return o
def rbox(x,y,a,b,r):X=np.abs(x)-a+r;Y=np.abs(y)-b+r;return np.hypot(np.maximum(X,0),np.maximum(Y,0))+np.minimum(np.maximum(X,Y),0)-r
def frame(d):
    a=np.cross(d,(0,1.,0));a/=np.linalg.norm(a);return a,np.cross(d,a)
def bolts(k):
    D=PATH[k];O=np.array(D['trunk'][-1]);d=np.array(D['d']);d/=np.linalg.norm(d);a,b=frame(d);return O,d,[O+RB_*(np.cos(t)*a+np.sin(t)*b) for t in(D['th'],D['th']-2*np.pi/3,D['th']+2*np.pi/3)]
def boss(k):
    """threaded boss: where the photo's line of sight to its mouth meets the collector"""
    return {'front':((-117,217),'5l'),'rear':((337,165),'5s')}[k]
BOSS={}
def sidebits(k):
    """secondary air port between two ports: (u of the plate's middle, sign)"""
    c=PATH[k]['c'];m=B[c[1]-1];return (m-45.5,-1) if k=='front' else (m+45.5,1)
def build(k,h=1.2):
    P,d=paths(k);O,_,BL=bolts(k);allp=np.vstack([p for p,_ in P]+[np.array(BL)]);um=B[PATH[k]['c'][1]-1]
    lo=np.minimum(allp.min(0)-30,(um-135,999,HP-30));hi=np.maximum(allp.max(0)+30,(um+135,QS+3*h,HP+30));hi[1]=QS+3*h;n=np.ceil((hi-lo)/h).astype(int)+1;print(k,n,n.prod()/1e6,flush=True)
    G=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).reshape(-1,3).astype('f4');u,q,z=G.T
    dt=[tube(G,p) for p in P];f=dt[0]
    for e in dt[1:]:f=smin(f,e,5.)
    bead=lambda a,b,r:np.sqrt(a*a+b*b)-r
    for e,j in((dt[1],0),(dt[2],0)):f=smin(f,bead(np.where(e<40,dt[0],9),e,2.3),1.5)                                # weld seams where the tubes meet
    i=WB[k];C=P[0][0];t=C[i+1]-C[i-1];t/=np.linalg.norm(t);s=(G-C[i])@t;r=np.linalg.norm(G-C[i]-s[:,None]*t,axis=1);f=smin(f,np.hypot(s,r-P[0][1][i]-.3)-2.2,1.2)                                                # the round seam on the first tube
    # head flange
    pl=np.maximum(rbox(u-um,z-HP,131.5,26.,10.),np.abs(q-(QS-TF/2))-TF/2);ox=np.hypot(np.maximum(np.abs(np.minimum(np.minimum(np.abs(u-um),np.abs(u-um-91)),np.abs(u-um+91)))-6.7,0),z-HP)-17.
    f=smin(f,bead(np.maximum(ox,-9),pl,2.6),1.6)
    # outlet flange
    a,b=frame(d);e=G-O;w=e@d;x=e@a;y=e@b;th=PATH[k]['th'];tri=np.full(len(G),-99,'f4');
    V=[((c-O)@a,(c-O)@b) for c in BL];V=[V[0],V[2],V[1]]
    near=np.abs(w)<30
    if near.any():
        xy=np.c_[x[near],y[near]];t=np.linspace(0,2*np.pi,360,endpoint=False);ci=np.c_[np.cos(t),np.sin(t)];from scipy.spatial import ConvexHull
        Q=np.vstack([np.array(v)+RC*ci for v in V]+[RD*ci]);e2=ConvexHull(Q).equations;k0=np.unique(e2.round(4),axis=0);tr=np.full(len(G),50.,'f4');tr[near]=np.max([xy@q[:2]+q[2] for q in k0],axis=0);fl=smax(tr,np.abs(w+TO/2)-TO/2,1.6)
        cut=np.where(near&(w>-.01)&(np.hypot(x,y)<60),w,-99.);f=np.maximum(f,cut);rt=np.hypot(x,y)-24.8;f=smin(f,np.hypot(np.where(near,w+TO,40),rt-.8)-2.8,1.5)
    # boss for the threaded plug
    c,ax=BOSS[k];s=(G-c)@ax;r=np.linalg.norm(G-c-s[:,None]*ax,axis=1);f=smin(f,np.maximum(np.maximum((r-17.5+.55*np.clip(s+4,-3,6)),s+1.6),-s-20),2.);f=smin(f,np.maximum(np.maximum(r-13.,s),-s-20),.8)
    del dt
    f=np.maximum(f,q-QS)
    m=mesh(f.reshape(n),lo,h,n);m=polish(m,f.reshape(n),lo,h,n);print('outer',len(m.faces),round(m.volume/1e3),flush=True)
    # inside
    f=np.minimum.reduce([tube(G,p,WALL) for p in P]);m2=mesh(f.reshape(n),lo,h,n);m2=polish(m2,f.reshape(n),lo,h,n);del G,f
    pc=M.CrossSection.square((263-20,52-20),True).offset(10,M.JoinType.Round,2,96);plate=slab(pc,TF,.7).transform(np.array([(1,0,0,um),(0,0,1,QF),(0,1,0,HP)],float))
    oc=M.CrossSection.hull_points(Q);ofl=slab(oc,TO,1.4).transform(np.c_[a,b,d,O-d*TO]);chk=[plate.volume()/1e3,ofl.volume()/1e3];print('plates',np.round(chk,1))
    K=man(decimate(m,150000))+plate+ofl-man(decimate(m2,110000));return finish(K,k,um,O,d,BL,c,ax)
def slab(c,t,e):
    """plate with a small chamfer at both faces"""
    if np.sign(c.area())<0:raise ValueError
    lay=lambda off,z0,z1:M.Manifold.extrude(c.offset(-off,M.JoinType.Round,2,96) if off else c,z1-z0).translate((0,0,z0));k=lay(0,e,t-e)
    for i in range(3):o=e*(i+1)/3;o0=e*i/3;k=k+lay(o*.9,e-o,t-e+o)
    return k
def cyl3(c,ax,L,r0,r1=None,n=48,up=(0,0,1)):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);a=np.cross(ax,up);a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-6 else np.array((1.,0,0));b=np.cross(ax,a);T=np.c_[a,b,ax,c];return M.Manifold.cylinder(L,r0,r0 if r1 is None else r1,n).transform(T)
def oval(a,b,q0,q1,u,h,n=64,a1=None):
    """stadium-shaped tool along q, half widths a and b (tapering to a1 wider)"""
    def sec(a,b):return M.CrossSection.hull_points([(s*(a-b)+b*np.cos(t),b*np.sin(t)) for s in(-1,1) for t in np.linspace(0,2*np.pi,n)])
    s=(b+(a1 or 0))/b;x=M.Manifold.extrude(sec(a,b),abs(q1-q0),0,0,(1.,1.));return x.transform(np.array([(1,0,0,u),(0,0,1 if q1>q0 else -1,q0),(0,1,0,h)],float)) 
def groove(pts,w,q0,q1):
    k=M.Manifold()
    for a,b in zip(pts,pts[1:]):k=k+M.Manifold.hull(cyl3((a[0],q0,a[1]),(0,1,0),q1-q0,w/2,n=20)+cyl3((b[0],q0,b[1]),(0,1,0),q1-q0,w/2,n=20))
    return k
def finish(K,k,um,O,d,BL,c,ax):
    Q=(0,1,0);us,sg=sidebits(k)
    # local picture coordinates of the plate: x along u from its middle port (rear: as in the photo; front: turned half round), y up
    X=lambda x,y:(um+x*sg,HP+y*sg)
    small=[X(32,17),X(59,-17)]
    for i in(-91,0,91):
        for a in(-32,32):
            for b in(-17,17):
                p=(um+i+a,HP+b);r=3.75 if min(np.hypot(p[0]-s[0],p[1]-s[1]) for s in small)<2 else 4.5;K=K-cyl3((p[0],QF-5,p[1]),Q,TF+10,r);K=K-cyl3((p[0],QF-.01,p[1]),Q,.7,r+.7,r)
        K=K-M.Manifold.hull(oval(24.3,17.6,QS+.02,QS-.01,um+i,HP)+oval(22.3,15.6,QS-2.2,QS-2.21,um+i,HP))                                                                                    # recess round every opening on the gasket side
    K=K-groove([X(22,-1),X(70,-1)],6.,QS-5.5,QS+2)                                                                                                                                             # air channel between two ports
    K=K-cyl3((X(45.5,1)[0],QF-5,X(45.5,1)[1]),Q,TF+10,5.6);K=K-cyl3((X(45.5,1)[0],QF-.01,X(45.5,1)[1]),Q,5.,7.2)
    L1=[(50.5,30),(50.5,19),(53.5,10),(59,2),(64.5,-9),(67,-18),(67,-30)];L2=[(24,30),(24,17),(27,8),(33,-1),(39.5,-9),(41.5,-16),(41.5,-30)]
    low=M.CrossSection([np.array(L1[::-1]+L2)])
    if low.area()<1:low=M.CrossSection([np.array((L1[::-1]+L2)[::-1])])
    lens=M.CrossSection.batch_hull([M.CrossSection.circle(7.,40).translate((32,17)),M.CrossSection.circle(11.5,48).translate((45.5,1))])+M.CrossSection.batch_hull([M.CrossSection.circle(7.,40).translate((59,-17)),M.CrossSection.circle(11.5,48).translate((45.5,1))])
    low=low-lens;e=M.Manifold.extrude(low,3.2);e=e.transform(np.array([(sg,0,0,um),(0,0,1,QF-1.8),(0,sg,0,HP)],float));K=K-e
    for p in BL:K=K-cyl3(p-d*(TO+3),d,TO+6,5.2)
    K=K-cyl3(O-d*1.5,d,3,25.6)                                                                                                                                                                 # seat for the outlet gasket
    K=K-cyl3(c-ax*26,ax,30,8.3,n=56)-cyl3(c-ax*1.2,ax,1.3,8.3,9.6,n=56)
    g=sorted(K.decompose(),key=lambda a:-a.volume());print(k,[round(a.volume()/1e3,2) for a in g[:5]]);return unman(g[0])
def setup():
    BOSS.update({'front':(np.array([-154.4,-122.86,80.61]),np.array([-.3606,.7703,.5259])),'rear':(np.array([-326.09,-139.18,120.98]),np.array([-.3002,.8996,-.3172]))});WB.update(front=219,rear=207)   # mouth and axis of the threaded boss, place of the weld seam: read off the photos
WB={}
if __name__=='__main__':
    setup();k=sys.argv[1];t=time.time();m=build(k,float(sys.argv[2]) if len(sys.argv)>2 else 1.6);print(k,m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3),round(time.time()-t));m.export('work/mf_%s.stl'%k)
