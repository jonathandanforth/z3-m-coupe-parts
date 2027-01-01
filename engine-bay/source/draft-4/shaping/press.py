"""Pressed sheet metal: every face is a low-order surface fitted through the scan (both sides of the car), joined by rounded creases; outlines are lines and arcs, holes are true circles and slots.
The scan gives size and place only, none of its bumps are kept."""
import sys,os,math,numpy as np
sys.path.insert(0,'/home/user/w/s2');sys.path.insert(0,'/home/user/w/cad3');os.chdir('/home/user/w/cad3')
from pfit2 import Poly,mask
import hlp,cadquery as cq,trimesh
from hlp import sdist,smooth,sheetmesh,along,ring2
OUT='/home/user/w/cad3/out/'
# ------------------------------------------------ outlines
def lines_arcs(P):
    """corner points (x,y[,r]) -> list of ('l',a,b) and ('a',a,mid,b)"""
    n=len(P);C=[]
    for i in range(n):
        a,b,c=[np.array(P[k][:2],float) for k in(i-1,i,(i+1)%n)];r=P[i][2] if len(P[i])>2 else 0;u=(a-b);v=(c-b);lu,lv=np.hypot(*u),np.hypot(*v);u/=lu;v/=lv;h=math.acos(np.clip(u@v,-1,1))/2
        if r<=0 or abs(h-math.pi/2)<1e-3:C.append((b,b,b));continue
        t=min(r/math.tan(h),lu*.495,lv*.495);r=t*math.tan(h);k=(u+v)/np.linalg.norm(u+v);o=b+k*r/math.sin(h);C.append((b+u*t,o-k*r,b+v*t))
    S=[]
    for i in range(n):
        p,m,q=C[i]
        if np.hypot(*(q-p))>1e-6:S.append(('a',p,m,q))
        a=q;b=C[(i+1)%n][0]
        if np.hypot(*(b-a))>1e-6:S.append(('l',a,b))
    return S
def circ(x,y,r):return [('a',np.array((x+r,y)),np.array((x,y+r)),np.array((x-r,y))),('a',np.array((x-r,y)),np.array((x,y-r)),np.array((x+r,y)))]
def track(x,y,ax,ay,L,W):
    """slot with round ends: axis direction, overall length and width"""
    u=np.array((ax,ay),float);u/=np.hypot(*u);v=np.array((-u[1],u[0]));c=np.array((x,y),float);r=W/2;h=L/2-r;return [('l',c-u*h-v*r,c+u*h-v*r),('a',c+u*h-v*r,c+u*(h+r),c+u*h+v*r),('l',c+u*h+v*r,c-u*h+v*r),('a',c-u*h+v*r,c-u*(h+r),c-u*h-v*r)]
def flip(S):return [((s[0],)+tuple(np.array((-p[0],p[1])) for p in s[1:][::-1])) for s in S[::-1]]
def poly(S,e=.06,mx=9):
    o=[]
    for s in S:
        if s[0]=='l':k=max(1,int(np.hypot(*(s[2]-s[1]))/mx));o+=[tuple(s[1]+(s[2]-s[1])*i/k) for i in range(k)]
        else:
            a,m,b=s[1:];c,r=_cen(a,m,b);t0=math.atan2(*(a-c)[::-1]);t1=math.atan2(*(b-c)[::-1]);tm=math.atan2(*(m-c)[::-1]);d=(t1-t0)%(2*math.pi)
            if not (tm-t0)%(2*math.pi)<=d+1e-9:d-=2*math.pi
            k=max(2,int(math.ceil(abs(d)/(2*math.acos(max(-1,1-e/r))))),int(abs(d)*r/mx));o+=[tuple(c+r*np.array((math.cos(t0+d*i/k),math.sin(t0+d*i/k)))) for i in range(k)]
    return o
def _cen(a,m,b):
    A=2*np.array([m-a,b-a]);c=np.linalg.solve(A,[m@m-a@a,b@b-a@a]);return c,float(np.hypot(*(a-c)))
