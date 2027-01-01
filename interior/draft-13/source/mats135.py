"""Floor mats of draft 13.5, laid on the lower carpets of 13.5 (the photos' lines of sight meet them further in). Rear edge, inner edge, notch and heel pad from two photos through the open doors of a 1997 M Coupe (0442, 0479; cameras solved on the body by the master thread, 5 to 10 mm);
front ends as in draft 13.2 (photos of a 1999 M Coupe); outer side, rounded rear corner and outer lock of the driver's mat from the car's own scan, moved 24 mm rearward as the photos ask."""
import sys,os,time; sys.path.insert(0,'work/w/build')
import numpy as np,trimesh,bspl
from ccad import *
from carpet13 import rp
from scipy.ndimage import gaussian_filter,maximum_filter
from scipy.interpolate import RectBivariateSpline as RB
ok=lambda q:q.is_valid if isinstance(q.is_valid,bool) else q.is_valid(); D='work/w/c13/new/'; AL='work/w/c13/all/'
MD=([(315,602.5),(526,602.5),(521.5,700),(526.5,738),(629,763.5),(625,1241),(214,1241),(243,1049.5),(231,1040),(232,774),(334,776.5),(333,668)],
    [14,18,60,14,14,47,28,5,12,16,14,60])
MP=([(-213,616),(-217,664),(-258,752),(-260,850),(-240,1010),(-190,1229),(-207,1241),(-216,1297),(-625,1297),(-629,715),(-612,616)],[30,90,110,300,300,6,6,16,47,200,24])
HOLES=([(583.6,1200),(269,1201)],[(-583.6,1200),(-214,1200)])      # two turn locks a mat: outer one from the car's own scan, inner one from the two photos through the open doors
def carpet_top(r):
    f=D+'floor_carpet'+('_right' if r else '')+'.stl'; ms=[trimesh.load(f),trimesh.load(AL+'tunnel_carpet.stl')]; h=4.; sx=-1 if r else 1
    X=np.arange(150 if r else 198,656,h); Y=np.arange(596,1332,h); g=np.array([(sx*x,y) for x in X for y in Y]); Z=np.full(len(g),-1e3)
    for m in ms:
        l,i,_=m.ray.intersects_location(np.c_[g,np.full(len(g),470.)],np.tile([0,0,-1.],(len(g),1)))
        if len(l): np.maximum.at(Z,i,l[:,2])
    Z=Z.reshape(len(X),len(Y)); bad=Z<100
    # the places cut for hinge, foot rest and net: fill from their neighbors
    from scipy.interpolate import griddata
    k=~bad; 
    for _ in range(2): k&=np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)
    A,B=np.meshgrid(X,Y,indexing='ij'); k=~bad; Z[bad]=griddata(np.c_[A[k],B[k]],Z[k],np.c_[A[bad],B[bad]],'nearest') if bad.any() else 0
    return X,Y,Z,sx
def smooth(r,sig=2.2):
    X,Y,Z,sx=carpet_top(r); Zs=gaussian_filter(Z,sig,mode='nearest'); up=np.clip(maximum_filter(Z-Zs,5),0,9); up=np.clip(gaussian_filter(up,sig+1),0,None); print('lifted',up.max().round(2),'mm at most',flush=True); return X,Y,Zs+up,sx
class Srf:
    def __init__(s,r):
        X,Y,Z,s.sx=smooth(r,5. if r else 2.2); s.f=RB(X,Y,Z,s=len(X)*len(Y)*.03**2); s.X,s.Y=X,Y
    def z(s,x,y): return s.f.ev(np.abs(x),y)
    def n(s,x,y): a=np.abs(x); q=np.c_[-s.f.ev(a,y,dx=1)*s.sx,-s.f.ev(a,y,dy=1),np.ones(np.size(a))]; return q/np.linalg.norm(q,axis=1)[:,None]
    def p(s,x,y): return np.c_[x,y,s.z(x,y)]
    def face(s,h,x0,x1,y0,y1,d=5.):
        x=np.linspace(x0,x1,round((x1-x0)/d)+1); y=np.linspace(y0,y1,round((y1-y0)/d)+1); A,B=np.meshgrid(x,y,indexing='ij'); a,b=A.ravel(),B.ravel(); G=(s.p(a,b)+h*s.n(a,b)).reshape(*A.shape,3); return bspl.surf(G,round((x1-x0)/16),round((y1-y0)/16))
def dens(f,step=2.):      # points along the outline of a flat face, no doubles
    w=f.faces()[0].outer_wire(); n=int(w.length/step); return np.array([tuple(w@(i/n))[:2] for i in range(n)])
def loop(P,tol=.05,far=70.):      # closed smooth curve through points in the plane, with no more points than it needs
    from scipy.interpolate import splprep,splev
    Q=np.r_[P,P[:1]]; (k,c,_),u=splprep(Q.T,s=len(P)*tol**2,per=1); L=np.hypot(*np.diff(Q,axis=0).T).sum(); v=np.unique(np.clip(k,0,1)); w=[0.]
    for a in v[1:]: n=max(1,int(np.ceil((a-w[-1])*L/far))); w+=list(w[-1]+(a-w[-1])*np.arange(1,n+1)/n)
    w=np.array(w[:-1]); w=w[np.r_[True,np.diff(w)*L>1.]]; q=np.array(splev(w,(k,c,3))).T; e=Edge.make_spline([Vector(*map(float,a)) for a in q],periodic=True); print('  curve through',len(q),'points',flush=True); return Wire([e])
