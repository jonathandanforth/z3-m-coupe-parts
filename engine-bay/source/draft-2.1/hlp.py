"""Helpers for the second draft: trace outlines in the calibrated photos, many cuts at once, slot rings."""
from lib import *
import cv2,os
D_=os.path.dirname(os.path.abspath(__file__))+'/cams/'
_K=np.array([[1795.,0,724.5],[0,1795.,1288.],[0,0,1]])
def _cam(k):
    p=np.load(D_+f'cam_{k}.npy');return cv2.Rodrigues(p[:3])[0],p[3:6]
def _ray(k,uv):
    R,t=_cam(k);uv=np.atleast_2d(np.array(uv,float));q=cv2.undistortPoints(uv[:,None],_K,np.r_[.006,0,0,0])[:,0];return -R.T@t,np.c_[q,np.ones(len(q))]@R
def unit(v):v=np.array(v,float);return v/np.linalg.norm(v)
def onp(k,uv,p0,n):
    """photo pixels -> points on the plane through p0 with normal n"""
    C,d=_ray(k,uv);n=unit(n);p0=np.array(p0,float);return C+d*(((p0-C)@n)/(d@n))[:,None]
def frame(n,x=(0,1,0)):
    n=unit(n);x=np.array(x,float);x=unit(x-x@n*n);return x,np.cross(n,x),n
def trace(k,uv,p0,n,depth,r=0,x=(0,1,0),up=0):
    """solid from an outline traced in photo k on plane (p0,n): extruded `depth` against the normal, `up` along it"""
    Q=onp(k,uv,p0,n);u,v,w=frame(n,x);o=np.array(p0,float);q=[(float((a-o)@u),float((a-o)@v)) for a in Q]
    if r:q=rnd(q,r)
    return cq.Workplane(cq.Plane(origin=tuple(o+w*up),xDir=tuple(u),normal=tuple(w))).polyline(q).close().extrude(-(depth+up))
def flat(pts,p0,n,depth,x=(0,1,0),up=0,r=0):
    """prism from (u,v) points in the local frame of a plane"""
    u,v,w=frame(n,x);o=np.array(p0,float);q=rnd(pts,r) if r else pts
    return cq.Workplane(cq.Plane(origin=tuple(o+w*up),xDir=tuple(u),normal=tuple(w))).polyline([tuple(map(float,a)) for a in q]).close().extrude(-(depth+up))
def vals(ws):
    o=[]
    for w in ws:o+=list(w.vals()) if hasattr(w,'vals') else [w]
    return o
def cut(b,*ws):
    v=vals(ws);r=b.val().cut(*v);return cq.Workplane(obj=r)
def fuse(b,*ws):
    v=vals(ws);r=b.val().fuse(*v);return cq.Workplane(obj=r)
def big(w):
    k=w.solids().vals();k.sort(key=lambda s:-s.Volume());return cq.Workplane(obj=k[0])
def rslot(c,a,y0,y1,r0,r1,w,rd=True):
    """slot through a drum about Y at c=(x,z): angle a from +X toward +Z"""
    t=math.radians(a);d=(math.cos(t),0,math.sin(t));p=(c[0]+r0*d[0],(y0+y1)/2,c[1]+r0*d[2]);q=cq.Workplane(cq.Plane(origin=p,xDir=(0,1,0),normal=d))
    return (q.slot2D(y1-y0,w) if rd else q.rect(y1-y0,w)).extrude(r1-r0)
def hexb(p,d,af,h,fl=0,flh=2,ch=True):
    """hex head with a chamfered crown and optional washer flange; base at p"""
    d=unit(d);p=np.array(p,float);r=af/2/math.cos(math.pi/6);x=np.array([1,0,0]) if abs(d[0])<.9 else np.array([0,1,0]);x=unit(x-x@d*d)
    b0=flh if fl else 0;q=plane(p+d*b0,d,x).polygon(6,2*r).extrude(h-b0)
    if ch:q=q.intersect(rev(p,d,[(0,0),(r*1.05,0),(r*1.05,h-r*.18),(af/2*.93,h),(0,h)]))
    return fuse(q,rev(p,d,[(0,0),(fl/2,0),(fl/2,flh*.55),(af/2*1.02,flh),(af/2*.9,flh+.6),(0,flh+.6)])) if fl else q
