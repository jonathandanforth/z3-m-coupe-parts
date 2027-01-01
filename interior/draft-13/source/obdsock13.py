"""16-pin diagnostic socket behind the cover on the passenger side, its steel holder and the cover's strap, draft 13.
Place: read from IMG_0977 (the owner's adapter plugged in, seen through the opening): the socket lies along the wall, its mouth faces the rear of the car. Sizes of the socket: the OBD II standard (SAE J1962 type A), outside about 1 mm. Holder: only its upper tab with one screw is visible, the rest is estimated."""
from obd13 import *
from surfmesh import fmesh
F13=frame()
SK=Location(Plane(origin=(-9.,-4.,-15.),x_dir=(1,0,0),z_dir=(0,1,0)))        # socket axes: x along the cover, z toward the rear (mouth), y = into the console
bxs=lambda x0,x1,y0,y1,z0,z1:Pos((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)*Box(x1-x0,y1-y0,z1-z0)
def sock():
    D=lambda g:[(-22.5+g,-10.5+g),(22.5-g,-10.5+g),(19.2-g,10.5-g),(-19.2+g,10.5-g)]         # wide side outward (to the cover)
    from ccad import rz
    R=lambda g,r,a,b:rz(D(g),r,a,b)
    s=R(0,1.8,-30,-4); fl=rz([(-28,-10.5),(28,-10.5),(28,10.5),(-28,10.5)],2.5,-9.4,-7.4); s=one(s+fl); s=one(s-R(1.5,1.2,-22,-3))
    t=bxs(-16.6,16.6,-1.75,1.75,-23,-5.5); s=one(s+t); s=one(s+rz([(-17,-8.),(17,-8.),(17,8.),(-17,8.)],1.,-36,-29)); C=[]
    for i in range(8):
        for y in(-1.75,1.75): C+=[bxs(-14+4*i-.75,-14+4*i+.75,*sorted((y*1.1,y*.35)),-21,-5.)]
        for y in(-4.,4.): C.append(bxs(-14+4*i-1.1,-14+4*i+1.1,y-1.6,y+1.6,-37,-30.5))
    for x in(-25.2,25.2): C.append(Pos(x,0,-8.4)*Cylinder(1.6,4))
    s=one(s-C); s=one(s+bxs(-3.,3.,-11.2,-10.3,-26,-10)); pins=[bxs(-14+4*i-.5,-14+4*i+.5,*sorted((y*1.05,y*.72)),-20.5,-8.) for i in range(8) for y in(-1.75,1.75) if (i,y) in USED]; return s,pins
USED={(3,-1.75),(4,-1.75),(6,-1.75),(7,1.75),(0,-1.75),(6,1.75)}      # pins that BMW fills on this car: 4, 5, 7, 16 and two more; which two is a guess
def holder():      # galvanized plate behind the flange, tab with the screw at its upper end
    from ccad import rz
    p=rz([(-30.5,-12.2),(30.5,-12.2),(30.5,12.),(-30.5,12.)],2.5,-11.1,-9.6)-rz([(-23.,-10.9),(23.,-10.9),(19.7,10.9),(-19.7,10.9)],1.8,-15,-5)
    t=one(bxs(29.,30.5,-7.,7.,-11.1,4.)+bxs(29.,46.,-7.,7.,2.5,4.)) if 0 else one(bxs(29.,30.5,-9.,9.,-11.1,-4.))
    p=one(p+t); tab=one(bxs(29.,42.,-8.6,-7.1,-11.1,13.)); p=one(p+tab); p=one(p-Pos(35.,-7.8,3.5)*Rot(90,0,0)*Cylinder(2.7,6)-[Pos(x,0,-10)*Cylinder(1.3,6) for x in(-25.2,25.2)]); return p
def screw(): h=Rot(90,0,0)*(Pos(0,0,0)*Cylinder(4.2,2.4,align=(Align.CENTER,Align.CENTER,Align.MIN))+Pos(0,0,-12)*Cylinder(2.4,12.1,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(0,0,1.)*(Box(5,1,4)+Box(1,5,4))); return Pos(35.,-8.6,3.5)*one(h)
def strap13():
    from obdgeom import strap; return strap()
if __name__=='__main__':
    O='work/w/c13/out/'; s,p=sock(); P=dict(obd_socket=[s],obd_socket_pins=p,obd_holder=[holder()],obd_holder_screw=[screw()])
    for n,L in P.items(): L=[F13*SK*q for q in L]; c=L[0] if len(L)==1 else Compound(L); export_step(c,O+n+'.step'); fmesh(c,.04,.2).export(O+n+'.stl'); print(n,len(L),all(q.is_valid for q in L),round(c.volume/1e3,2))
    c=F13*strap13(); export_step(c,O+'obd_cover_strap.step'); fmesh(c,.04,.2).export(O+'obd_cover_strap.stl')
    f=F13; import numpy as np; n=[np.array([*(f*Pos(*q)).position])-np.array([*f.position]) for q in((1,0,0),(0,1,0),(0,0,1))]; print('#center',f.position,[k.round(2).tolist() for k in n])
