"""Stock airbox, draft 3.1: the original clip-on filter cover with its latch, and the rubber mount bolted to the side tab
(drawn from photos of two like cars and photos of this car's own airbox); the rubber dome under the airbox with its seat.
The airbox itself comes from its own scan; s2/fit31.py says where it sits."""
import sys;sys.path.insert(0,'/home/user/w/s2')
from sc import *
from preg import *
from p3_r import YE
import fit31,lidf
BX='photos of two like cars; size from the stock airbox it clips onto';GS='airbox: stock'
def seat(w):                                        # from the airbox's own axes to where the box sits in the car
    T=fit31.M(fit31.B);from OCP.gp import gp_Trsf;from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform as BT
    t=gp_Trsf();t.SetValues(*[float(v) for v in T.ravel()]);return cq.Workplane(obj=cq.Shape.cast(BT(w.val().wrapped,t,True).Shape()))
LP=cq.Plane(origin=tuple(lidf.O),xDir=tuple(lidf.U),normal=tuple(lidf.W))   # u across (toward the fender), v rearward, w out of the box
def bx(u0,u1,v0,v1,w0,w1):return cq.Workplane(LP).workplane(offset=w0).center((u0+u1)/2,(v0+v1)/2).rect(u1-u0,v1-v0).extrude(w1-w0)
U0,U1,V0,V1,TOP=-40.2,38.9,-129.,128.,-3.2
NV=38.                                              # place of the thumb notch in the fender-side edge
@part('stock-airbox-filter-cover','Stock airbox, original clip-on filter cover',A2,'#1f2023','plastic','detailed',BX,group=GS,pr=True)
def _():
    # flat plate with a rim on all four sides; the rear edge steps out over the outer half
    o=[(U0,V0),(U1,V0),(U1,V1+1.6),(-4,V1+1.6),(-6,V1),(U0,V1)]
    r=cq.Workplane(LP).workplane(offset=-17.5).polyline(o).close().extrude(TOP+17.5)
    r=r.edges(cq.selectors.ParallelDirSelector(cq.Vector(*lidf.W))).fillet(2.2) if 0 else r.edges(cq.selectors.ParallelDirSelector(cq.Vector(*lidf.W))).chamfer(1.1)
    r=r.faces(cq.selectors.DirectionMinMaxSelector(cq.Vector(*lidf.W),True)).edges().fillet(1.3)
    r=r.cut(bx(U0+1.7,U1-1.7,V0+1.7,V1-1.7,-30,-6.6))
    # fender side: the box's shoulder is right under the lid, so the rim is short there
    r=r.cut(bx(U1-1.8,U1+3,V0+14,V1+4,-30,-8.7)).cut(bx(35,U1+3,V0+14,V1+4,-30,-8.7)).cut(bx(30,U1+3,V1-2,V1+4,-30,-10.5)).cut(bx(24,U1+3,V0-2,V0+15,-30,-12.5))
    # ledge along the engine side, seen as a second dark line under the lid's edge
    r=r.union(bx(U0-2.2,U0+1.0,V0+10,V1-6,-17.5,-15.6))
    # thumb notch
    r=r.cut(bx(U1-2.4,U1+3,NV-5,NV+5,-30,5))
    # two stops under the plate hold the filter down
    for v in(-70,70):r=r.union(bx(-20,20,v-1,v+1,-9.2,-6.5))
    # opening for the latch in the front rim, with a strike bar for it
    r=r.cut(bx(LU-13,LU+13,V0-1,V0+1.6,-14.5,-8)).union(bx(LU-14,LU+14,V0-1.6,V0+.4,-8.2,-6.2))
    return seat(r)
LU=10.                                              # middle of the latch, across the lid
@part('stock-airbox-cover-clip','Stock airbox, latch of the filter cover',A2,'#17181a','plastic','detailed',BX+'; how it hinges is not visible',group=GS,pr=True)
def _():
    w=17.5;f=V0-1.9
    r=bx(LU-w,LU+w,f-2.6,f,-31,-1.6)                                     # face plate
    r=r.union(bx(LU-w,LU+w,f-2.6,V0+5,-2.9,-.9))                          # hook lies on top of the lid
    for s in(-1,1):r=r.union(bx(LU+s*(w-1.2)-1.2,LU+s*(w-1.2)+1.2,f-4.2,V0+4,-1.2,3.4)).union(bx(LU+s*(w-1.2)-1.2,LU+s*(w-1.2)+1.2,f-6,f-2,-31,-.9))
    r=r.union(bx(LU-w+2,LU+w-2,f-4.6,f-2.4,-14.4,-12.2)).cut(bx(LU-9,LU+9,f-4,f+1,-10.5,-5.5))   # grip bar and window
    r=r.union(cq.Workplane(cq.Plane(origin=LP.toWorldCoords((LU-w,f-2.6,-31)).toTuple(),xDir=tuple(lidf.V),normal=tuple(lidf.U))).circle(2.6).extrude(2*w))
    return seat(r)