def threads(p,d,r,h,pitch=1.25):
    """rod with thread-like grooves"""
    k=int(h/pitch);pr=[(0,0)]
    for i in range(k):pr+=[(r-pitch*.45,i*pitch),(r,(i+.5)*pitch)]
    pr+=[(r-pitch*.45,k*pitch),(0,k*pitch)];return rev(p,d,pr)
def coilhose(pts,r,pitch,dp,ri=None,n=None):
    """corrugated hose along a spline: revolved profile is not possible on a bend, so rings are lofted"""
    e=cq.Edge.makeSpline([V(*p) for p in pts]);L=e.Length();n=n or int(L/pitch);w=[]
    for i in range(2*n+1):
        s=i/(2*n);p=e.positionAt(s);t=e.tangentAt(s);w.append(cq.Wire.makeCircle(r-(dp if i%2==0 else 0),p,t))
    b=cq.Workplane(obj=cq.Solid.makeLoft(w,True))
    if ri:b=cut(b,cq.Workplane(cq.Plane(origin=e.positionAt(0).toTuple(),normal=e.tangentAt(0).toTuple())).circle(ri).sweep(cq.Workplane(obj=cq.Wire.assembleEdges([e]))))
    return b
def worm(p,d,r,a,w=12,t=.8,sr=4.2,x=None,sl=22):
    """worm drive hose clamp: band radius r about axis d at p, screw housing at angle a"""
    d=unit(d);x=np.array(x if x is not None else ([1,0,0] if abs(d[0])<.9 else [0,0,1]),float);x=unit(x-x@d*d);y=np.cross(d,x);k=math.radians(a);o=x*math.cos(k)+y*math.sin(k);s=np.cross(d,o);p=np.array(p,float)
    band=rev(p-d*w/2,d,[(r,0),(r+t*.5,-.4),(r+t,0),(r+t,w),(r+t*.5,w+.4),(r,w)]);tail=flat([(-w*.42,-2),(w*.42,-2),(w*.42,15),(w*.3,17),(-w*.3,17),(-w*.42,15)],p+o*(r+t*1.9),o,t,x=d)
    h=cq.Workplane(cq.Plane(origin=tuple(p+o*(r+t)-s*sl*.32),xDir=tuple(d),normal=tuple(s))).polyline([(-w*.5,-.6),(w*.5,-.6),(w*.5,2.5),(w*.38,sr*1.5),(w*.2,sr*2+.8),(-w*.2,sr*2+.8),(-w*.38,sr*1.5),(-w*.5,2.5)]).close().extrude(sl*.64) if 0 else cyl(p+o*(r+t+sr*.8)-s*sl*.32,s,sl*.64,sr+.9)
    foot=flat([(-w*.5,-sl*.3),(w*.5,-sl*.3),(w*.5,sl*.3),(-w*.5,sl*.3)],p+o*(r+t+1.6),o,2.4,x=d)
    q=p+o*(r+t+sr*.8)-s*(sl*.32+sl*.36);scr=cyl(q,s,sl*.4,sr*.72);hd=cut(hexb(q,-s,7,5.5,9.5,1.6),plane(q-s*4.2,-s,o).rect(9,1.2).extrude(4))
    g=[]
    for i in range(14):
        b=a+18+i*7*18/r*1.0;k2=math.radians(b);o2=x*math.cos(k2)+y*math.sin(k2);g.append(flat([(-w*.3,-.55),(w*.3,-.55),(w*.3,.55),(-w*.3,.55)],p+o2*(r+t+.6),o2,.9,x=unit(d+np.cross(d,o2)*.12)))
    return fuse(cut(band,*g),foot,h,scr,hd,tail)