# ------------------------------------------------ surface and solid
def bsurf(xs,ys,Zg,tol=.08):
    """z over x,y as one B-spline whose own parameters are x and y (few poles: knots only where the shape bends)"""
    from scipy.interpolate import RectBivariateSpline as R
    from OCP.Geom import Geom_BSplineSurface
    from OCP.TColgp import TColgp_Array2OfPnt
    from OCP.TColStd import TColStd_Array1OfReal,TColStd_Array1OfInteger
    from OCP.gp import gp_Pnt
    f=R(xs,ys,Zg.T,kx=3,ky=3,s=tol**2*Zg.size);tx,ty=f.get_knots();c=f.get_coeffs().reshape(len(tx)-4,len(ty)-4)
    e=abs(f(xs,ys).T-Zg);print(f'  spline {c.shape[0]}x{c.shape[1]} poles, off by {e.max():.2f} at most, {np.percentile(e,99):.3f} for 99%')
    gx=[(tx[i+1]+tx[i+2]+tx[i+3])/3 for i in range(c.shape[0])];gy=[(ty[i+1]+ty[i+2]+ty[i+3])/3 for i in range(c.shape[1])]
    A=TColgp_Array2OfPnt(1,len(gx),1,len(gy))
    for i,x in enumerate(gx):
        for j,y in enumerate(gy):A.SetValue(i+1,j+1,gp_Pnt(float(x),float(y),float(c[i,j])))
    def kn(t):
        k,m=np.unique(t,return_counts=True);a=TColStd_Array1OfReal(1,len(k));b=TColStd_Array1OfInteger(1,len(k))
        for i in range(len(k)):a.SetValue(i+1,float(k[i]));b.SetValue(i+1,int(m[i]))
        return a,b
    ka,ma=kn(tx);kb,mb=kn(ty);return Geom_BSplineSurface(A,ka,kb,ma,mb,3,3),f
def solid(S,outer,holes,t):
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge as ME,BRepBuilderAPI_MakeWire as MW,BRepBuilderAPI_MakeFace as MF
    from OCP.GCE2d import GCE2d_MakeSegment,GCE2d_MakeArcOfCircle
    from OCP.gp import gp_Pnt2d,gp_Vec
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    from OCP.ShapeFix import ShapeFix_Face
    from OCP.BRepLib import BRepLib
    from OCP.TopoDS import TopoDS
    p2=lambda q:gp_Pnt2d(float(q[0]),float(q[1]))
    def wire(L,ccw):
        q=poly(L);ar=sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(len(q)))
        if (ar>0)!=ccw:L=[(s[0],)+s[1:][::-1] for s in L[::-1]]
        w=MW()
        for s in L:
            c=GCE2d_MakeSegment(p2(s[1]),p2(s[2])).Value() if s[0]=='l' else GCE2d_MakeArcOfCircle(p2(s[1]),p2(s[2]),p2(s[3])).Value();w.Add(ME(c,S).Edge());assert w.IsDone(),(w.Error(),s)
        assert w.IsDone(),L;return w.Wire()
    f=MF(S,wire(outer,True),True)
    for h in holes:f.Add(wire(h,False))
    fx=ShapeFix_Face(f.Face());fx.Perform();F=fx.Face();BRepLib.BuildCurves3d_s(F);return cq.Workplane(obj=cq.Shape.cast(BRepPrimAPI_MakePrism(F,gp_Vec(0,0,-t)).Shape()))
