"""Transmission tunnel as the owner's two console scans of 27 December show it (passenger side, Y 1000 to 1340): 796 points on the carpet beside the console, both scans within 2 mm (rms).
The flank slopes and the tunnel narrows evenly toward the rear. Driver's side mirrored (not scanned). Top height from the underbody's floor pan (Z 411 at the shifter, also from a scan).
Ahead of Y 960 and behind Y 1345 the width stays as it is there (no scan)."""
import math,numpy as np
C_=(146.76,-34.69,-36.26,7.30,12.13,.57,-1.3); CARPET=5.; GAP=2.
_sp=lambda a,s:s*math.log(1+math.exp(max(-60.,min(60.,a/s))))
def _ye(y): return 962+_sp(y-962,16)-_sp(y-1345,16)
def W(y,z):                              # half width of the carpet's outer face at height Z; moved with the console (+26, -4) on 29 December
    y-=26.; z+=4.
    u=(_ye(y)-1160)/150; v=(min(z,440)-320)/100; w=max(0,(262-z)/50); return C_[0]+C_[1]*u+C_[2]*v+C_[3]*u*v+C_[4]*v*v+C_[5]*u*u+C_[6]*w*w
def H(y):                                # top of the carpet: floor pan's top + 7, in soft bends
    y-=26.
    r=lambda q:_sp(q-1012,14)-_sp(q-1186,14); return 458-51.*(r(y-6)/174.)+GAP+CARPET+2.2*min(1.,max(0.,(y-1540)/200))      # the floor pan rises a little again behind Y 1600
def RC(y): y-=26.; t=min(1.,max(0.,(y-1140)/100)); return 44.-16.*t*t*(3-2*t)      # shoulder radius: 44 ahead of the shifter (the console side's scanned lower edge needs it), 28 behind Y 1240 (scan at Z 400)
def half(y,g=0.,zb=210.,n=(7,7,6)):      # outline of one half from the foot up to the middle; g in mm inward (5: inside of the carpet, 7: steel)
    r=RC(y); h=H(y); zc=h-r; s=-(W(y,zc+1)-W(y,zc-1))/2; xc=W(y,zc)-r*math.sqrt(1+s*s); a0=math.atan(s); P=[]
    z1=zc+r*math.sin(a0)
    for z in np.linspace(zb,z1-6,n[0]):
        d=-(W(y,z+1)-W(y,z-1))/2; k=math.sqrt(1+d*d); P.append((W(y,z)-g/k,z-g*d/k))
    P[0]=(W(y,zb)-g*math.sqrt(1+((W(y,zb+1)-W(y,zb-1))/2)**2),zb)
    for a in np.linspace(a0,math.pi/2,n[1]): P.append((xc+(r-g)*math.cos(a),zc+(r-g)*math.sin(a)))
    for x in np.linspace(xc,0,n[2])[1:]: P.append((x,h-g))
    return P
def outline(y,g=0.,zb=210.,n=(7,7,6)): q=half(y,g,zb,n); return [(-x,z) for x,z in q[:-1]]+q[::-1]
def solid(g=0.,y0=612.,y1=1836.,zb=210.,t=None):
    """the tunnel's body up to that face; with t a shell of thickness t inward"""
    from build123d import Wire,Edge,Vector,Solid
    ys=np.linspace(y0,y1,max(4,round((y1-y0)/27)+1)); w=[]      # even steps: uneven ones make the loft swing at its ends
    zb_=zb
    for y in ys:
        y=float(y); zb=seam(y) if zb_ is None else zb_; V=lambda q:[Vector(float(x),y,float(z)) for x,z in q]; o=V(outline(y,g,zb))
        if t is None: e=[Edge.make_spline(o),Edge.make_line(o[-1],o[0])]
        else: i=V(outline(y,g+t,zb))[::-1]; e=[Edge.make_spline(o),Edge.make_line(o[-1],i[0]),Edge.make_spline(i),Edge.make_line(i[-1],o[0])]
        w.append(Wire(e))
    s=Solid.make_loft(w,False); return s if s.volume>0 else Solid(s.wrapped.Reversed())
def flanks(y0=562.,y1=1840.,zb=150.,ny=19):       # the whole tunnel body for cutting the floor carpets, from few points: a light surface, so the cut edges stay light too
    from build123d import Wire,Edge,Vector,Solid
    w=[]
    for y in np.linspace(y0,y1,ny):
        y=float(y); q=np.array(half(y,0.,zb,(60,60,6)))[:119]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=60; t=np.r_[np.linspace(0,d[k],6),np.linspace(d[k],d[-1],6)[1:]]
        P=[Vector(float(np.interp(u,d,q[:,0])),y,float(np.interp(u,d,q[:,1]))) for u in t]; Q=[Vector(-p.X,p.Y,p.Z) for p in P][::-1]
        w.append(Wire([Edge.make_spline(P),Edge.make_line(P[-1],Q[0]),Edge.make_spline(Q),Edge.make_line(Q[-1],P[0])]))
    s=Solid.make_loft(w,False); return s if s.volume>0 else Solid(s.wrapped.Reversed())
def seam(y):                             # lower edge of the tunnel carpet, where the floor carpets' cove ends
    zf=float(np.interp(y,[576.2,706.6,720],[416,190,190])); s=min(1.,max(0.,(1110-y)/110)); return max(232+62*s*s*(3-2*s),zf+34) if y>640 else zf+34
def grid(t=CARPET,y0=612.,y1=1836.,zb=None,ny=78):       # the carpet's shell as an even mesh; the kernel's own mesh of this surface is either huge or wavy
    import trimesh; n=(12,9,7); Y=np.linspace(y0,y1,ny); A=np.array([[(x,y,z) for x,z in outline(y,0.,seam(y) if zb is None else zb,n)] for y in Y]); B=np.array([[(x,y,z) for x,z in outline(y,t,seam(y) if zb is None else zb,n)] for y in Y]); G=np.concatenate([A,B[:,::-1]],1); a,b=G.shape[:2]; I=np.arange(a*b).reshape(a,b); F=[]
    for i in range(a-1):
        for j in range(b): p,q,r,s=I[i,j],I[i,(j+1)%b],I[i+1,(j+1)%b],I[i+1,j]; F+=[(p,q,r),(p,r,s)]
    h=b//2
    for i,f in((0,1),(a-1,-1)):
        for j in range(h-1): p,q,r,s=I[i,j],I[i,j+1],I[i,b-2-j],I[i,b-1-j]; F+=[(p,r,q)[::f],(p,s,r)[::f]]
    m=trimesh.Trimesh(G.reshape(-1,3),F,process=False); 
    if m.volume<0: m.invert()
    return m
