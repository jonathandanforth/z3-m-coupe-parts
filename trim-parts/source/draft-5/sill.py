"""Loading sill trim and its six square screw caps. Flat, arc, counter arc and straight arm, solved from four of the owner's photos together
(0941, 0944, 0946, 0948): middle about 1 mm, arms about 3 mm, top end of the arms about 10 mm."""
from lib import *
import numpy as np
Z0,Y0=610.1,3015.9; TH=2.4; RI,RO=10.,13.
XB,R1,A1,A2,R2=238.9,76.7,math.radians(81.),math.radians(56.9),123.8; L1=R1*A1; L2=L1+R2*(A1-A2); S1=78.; SE=266.; S0=-25.
Q0,Q1=.033,-.109
def base(s):
    if s<=0: return XB+s,Z0,0.
    c=(XB,Z0+R1)
    if s<=L1: a=s/R1; return c[0]+R1*math.sin(a),c[1]-R1*math.cos(a),a
    p=(c[0]+R1*math.sin(A1),c[1]-R1*math.cos(A1)); d=(p[0]+R2*math.sin(A1),p[1]-R2*math.cos(A1)); a=A1-(min(s,L2)-L1)/R2; q=(d[0]-R2*math.sin(a),d[1]+R2*math.cos(a)); u=max(0.,s-L2); return q[0]+u*math.cos(a),q[1]+u*math.sin(a),a
def sm(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def q(s): return Q0+(Q1-Q0)*sm(s/L1)
T=lambda s:max(0.,(s+25)/275)
yi=lambda s:3011.6-179.0*T(s)**2+292.2*T(s)**3-175.1*T(s)**4
yo=lambda s:3082.0-219.6*T(s)**2+351.8*T(s)**3-216.9*T(s)**4
ye=lambda s:yo(s)-10.3
dp=lambda s:20.-5.*max(0.,min(1.,s/SE))
def P(s,y,h):
    x,z,a=base(s); o=q(s)*(y-Y0)+h; return V(x-math.sin(a)*o,y,z+math.cos(a)*o)
E=cq.Edge; RT=math.sqrt(.5)
def pieces(s,seq): # profile as control points (y,h,weight): lines and exact quarter arcs
    o=[]; p=seq[0]
    for k in seq[1:]:
        if isinstance(k[0],tuple):
            (x1,y1),(x2,y2),(x3,y3)=p,k[0],k[1]; d=2*(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2)); ux=((x1*x1+y1*y1)*(y2-y3)+(x2*x2+y2*y2)*(y3-y1)+(x3*x3+y3*y3)*(y1-y2))/d; uy=((x1*x1+y1*y1)*(x3-x2)+(x2*x2+y2*y2)*(x1-x3)+(x3*x3+y3*y3)*(x2-x1))/d
            r=math.hypot(x1-ux,y1-uy); mx,my=(x1+x3)/2-ux,(y1+y3)/2-uy; l=math.hypot(mx,my); co=l/r; o.append([(x1,y1,1.),(ux+mx/l*r/co,uy+my/l*r/co,co),(x3,y3,1.)]); p=k[1]
        else: o.append([(p[0],p[1],1.),(k[0],k[1],1.)]); p=k
    return o
def wr(s,seq): # closed outline of one section, same curves as the long faces
    from OCP.Geom import Geom_BezierCurve; from OCP.TColgp import TColgp_Array1OfPnt; from OCP.TColStd import TColStd_Array1OfReal; from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge as ME
    e=[]
    for k in pieces(s,seq):
        if len(k)==2: e.append(E.makeLine(P(s,*k[0][:2]),P(s,*k[1][:2]))); continue
        A=TColgp_Array1OfPnt(1,3); W=TColStd_Array1OfReal(1,3)
        for i,c in enumerate(k): A.SetValue(i+1,P(s,c[0],c[1]).toPnt()); W.SetValue(i+1,c[2])
        e.append(cq.Shape.cast(ME(Geom_BezierCurve(A,W)).Edge()))
    return cq.Wire.assembleEdges(e)