def tape(s,P,w=8.5,lo=.6,hi=6.9,nu=None,parts=3):
    """edge tape: a rounded section carried along the outline, 4 faces round, in lengths"""
    a=s.p(*P.T); t=np.roll(a,-1,0)-np.roll(a,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; n=s.n(*P.T); c=np.cross(n,t); A=np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)); c=c if A>0 else -c      # c points inward
    from scipy.ndimage import gaussian_filter1d as gf
    c=gf(c,2,axis=0,mode='wrap'); c/=np.linalg.norm(c,axis=1)[:,None]
    R,r,b=2.9,1.8,.9; q=lambda cx,cy,rr,a0,a1,m=13:[(cx+rr*np.cos(x),cy+rr*np.sin(x)) for x in np.radians(np.linspace(a0,a1,m))]; ln=lambda p,q_,m=7:[(p[0]+(q_[0]-p[0])*k,p[1]+(q_[1]-p[1])*k) for k in np.linspace(0,1,m)]
    S=[q(R,hi-R,R,180,90),ln((R,hi),(w-r,hi)),q(w-r,hi-r,r,90,0),ln((w,hi-r),(w,lo+b)),q(w-b,lo+b,b,0,-90,9),ln((w-b,lo),(b,lo)),q(b,lo+b,b,-90,-180,9),ln((0,lo+b),(0,hi-R))]      # across (inward), up
    N=len(P); I=np.linspace(0,N,parts+1).round().astype(int); F=[]
    for i0,i1 in zip(I[:-1],I[1:]):
        ix=np.arange(i0,i1+1)%N; L=np.linalg.norm(np.diff(a[ix],axis=0),axis=1).sum()
        for sec in S: G=np.array([[a[i]+c[i]*x+n[i]*y for x,y in sec] for i in ix]); F.append(bspl.surf(G,round(L/5.5),3 if len(sec)>8 else 1,say=False))
    q=Solid(Shell(F)); return q if q.volume>0 else -q
def inset(s,P,w,h=.5):
    a=s.p(*P.T); t=np.roll(a,-1,0)-np.roll(a,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; n=s.n(*P.T); c=np.cross(n,t); A=np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)); q=a+c*w*(1 if A>0 else -1)+n*h; return q[:,:2]
def prism(W): return Solid.extrude(Face(W),Vector(0,0,420)).moved(Location((0,0,120)))
def trim(f,W,hole=None):
    g=f&prism(W); g=sorted(g.faces(),key=lambda q:-q.area)[0]
    if hole is not None: g=sorted((g-prism(hole)).faces(),key=lambda q:-q.area)[0]
    return g
def thick(f,t): return Solid.thicken(f,t,Vector(0,0,1))
def rnd_edges(q,f,rt,ri,rb):      # round the long edges of the tape: outer top, inner top, both lower ones
    for R in((rt,ri),(rt*.8,ri*.8),(rt*.6,ri*.6)):
        try:
            E=sorted(q.edges(),key=lambda e:-e.length)[:4]; c=[e for e in E if e.length>1000]; top=[e for e in c if all((e@u).Z>f((e@u).X,(e@u).Y)+3.2 for u in(.1,.35,.6,.85))]; top.sort(key=lambda e:-e.length)
            k=q.fillet(R[0],[top[0]]); k=k.fillet(R[1],[sorted([e for e in k.edges() if (e@.3-top[1]@.3).length<.5 or abs(e.length-top[1].length)<.5],key=lambda e:abs(e.length-top[1].length))[0]]) if len(top)>1 else k
            if ok(k): return k,R
        except Exception as x: print('   fillet',R,type(x).__name__,str(x)[:80])
    return q,None
def save(n,S):
    from surfmesh import fmesh
    c=S[0] if len(S)==1 else Compound(S); export_step(c,D+n+'.step',write_pcurves=False); m=fmesh(c,.05,.45); m.export(D+n+'.stl'); print(n,[ok(q) for q in S],len(c.faces()),'faces',round(m.volume/1e3,1),'cm3 closed',m.is_watertight,len(m.faces),os.path.getsize(D+n+'.step')//1000,'kB',flush=True)
if __name__=='__main__':
    r=int(sys.argv[1]); t0=time.time(); s=Srf(r); tg='_right' if r else ''; pts,rad=(MP if r else MD); P=dens(rp(pts,rad)); print(len(P),round(time.time()-t0,1))
    x0,x1=(-646,-164) if r else (226,646); f=s.face(.5,x0,x1,604,1312); print('surface',round(time.time()-t0,1),flush=True)
    Q=inset(s,P,8.6); wi=loop(Q,.15); hz=lambda x,y:float(s.z(x,y))
    a=trim(f,wi)
    for hx,hy in HOLES[r]: a=sorted((a-prism(Wire([Edge.make_circle(13.2,Plane((hx,hy,0)))]))).faces(),key=lambda q:-q.area)[0]
    m=thick(a,5.); print('mat',ok(m),round(time.time()-t0,1),flush=True); save('floor_mat'+tg,[m])
    b=tape(s,P); print('tape',ok(b),len(b.faces()),round(time.time()-t0,1),flush=True); save('floor_mat_binding'+tg,[b])
    if not r:
        h=rp([(258,824),(499.5,806),(512.5,991),(262,1000)],[11]*4).faces()[0].outer_wire(); f2=s.face(5.7,240,530,790,1016); q=thick(trim(f2,h),2.3); save('floor_mat_heel_pad',[q])
    np.savez(f'work/w/c13/mat135_{r}.npz',P=P,Q=Q,z=s.p(*P.T))
