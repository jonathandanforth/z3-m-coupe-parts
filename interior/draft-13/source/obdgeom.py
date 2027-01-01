"""Cover of the OBD socket in the console's plastic side, passenger side (BMW 51162497214 black, 51168412639 beige, "cover for CARB connection").
Measured in the owner's console scan of 27 December (x 1.035), where the cover hangs open on its strap: outline, ribs, hooks and catches on the back, and the opening with its two notches.
Front (scoop, letters, rounded edges) from BMW's photos of the part.
Local axes: x up along the cover, away from the finger scoop; y toward the rear of the car; z outward, 0 on the plastic side. The zero point is the middle of the cover."""
from base import *
import consoleside as CS
from shapely.geometry import Polygon as SP, box as SB, Point
L,W,T,R=80.6,57.6,3.8,4.5               # cover: length, width, thickness, corner radius
OX0,OX1,OY0,OY1=-38.5,26.8,-23.,20.5    # opening
NOT=((-16.7,-7.1),(16.,25.6)); NY=24.   # its two notches in the rear edge, and how deep they go
HX=(-16.3,15.9); HW=8.5                 # hooks and catches: middle and width in the scan
WALL=2.6                                # plastic wall at the opening: MEASURE BEFORE PRINTING
AN=CS.AN+.0015*CS.AX+.0023*CS.AY; AN/=np.linalg.norm(AN); AX=CS.AX-AN*(CS.AX@AN); AX/=np.linalg.norm(AX); AY=np.cross(AN,AX); C0=CS.P0-CS.AN*.096+np.array([0,CS.SH(CS.P0[0],CS.P0[1])-CS.P0[1],0])          # laid on the plastic side, which is flat within 0.1 mm here
LOC=Plane(origin=tuple(C0),x_dir=tuple(AX),z_dir=tuple(AN)).location
def poly(P,z0,z1): return Pos(0,0,z0)*extrude(make_face(Polyline(*[tuple(map(float,p)) for p in P],close=True)),z1-z0)
def ex(g,z0,z1): return poly(list(g.exterior.coords)[:-1],z0,z1) if not len(g.interiors) else poly(list(g.exterior.coords)[:-1],z0,z1)-poly(list(g.interiors[0].coords)[:-1],z0-1,z1+1)
def yz(P,x0,x1): return Solid.extrude(Face(Wire.make_polygon([Vector(x0,a,b) for a,b in P],close=True)),Vector(x1-x0,0,0))
def xz(P,y0,y1): return Solid.extrude(Face(Wire.make_polygon([Vector(a,y0,b) for a,b in P],close=True)),Vector(0,y1-y0,0))
def rr(l,w,r): return SP(SB(-l/2+r,-w/2+r,l/2-r,w/2-r).buffer(r,quad_segs=10).exterior)
def letters(h=7.4,w=4.7,s=1.25,gap=.9):             # squared letters with even strokes, as on the part
    o=lambda rl,rr_:SB(0,0,w,h).buffer(-1.2).buffer(1.2,quad_segs=6) if rl==rr_ else SB(0,0,w,h).buffer(-1.3).buffer(1.3,quad_segs=6).union(SB(0,0,w*.5,h))
    O=o(1,1); O=O.difference(O.buffer(-s)); D=o(0,1); D=D.difference(D.buffer(-s)); B=o(0,1); B=B.difference(B.buffer(-s)).union(SB(s*.5,h/2-s/2,w-s*.5,h/2+s/2)).difference(SP([(w+.01,h/2-.55),(w+.01,h/2+.55),(w-.55,h/2)]))
    from shapely.affinity import translate as tr; t=3*w+2*gap; return [tr(g,-t/2+i*(w+gap),-h/2) for i,g in enumerate((O,B,D))]
def hole(g=0):
    q=SB(OX0-g,OY0-g,OX1+g,OY1+g).buffer(-2.2).buffer(2.2,quad_segs=8)
    for a,b in NOT: q=q.union(SB(a-g,0,b+g,NY+g))
    return q.simplify(.01)