class Surf:
    """height grid (y,x,3) with ray hits from the photos"""
    def __init__(s,P):
        from scipy.interpolate import RegularGridInterpolator as RG
        s.P=P;s.f=RG((P[:,0,1],P[0,:,0]),P[...,2],bounds_error=False,fill_value=None)
    def z(s,x,y):return s.f(np.c_[np.atleast_1d(y),np.atleast_1d(x)])
    def hit(s,k,uv,z0=700,up=0):
        C,d=_ray(k,uv);z=np.full(len(d),float(z0))
        for i in range(60):
            q=C+d*((z-C[2])/d[:,2])[:,None];z=z*.4+.6*(s.z(q[:,0],q[:,1])+up)
        return C+d*((z-C[2])/d[:,2])[:,None]
    def n(s,x,y):
        e=4;gx=(s.z(x+e,y)-s.z(x-e,y))[0]/2/e;gy=(s.z(x,y+e)-s.z(x,y-e))[0]/2/e;return unit((-gx,-gy,1))
    def patch(s,poly,h,down=1.4,holes=(),r=0):
        """raised pad of height h that follows the surface; poly in x,y"""
        poly=[tuple(map(float,p[:2])) for p in poly];poly=rnd(poly,r) if r else poly
        a=np.array(poly);P=s.P;ix=(P[0,:,0]>a[:,0].min()-14)&(P[0,:,0]<a[:,0].max()+14);iy=(P[:,0,1]>a[:,1].min()-14)&(P[:,0,1]<a[:,1].max()+14);Q=P[np.ix_(iy,ix)].copy();Q[...,2]+=h;return patchsheet(Q,poly,list(holes),h+down)
def patchsheet(P,outer,holes,t):
    """like heightsheet but free of its fixed test point"""
    from OCP.TColStd import TColStd_HArray2OfReal
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeWire
    from OCP.GCE2d import GCE2d_MakeSegment
    from OCP.gp import gp_Pnt2d,gp_Vec
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    from OCP.ShapeFix import ShapeFix_Face
    xs,ys=P[0,:,0],P[:,0,1];A=TColStd_HArray2OfReal(1,len(xs),1,len(ys))
    for i in range(len(xs)):
        for j in range(len(ys)):A.SetValue(i+1,j+1,float(P[j,i,2]))
    g=GeomAPI_PointsToBSplineSurface();g.Interpolate(A,float(xs[0]),float(xs[1]-xs[0]),float(ys[0]),float(ys[1]-ys[0]));S=g.Surface();u0,u1,v0,v1=S.Bounds()
    a=S.Value(u0,v0);b=S.Value(u1,v1);sx=(u1-u0)/(b.X()-a.X());sy=(v1-v0)/(b.Y()-a.Y());m=lambda x,y:gp_Pnt2d(u0+(x-a.X())*sx,v0+(y-a.Y())*sy)
    def wire(p):
        w=BRepBuilderAPI_MakeWire();p=list(p);ar=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))
        if ar<0:p=p[::-1]
        for c,d in zip(p,p[1:]+p[:1]):w.Add(BRepBuilderAPI_MakeEdge(GCE2d_MakeSegment(m(*c),m(*d)).Value(),S).Edge())
        return w.Wire()
    f=BRepBuilderAPI_MakeFace(S,wire(outer),True)
    for h in holes:f.Add(TopoDS.Wire_s(wire(h).Reversed()))
    fx=ShapeFix_Face(f.Face());fx.Perform();F=fx.Face();BRepLib.BuildCurves3d_s(F);return cq.Workplane(obj=cq.Shape.cast(BRepPrimAPI_MakePrism(F,gp_Vec(0,0,-t)).Shape()))
def ring2(x,y,r,n=24):return [(x+r*math.cos(a),y+r*math.sin(a)) for a in np.arange(0,2*math.pi-.01,2*math.pi/n)]

def sdist(X,Y,poly,closed=True):
    """signed distance to a polygon in x,y: positive inside"""
    p=np.array(poly,float);q=np.roll(p,-1,0) if closed else p[1:];p=p if closed else p[:-1];Z=np.c_[X.ravel(),Y.ravel()];D=np.full(len(Z),1e9)
    for a,b in zip(p,q):
        d=b-a;t=np.clip(((Z-a)@d)/max(d@d,1e-9),0,1);D=np.minimum(D,np.linalg.norm(Z-a-t[:,None]*d,axis=1))
    if closed:D=np.where(Path(poly).contains_points(Z),D,-D)
    return D.reshape(X.shape)