# ---- mount on the side tab
T=fit31.M(fit31.B);MA=T[:,:3]@(np.array([.953,.083,.29])/np.linalg.norm([.953,.083,.29]));MC=T[:,:3]@np.array([529.757,-128.097,681.779])+T[:,3]
PE=MC+MA*-11.2                                      # end of the box's molded post
TN=np.array([.96664876,.06472636,.24779158]);TC=np.array([531.89,-130.59,666.51]) # tab: its normal, middle of the slot
_u=np.array([0,1,0])-TN[1]*TN;_u/=np.linalg.norm(_u);_z=np.cross(TN,_u)
_x=MC+MA*(((TC-MC)@TN)/(MA@TN));SP=TC+_z*((_x-TC)@_z)+_u*np.clip((_x-TC)@_u,-1.2,1.2)       # where the stud goes through the slot
def cylp(a,n,r,l):return cq.Workplane(cq.Plane(origin=tuple(a),xDir=tuple(np.cross(n,[0,0,1])),normal=tuple(n))).circle(r).extrude(l)
def shear(a,na,b,nb,ra,rb):
    w=lambda c,n,r:cq.Wire.makeCircle(r,cq.Vector(*c),cq.Vector(*n));return cq.Workplane(obj=cq.Solid.makeLoft([w(a,na,ra),w(b,nb,rb)],True))
@part('stock-airbox-rubber-mount','Stock airbox, rubber mount to the side tab',A2,'#1a1b1d','rubber','detailed',"photos of this car's own airbox and of two like cars; length from the post to the scanned tab",group=GS)
def _():
    b=SP-TN*.6;m=PE+(b-PE)*.30
    r=shear(PE,MA,m,MA,12.4,12.9).union(shear(m,MA,b,TN,13.6,13.6))
    return r
@part('stock-airbox-mount-nut','Stock airbox, stud, washer and nut at the side tab',A2,'#c9cbc8','steel','detailed',"photos of this car's own airbox and of a like car",group=GS)
def _():
    o=SP+TN*1.4
    r=cylp(SP-TN*8,TN,3,24).union(cylp(o,TN,7.5,1.5)).union(cq.Workplane(cq.Plane(origin=tuple(o+TN*1.5),xDir=tuple(_u),normal=tuple(TN))).polygon(6,11.55).extrude(5.2))
    return r
# ---- dome
DC=fit31.DOME.copy();DB=DC[2]-27.14
@part('airbox-dome','Rubber dome that carries the airbox',A2,'#101113','rubber','detailed',SN+' for its place; size by calipers and two photos of the loose dome',pr=True)
def _():
    p=[(2.9,0),(15.3,0),(15.82,.5),(15.82,3.2),(15.4,3.7),(14.95,4.1),(14.7,9),(14.35,12.6),(13.6,16.2),(12.3,19.6),(10.4,22.4),(7.9,24.8),(5.2,26.3),(3.4,26.95),(2.9,27.14)]
    r=cq.Workplane('XZ').polyline(p).close().revolve(360,(0,0,0),(0,1,0))
    return r.translate((DC[0],DC[1],DB))
@part('airbox-dome-seat','Seat of the rubber dome in the sheet metal',A1,YE,'sheet steel','approximate',SN+' shows the dome level with the sheet around it; the depth of the seat follows from the dome\'s height',note='The shape under the dome is hidden.')
def _():
    r=cq.Workplane('XY').circle(22).extrude(27).cut(cq.Workplane('XY').workplane(offset=2.4).circle(20).extrude(30)).cut(cq.Workplane('XY').circle(4).extrude(5))
    r=r.translate((DC[0],DC[1],DB-2.4));return r.cut(cq.Workplane('XY').box(40,80,80).translate((365.2-20,DC[1],DC[2])))   # the hose along the rail passes here
CUT={'airbox-dome-seat':'front-apron','stock-airbox-rubber-mount':'stock-airbox-mount-nut'}
