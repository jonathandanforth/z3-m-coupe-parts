"""Coin holder in the map pocket of the driver's door (51 41 8 397 813, read from the molded mark, ABS), draft 13.
Measured on two of the owner's close-ups solved together (every corner within about 1 mm of each other); the overall size comes from the owner's phone scan of the door and is good to about 5 percent.
Own axes: x forward along the hinge, y toward the door skin (so minus y is toward the seat), z up, zero at the rear end of the lid's hinge line. Not seen: underside, fixing to the pocket, depth of the coin fingers' slots."""
from ccad import *
from surfmesh import fmesh
K_=.92
UP=(Align.CENTER,Align.CENTER,Align.MIN)
EDGE=[(0,48),(20,47.2),(40,45.6),(59,43.2),(75,41.),(87,38.2),(99,34.4),(111,28.2),(120,22.),(127,15.8),(133,10.6),(138,4.)]      # seat side edge of the opening
FREE=[(0,41.2),(25,41.),(42,40.2),(63,39.4),(78,38.),(88,36.5),(98.5,33.9),(110,29.1),(120,23.1),(127,17.4),(130.5,14.)]                # lid: lower edge of its curved wall
TOPL=[(0,46.4),(15,47.8),(30,47.9),(59,45.7),(79.5,41.6),(90,38.6),(101.4,34.9),(112,30.4),(121.5,24.6),(128.5,18.2),(131.6,14.4)]         # lid: edge of its top plate
f2=lambda P:[(x,-t) for x,t in P]
def face(P,z,rear,front):      # closed face: spline along the seat side, straight ends and hinge side
    q=[Vector(x,y,z) for x,y in f2(P)]; c=Edge.make_spline(q); a=Vector(q[0].X,-rear,z); b=Vector(front[0],-front[1],z); return Face(Wire([c,Edge.make_line(q[-1],b),Edge.make_line(b,a),Edge.make_line(a,q[0])]))
def prism(P,z0,z1,rear,front): return Solid.extrude(face(P,z0,rear,front),Vector(0,0,z1-z0))
def inset(P,d):
    R=[]; n=len(P)
    for i,(x,t) in enumerate(P):
        a=P[max(i-1,0)]; b=P[min(i+1,n-1)]; u,v=b[0]-a[0],b[1]-a[1]; L=math.hypot(u,v); R.append((x+v/L*d,t-u/L*d))
    return R
def yz(x0,x1,P): return Solid.extrude(Face(Wire.make_polygon([Vector(x0,-t,z) for t,z in P],close=True)),Vector(x1-x0,0,0))
def box_():
    O=[(x-1.6 if i==0 else x,t+.9) for i,(x,t) in enumerate(EDGE)]; B=prism(O,-27.5,-1.7,-1.6,(128.4,-1.6))
    cut=prism(inset([(.3,48)]+EDGE[1:],1.3),-40,5,-.1,(126,.1))
    a=taper([(5.6,-4.2),(36.4,-4.2),(36.4,-39.6),(5.6,-41.)],[4]*4,-25.,[(.3,-.2),(38.,-.2),(39.,-60),(.3,-60)],[1.5]*4,-1.6); b=taper([(42.6,-4.2),(75.5,-4.2),(75.5,-37),(43.4,-38.6)],[4]*4,-25.,[(41.2,-.2),(83.1,-.2),(82.3,-60),(41.,-60)],[1.5]*4,-1.6)
    hol=[one(q&cut) for q in(a,b)]; B=one(B-hol)
    und=prism(inset([(x,t) for x,t in EDGE if x>80],3.),-30,-3.6,2.2,(125.,2.2)); und=one(und&bx(86,140,-60,10,-40,0)); B=one(B-und)                                     # hollow under the coin plate
    # column with the lid's spring, from the floor to the deck
    c=one(rz(rect(31.4,46.2,-9.6,-.5),[2,2,1,1],-26,-1.)); c=one(c-bx(34.6,45.4,-7.6,1,-9.,1)); B=one(B+c)
    # raised rib at the rear end: high at the door side, runs down to the pocket's lip
    r=yz(-12.3,-1.2,[(-2.,-27.5),(-2.,7.2),(.4,9.1),(6.,8.6),(40,1.2),(46.,-1.4),(49.4,-5.),(49.4,-27.5)]); r=fil(r,[e for e in r.edges() if e.center().Z>-3 and (abs(e.center().X+12.3)<.02 or abs(e.center().X+1.2)<.02)],2.); B=one(B+r)
    # front end: short ramp up to the pocket wall
    w=Solid.extrude(Face(Wire.make_polygon([Vector(x,-t,-2) for x,t in((128.4,-1.5),(130.6,11.),(137.6,4.4),(139,-1.5))],close=True)),Vector(0,0,8)); w=one(w&one(Solid.extrude(Face(Wire.make_polygon([Vector(126,-30,-3),Vector(126,-30,-1.8),Vector(141,-30,4.6),Vector(141,-30,-3)],close=True)),Vector(0,40,0)))); B=one(B+w)
    # two coin fingers: fixed at the front end, free and 1.9 mm above the plate toward the seat
    for (x0,t0),(x1,t1) in(((88.9,22.6),(107.8,10.3)),((93.5,32.6),(112.5,19.3))):
        L=math.hypot(x1-x0,t1-t0); an=math.degrees(math.atan2(-(t1-t0),x1-x0)); f=Solid.extrude(Face(Wire.make_polygon([Vector(x,-2.9,z) for x,z in((0,.2),(0,1.6),(1.,2.3),(L-3,1.7),(L,-.6),(L,-2.5),(L-6.5,-2.5),(L-7.5,.2))],close=True)),Vector(0,5.8,0)); f=fil(f,[e for e in f.edges() if e.center().Z>.9 and abs(abs(e.center().Y)-2.9)<.01],.7); B=one(B+Pos(x0,-t0,0)*Rot(0,0,an)*f)
    return B