def cut_panel(p): return one(p-LOC*poly(list(hole().exterior.coords)[:-1],-9,9))
def cover():
    p=Pos(0,0,.1)*extrude(RectangleRounded(L,W,R),T-.1); top=p.faces().sort_by(Axis.Z)[-1]; p=fil(p,top.edges(),2.7)
    # the upper short end stands on the print bed: 45 degree bevel there instead of the round
    b=.75; p+=Pos(L/2-3,0,(.1+T)/2)*Box(6,W-2*R-.6,T-.1); p-=xz([(L/2+1,b),(L/2+1,T+1),(L/2-T+b-1,T+1)],-W,W)
    # finger scoop at the lower end between two steep ends
    y0,y1=-9.8,16.2; sc=Solid.make_loft([Wire.make_polygon([Vector(x,y0-e,T+.6),Vector(x,y0+f,T-d),Vector(x,y1-f,T-d),Vector(x,y1+e,T+.6)],close=True) for x,e,f,d in((-L/2-1,.6,1.6,2.),(-L/2+3.5,.4,1.4,1.25),(-L/2+8.5,-1.2,1.6,.0))],True); p-=sc
    for g in letters(7.,4.2,1.2,.9): p+=Pos(0,3.4,0)*ex(g,T-.4,T+.5)
    B=.3                                                      # everything on the back starts inside the plate
    # The cover prints standing on its upper end, so every face that looks up the cover (+x) is a 45 degree slope.
    # Nothing on the back reaches past x = XE: the cover goes in 5 mm higher than it sits, then slides down.
    XE=21.7
    for y,x0 in((14.9,-22.),(-.6,-29.),(-15.3,-29.5)): p+=xz([(x0,B),(x0,-2.7),(XE-2.7,-2.7),(XE+B,B)],y-.7,y+.7)          # three long ribs
    p+=xz([(XE+B,B),(XE-2.7,-2.7),(XE-4.2,-2.7),(XE-1.2,B)],14.3,17.6)                                                       # short return at their upper end
    fx=-37.6; p+=xz([(fx,B),(fx,-2.9),(fx+1.4,-2.9),(fx+4.6,B)],-10.6,15.)                                                   # fence behind the scoop
    for y in(-10.6,13.7): p+=xz([(fx+.5,B),(fx+.5,-2.9),(-32.,-2.9),(-28.8,B)],y,y+1.3)
    h0=OY1-.35; lz=-WALL-.3; dp=11.5; t=1.3; yo=OY0+1.3; yi=yo+t+2.4
    # spring catch, seen along the cover: down from the plate, round, and back up to a nose that snaps behind the wall
    u=SB(yi,-dp+3,yi+t,B).union(SB(yo,-dp+3,yo+t,-1.1)); m_=(yo+yi+t)/2; ro=(yi+t-yo)/2
    u=u.union(Point(m_,-dp+3).buffer(ro,quad_segs=12).difference(Point(m_,-dp+3).buffer(ro-t,quad_segs=12)).intersection(SB(-99,-99,99,-dp+3)))
    u=u.union(SP([(OY0+1.5,-WALL+1.4),(OY0-.8,-WALL-.9),(OY0-.8,-WALL-1.2),(OY0+1.5,-WALL-3.8)])).union(SP([(yi+t-.1,B),(yi+t+1.6,B),(yi+t-.1,-1.5)])).buffer(0)
    for c in HX:
        xe=c+XE-HX[1]; slope=xz([(xe,0),(xe-20,-20),(xe+30,-20),(xe+30,0)],-60,60)
        k=yz([(h0-2.,B),(h0-2.,lz-2.),(h0+1.9,lz-2.),(h0+2.7,lz-1.2),(h0+2.7,lz),(h0,lz),(h0,B)],c-HW/2,xe)-slope          # hook on the rear long side
        e=xe+lz; k-=poly([(e+.01,h0),(e+.01,h0+9),(e-9,h0+9)],lz-3,lz+.01); p+=k
        p+=yz(list(u.exterior.coords)[:-1],xe-17.,xe)-slope
    return one(p)
def strap():        # keeps the cover on the car: from the lower hook round into the opening, folded up behind the closed cover
    P=[(-13.,17.2,-1.6),(-20.,16.,-5.),(-30.,11.,-7.),(-36.5,5.,-6.),(-39.5,2.,-3.9),(-44.,1.,-3.6)]
    return one(Solid.sweep(Wire([Edge.make_circle(.9,Plane(origin=P[0],z_dir=(-1,-.1,-.4)))]),Wire([Edge.make_spline([Vector(*q) for q in P])])))
def socket():        # 16-pin socket of the OBD II standard: outer sizes approximate
    D=lambda g:[(-22.5+g,10.5-g),(22.5-g,10.5-g),(19.2-g,-10.5+g),(-19.2+g,-10.5+g)]
    fl=ex(rr(60,27,3),-9,-7); s=fil(poly(D(0),-32,-6),poly(D(0),-32,-6).edges().filter_by(Axis.Z),1.8); s=s-poly(D(1.9),-26,-5); t=poly([(-16.6,1.7),(16.6,1.7),(16.6,-1.7),(-16.6,-1.7)],-27,-8.5)
    s=one(fl-poly(D(1.),-12,-4)+s)+t; s=one(s)
    for i in range(8):
        for y in(-1.7,1.7): s-=Pos(-14+4*i,y,-14)*Box(1.6,1.3,14)
    for x in(-26,26): s-=Pos(x,0,-8)*Cylinder(1.9,9)
    s+=ex(rr(30,14,2),-38,-31.5); return one(s)