def check(L):
    """stop if two outlines touch or cross"""
    from scipy.spatial import cKDTree
    D=[]
    for l in L:
        p=np.array(l);q=np.roll(p,-1,0);k=np.arange(0,1,.1);D.append((p[:,None]+(q-p)[:,None]*k[None,:,None]).reshape(-1,2))
    for i in range(len(D)):
        for j in range(i):
            d,_=cKDTree(D[i]).query(D[j]);a=d.argmin()
            if d[a]<1.2:print('  outlines',j,i,'come within %.1f'%d[a],'at',D[j][a].round(1))
        d=cKDTree(D[i][::3]).query_pairs(.25);n=len(D[i][::3]);d=[(a,b) for a,b in d if min((a-b)%n,(b-a)%n)>12]
        if d:print('  outline',i,'crosses itself near',D[i][::3][d[0][0]].round(1))
def under(f,xs,ys,t):
    """underside of a sheet of even thickness, also where its walls are steep: the surface lowered by a ball of radius t"""
    h=.5;a=np.arange(xs[0],xs[-1]+h/2,h);b=np.arange(ys[0],ys[-1]+h/2,h);Z=f(a,b).T;k=int(t/h);O=np.full(Z.shape,1e9);Q=np.pad(Z,k,mode='edge')
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            r=(i*i+j*j)*h*h
            if r<=t*t:O=np.minimum(O,Q[k+i:k+i+Z.shape[0],k+j:k+j+Z.shape[1]]-math.sqrt(t*t-r))
    from scipy.ndimage import gaussian_filter as GF
    O=GF(O,1.6);q=int(round((xs[1]-xs[0])/h));X,Y=np.meshgrid(xs,ys);return np.stack([X,Y,O[::q,::q][:len(ys),:len(xs)]],-1)
def thick(S,outer,holes,Pu,Su,H):
    """solid between the upper surface and the underside"""
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace as MF
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism as MP
    from OCP.gp import gp_Vec
    a=solid(S,outer,holes,60.);b=cq.Workplane(obj=cq.Shape.cast(MP(MF(Su,1e-6).Face(),gp_Vec(0,0,-H-200)).Shape()));return cq.Workplane(obj=a.val().cut(b.val()).Solids()[0]) if len(a.val().cut(b.val()).Solids())==1 else a.cut(b)
def relax(v,T,f,rounds=12):
    """turn the shared edge of two triangles wherever the other diagonal lies closer to the surface"""
    T=np.array(T);z=f.ev(v[:,1],v[:,0]);P=np.c_[v,z];er=lambda a,b:sum(np.abs(f.ev(v[a,1]*(1-k)+v[b,1]*k,v[a,0]*(1-k)+v[b,0]*k)-z[a]*(1-k)-z[b]*k) for k in(.25,.5,.75))
    cr=lambda a,b,c:(v[b,0]-v[a,0])*(v[c,1]-v[a,1])-(v[b,1]-v[a,1])*(v[c,0]-v[a,0])
    for _ in range(rounds):
        n=len(T);E=np.vstack([np.c_[T[:,i],T[:,(i+1)%3],T[:,(i+2)%3],np.arange(n)] for i in range(3)]);k=np.sort(E[:,:2],1);o=np.lexsort((k[:,1],k[:,0]));E=E[o];k=k[o];s=np.where((k[1:]==k[:-1]).all(1))[0];A,B=E[s],E[s+1];a,b,c,d=A[:,0],A[:,1],A[:,2],B[:,2]
        ok=(cr(a,d,c)>.02)&(cr(d,b,c)>.02);g=er(a,b)-er(c,d);w=np.where(ok&(g>.02))[0];w=w[np.argsort(-g[w])];used=np.zeros(n,bool);m=0
        for i in w:
            t,u=A[i,3],B[i,3]
            if used[t] or used[u]:continue
            used[t]=used[u]=True;T[t]=(a[i],d[i],c[i]);T[u]=(d[i],b[i],c[i]);m+=1
        if not m:break
    return T
