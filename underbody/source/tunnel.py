"""Transmission tunnel as the owner's two console scans of 27 December show it (passenger side, Y 1000 to 1340): 796 points on the carpet beside the console, both scans within 2 mm (rms).
The flank slopes and the tunnel narrows evenly toward the rear. Driver's side mirrored (not scanned). Top height from the underbody's floor pan (Z 411 at the shifter, also from a scan).
Ahead of Y 960 and behind Y 1345 the width stays as it is there (no scan)."""
import math,numpy as np
C_=(146.76,-34.69,-36.26,7.30,12.13,.57,-1.3); CARPET=5.; GAP=2.
DY=26.     # whole tunnel moved rearward 26 mm, solved in four photos by the interior set, 29 December
_sp=lambda a,s:s*math.log(1+math.exp(max(-60.,min(60.,a/s))))
def _ye(y): y=y-DY; return 962+_sp(y-962,16)-_sp(y-1345,16)
def W(y,z):                              # half width of the carpet's outer face at height Z
    u=(_ye(y)-1160)/150; v=(min(z,440)-320)/100; w=max(0,(262-z)/50); return C_[0]+C_[1]*u+C_[2]*v+C_[3]*u*v+C_[4]*v*v+C_[5]*u*u+C_[6]*w*w
def H(y):                                # top of the carpet: floor pan's top + 7, in soft bends
    r=lambda q:_sp(q-1012,14)-_sp(q-1186,14); return 458-51.*(r(y-DY-6)/174.)+GAP+CARPET
def half(y,g=0.,zb=210.,n=(7,7,6)):      # outline of one half from the foot up to the middle; g in mm inward (5: inside of the carpet, 7: steel)
    r=26.; h=H(y); zc=h-r; s=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+s*s); a0=math.atan(s); P=[]
    z1=zc+r*math.sin(a0)
    for z in np.linspace(zb,z1-6,n[0]):
        d=-(W(y,z+1)-W(y,z-1))/2; k=math.sqrt(1+d*d); P.append((W(y,z)-g/k,z-g*d/k))
    P[0]=(W(y,zb)-g*math.sqrt(1+((W(y,zb+1)-W(y,zb-1))/2)**2),zb)
    for a in np.linspace(a0,math.pi/2,n[1]): P.append((xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a)))
    for x in np.linspace(xc,0,n[2])[1:]: P.append((x,h-g))
    return P
def outline(y,g=0.,zb=210.): q=half(y,g,zb); return [(-x,z) for x,z in q[:-1]]+q[::-1]
# ---- underbody: the shape above comes from the interior set (source/tunnel3.py); here it becomes the floor pan's sheet
import cadquery as cq
from cadquery import Vector as V,Edge,Wire,Solid
def RS(y): y=y-DY; return 7+37-16*min(1.,max(0.,(y-1140)/100.))      # corner radius from the interior set's table: steel 37 mm ahead of Y 1140, 21 mm from Y 1240 back
def side(y,g,zb):
    """flank, rounded corner and roof edge of one half, for the face g inside the carpet"""
    r=RS(y); h=H(y); zc=h-r; k=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+k*k); a0=math.atan(k); z1=zc+r*math.sin(a0); F=[]
    c=lambda a:(xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a))
    for z in np.linspace(zb,z1-12,5):
        d=-(W(y,z+1)-W(y,z-1))/2; q=math.sqrt(1+d*d); F.append((W(y,z)-g/q,z-g*d/q) if z>zb else (W(y,z)-g*q,z))
    return F+[c(a0)],c((a0+math.pi/2)/2),c(math.pi/2)
def body(g,y0,y1,zb=195.):
    """space inside the tunnel's face that lies g inside the carpet: 7 is the outside of the steel, 9 its inside"""
    def wire(y):
        F,m,t=side(y,g,zb); v=lambda p,k=1:V(float(k*p[0]),float(y),float(p[1])); L=[v(p) for p in F]; M=[v(p,-1) for p in F]
        return Wire.assembleEdges([Edge.makeSpline(L),Edge.makeThreePointArc(L[-1],v(m),v(t)),Edge.makeLine(v(t),v(t,-1)),Edge.makeThreePointArc(v(t,-1),v(m,-1),M[-1]),Edge.makeSpline(M[::-1]),Edge.makeLine(M[0],L[0])])
    up=lambda s:s if s.Volume()>0 else Solid(s.wrapped.Reversed())
    # straight ahead of Y 900 and behind Y 1420, one smooth surface between
    a,b=max(y0,926.),min(y1,1446.); S=[]
    if y0<a: S.append(up(Solid.makeLoft([wire(y0),wire(a)],True)))
    if a<b: S.append(up(Solid.makeLoft([wire(float(y)) for y in np.linspace(a,b,max(3,round((b-a)/40)+1))],False)))
    if b<y1: S.append(up(Solid.makeLoft([wire(b),wire(y1)],True)))
    return S[0] if len(S)==1 else S[0].fuse(*S[1:])
