"""Clean-curve helpers for the console: outlines are true lines and tangent arcs, walls are one smooth surface each.
Wall law: half width at Z 430 is a convex degree-6 curve fitted to the scan (rms 0.7 mm driver, 1.1 mm passenger), plus one twist law for both sides."""
from base import *
import numpy as np, math, pickle, time
T0=time.time()
def say(*a): print(f'[{time.time()-T0:5.1f}]',*a,flush=True)
PD,PP=[[28.801929800639716, 1.7958868052051329, -48.39702988267585, -13.964244140902336, 69.75177449616962, -25.11708814477725, 88.94729392001828], [2.1910687578638206, 18.208029889941994, -11.23120258149818, -47.67273673900664, 66.45625431880364, -29.78003293826774, 90.46890087806769]]      # side walls: fitted curves, driver and passenger
def sm(t): t=np.clip(t,0,1); return t*t*t*(10-15*t+6*t*t)
twist=lambda y:-.02+.245*sm((1165-np.asarray(y,float))/215)
tuck=lambda y:7.0e-4*np.clip(np.asarray(y,float)-1870,0,None)**2      # the last 10 cm draw in a little, photo from above
def wx(s,y,z,off=0.): return s*(np.polyval(PD if s>0 else PP,(np.asarray(y,float)-1430)/560)+3.-tuck(y)+twist(y)*(np.asarray(z,float)-430)-off)
def wall(s,off,y0=862,y1=1992,z0=300,z1=740):     # one smooth surface through points of the wall law
    ys=np.linspace(y0,y1,24); return Face.make_surface_from_array_of_points([[Vector(float(wx(s,y,z,off)),float(y),float(z)) for z in np.linspace(z0,z1,5)] for y in ys],tol=.02,min_deg=3,max_deg=5)
def segs2(pts,rad):
    """closed outline: corners rounded with true arcs -> list of ('l',a,b) / ('a',a,mid,b)"""
    P=[np.array(p,float) for p in pts]; n=len(P); A=[]
    for i,p in enumerate(P):
        r=rad[i] if hasattr(rad,'__len__') else rad
        if r<=0: A.append((p,p,None)); continue
        a=P[i-1]-p; b=P[(i+1)%n]-p; la,lb=np.linalg.norm(a),np.linalg.norm(b); a/=la; b/=lb; h=math.acos(max(-1,min(1,a@b)))/2; d=r/math.tan(h)
        c=p+(a+b)/np.linalg.norm(a+b)*r/math.sin(h); m=c+(p-c)/np.linalg.norm(p-c)*r; A.append((p+a*d,p+b*d,m))
    S=[]
    for i in range(n):
        a,b,m=A[i]
        if m is not None: S.append(('a',a,m,b))
        q=A[(i+1)%n][0]
        if np.linalg.norm(q-b)>1e-4: S.append(('l',b,q))
    return S
def rwire(pts,rad,f):       # f: (u,v) -> 3D point, an isometry of the plane
    E=[]
    for s in segs2(pts,rad): q=[Vector(*map(float,f(*p))) for p in s[1:]]; E.append(Edge.make_line(*q) if s[0]=='l' else Edge.make_three_point_arc(*q))
    return Wire(E)
def rz(pts,rad,z0,z1): return Solid.extrude(Face(rwire(pts,rad,lambda x,y:(x,y,z0))),Vector(0,0,z1-z0))
def ry(pts,rad,x0,x1): return Solid.extrude(Face(rwire(pts,rad,lambda y,z:(x0,y,z))),Vector(x1-x0,0,0))      # outline in Y,Z
def taper(p0,r0,z0,p1,r1,z1): return Solid.loft([rwire(p0,r0,lambda x,y:(x,y,z0)),rwire(p1,r1,lambda x,y:(x,y,z1))],True)
def rect(x0,x1,y0,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
class Path:
    """open chain of lines with tangent arcs, in Y,Z ; gives edges, offsets and heights"""
    def __init__(s,pts,rad):    # rad for the inner corners
        P=[np.array(p,float) for p in pts]; s.P=P; s.R=[0]+list(rad)+[0]; s.S=[]; last=P[0]
        for i in range(1,len(P)-1):
            p=P[i]; r=s.R[i]; a=P[i-1]-p; b=P[i+1]-p; a/=np.linalg.norm(a); b/=np.linalg.norm(b); h=math.acos(max(-1,min(1,a@b)))/2
            if r<=0: s.S.append(('l',last,p)); last=p; continue
            d=r/math.tan(h); c=p+(a+b)/np.linalg.norm(a+b)*r/math.sin(h); m=c+(p-c)/np.linalg.norm(p-c)*r; s.S+=[('l',last,p+a*d),('a',p+a*d,m,p+b*d)]; last=p+b*d
        s.S.append(('l',last,P[-1])); s.S=[q for q in s.S if np.linalg.norm(q[1]-q[-1])>1e-4]
    def edges(s,f): return [Edge.make_line(*[Vector(*f(*p)) for p in q[1:]]) if q[0]=='l' else Edge.make_three_point_arc(*[Vector(*f(*p)) for p in q[1:]]) for q in s.S]
    def off(s,o):     # moved to the right of the travel direction by o
        L=[]; 
        for a,b in zip(s.P[:-1],s.P[1:]): d=(b-a)/np.linalg.norm(b-a); n=np.array([d[1],-d[0]]); L.append((a+n*o,d,n))
        Q=[L[0][0]]
        for (a,d,n),(c,e,m) in zip(L[:-1],L[1:]): t=np.linalg.solve(np.c_[d,-e],c-a); Q.append(a+d*t[0])
        Q.append(s.P[-1]+L[-1][2]*o); R=[]
        for i,r in enumerate(s.R[1:-1],1):
            a,b=s.P[i]-s.P[i-1],s.P[i+1]-s.P[i]; left=a[0]*b[1]-a[1]*b[0]>0; R.append(max(.01,r+(o if left else -o)) if r>0 else 0)
        return Path(Q,R)
    def pts(s,n=12):
        o=[]
        for q in s.S:
            if q[0]=='l': o+=[q[1],q[2]]
            else:
                a,m,b=q[1:]; A=np.array([2*(m-a),2*(b-a)]); c=np.linalg.solve(A,[m@m-a@a,b@b-a@a]); r=np.linalg.norm(a-c); t0=math.atan2(*(a-c)[::-1]); t1=math.atan2(*(b-c)[::-1]); dt=(t1-t0+math.pi)%(2*math.pi)-math.pi; o+=[c+r*np.array([math.cos(t0+dt*k/n),math.sin(t0+dt*k/n)]) for k in range(n+1)]
        return np.array(o)
    def z(s,y): P=s.pts(40); return float(np.interp(y,P[:,0],P[:,1]))
def closed_x(paths,x0,x1):   # paths: list of Path or list of points (spline) or 2-point lines, head to tail
    E=[]
    for p in paths:
        f=lambda y,z:(x0,float(y),float(z))
        if isinstance(p,Path): E+=p.edges(f)
        elif isinstance(p,tuple): E.append(Edge.make_bezier(*[Vector(*f(*q)) for q in p]))
        elif len(p)==2: E.append(Edge.make_line(*[Vector(*f(*q)) for q in p]))
        else: E.append(Edge.make_spline([Vector(*f(*q)) for q in p]))
    w=Wire.combine(E,tol=1e-3); w=w[0] if hasattr(w,'__len__') else w
    return Solid.extrude(Face(w),Vector(x1-x0,0,0))