_src=__import__('inspect').getsource(hlp.sheetmesh).replace('def sheetmesh(P,outer,holes,t,lines=(),cap=18400,edge=5):','def sheetmesh2(P,outer,holes,t,lines=(),cap=18400,edge=5,PU=None):').replace("def dens(a,e=edge):","fu=R(PU[:,0,1],PU[0,:,0],PU[...,2],kx=3,ky=3);zu=lambda p:fu.ev(p[:,1],p[:,0])\n    def dens(a,e=edge):",1).replace("def grow(I,lim,tol):","def grow(I,lim,tol,f=f,z=z):").replace("low=int(tot*.32);I2=I[::4]","low=int(tot*.42);I2=I[::2]").replace("grow(I2,low,.05)","grow(I2,low,.05,fu,zu)").replace("zb-t","zb").replace("    n=len(v);top=","    T=relax(v,T,f);Tb=relax(vb,Tb,fu)\n    n=len(v);top=")
assert 'relax(v,T,f)' in _src and 'fu,zu)' in _src and 'zb]' in _src and 'f=f,z=z' in _src,'sheetmesh changed'
hlp.relax=relax;exec(_src,hlp.__dict__);sheetmesh2=hlp.sheetmesh2
def make(n,zf,dom,outer,holes,t,crease=(),step=2,mirror=False,cap=15000,tol=.035,sg=1.5,even=True):
    """n: part name; zf(X,Y)->Z; dom: x0,x1,y0,y1; crease: point rows for the mesh"""
    x0,x1,y0,y1=dom;xs=np.arange(x0,x1+step/2,step);ys=np.arange(y0,y1+step/2,step);X,Y=np.meshgrid(xs,ys);Zg=zf(X,Y)
    from scipy.ndimage import gaussian_filter as GF
    Zg=GF(Zg,sg/step,mode='nearest');S,f=bsurf(xs,ys,Zg,tol);w=solid(S,outer,holes,t);Pg=np.stack([X,Y,f(xs,ys).T],-1)
    check([poly(outer)]+[poly(h) for h in holes])
    Pu=None
    if even:Pu=under(f,xs,ys,t);w=thick(S,outer,holes,Pu,bsurf(xs,ys,Pu[...,2],tol*2)[0],float(np.ptp(Zg)))
    m=(sheetmesh if Pu is None else sheetmesh2)(Pg,poly(outer),[poly(h) for h in holes],t,crease,cap=cap,edge=9,**({} if Pu is None else dict(PU=Pu)))
    if mirror:w=cq.Workplane(obj=w.val().mirror('YZ'));m.vertices[:,0]*=-1;m.invert()
    s=w.val();cq.exporters.export(w,OUT+n+'.step',opt={'write_pcurves':False});m.export(OUT+n+'.stl')
    print(n,'valid',s.isValid(),'solids',len(w.solids().vals()),'faces',len(w.faces().vals()),'step kB',os.path.getsize(OUT+n+'.step')//1024,'tight',m.is_watertight,len(m.faces),'volume ratio %.4f'%(m.volume/abs(s.Volume())),m.bounds.round(1).tolist());return w,m
# ------------------------------------------------ shaping
def smin(a,b,r):
    """lower of two surfaces with a rounded valley/edge of size r"""
    h=np.clip(.5+.5*(b-a)/r,0,1);return b*(1-h)+a*h-r*h*(1-h)*.5
def smax(a,b,r):return -smin(-a,-b,r)
def rib(X,Y,l,h,w,taper=8):
    """rounded raised rib along a line, running out at both ends"""
    p=np.array(l,float);D=np.full(X.shape,1e9);
    for a,b in zip(p,p[1:]):
        d=b-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d),0,1);D=np.minimum(D,np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]))
    k=smooth(1-D/w);e=np.minimum(np.hypot(X-p[0,0],Y-p[0,1]),np.hypot(X-p[-1,0],Y-p[-1,1]));return h*k*smooth((e)/taper+.15)
def side(X,Y,line,far):
    """signed distance to an open line, positive on the side that holds the points `far` closes round"""
    from matplotlib.path import Path
    L=[tuple(p) for p in line];d=sdist(X,Y,L,False);k=Path(L+list(far)).contains_points(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape);return np.where(k,d,-d)
