"""Small CAD helpers. mm, car axes: +X car's left, +Y rear, +Z up, zero on the ground under the front axle."""
import cadquery as cq, numpy as np, math
from cadquery import Vector as V, Edge, Wire, Face, Solid, Workplane as W
PARTS={}
def part(name,title,area,pair,color,material,level,source,replaces=''):
    def d(f): PARTS[name]=dict(fn=f,title=title,area=area,side='left, mirrored right' if pair else 'one',color=color,material=material,level=level,source=source,replaces=replaces); return f
    return d
def v(p): return V(*map(float,p))
def fuse(*s):
    s=[x.val() if isinstance(x,W) else x for x in s]; r=s[0]
    if len(s)>1: r=r.fuse(*s[1:],tol=1e-4)
    return r.clean()
def cut(a,*b):
    b=[x.val() if isinstance(x,W) else x for x in b]; a=a.val() if isinstance(a,W) else a
    return a.cut(*b)
def cyl(p,q,r,r2=None):
    p,q=v(p),v(q); d=q-p
    return Solid.makeCylinder(r,d.Length,p,d) if r2 is None else Solid.makeCone(r,r2,d.Length,p,d)
def ring(p,q,ro,ri): return cyl(p,q,ro).cut(cyl(v(p)-(v(q)-v(p))*.2,v(q)+(v(q)-v(p))*.2,ri)) if 0 else cyl(p,q,ro).cut(cyl(ext(p,q,-5),ext(q,p,-5),ri))
def ext(p,q,d): p,q=np.array(p,float),np.array(q,float); u=(q-p)/np.linalg.norm(q-p); return tuple(p+u*d)
def box(x0,y0,z0,x1,y1,z1,r=0,sel=None):
    b=W('XY').box(x1-x0,y1-y0,z1-z0).translate(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
    if r: b=(b.edges(sel) if sel else b.edges()).fillet(r)
    return b.val()
def path(pts,R):
    """polyline with rounded corners; R one radius or one per inner corner"""
    P=[np.array(p,float) for p in pts]; n=len(P); R=[R]*(n-2) if np.isscalar(R) else R; E=[]; a=P[0]
    for i in range(1,n-1):
        u=P[i-1]-P[i]; w=P[i+1]-P[i]; lu,lw=np.linalg.norm(u),np.linalg.norm(w); u/=lu; w/=lw; th=math.acos(np.clip(u@w,-1,1))
        if math.pi-th<.02: continue
        t=min(R[i-1]/math.tan(th/2),lu*.48,lw*.48); r=t*math.tan(th/2); b=(u+w)/np.linalg.norm(u+w); c=P[i]+b*r/math.sin(th/2)
        s,e=P[i]+u*t,P[i]+w*t; m=c-b*r
        if np.linalg.norm(s-a)>1e-3: E.append(Edge.makeLine(v(a),v(s)))
        E.append(Edge.makeThreePointArc(v(s),v(m),v(e))); a=e
    E.append(Edge.makeLine(v(a),v(P[-1]))); return Wire.assembleEdges(E)
def tube(pts,r,R=60,ri=0):
    w=path(pts,R); p=v(pts[0]); d=v(pts[1])-p
    o=Solid.sweep(Wire.makeCircle(r,p,d),[Wire.makeCircle(ri,p,d)] if ri else [],w,True,True); return o
def rail(pts,w,h,R=60,rc=6):
    """rounded rectangular bar, w sideways to the path and in the level plane, h upright"""
    p=v(pts[0]); d=(v(pts[1])-p).normalized(); x=d.cross(V(0,0,1)).normalized(); pl=cq.Plane(p,x,d)
    s=W(pl).rect(w,h).extrude(1).edges('|(%f,%f,%f)'%d.toTuple()).fillet(rc).faces('<(%f,%f,%f)'%d.toTuple()).wires().val() if 0 else None
    sk=cq.Sketch().rect(w,h).vertices().fillet(rc); f=W(pl).placeSketch(sk); pa=path(pts,R)
    return f.sweep(W(obj=pa),isFrenet=False,transition='round').val()
def poly(pts,z0,z1,r=0,plane='XY'):
    s=cq.Sketch().polygon([tuple(map(float,p)) for p in pts]+[tuple(map(float,pts[0]))])
    if r: s=s.vertices().fillet(r)
    return W(plane,origin=(0,0,z0) if plane=='XY' else (0,z0,0) if plane=='XZ' else (z0,0,0)).placeSketch(s).extrude((z1-z0)*(-1 if plane=='XZ' else 1)).val()
def lathe(prof,o=(0,0,0),axis='x'):
    """(radius, along) profile turned about an axis through o"""
    w=W('XZ').polyline([(a,r) for r,a in prof]).close().revolve(360,(0,0,0),(1,0,0)).val() 
    if axis=='y': w=w.rotate(V(0,0,0),V(0,0,1),90)
    if axis=='z': w=w.rotate(V(0,0,0),V(0,1,0),-90)
    return w.translate(v(o))
def loft(secs): return Solid.makeLoft(secs,True)
def rrect(cx,y,cz,w,h,r):
    """rounded rectangle wire standing across the car at y"""
    s=cq.Sketch().rect(w,h).vertices().fillet(min(r,w/2-.5,h/2-.5)); return W(cq.Plane((cx,y,cz),(1,0,0),(0,-1,0))).placeSketch(s).extrude(1).faces('>Y').wires().val()
def bolt(p,d,af=17,h=10,l=0):
    p,d=np.array(p,float),np.array(d,float); d/=np.linalg.norm(d); hx=W(cq.Plane(tuple(p),normal=tuple(d))).polygon(6,af/math.cos(math.pi/6)).extrude(h).val()
    fl=cyl(p-d*.2,p+d*2.5,af*.72); return [hx,fl]+([cyl(p-d*l,p+d*.2,af*.35)] if l else [])
def rotx(s,a,y,z): return s.rotate(V(0,y,z),V(1,y,z),a)
def tryfil(s,r,sel):
    try:
        q=sel(W(obj=s)).fillet(r).val()
        if q.isValid() and q.Volume()>0: return q
    except Exception: pass
    print('   fillet skipped',r); return s

NSET={}      # parts that are a set of loose pieces: name -> how many
def many(name,n): NSET[name]=n
def group(*s):
    q=[]
    for x in s: q+=(x.val() if isinstance(x,W) else x).Solids()
    return cq.Compound.makeCompound(q)
def coilx(p,q,r,w,n):
    """helical spring from p to q, mean radius r, wire radius w, with straight ends on the axis"""
    p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); h=Wire.makeHelix(L/n,L,r); pr=Wire.makeCircle(w,V(r,0,0),V(0,2*math.pi*r,L/n))
    s=Solid.sweep(pr,[],h,True,True); d=(q-p)/L; pl=cq.Plane(tuple(p),normal=tuple(d)); s=s.moved(pl.location)
    hk=[]
    for t,k in((0,1),(L,-1)):
        hk.append(cyl((r-w*1.2,0,t),(-w*.5,0,t),w) if 0 else cyl((r,0,t),(-w*.2,0,t),w*.98)); hk.append(cyl((0,0,t+k*w*.5),(0,0,t-k*5*w),w*.98))
    return fuse(s,*[x.moved(pl.location) for x in hk])
def arcpoly(r0,r1,a0,a1,n=24):
    """outline of a ring sector, angles in degrees from +Z towards +Y, as (y,z) points"""
    A=np.radians(np.linspace(a0,a1,n)); return [(r1*math.sin(t),r1*math.cos(t)) for t in A]+[(r0*math.sin(t),r0*math.cos(t)) for t in A[::-1]]
def sector(r0,r1,a0,a1,x0,x1):
    """clean ring sector about the x axis"""
    s=ring((x0,0,0),(x1,0,0),r1,r0); f=lambda t:(r1*3*math.sin(math.radians(t)),r1*3*math.cos(math.radians(t))); m=np.linspace(a0,a1,5)
    return s.intersect(poly([(0,0)]+[f(t) for t in m],min(x0,x1)-1,max(x0,x1)+1,0,'YZ'))
