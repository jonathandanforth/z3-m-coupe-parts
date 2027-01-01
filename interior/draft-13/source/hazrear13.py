"""Hazard warning switch and the open box in the rear opening of the center console, draft 13.
Switch: cap 56.6 x 24.6 mm and the printed triangle measured on two of the owner's photos (about 1 mm); everything below the cap is not visible in any photo and is estimated. There is no separate frame: the shell's own collar holds the switch.
Rear box: frame 100.3 x 69.7 mm (fills the measured recess) and border 7.3 mm wide all round measured on the photo from above (about 1.5 mm, its front half hidden under the coin dish and taken as the mirror of the rear half); depth 40 mm is estimated."""
from ccad import *
from surfmesh import fmesh
UP=(Align.CENTER,Align.CENTER,Align.MIN)
def out(n,parts):
    L=[]
    for q in parts: L+=[t for t in(q.solids() if not isinstance(q,Solid) else [q])]
    c=L[0] if len(L)==1 else Compound(children=L); export_step(c,f'work/w/c13/out/{n}.step'); fmesh(c,.04,.2).export(f'work/w/c13/out/{n}.stl'); say(n,all(t.is_valid for t in L),len(L),'solids',round(sum(t.volume for t in L)/1e3,2),'cm3')
CX,CY,ZC=-42.8,1454.9,474.4
HP={1:(-9.2,3.5),2:(-9.2,0.),3:(-9.2,-3.5),5:(9.2,0.),4:(9.2,-3.5)}
def rb(w,d,z0,z1,r,x=CX,y=CY): return rz(rect(x-w/2,x+w/2,y-d/2,y+d/2),r,z0,z1)
def hazard():
    c=rb(56.6,24.6,ZC-7.5,ZC,3.2); f=[e for e in c.edges() if abs(e.center().Z-ZC)<.01 and abs(e.center().Y-(CY-12.3))<.05]; c=fil(c,f,3.6)
    t=[e for e in c.edges() if abs(e.center().Z-ZC)<.01 and e.center().Y>CY-7]; c=fil(c,t,.9)
    c=one(c-rb(53.,21.,ZC-9,ZC-4.9,2.)); 
    # two guide walls under the cap that slide in the housing
    c=one(c+[bx(CX+s*21-.9,CX+s*21+.9,CY-7.5,CY+7.5,ZC-13.5,ZC-4.8) for s in(-1,1)]+[bx(CX-4,CX+4,CY-4,CY+4,ZC-14.5,ZC-4.8)])
    b=one(rb(50.4,20.4,ZC-36,ZC-9.,1.5)-rb(47.,17.,ZC-34,ZC-5,1.)); b=one(b+[bx(CX-25.2,CX+25.2,CY-10.2,CY+10.2,ZC-26,ZC-23.8)]); 
    # plug collar below, snap tongues at both ends
    b=one(b-rb(26.,12.,ZC-37,ZC-26,1.)); b=one(b+one(rb(28.6,14.6,ZC-41,ZC-25.9,1.5)-rb(26.,12.,ZC-42,ZC-25.8,1.)))
    for s in(-1,1):
        g=Solid.extrude(Face(Wire.make_polygon([Vector(CX+s*x,CY-4,z) for x,z in((25.1,ZC-30),(25.1,ZC-17.6),(28.2,ZC-17.9),(28.,ZC-20.),(25.1,ZC-27))],close=True)),Vector(0,8,0)); b=one(b+g)
    pins=[Pos(CX+x,CY+y,ZC-38.5)*Cylinder(.75,16.,align=UP) for x,y in HP.values()]      # five round contacts, order from BMW's connector view 02-6; spacing estimated
    b=one(b-pins)
    # printed triangle, .12 mm proud
    from shapely.geometry import Polygon
    T=Polygon([(CX-.9-7.1,CY+6.1),(CX-.9+7.1,CY+6.1),(CX-.9,CY-6.4)]); ins=lambda d:list(T.buffer(-d,join_style=2).exterior.coords)[:3]
    pr=lambda p,z,h:Solid.extrude(Face(Wire.make_polygon([Vector(x,y,z) for x,y in p],close=True)),Vector(0,0,h)); ring=lambda a,b:one(pr(a,ZC-.01,.12)-pr(b,ZC-.1,.4))
    return c,b,pins,[ring(ins(0),ins(1.3)),ring(ins(1.8),ins(2.77))]
A_=math.radians(32.18); RP=Plane(origin=(3.5,1905,497.8),x_dir=(1,0,0),z_dir=(0,-math.sin(A_),math.cos(A_)))
def rearbox():
    L=RP.location; O=rz(rect(-50.15,50.15,-34.65,35.15),11,-.35,2.2); O=fil(O,[e for e in O.edges() if abs(e.center().Z-2.2)<.01],1.6)
    x=42.85; f=[(-32.,-16.5),(32.,-16.5),(32.,17.),(-32.,17.)]; T=[(-x,-27.3),(x,-27.3),(x,27.8),(-x,27.8)]
    g=lambda P,o:[(a+math.copysign(o,a),b+math.copysign(o,b)) for a,b in P]
    o=taper(g(f,1.8),[6]*4,-41.8,g(T,1.9),[7.4]*4,1.); i=taper(f,[5]*4,-40.,T,[5.5]*4,2.25); i=fil(i,[e for e in i.edges() if abs(e.center().Z+40)<.01],4.5)
    B=one(O+o); B=one(B-i); e=[e for e in B.edges() if abs(e.center().Z-2.2)<.03 and abs(e.center().X)<43.5 and abs(e.center().Y)<28.5]; B=fil(B,e,.8)
    # tongues through the notches of the opening: one wide at the rear, two at the front
    def tongue(u0,u1,v,s): return Solid.extrude(Face(Wire.make_polygon([Vector(u0,a,z) for a,z in((v,.2),(v+s*1.6,.2),(v+s*1.6,-3.9),(v+s*2.7,-4.5),(v+s*1.6,-8.5),(v,-8.5))],close=True)),Vector(u1-u0,0,0))
    B=one(B+[tongue(-31.5,31.5,29.4,1),tongue(15.8,28.2,-29.2,-1),tongue(-24.2,-10.8,-29.2,-1)]); return L*B
if __name__=='__main__':
    c,b,p,t=hazard(); out('hazard_switch_cap',[c]); out('hazard_switch_body',[b]); out('hazard_switch_pins',p); out('hazard_switch_symbol',t); out('console_rear_box',[one(rearbox()-import_step('work/w/c13/out/console_insert.step').solids()[0])])
