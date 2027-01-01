"""Floor carpets of draft 13.5: both humps beside the tunnel lower, after two photos through the open doors and the steel floor of 1 January 2027 (driver: fuel filter, flat from Y 1165; passenger: falls with the front pipes, Z 235 at Y 700 to 219 at Y 1010). Otherwise the shape of floors.py as true smooth surfaces (one face on top, one below) in place of flat facets. Final car coordinates."""
import sys,os,time; sys.path.insert(0,'work/w/build')
import numpy as np, carpet13, tunnel3 as T, floors as F
from ccad import *
sm=F.sm
def hump(y,z=190.):      # passenger side, height over the floor: 7 mm over the steel, corners of its line rounded
    Y=np.arange(-45,46,5.)+y; w=np.exp(-(Y-y)**2/(2*16.**2)); t=7+float((np.interp(Y,[560,700,850,950,1010,1158,1170],[241.5,235,227.5,222.5,219.5,183.5,183.])*w).sum()/w.sum()); f=t-z
    return (0. if f<=-6 else f if f>=6 else (f+6)**2/24) if 620<y<1180 else 0.
def humpl(y): return 25.*sm(790,852,y)*sm(1172,1138,y) if y>720 else 0.
F.hump,F.humpl=hump,humpl
OUT='work/w/c13/out/'
ok=lambda q:q.is_valid if isinstance(q.is_valid,bool) else q.is_valid()
SF=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def path(step):
    P=F.rnd(F.TOE+[(F.YC,F.ZF),(float(F.WY(621.)),621.)],(45,70,30),40); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,s[-1],round(s[-1]/step)+1)
    d=np.gradient(P,s,axis=0) if 0 else None; Q=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]; e=.5; a=np.c_[np.interp(np.clip(u-e,0,s[-1]),s,P[:,0]),np.interp(np.clip(u-e,0,s[-1]),s,P[:,1])]; b=np.c_[np.interp(np.clip(u+e,0,s[-1]),s,P[:,0]),np.interp(np.clip(u+e,0,s[-1]),s,P[:,1])]
    t=b-a; t/=np.hypot(*t.T)[:,None]; return Q,np.c_[-t[:,1],t[:,0]]
def section(y,z,right,N):
    fl=lambda v:T.W(min(max(y,612.),1836.),v); wall=y>F.YC+1; toe=y<706.6
    k=1.-sm(200,290,z) if wall else 1.-sm(320,425,z) if toe else 1.
    fw=fl; w0=fl(z); w0=w0+(109.8-w0)*(sm(385,440,z) if toe else 0.); w0=max(109.8,w0)
    h=(F.hump(y,z) if right else F.humpl(y)) if not wall else 0.; c=max(T.seam(y)-z,0.) if wall else (max(T.seam(y),z+h+12 if h>1 else 0)-z)*k; xt=max(109.8,fl(z+c)) if c>1 else w0
    if toe: xt=xt+(109.8-xt)*sm(385,440,z)
    e=12.5*sm(292,322,z)*sm(560,530,z) if right and wall else 0.
    if e>.1: P=F.rnd([(F.XO,0.),(458.,0.),(428.,e),(168.,e),(max(138.,w0+6),0.),(w0,0.)],(30,30,30,30),14)
    elif h>1: P=F.rnd([(F.XO,0.),(485.,0.),(345. if right else 352.,h),(fl(z+h)+0.,h),(xt,c)],(160,120,60),25)
    elif c>1: P=F.rnd([(F.XO,0.),(w0,0.),(xt,c)],(72,),25)
    else: P=np.array([(F.XO,0.),(w0,0.)])
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],N); return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
def grids(right,step=5.,N=140):
    Q,n=path(step); A=[];B=[]
    for (y,z),m in zip(Q,n):
        q=section(y,z,right,N); d=np.gradient(q,axis=0); d/=np.hypot(*d.T)[:,None]; u=np.c_[-d[:,1],d[:,0]]; u*=np.where(u[:,1:]<0,-1,1)
        f=float(SF(.80,.97,abs(m[1]))) if y<F.YC+40 else 0.; f*=1.-sm(F.YC-30,F.YC+5,y); t=f*(5.4+9.8*SF(345,378,q[:,0]))+(1-f)*(5.4+7.6*sm(745,690,y)); k=np.clip(q[:,1]/14,0,1); t=t*(1-k)+5.*k
        a=np.c_[q[:,0],np.full(N,y),z+q[:,1]]; b=a.copy(); b[:,0]-=u[:,0]*t; b[:,1]-=m[0]*u[:,1]*t; b[:,2]-=m[1]*u[:,1]*t; A.append(a); B.append(b)
    A=np.array(A); B=np.array(B)
    if right: A[:,:,0]*=-1; B[:,:,0]*=-1
    return A,B
