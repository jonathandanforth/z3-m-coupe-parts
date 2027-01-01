"""Cup holder lid, its hinge rod and rubber rings, draft 13, in the insert's axes (see insert13.py)."""
from insert13 import *
B0,B1=117.,283.; ZB=.6; ZT=lambda x:26.4+(x-B0)*2.5/(B1-B0)
def shell_(g,z0,zt,r,tt=0):      # body with draft; g inward offset, top plane tilted
    q=lambda z:g+1.3*(z-ZB)/27; f=lambda z:q(z)+1.2*(z-ZB)/27-(.5 if g>1 else 0); a=taper(rect(B0+f(z0),B1-q(z0),-41.8+q(z0),41.8-q(z0)),[r]*4,z0,rect(B0+f(32),B1-q(32),-41.8+q(32),41.8-q(32)),[r]*4,32.)
    c=xcut([(B0-10,-60),(B1+10,-60),(B1+10,ZT(B1+10)-tt),(B0-10,ZT(B0-10)-tt)]); return one(a&c)
def prism(y0,y1,P): return Solid.extrude(Face(Wire.make_polygon([Vector(x,y0,z) for x,z in P],close=True)),Vector(0,y1-y0,0))
def cyly(r,y0,y1,x,z): return Solid.make_cylinder(r,y1-y0,Plane(origin=(x,y0,z),z_dir=(0,1,0)))
PEG=(EAR[0]-11.5,EAR[1]+6.)
def lid():
    o=shell_(0,ZB,0,5.); o=fil(o,[e for e in o.edges() if e.center().Z>20 and abs(e.center().Z-ZT(e.center().X))<.3],4.4); say('lid out',o.is_valid)
    i=shell_(2.2,ZB-3,0,3.2,2.3); i=fil(i,[e for e in i.edges() if e.center().Z>18 and abs(e.center().Z-ZT(e.center().X)+2.3)<.3],2.)
    L=one(o-i); say('lid hollow',L.is_valid,round(L.volume/1e3,1))
    L=one(L-prism(-30.1,30.1,[(270.,-5),(290,-5),(290,19.5),(277.5,19.5)]))      # the rear wall ends above the hinge rod
    # corner blocks over the hinge ears, with the hinge plates
    full=o
    for s in(-1,1):
        y0,y1=sorted((s*26.9,s*41.)); L=one(L+one(prism(y0,y1,[(259.5,19.),(281,19.),(281,31),(259.5,31)])&full))
        y0,y1=sorted((s*26.9,s*29.7)); L=one(L+one(one(prism(y0,y1,[(PEG[0]-4.5,31),(PEG[0]-4.5,14.5),(EAR[0]-5.,7.9),(EAR[0]+3.,7.9),(EAR[0]+5,31)]))&full))
        y0,y1=sorted((s*23.,s*27.5)); L=one(L+[cyly(2.,y0,y1,*PEG),cyly(3.1,*sorted((s*22.,s*23.4)),*PEG)])
    say('blocks',L.is_valid)
    C=[cyly(1.75,-60,60,*EAR),prism(-29.8,29.8,[(EAR[0]-1.75,EAR[1]),(EAR[0]+1.75,EAR[1]),(EAR[0]+2.3,0),(EAR[0]-2.3,0)])]      # seat on the rod, open downward
    for s in(-1,1):
        y0,y1=sorted((s*29.7,s*60)); C+=[cyly(7.3,y0,y1,*EAR),prism(y0,y1,[(EAR[0]-7.3,EAR[1]),(EAR[0]+7.3,EAR[1]),(EAR[0]+7.3,-5),(EAR[0]-7.3,-5)])]
    C.append(prism(-50,50,[(274.,-5),(290,-5),(290,9.),(283.6,4.2)]))
    # arched lower front edge
    C.append(Solid.extrude(Face(Wire([Edge.make_three_point_arc(Vector(B0-5,-27,ZB-.3),Vector(B0-5,0,ZB+5.2),Vector(B0-5,27,ZB-.3)),Edge.make_line(Vector(B0-5,27,ZB-.3),Vector(B0-5,27,-4)),Edge.make_line(Vector(B0-5,27,-4),Vector(B0-5,-27,-4)),Edge.make_line(Vector(B0-5,-27,-4),Vector(B0-5,-27,ZB-.3))])),Vector(12,0,0)))
    # molding marks inside
    for x,y in((136,-27.5),(136,27.5),(214,-27.5),(214,27.5)):
        z=ZT(x)-2.3; C.append(one(cy(4.6,z-1,z+.25,x,y)-cy(4.25,z-2,z+2,x,y)))
    for c in C: L=one(L-c) if isinstance(c,Solid) else one(L-list(c.solids()))
    say('cuts',L.is_valid)
    # nubs near the front, latch hook, grip lines
    A_=[]
    for s in(-1,1): A_.append(one(cy(1.9,ZB+.6,10.,132.,s*39.6)&shell_(.4,ZB,0,4.6)))
    y_=lambda z:-41.8+1.3*(z-ZB)/27
    A_.append(Solid.extrude(Face(Wire.make_polygon([Vector(194.4,y,z) for y,z in((-39.9,9),(-37.9,9),(-36.6,-2.4),(-36.6,-7.4),(-37.6,-7.4),(-38.5,-4.6),(-37.8,-4.2),(-38.4,1.2),(-40.2,1.2))],close=True)),Vector(12.2,0,0)))
    for k in range(5): z=5.5+2.5*k; A_.append(rodc(.55,189.,203.,y_(z)+.15,z))
    L=one(L+A_)
    L=max((L-bx(118.8,122.,-39.6,-35.,-4.,7.4)).solids(),key=lambda q:q.volume)   # pocket .3 clear of the insert's small upright tab (release 0.13.1)
    say('lid',L.is_valid,len(L.solids()),round(L.volume/1e3,1)); return L