def smooth(t):t=np.clip(t,0,1);return t*t*(3-2*t)
def pad(P,poly,h,w=3):
    """raise (or sink) the inside of an outline by h with a flank of width w"""
    P=P.copy();P[...,2]+=h*smooth(sdist(P[...,0],P[...,1],poly)/w+.5);return P
def bead(P,line,h,w):
    """rounded bead along an open line"""
    P=P.copy();d=sdist(P[...,0],P[...,1],line,False);P[...,2]+=h*smooth(1-d/w);return P
def lipd(P,hole,h,w):
    """edge of a hole rolled down by h over w"""
    P=P.copy();d=-sdist(P[...,0],P[...,1],hole);P[...,2]-=h*np.clip(1-d/w,0,1.6)**2;return P
def fine(S,step,x0,x1,y0,y1):
    from scipy.interpolate import RectBivariateSpline as R
    f=R(S.P[:,0,1],S.P[0,:,0],S.P[...,2],kx=3,ky=3);xs=np.arange(x0,x1+step/2,step);ys=np.arange(y0,y1+step/2,step);X,Y=np.meshgrid(xs,ys);return np.stack([X,Y,f(ys,xs)],-1)

def letters(shell,ws):
    """each letter prism cut to a thin shell, one at a time"""
    o=[];sh=shell.val()
    for v in vals(ws):
        for s in v.Solids():
            q=s.intersect(sh)
            for k in q.Solids():
                if k.Volume()>1e-4:o.append(k)
    return o
# ---- raised print: one flat-faced solid built face by face (no boolean work)
def _dp(p,e):
    """drop points closer than e to the line between their neighbours"""
    p=np.asarray(p,float);n=len(p)
    i=int(np.argmax(((p-p[0])**2).sum(1)))
    def r(a):
        if len(a)<3:return a
        d=a[-1]-a[0];q=np.abs(d[0]*(a[:,1]-a[0,1])-d[1]*(a[:,0]-a[0,0]))/max(np.hypot(*d),1e-9);k=int(q.argmax())
        return np.array([a[0],a[-1]]) if q[k]<e else np.vstack([r(a[:k+1])[:-1],r(a[k:])])
    return np.vstack([r(p[:i+1])[:-1],r(np.vstack([p[i:],p[:1]]))[:-1]])