def smooth(f,a,b,n=33): # solid with long faces that run through exact points of the curves (degree 5), arcs exact: no ripples
    from scipy.interpolate import make_interp_spline as MI
    from OCP.TColgp import TColgp_Array2OfPnt; from OCP.TColStd import TColStd_Array2OfReal,TColStd_Array1OfReal,TColStd_Array1OfInteger; from OCP.Geom import Geom_BSplineSurface; from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace as MF,BRepBuilderAPI_Sewing as SW,BRepBuilderAPI_MakeSolid as MS; from OCP.TopoDS import TopoDS; from OCP.BRepLib import BRepLib
    n=max(n,9); S=np.linspace(a,b,n); G=[pieces(s,f(s)) for s in S]; sew=SW(1e-4); K=5
    def arr(v,A,t): r=A(1,len(v)); [r.SetValue(i+1,t(x)) for i,x in enumerate(v)]; return r
    for k in range(len(G[0])):
        m=len(G[0][k]); X=np.array([[P(S[i],*G[i][k][j][:2]).toTuple() for j in range(m)] for i in range(n)]); sp=MI(S,X,k=K); C=sp.c; u,mu=np.unique(sp.t,return_counts=True)
        A=TColgp_Array2OfPnt(1,len(C),1,m); W=TColStd_Array2OfReal(1,len(C),1,m)
        for i in range(len(C)):
            for j in range(m): A.SetValue(i+1,j+1,V(*C[i,j]).toPnt()); W.SetValue(i+1,j+1,G[0][k][j][2])
        g=Geom_BSplineSurface(A,W,arr(u,TColStd_Array1OfReal,float),arr([0.,1.],TColStd_Array1OfReal,float),arr(mu,TColStd_Array1OfInteger,int),arr([m,m],TColStd_Array1OfInteger,int),K,m-1,False,False); sew.Add(MF(g,1e-6).Face())
    for s in(a,b): sew.Add(cq.Face.makeFromWires(wr(s,f(s))).wrapped)
    sew.Perform(); q=cq.Shape.cast(sew.SewedShape()); assert q.ShapeType()=='Shell' and sew.NbFreeEdges()==0,(f,sew.NbFreeEdges()); w=MS(TopoDS.Shell_s(q.wrapped)).Solid(); BRepLib.OrientClosedSolid_s(w); w=cq.Shape.cast(w); assert w.isValid() and w.Volume()>0,(f,a,b,w.Volume()); return cq.Workplane(w)
def full(s):
    a,b,d=yi(s),yo(s),dp(s); f=a-RI; g=b+RO; r,t=RI-TH,RO-TH
    return [(f,-d),(f,-RI),((a-RI*RT,-RI+RI*RT),(a,0)),(b,0),((b+RO*RT,-RO+RO*RT),(g,-RO)),(g,-d),(g-TH,-d),(g-TH,-RO),((b+t*RT,-RO+t*RT),(b,-TH)),(a,-TH),((a-r*RT,-RI+r*RT),(f+TH,-RI)),(f+TH,-d),(f,-d)]
def arm(s):
    a,b,d=yi(s),ye(s),dp(s); f=a-RI; r=RI-TH; w=9.
    return [(f,-d),(f,-RI),((a-RI*RT,-RI+RI*RT),(a,0)),(b-1.2,0),((b-1.2+1.2*RT,-1.2+1.2*RT),(b,-1.2)),(b,-w),(b-TH,-w),(b-TH,-TH),(a,-TH),((a-r*RT,-RI+r*RT),(f+TH,-RI)),(f+TH,-d),(f,-d)]
def endw(s):
    a,b=ye(s)-TH,yo(s); g=b+RO; return [(a,-.2),(a,-17.),(g-.2,-17.),(g-.2,-RO),((b+(RO-.2)*RT,-RO+(RO-.2)*RT),(b,-.2)),(a,-.2)]
