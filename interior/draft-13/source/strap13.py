"""Galvanized strap under the tray and its clip nut, draft 13. Plate, nut and hole measured on bench-IMG_1015/1016; height of the two legs estimated (their tops are hidden)."""
from ccad import *
X0,X1=-78.,-7.2; Z0=405.4; T_=1.5; NX,NY=-43.3,1626.3
def strap():
    f=lambda y0:(lambda x,z:(x,y0,z)); o=lambda y0,y1,z1:one(Solid.extrude(Face(rwire([(X0,Z0),(X1,Z0),(X1,z1),(X0,z1)],[3.,3.,0,0],f(y0))),Vector(0,y1-y0,0))-Solid.extrude(Face(rwire([(X0+T_,Z0+T_),(X1-T_,Z0+T_),(X1-T_,z1+1),(X0+T_,z1+1)],[1.5,1.5,0,0],f(y0-1))),Vector(0,y1-y0+2,0)))
    u=o(1607.,1622.,436.); p=one(rz(rect(X0,X1,1612.6,1633.2),[.3,.3,5,5],Z0-1,Z0+1.4)&one(o(1612.,1634.,Z0+1.41))); u=one(u-bx(X0+3.,X1-3.,1600,1612.6,Z0-1,Z0+3)); return one(one(u+p)-cyl((NX,NY,400),(0,0,1),4.2,9))
def clipnut():      # U-shaped spring steel clip with a threaded collar, pushed on from the rear edge
    a=rz(rect(NX-5.6,NX+5.6,1619.,1634.6),[1.5,1.5,.3,.3],Z0-1.1,Z0-.1); b=rz(rect(NX-5.6,NX+5.6,1620.5,1634.6),[1.5,1.5,.3,.3],Z0+T_+.1,Z0+T_+1.1); c=bx(NX-5.6,NX+5.6,1633.6,1634.6,Z0-1.1,Z0+T_+1.1); d=cyl((NX,NY,Z0-3.6),(0,0,1),4.,3.)
    return one(one(one(a)+[b,c,d])-cyl((NX,NY,Z0-9),(0,0,1),2.9,9)-cyl((NX,NY,Z0),(0,0,1),3.4,9))
if __name__=='__main__':
    O='work/w/c13/out/'
    for n,f in(('strap',strap),('strap_clip_nut',clipnut)): s=f(); say(n,s.is_valid,round(s.volume/1e3,2)); export_step(s,O+n+'.step'); export_stl(s,O+n+'.stl',.03,.1)