def relief(pl,back,T,h0,h1,h2,cap=18400,e0=.012,S=None):
    """pl: plane; back: outline in plane coordinates; T: letter prisms standing on that plane's direction; h0,h1,h2: heights of underside, sheet, print. S: curved surface the label lies on (sheet is then made of small flat facets, each letter stays flat)"""
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
    G=[]
    for w in T:
        for v in vals(w):
            for s in v.Solids():
                f=min((f for f in s.Faces() if f.geomType()=='PLANE' and abs(f.normalAt().dot(pl.zDir))>.999),key=lambda f:pl.toLocalCoords(f.Center()).z)
                poly=lambda wr:np.array([pl.toLocalCoords(cq.Vector(*q)).toTuple()[:2] for e in _walk(wr) for q in e])
                G.append((poly(f.outerWire()),[poly(q) for q in f.innerWires()]))
    import manifold3d as M
    cs=M.CrossSection()
    for a,B in G:
        ar=lambda p:float(np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]))
        o=[a if ar(a)>0 else a[::-1]]+[b if ar(b)<0 else b[::-1] for b in B];cs=cs+M.CrossSection([np.asarray(p,float) for p in o])
    bk=np.asarray(back,float);bk=bk if ar(bk)>0 else bk[::-1];cs=(cs^M.CrossSection([bk]).offset(-.12,M.JoinType.Miter)).offset(-.004,M.JoinType.Miter);G=[]
    for c in cs.decompose():
        P=[np.array(p,float) for p in c.to_polygons()];P.sort(key=lambda p:-np.ptp(p[:,0])*np.ptp(p[:,1]));G.append((P[0],P[1:]))
    e=e0
    while 1:
        Q=[(_dp(a,e),[_dp(b,e) for b in B]) for a,B in G];Q=[(a,[b for b in B if len(b)>2]) for a,B in Q if len(a)>2];n=sum(4*sum(map(len,[a]+B)) for a,B in Q)+(2600 if S else 0)
        if n<cap:break
        e*=1.15
    O,X,Y,N=[np.array(q.toTuple()) for q in(pl.origin,pl.xDir,pl.yDir,pl.zDir)]
    def lift(p):
        """height above the plane of the curved surface at plane points p"""
        p=np.atleast_2d(p)[:,:2]
        if S is None:return np.zeros(len(p))
        ks=[tuple(q) for q in np.round(p,7)];new=[k for k in dict.fromkeys(ks) if k not in seen]
        if new:seen.update(zip(new,_lift(np.array(new))))
        return np.array([seen[k] for k in ks])
    seen={}
    def _lift(p):
        t=np.zeros(len(p))
        for _ in range(12):
            q=O+p[:,:1]*X+p[:,1:]*Y+t[:,None]*N;t=t+(np.asarray(S.z(q[:,0],q[:,1]),float)-q[:,2])*N[2]
        return t
    pts=lambda p,h:[cq.Vector(*q) for q in O+np.asarray(p)[:,:1]*X+np.asarray(p)[:,1:2]*Y+np.asarray(h,float).reshape(-1,1)*N]
    F=[];face=lambda o,H=():F.append((o,H))
    def side(a,b):
        for i in range(len(a)):
            j=(i+1)%len(a);face([a[i],a[j],b[j],b[i]])
    if S is not None:
        b=np.array(back,float);o=[]
        for i in range(len(b)):
            d=b[(i+1)%len(b)]-b[i];k=max(1,int(np.hypot(*d)/4));o+=[b[i]+d*q/k for q in range(k)]
        back=np.array(o)
        def dens(a):
            r=[]
            for i in range(len(a)):
                d=a[(i+1)%len(a)]-a[i];k=max(1,int(np.hypot(*d)/4));r+=[a[i]+d*q/k for q in range(k)]
            return np.array(r)
        Q=[(dens(a),B) for a,B in Q]
    def tri(outer,holes,area=5):
        import triangle
        V=[];E=[];C=[]
        for r in [outer]+holes:
            k=len(V);V+=list(map(tuple,r));E+=[(k+i,k+(i+1)%len(r)) for i in range(len(r))]
        for r in holes:C.append(_inside(r))
        d=dict(vertices=np.array(V),segments=np.array(E))
        if C:d['holes']=np.array(C)
        t=triangle.triangulate(d,f'pYYqa{area}');return t['vertices'],t['triangles']
    back=np.asarray(back,float);back=back if np.sum(back[:,0]*np.roll(back[:,1],-1)-np.roll(back[:,0],-1)*back[:,1])>0 else back[::-1];lb=lift(back)
    def top(outer,holes,h,area=5):
        if S is None:face(pts(outer if h>h0 else outer[::-1],np.full(len(outer),h)),[pts(r[::-1],np.full(len(r),h)) for r in holes])
        else:
            v,t=tri(outer,holes,area);p=pts(v,lift(v)+h)
            for a in t:face([p[k] for k in (a if h>h0 else a[::-1])])
    
    HO=[(k,m) for k,(a,B) in enumerate(Q) for m in range(len(B))];kid={h:[] for h in HO};free=[]
    for k,(a,B) in enumerate(Q):   # letters that stand inside a ring belong to the sheet inside that ring
        c=[(np.ptp(Q[i][1][m][:,0]),(i,m)) for i,m in HO if i!=k and _pin(a[0],Q[i][1][m])]
        (kid[min(c)[1]] if c else free).append(a)
    top(back,[],h0,14);top(back,free,h1);side(pts(back,lb+h0),pts(back,lb+h1))
    for k,(a,B) in enumerate(Q):
        A=np.vstack([a]+B);la=lift(A);M=np.linalg.lstsq(np.c_[A,np.ones(len(A))],la,rcond=None)[0];fl=lambda p:np.c_[p,np.ones(len(p))]@M+h2
        long=S is not None and max(np.ptp(a,axis=0))>4
        if long:fl=lambda p:lift(p)+h2   # rules and joined words follow the sheet instead of staying flat
        ta=pts(a,fl(a));side(pts(a,lift(a)+h1),ta);TB=[pts(b,fl(b)) for b in B]
        if long:top(a,[b[::-1] for b in B],h2,4)
        else:face(ta,TB)
        for m,(b,tb) in enumerate(zip(B,TB)):side(pts(b,lift(b)+h1),tb);top(b[::-1],kid[k,m],h1)
    s=facesolid(F);print(f'relief: {len(Q)} letters, detail {e:.3f} mm, {len(F)} faces',flush=True);return cq.Workplane(obj=s)