def both(w): return many([w,mir(w)])
def prism(pts,n,d0,d1): # polygon moved along n
    n=V(*n).normalized(); w=cq.Wire.makePolygon([V(*p)+n*d0 for p in pts],close=True); return cq.Workplane(cq.Solid.extrudeLinear(w,[],n*(d1-d0)))
def flat(h0,h1,x0=-238.,x1=238.,y0=3005.,y1=3090.): # slab parallel to the flat
    g=lambda y,h:(y,Z0+Q0*(y-Y0)+h); return yz([g(y0,h0),g(y1,h0),g(y1,h1),g(y0,h1)],x0,x1)
def slab(h0,h1,a,b,n): # slab that follows the bend
    return smooth(lambda s:[(yi(s)+.2,h0),(ye(s)-1.4,h0),(ye(s)-1.4,h1),(yi(s)+.2,h1),(yi(s)+.2,h0)],a,b,n)
SL=[147.4+21*k for k in range(6)]; SM=[0,42.3,63.3,84.3,105.3,126.3]
CAPS=[(8.1,3015.5,33.3,3039.),(113.3,3036.1,138.5,3059.5)]; SQ=(167.8,3008.8,-.037,12.5,11.75)
def bend(h): g=lambda s:[(3010.,-1.2),(3080.,-1.2),(3080.,h),(3010.,h),(3010.,-1.2)]; return smooth(g,-8.,0.,5).union(smooth(g,0.,32.,21))
def long_pad(x,g=0.): return cq.Workplane('XY',origin=(x,3045.7,590)).slot2D(59.6-2*g,11.5-2*g,90).extrude(60)
def short_pad(x,g=0.):
    r=5.75-g; y0,y1=3017.7+g,3034.5-g; return cq.Workplane('XY',origin=(x,0,590)).moveTo(-r,y0+r).threePointArc((0,y0),(r,y0+r)).lineTo(r,y1-2.6).threePointArc((r-2.6+2.6*RT,y1-2.6+2.6*RT),(r-2.6,y1)).lineTo(-r+2.6,y1).threePointArc((-r+2.6-2.6*RT,y1-2.6+2.6*RT),(-r,y1-2.6)).close().extrude(40)
def sqpts(g,h): # square on the arm
    s0,y0,w,u,v=SQ; u-=g; v-=g; o=[]
    for a,b in((u,-v),(u,v),(-u,v),(-u,-v)): o.append(P(s0+a*math.cos(w)-b*math.sin(w),y0+a*math.sin(w)+b*math.cos(w),h).toTuple())
    return o
def armsq(g,h0,h1):
    s0,y0,w,u,v=SQ; c=P(s0,y0,0); n=(P(s0,y0,1)-c).normalized(); t=(P(s0+1,y0,0)-P(s0-1,y0,0)).normalized()
    b=box(-u+g,u-g,-v+g,v-g,h0,h1).rotate((0,0,0),(0,0,1),math.degrees(w)); return cq.Workplane(b.val().moved(cq.Location(cq.Plane(origin=c.toTuple(),xDir=t.toTuple(),normal=n.toTuple()))))
# pocket for the hand: three flat walls, read from two photos together
F0,F1=(3045.,Z0+Q0*29.1),(3065.3,592.5); R_=(3092.6,603.6)
def half(p,n,off=0.,big=400.): # box on the side of n of a plane
    n=V(*n).normalized(); return cq.Workplane(cq.Plane(origin=(V(*p)-n*off).toTuple(),xDir=(1,0,0) if abs(n.x)<.9 else (0,1,0),normal=n.toTuple())).rect(big,big).extrude(big/2)
def pocket(off=0.):
    nf=(0,F0[1]-F1[1],F1[0]-F0[0]); nr=(0,-(R_[1]-F1[1]),R_[0]-F1[0]); w=half((0,)+F0,nf,off).intersect(half((0,)+F1,nr,off))
    A,B,C=V(88.9,*F0),V(91.8,3085.,610.8),V(63.3,*F1); n=(B-A).cross(C-A); n=n if n.x<0 else n*-1
    return w.intersect(half(A.toTuple(),n.toTuple(),off)).intersect(half((-A.x,A.y,A.z),(-n.x,n.y,n.z),off))