def lid_():
    W=7.2; o=Solid.make_loft([face(FREE,0.,0.,(127.2,0)).outer_wire(),face(TOPL,W,0.,(127.2,0)).outer_wire()],True); i=Solid.make_loft([face([(x+1.4 if k==0 else x,t) for k,(x,t) in enumerate(inset(FREE,1.5))],-.01,1.4,(125.9,1.4)).outer_wire(),face([(x+1.4 if k==0 else x,t) for k,(x,t) in enumerate(inset(TOPL,1.9))],W-1.6,1.4,(125.9,1.4)).outer_wire()],True)
    o=Pos(-1.5,0,0)*o if False else o; e=[q for q in o.edges() if abs(q.center().Z-W)<.01]; o=fil(o,e,.9); L=one(o-i)
    pin=Solid.make_cylinder(2.2,2.4,Plane(origin=(-1.3,0,1.6),z_dir=(1,0,0))); L=one(L+pin)
    L=one(L+one(yz(0,126.5,[(0.,0.),(7.2,2.8),(7.2,5.7),(0.,7.)])&o))
    L=one(L-bx(32.6,48.,-7.6,2.,-1,4.4))                                                         # gap in the hinge wall for the spring
    return L
def spring():
    pin=Solid.make_cylinder(1.,14.1,Plane(origin=(33.3,-2.6,-2.6),z_dir=(1,0,0))); S=[pin]
    for x in(35.6,44.9): S.append(one(sweep(Plane(origin=(x,-.6,-5.4),z_dir=(0,-.3,1))*Circle(.5),path=Wire([Edge.make_spline([Vector(x,-.6,-5.4),Vector(x,-1.2,-3.6),Vector(x,-2.2,-1.1),Vector(x,-6,.2),Vector(x,-13.4,1.6)])]))))
    lf=Solid.extrude(Face(Wire([Edge.make_spline([Vector(39.2,-4.,-4.6),Vector(39.2,-4.4,-1.),Vector(39.2,-7.,2.6),Vector(39.2,-14.7,5.2)]),Edge.make_line(Vector(39.2,-14.7,5.2),Vector(39.2,-14.8,5.5)),Edge.make_spline([Vector(39.2,-14.8,5.5),Vector(39.2,-6.8,2.95),Vector(39.2,-4.05,-.9),Vector(39.2,-3.65,-4.6)]),Edge.make_line(Vector(39.2,-3.65,-4.6),Vector(39.2,-4.,-4.6))])),Vector(5.4,0,0)); S.append(one(lf)); return S
CAR=Plane(origin=(684.,1100.,486.5),x_dir=(0,-1,0),z_dir=(0,0,1)).location
def out(n,parts):
    L=[]
    for q in parts:
        q=CAR*scale(q,K_); L+=[t for t in(q.solids() if not isinstance(q,Solid) else [q])]
    c=L[0] if len(L)==1 else Compound(children=L); export_step(c,f'work/w/c13/out/{n}.step'); fmesh(c,.04,.2).export(f'work/w/c13/out/{n}.stl'); say(n,all(t.is_valid for t in L),len(L),'solids',round(sum(t.volume for t in L)/1e3,2),'cm3')
if __name__=='__main__':
    L_=lid_(); S_=spring(); S_=S_ if isinstance(S_,list) else list(S_.solids()); out('door_coin_box',[one(box_()-([L_]+S_))]); out('door_coin_box_lid',[L_]); out('door_coin_box_spring',spring())