def facesolid(F):
    """closed solid from flat faces given as corner loops that share their corners exactly"""
    from OCP.BRep import BRep_Builder
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeVertex as MV,BRepBuilderAPI_MakeEdge as ME,BRepBuilderAPI_MakeFace as MF
    from OCP.TopoDS import TopoDS_Wire,TopoDS_Shell,TopoDS_Solid,TopoDS
    from OCP.gp import gp_Pnt,gp_Pln,gp_Dir
    B=BRep_Builder();VV={};EE={};use={}
    def vx(p):
        k=tuple(np.round(p.toTuple(),6))
        if k not in VV:VV[k]=(len(VV),MV(gp_Pnt(*k)).Vertex(),k)
        return VV[k]
    def wire(L):
        w=TopoDS_Wire();B.MakeWire(w);q=[vx(p) for p in L]
        for i in range(len(q)):
            a,b=q[i-1],q[i];k=(min(a[0],b[0]),max(a[0],b[0]))
            if k not in EE:x,y=(a,b) if a[0]<b[0] else (b,a);EE[k]=ME(x[1],y[1]).Edge()
            use[k]=use.get(k,0)+(1 if a[0]<b[0] else -1);e=EE[k];B.Add(w,e if a[0]<b[0] else TopoDS.Edge_s(e.Reversed()))
        w.Closed(True);return w,np.array([v[2] for v in q])
    sh=TopoDS_Shell();B.MakeShell(sh)
    for o,H in F:
        w,p=wire(o);n=np.zeros(3)
        c=p.mean(0)
        for i in range(len(p)):n+=np.cross(p[i-1]-c,p[i]-c)
        f=MF(gp_Pln(gp_Pnt(*map(float,c)),gp_Dir(*map(float,n))),w,False)
        for h in H:f.Add(wire(h)[0])
        B.Add(sh,f.Face())
    bad=[k for k,v in use.items() if v];assert not bad,f'{len(bad)} edges do not close'
    sh.Closed(True);so=TopoDS_Solid();B.MakeSolid(so);B.Add(so,sh)
    from OCP.ShapeFix import ShapeFix_Solid
    q=ShapeFix_Solid(so);q.Perform();return cq.Shape.cast(q.Solid())
def _inside(r):
    """a point well inside a polygon"""
    r=np.asarray(r);n=len(r);best=None
    for i in range(n):
        a,b=r[i],r[(i+1)%n];m=(a+b)/2;d=b-a;L=np.hypot(*d)
        if L<1e-6:continue
        for sg in(1,-1):
            nn=np.array([-d[1],d[0]])/L*sg;q=m+nn*1e-3
            if _pin(q,r):
                t=min((x for x in _hits(q,nn,r)),default=0)
                if best is None or t>best[0]:best=(t,q+nn*t/2)
    return best[1]
def _pin(q,r):
    c=False
    for i in range(len(r)):
        a,b=r[i-1],r[i]
        if (a[1]>q[1])!=(b[1]>q[1]) and q[0]<(b[0]-a[0])*(q[1]-a[1])/(b[1]-a[1])+a[0]:c=not c
    return c
