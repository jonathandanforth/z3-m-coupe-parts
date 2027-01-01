"""Small parts of the storage and cup holder insert, draft 13 (insert's axes, see insert13.py): loose tray, fleece, rubber plug, screws.
Loose tray: proportions from the owner's one photo of it (camera solved on the storage lid and hinge, f 1710 px): 170 x 60 x 17 mm if it is as wide as the box opening allows; about 5 mm. In the owner's car a piece of its latch side is missing with rough, whitened edges, read as broken off; drawn whole."""
from insert13 import *
I=IF.inverse()
def torx(r,d,z):        # six-lobed socket, simplified to a rounded star
    P=[((r if k%2==0 else r*.74)*math.cos(math.pi*k/6),(r if k%2==0 else r*.74)*math.sin(math.pi*k/6)) for k in range(12)]; w=Wire([Edge.make_spline([Vector(x,y,0) for x,y in P],periodic=True)]); return Pos(0,0,z-d)*Solid.extrude(Face(w),Vector(0,0,d+.5))
def screw(r,L,rh,hh,t,wash=None,pitch=1.6):     # pan head screw, top of the head at z=0 pointing down, thread as rings
    h=one(Pos(0,0,-hh)*Cylinder(rh,hh,align=UP)); h=fil(h,[e for e in h.edges() if abs(e.center().Z)<.01],min(hh*.55,1.4)); s=[cy(r*.78,-hh-L+2.5,-hh+.01),co(.5,r*.78,-hh-L,-hh-L+2.5)]
    k=-hh-L+3.
    while k<-hh-2.5: s.append(one(co(r*.78,r,k,k+.45)+co(r,r*.78,k+.45,k+.9))); k+=pitch
    if wash: s.append(one(cy(wash[0],-hh-wash[1],-hh)))
    return one(one(h+s)-torx(t,min(hh*.75,2.6),0.))
def tray_():
    L,W,D=170.,60.,17.; x0,x1,y0,y1=-L/2,L/2,-W/2-.9,W/2-.9; q=lambda g:rect(x0+g,x1-g,y0+g,y1-g)
    o=taper(q(1.6),[4]*4,-D-2.,q(0),[5]*4,-2.); i=taper(q(3.2),[3]*4,-D-.3,q(1.6),[3.4]*4,-1.); o=fil(o,[e for e in o.edges() if abs(e.center().Z+D+2)<.01],2.2); i=fil(i,[e for e in i.edges() if abs(e.center().Z+D+.3)<.01],2.); T=one(o-i)
    f=Face(Wire.make_polygon([Vector(a,y1-3.4,z) for a,z in((-9,1.6),(-1,1.6),(2,-D-1),(-8.5,-D-1))],close=True)); T=one(T+Solid.extrude(f,Vector(0,2.6,0)))
    T=one(T+one(bx(-9,-1,y1-3.4,y1+.2,-2.05,1.6)))                                       # finger tab that stands above the rim
    T=one(T+Solid.extrude(Face(Wire.make_polygon([Vector(65,y1-1.4,-2.6),Vector(65,y1-4.4,-2.9),Vector(65,y1-2.6,-13)],close=True)),Vector(1.6,0,0)))      # small gusset
    for x,y,r in((-58.7,7.,10.5),(69.7,19.,3.3)): T=one(T-one(cy(r,-D-.5,-D-.15,x,y)-cy(r-.3,-D-1,-D,x,y)))
    return T
if __name__=='__main__':
    out('storage_loose_tray',[tray_()])
    o,i=storage(); g=lambda P:one(walls(-2.3,2.)&above(P)); FT=[(1440,435.4),(1508.,435.4),(1508.,426.1),(1760,426.1)]; FB=[(1440,433.6),(1506.2,433.6),(1506.2,424.3),(1760,424.3)]
    fl=one(g(FB)-above(FT)); fl=one(fl-([I*cyl((X,Y,420),(0,0,1),5.,5.75) for X,Y in((-39,1511),(-39,1577.6))]+[I*cyl((-42.9,1626.5,420),(0,0,1),5.3,5.3)]))      # hollows over the two screw heads and the strap's screw
    P_=Pos(-42.9,1626.5,0); up=(Align.CENTER,Align.CENTER,Align.MIN); fl=one(one(fl+I*P_*Pos(0,0,425.9)*Cone(8.6,6.4,1.7,align=up))-I*P_*Pos(0,0,424)*Cylinder(5.,2.55,align=up))      # the cloth rises 1.5 mm over the strap's screw
    out('storage_fleece',[fl])
    pl=one(cy(7.6,-21.9,-20.1,256.5,-86.8)+[cy(7.2,-27.,-21.8,256.5,-86.8)]); pl=fil(pl,[e for e in pl.edges() if abs(e.center().Z+20.1)<.01],.6); pl=one(pl-cy(5.6,-28.,-22.4,256.5,-86.8)); out('coin_dish_plug',[pl])
    out('console_rear_screw',[(Pos(256.5,-86.8,-33+5.16)*screw(3.,22.,6.2,4.,2.5,(7.4,1.1)))])
    out('insert_screws',[I*(Pos(X,Y,424.25+1.5)*screw(2.4,16.,4.6,1.5,2.)) for X,Y in((-39,1511),(-39,1577.6))])