SRC='Photos of the owner\'s car, 30 December 2026 (0941, 0944, 0946, 0948)'
def shell():
    c=cq.Workplane(cq.Solid.extrudeLinear(wr(S0,full(S0)),[],V(-2*base(S0)[0],0,0)))
    for f,a,b,n in((full,S0,0,17),(full,0,S1,41),(endw,S1-2.2,S1,5),(arm,S1,L1,17),(arm,L1,L2,33),(arm,L2,SE,33)): c=c.union(both(smooth(f,a,b,n)))
    return c
def make():
    B=shell()
    # pocket: outer skin first, clipped under the top face, then the hollow
    top=cq.Workplane(cq.Solid.extrudeLinear(wr(-100.,[(3020.,-.01),(yo(-100),-.01),((yo(-100)+RO*RT,-RO+RO*RT),(yo(-100)+RO,-RO)),(yo(-100)+RO,-28.),(3020.,-28.),(3020.,-.01)]),[],V(-292,0,0)))
    Pk=pocket(0.).edges(cq.selectors.BoxSelector((-120,3030,560),(120,3096,612))).fillet(2.2)
    B=B.union(pocket(TH).intersect(top)).cut(Pk)
    try: B=B.edges(cq.selectors.BoxSelector((-95,3044,610.3),(95,3046,611.9))).fillet(1.5)
    except Exception as ex: print('lip fillet',ex)
    # window in the front wall, notch in the lip
    d=V(0,-(F0[1]-F1[1]),-(F1[0]-F0[0])).normalized(); g=V(0,F1[0]-F0[0],F1[1]-F0[1]).normalized(); p=lambda x,u,w:(V(x,*F0)+g*u+d*w).toTuple()
    w=cq.Workplane(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(-48.3,*t[1:]) for t in(p(0,3.1,-3),p(0,3.1,7),p(0,28.4,7),(0,3068.5,F1[1]-6),(0,3068.5,F1[1]+4),p(0,24,-3))],close=True),[],V(105.2,0,0)))
    B=B.cut(w).cut(rbox(-17.1,17.1,3039.6,3052,600,620,1.,'|Z')).cut(box(-17.1,17.1,3045,3052,600,620))
    sl=flat(-1.2,.7); pads=[]
    for x in SL[:-1]: pads.append(long_pad(x).intersect(sl).faces('>Z').edges().chamfer(.3))
    for x in SM: pads.append(short_pad(x).intersect(sl).faces('>Z').edges().chamfer(.3))
    k=long_pad(SL[-1]).intersect(bend(.45)); pads.append(k)
    pads.append(long_pad(SL[-1],.25).intersect(bend(.7)))
    for p in pads:
        B=B.union(p)
        if abs(p.val().Center().x)>1: B=B.union(mir(p))
    for a,b,c,e in CAPS: t=box(a,c,b,e,590,640).intersect(flat(-1.4,3.)); B=B.cut(both(t))
    return B.cut(both(armsq(0.,-1.4,4.)))
def capset():
    l=[]
    for a,b,c,e in CAPS: l.append(box(a+.3,c-.3,b+.3,e-.3,590,640).intersect(flat(-1.3,.15)).faces('>Z').edges().chamfer(.25))
    l.append(armsq(.3,-1.3,.15)); return many([w for k in l for w in(k,mir(k))])
part('loading_sill_trim','Loading sill trim','cargo','one','#222224','Plastic, fine grain','photo','hatch_sill_trim',SRC,'Cameras shared with the car model; arms solved from three photos together','','','')(make)
part('loading_sill_caps','Loading sill trim, six square screw caps','cargo','one','#242427','Plastic, fine grain','photo','f_sill_caps',SRC,'Cameras shared with the car model; arms solved from three photos together','','','51478401899')(capset)
if __name__=='__main__': save(set(sys.argv[1:]) if len(sys.argv)>1 else None)