def _hits(q,d,r):
    for i in range(len(r)):
        a,b=r[i-1],r[i];e=b-a;k=d[0]*e[1]-d[1]*e[0]
        if abs(k)<1e-12:continue
        w=a-q;t=(w[0]*e[1]-w[1]*e[0])/k;u=(w[0]*d[1]-w[1]*d[0])/k
        if t>1e-6 and -1e-9<=u<=1+1e-9:yield t
def loc(pl,P,S=None):
    """world points to plane coordinates"""
    return [pl.toLocalCoords(cq.Vector(*(tuple(p) if len(p)==3 else (p[0],p[1],float(np.ravel(S.z(p[0],p[1]))[0]))))).toTuple()[:2] for p in P]
def _walk(wr):
    """edges of a wire in order, each as a run of points without its last one"""
    from OCP.BRepTools import BRepTools_WireExplorer
    from OCP.TopAbs import TopAbs_REVERSED
    x=BRepTools_WireExplorer(wr.wrapped);o=[]
    while x.More():
        e=cq.Edge(x.Current());n=1 if e.geomType()=='LINE' else 9;t=np.linspace(0,1,n+1)
        if x.Orientation()==TopAbs_REVERSED:t=t[::-1]
        a,b=e._bounds();q=[e.positionAt(a+(b-a)*k,mode='parameter').toTuple() for k in t]
        o.append(q[:-1]);x.Next()
    return o
def flatness(S,poly,n=15):
    """best plane through a surface patch, and how far the patch strays from it"""
    A,B,C,D=[np.array(p,float) for p in poly];g=np.linspace(0,1,n);p=np.array([(A*(1-u)+B*u)*(1-v)+(D*(1-u)+C*u)*v for u in g for v in g]);z=np.asarray(S.z(p[:,0],p[:,1]),float);M=np.c_[p,np.ones(len(p))];k=np.linalg.lstsq(M,z,rcond=None)[0];r=z-M@k;return k,r.min(),r.max()

def regfit(P,M,sg,dx):
    """local plane fit with Gaussian weights that only uses the grid points marked in M; carries on smoothly outside them"""
    from scipy.ndimage import gaussian_filter as G
    X,Y,Z=P[...,0],P[...,1],P[...,2];o=None
    for s in(sg,sg*2.5,sg*7):
        g=lambda a:G(a,s/dx,mode='constant',truncate=4);w=M.astype(float);W=g(w)+1e-12;Sx,Sy,Sz=[g(w*a)/W for a in(X,Y,Z)];xx=g(w*X*X)/W-Sx*Sx+1e-3;yy=g(w*Y*Y)/W-Sy*Sy+1e-3;xy=g(w*X*Y)/W-Sx*Sy;xz=g(w*X*Z)/W-Sx*Sz;yz=g(w*Y*Z)/W-Sy*Sz
        d=xx*yy-xy*xy;a=(xz*yy-yz*xy)/d;b=(yz*xx-xz*xy)/d;f=Sz+a*(X-Sx)+b*(Y-Sy);c=smooth((W-.04)/.12)
        o=(f,c) if o is None else (np.where(o[1]>=1,o[0],o[0]*o[1]+f*(1-o[1])),np.maximum(o[1],c))
    return o[0]