def loop(c0,r0,c1,r1,a,plane):    # rubber ring round two round things: cord radius a; c = centres (u,v), plane(u,v)->Vector
    r0+=a; r1+=a; u=np.subtract(c1,c0); d=np.hypot(*u); u=u/d; n=np.array([-u[1],u[0]]); s=(r0-r1)/d; k=math.sqrt(1-s*s)
    t=[u*s+n*k,u*s-n*k]; p=lambda c,r,w:plane(*(np.array(c)+r*np.array(w)))
    w=Wire([Edge.make_line(p(c0,r0,t[0]),p(c1,r1,t[0])),Edge.make_three_point_arc(p(c1,r1,t[0]),p(c1,r1,u),p(c1,r1,t[1])),Edge.make_line(p(c1,r1,t[1]),p(c0,r0,t[1])),Edge.make_three_point_arc(p(c0,r0,t[1]),p(c0,r0,-u),p(c0,r0,t[0]))])
    q=w@.1; return one(sweep(Plane(origin=q,z_dir=w%.1)*Circle(a),path=w))
if __name__=='__main__':
    out('cupholder_lid',[lid()])
    out('cupholder_hinge_rod',[cyly(1.5,-43.3,43.3,*EAR)])
    R_c=[loop(EAR,1.5,PEG,2.,1.05,lambda u,v,s=s:Vector(u,s*25.,v)) for s in(-1,1)]
    R_s=[loop((34.5,9.5),1.56,(27.5,15.1),2.,1.05,lambda u,v,x=x:Vector(x,u,v)) for x in(-91.,90.)]
    out('lid_rubber_rings',R_c+R_s)
    out('storage_hinge_rod',[rodc(1.555,-106.5,107.5,34.5,9.5)])
    out('storage_hinge_sleeve',[one(rodc(3.16,-79.5,87.5,34.5,9.5)-rodc(1.62,-90,100,34.5,9.5))])
    bump=[one(cy(4.3,-.5,1.1,x,y)+cy(3.,1.,2.1,x,y)+cy(2.5,-3.2,-.4,x,y)+co(3.1,1.9,-4.6,-3.1,x,y)) for x,y in((-77.8,-36.5),(88.,-36.5),(127.4,-37.))]; out('lid_bumpers',bump)