def spl(G,tol): return Face.make_surface_from_array_of_points([[Vector(*map(float,p)) for p in r] for r in G],tol=tol,smoothing=None,min_deg=3,max_deg=3)
import bspl
def body(A,B,nu=96,nv=44):
    """closed solid between two smooth faces; straight ruled sides"""
    fa,fb=bspl.surf(A,nu,nv),bspl.surf(B,nu,nv); S=[fa,fb]
    for e in fa.edges():
        k=min(fb.edges(),key=lambda q:min((q@0-e@0).length+(q@1-e@1).length,(q@0-e@1).length+(q@1-e@0).length)+((q@.5)-(e@.5)).length)
        S.append(Face.make_surface_from_curves(e,k if (k@0-e@0).length<(k@0-e@1).length else k.reversed() if hasattr(k,'reversed') else k))
    s=Solid(Shell(S)); return fa,fb,(s if s.volume>0 else -s)
def foot_rest_hole():      # the carpet is open under the foot rest: its outline, straight down onto the sloping toe board
    import trimesh; from shapely.geometry import MultiPoint
    v=trimesh.load('work/w/c13/all/foot_rest.stl').vertices; d=np.array([0,130.4,-226.]); d/=np.linalg.norm(d); n=np.array([0,-d[2],d[1]]); o=np.array([0,706.6,190.]); q=np.c_[v[:,0],(v-o)@d]; h=(v-o)@n; g=MultiPoint(q).convex_hull.simplify(.3).buffer(.5,join_style=2); c=np.array(g.exterior.coords)[:-1]
    W=Wire.make_polygon([Vector(*(o+d*b+n*-60+np.array([a,0,0]))) for a,b in c],close=True); return Solid.extrude(Face(W),Vector(*(n*150)))
if __name__=='__main__':
    import trimesh
    for r,n in((0,'floor_carpet'),(1,'floor_carpet_right')):
        if len(sys.argv)>1 and str(r)!=sys.argv[1]: continue
        t0=time.time(); A,B=grids(bool(r)); o=F.carpet(bool(r)); m=F.tri(*o); q,d,_=trimesh.proximity.closest_point(m,A.reshape(-1,3)[::23]); d=d.reshape(-1); i=d.argsort()[::-1][:400:40]; print(n,A.shape,'old to new: mean',d.mean().round(2),'95%',np.percentile(d,95).round(2),'max',d.max().round(1),A.reshape(-1,3)[::23][i].round().astype(int).tolist(),round(time.time()-t0,1),flush=True)
        fa,fb,s=body(A,B); e=np.array([tuple(fa.position_at(u,v)) for u in np.linspace(.01,.99,30) for v in np.linspace(.01,.99,30)]); gm=F.tri(A,B); _,dd,_=trimesh.proximity.closest_point(gm,e); print('fit',dd.max().round(2),dd.mean().round(3),'solid',ok(s),round(s.volume/1e3),len(s.faces()),round(time.time()-t0,1),flush=True)
        SL=[(147.5,196.5,1325,1794,150,215),(564.4,612.4,1319.8,1794,150,215),(166,178,1772,1790,150,215)]      # slots for the seat rails and their feet
        SL+=[(645.4,660,1955,2110,425,640)]
        cut=[bx(*((-b[1],-b[0],*b[2:]) if r else b)) for b in SL]
        if not r: cut+=[bx(269,335,738,780,150,262),foot_rest_hole()]       # gas pedal hinge, foot rest
        def sub(q,k):
            L=sorted((q-k).solids(),key=lambda x:-x.volume); return L[0]
        for k in cut: s=sub(s,k)
        print('slots',ok(s),round(s.volume/1e3),round(time.time()-t0,1),flush=True)
        for nm in sys.argv[2].split(',') if len(sys.argv)>2 else []:
            for q in import_step('work/w/c13/all/'+nm+'.step').solids():
                bb=q.bounding_box(); b0=s.bounding_box()
                if any(getattr(bb.min,x)>getattr(b0.max,x) or getattr(b0.min,x)>getattr(bb.max,x) for x in'XYZ'): continue
                u=sub(s,q)
                if ok(u) and u.volume>.9*s.volume: s=u
                else: print('  skipped',nm,ok(u),u.volume/1e3)
            print(nm,ok(s),round(s.volume/1e3,1),len(s.faces()),round(time.time()-t0,1),flush=True)
        export_step(s,f'work/w/c13/new/{n}.step'); from surfmesh import fmesh
        m=fmesh(s,.12,.35); m.export(f'work/w/c13/new/{n}.stl'); print(n,'mesh',m.is_watertight,len(m.faces),round(m.volume/1e3),os.path.getsize(f'work/w/c13/new/{n}.step')//1000,'kB',round(time.time()-t0,1),flush=True)