def sheetmesh(P,outer,holes,t,lines=(),cap=18400,edge=5):
    """clean triangle mesh of a sheet: corners on the outline and along the given crease lines first, then points where the shape bends most"""
    import triangle,trimesh
    from scipy.interpolate import RectBivariateSpline as R
    f=R(P[:,0,1],P[0,:,0],P[...,2],kx=3,ky=3);z=lambda p:f.ev(p[:,1],p[:,0])
    def dens(a,e=edge):
        a=np.asarray(a,float);r=[]
        for i in range(len(a)):
            d=a[(i+1)%len(a)]-a[i];k=max(1,int(np.hypot(*d)/e));r+=[a[i]+d*q/k for q in range(k)]
        return np.array(r)
    slim=lambda a,e:_dp(np.asarray(a,float),e)
    V=[];E=[];C=[]
    for r in [dens(slim(outer,.12),9)]+[dens(slim(h,.18),7) for h in holes]:
        k=len(V);V+=list(map(tuple,r));E+=[(k+i,k+(i+1)%len(r)) for i in range(len(r))]
    for h in holes:C.append(_inside(np.asarray(h,float)))
    nb=len(V);V=np.array(V);E=np.array(E);po=Path(outer);ok=lambda q,g:q[(sdist(q[:,0],q[:,1],outer)>g)&np.all([sdist(q[:,0],q[:,1],h)<-g for h in holes] or [np.ones(len(q),bool)],axis=0)]
    I=[ok(np.array(l,float),1.6) for l in lines];I=np.vstack([q for q in I if len(q)]) if any(len(q) for q in I) else np.zeros((0,2))
    if len(I):
        from scipy.spatial import cKDTree
        keep=np.ones(len(I),bool)
        for a,b in sorted(cKDTree(I).query_pairs(1.3)):
            if keep[a]:keep[b]=False
        I=I[keep]
    n0=len(I);bc=np.array([(1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6),(.45,.45,.1),(.45,.1,.45),(.1,.45,.45)])
    def grow(I,lim,tol):
        """add points where the triangles miss the shape most, up to lim triangles"""
        for it in range(70):
            d=dict(vertices=np.vstack([V,I]),segments=E)
            if C:d['holes']=np.array(C)
            m=triangle.triangulate(d,'pYY');v,T=m['vertices'],m['triangles'];n=len(T);zz=z(v);room=(lim-n)//2
            q=np.einsum('kj,tjc->tkc',bc,v[T]);qq=q.reshape(-1,2);e=np.abs(np.einsum('kj,tj->tk',bc,zz[T])-z(qq).reshape(n,-1));e=e/np.sqrt(1+f.ev(qq[:,1],qq[:,0],dy=1)**2+f.ev(qq[:,1],qq[:,0],dx=1)**2).reshape(e.shape);L=np.linalg.norm(v[T]-np.roll(v[T],1,1),axis=2).max(1);w0=e.max(1);e=e+np.where(L>26,.15,0)[:,None];w=e.max(1)
            if room<20:break
            b=np.argsort(-w);b=b[w[b]>tol][:min(room,max(60,n//6))]
            if not len(b):break
            N=ok(q[b,e[b].argmax(1)],1.);I=np.vstack([I,N])
            if not len(N):break
        return v,T,zz,w0
    tot=cap-4-2*nb;low=int(tot*.32);I2=I[::4]
    vb,Tb,zb,wb=grow(I2,low,.05);v,T,zz,w=grow(I,tot-len(Tb),.03)
    n=len(v);top=np.c_[v,zz];bot=np.c_[vb,zb-t];F=[T,Tb[:,::-1]+n];S=[]
    cnt={(int(a[i]),int(a[(i+1)%3])) for a in T for i in range(3)}
    for a,b in cnt:
        if (b,a) not in cnt:S+=[(b,a,a+n),(b,a+n,b+n)]   # the outline corners come first and are the same in both layers
    F.append(np.array(S));M=trimesh.Trimesh(np.vstack([top,bot]),np.vstack(F),process=False);M.remove_unreferenced_vertices()
    print(f'outline {nb}, set points {n0}; upper side {len(T)} triangles, 99% within {np.percentile(w,99):.2f}, worst {w.max():.2f}; under side {len(Tb)}, 99% {np.percentile(wb,99):.2f}, worst {wb.max():.2f}; closed {M.is_watertight}',flush=True);return M
def _dp2(r,mn):
    """drop corners closer than mn to the one before"""
    o=[r[0]]
    for q in r[1:]:
        if np.hypot(*(q-o[-1]))>=mn:o.append(q)
    if np.hypot(*(o[-1]-o[0]))<mn:o.pop()
    return np.array(o)
def along(line,offs,step,closed=False):
    """rows of points beside a line, for sheetmesh"""
    p=np.array(line,float);p=np.vstack([p,p[:1]]) if closed else p;L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=np.arange(0,L[-1],step);q=np.c_[np.interp(s,L,p[:,0]),np.interp(s,L,p[:,1])];d=np.gradient(q,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;n=np.c_[-d[:,1],d[:,0]];return [q+n*o for o in offs]
MESH={}
