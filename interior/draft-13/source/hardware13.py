"""Screws, clips, nuts, felt and the gray rear bracket of the center console, draft 13 (car axes).
Seen on the owner's photos: the black flange screws (bench-IMG_1015, 1016: flange 11 mm, cross recess), the gold screw with its washer and the strap's screw in the tray (IMG_0985, 0986), the ten ring screws, the bright spring clips in the shifter opening (IMG_1015, 1016), the felt strips and the gray bracket with two bolt ends under the rear opening (IMG_0985, 0987).
Not seen, drawn from their holes: the footwell screws, the rear side screws, the six bolster screws' tips. Every shank length is an estimate: it is as long as the hole allows."""
import sys,math,numpy as np
from ccad import *
from trim13 import CAR,RSC,solids,DX,CS
from console13_sizes import CUPS
from surfmesh import fmesh
def one(s):      # fuse a list, or take the largest solid
    if isinstance(s,(list,tuple)): a=s[0]; s=a+list(s[1:]) if len(s)>1 else a
    q=sorted(s.solids(),key=lambda t:-t.volume); return q[0]
UPM=(Align.CENTER,Align.CENTER,Align.MIN)
cy=lambda r,z0,z1,x=0,y=0:Pos(x,y,z0)*Cylinder(r,z1-z0,align=UPM)
co=lambda r0,r1,z0,z1:Pos(0,0,z0)*Cone(r0,r1,z1-z0,align=UPM)
def cross(w,z,d,t=1.05):     # cross recess, narrowing with depth
    q=[Pos(0,0,z-d)*Solid.extrude(Face(Wire.make_polygon([Vector(-a,-b,0),Vector(a,-b,0),Vector(a,b,0),Vector(-a,b,0)],close=True)),Vector(0,0,d+2)) for a,b in((w/2,t/2),(t/2,w/2))]; return one(one(q)+cy(t*.95,z-d,z+2)&co(w*.28,w*.62+1,z-d,z+2.)) 
def thread(r,L,p=1.6,tip=2.5,core=.76):      # self-tapping thread drawn as rings, tip at -L
    s=[cy(r*core,-L+tip,.01),co(.35,r*core,-L,-L+tip)]; k=-L+1.2
    while k<-.9:
        c=min(1.,(k+L)/tip); s.append(one(co(r*core*.98 if c>=1 else .3+.7*r*core*c,r*max(c,.45),k,k+p*.32)+co(r*max(c,.45),r*core*.98 if c>=1 else .3+.7*r*core*c,k+p*.32,k+p*.64))); k+=p
    return s
def flange(r,L,R=5.5,rh=3.6,hh=2.6,ft=1.,rec=4.4,washer=None,p=1.6,metric=False):    # seat at z=0, head above
    h=fil(one(cy(R,0,ft)),[],.1) if 0 else cy(R,0,ft*.7)+co(R,R-.9,ft*.7,ft); b=cy(rh,ft-.01,ft+hh); b=fil(b,[e for e in b.edges() if abs(e.center().Z-ft-hh)<.01],hh*.55); h=one(h+b); h=one(h-cross(rec,ft+hh,hh*.85)); return one(h+thread(r,L,p) if not metric else h+[cy(r*.86,-L+.6,.01),co(r*.6,r*.86,-L,-L+.6)]+[one(co(r*.84,r,k,k+p*.45)+co(r,r*.84,k+p*.45,k+p*.9)) for k in np.arange(-L+.8,-.8-p,p)])
def along(o,d): o=Vector(*map(float,o)); d=np.array(d,float); d/=np.linalg.norm(d); h=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0]); x=np.cross(h,d); x/=np.linalg.norm(x); return Plane(origin=o,x_dir=Vector(*map(float,x)),z_dir=Vector(*map(float,d))).location      # z along the head side
P={}
def put(n,*q): P.setdefault(n,[]).extend(q)
def trimscrews():
    u=(-.0,.1204,.9927); w=(.0324,.668,.7434); g=(.0358,.8197,.5717); t=(.0434,.989,.1411); m=lambda v:[-a for a in v]
    for o,d,L,r in(((-68.6+DX,1346.6,469.05),u,11.,2.1),((72.3+DX,1349.3,469.05),u,11.,2.1),((-87.45+DX,1200.95,499.33),w,15.,2.1),((89.4+DX,1190.95,502.05),w,15.,2.1)): put('trim_screws',along(o,m(d))*flange(r,L))
    for o in((-34.85+DX,1172.35,528.65),(29.8+DX,1169.55,528.65)): put('gauge_clamp_screws',along(o,m(g))*flange(1.75,13.,5.,3.3,2.4,.9,4.,p=1.4))
    for o in((-105.45+DX,1128.85,709.6),(96.4+DX,1120.05,709.6)): put('panel_top_screws',along(o,m(t))*flange(2.1,7.,5.,3.3,2.4,.9,4.))
def ringscrews():
    for x,y in RSC:
        h=one([co(1.55,3.1,2.36,3.76),one(Pos(0,0,3.76-7.4)*Sphere(8.02)&cy(3.1,3.75,5.))]); h=one(h-cross(3.2,4.3,1.6,.8)); s=[q.moved(Location((0,0,2.37))) for q in thread(1.45,8.6,1.1,2.)]; put('shift_ring_screws',CAR*Pos(x,y,0)*one(h+s))
def bolsterscrews():     # heads sit flat on whatever lies innermost at each recess: the steel bracket at the front and rear ones, the plastic at the middle one
    import trimesh; sh=trimesh.load('work/w/c13/out/console_shell.stl')
    for s,n in((1,'driver'),(-1,'passenger')):
        br=trimesh.load(f'work/w/c13/out/bracket_{n}.stl')
        for k,(y,z,a,b,dp) in enumerate(CUPS[s]):
            m=sh if k==0 else br; Q=[]
            for t in np.arange(0,2*math.pi,math.pi/8):
                h=np.array(m.ray.intersects_location([[s*30,y+4.2*math.cos(t),z+4.2*math.sin(t)]],[[s,0,0]])[0]).reshape(-1,3)
                if len(h): Q.append(h[np.argmin(abs(h[:,0]))])
            Q=np.array(Q); c=np.median(Q,0); Q=Q[abs(Q[:,0]-c[0])<2.2]; A=np.c_[Q[:,1]-y,Q[:,2]-z,np.ones(len(Q))]; f=np.linalg.lstsq(A,Q[:,0],rcond=None)[0]; d=np.array([1,-f[0],-f[1]]); d/=np.linalg.norm(d); d*=s; g=lambda dy,dz:float(wx(s,y+dy,z+dz)); ax=np.array([1,-(g(2,0)-g(-2,0))/4,-(g(0,2)-g(0,-2))/4]); q0=np.array([g(0,0),0,0]); t=(q0[0]-f[2])/(ax[0]-f[0]*ax[1]-f[1]*ax[2]); o=q0-ax*t+np.array([0,y,z]); L=abs(float(wx(s,y,z)))-abs(f[2])-dp+.5+11.; say('bolster screw',n,k,o.round(1),'rest',round(float(np.abs(A@f-Q[:,0]).max()),2),'length',round(L,1)); put('bolster_screws',along(o-d*(float(max(0,(s*(A@f-Q[:,0])).max()))+.02),-d)*flange(2.1,L,5.5,3.6,1.7,.7,4.))
def footscrews():
    for o,d,r,L,R in(((171.8,1007.2,594.4),(.911,.38,-.17),2.4,20.,6.2),((183.,902.1,514.3),(.94,.26,-.21),2.4,18.,6.2),((-179.5,1030.2,595.3),(-.85,.51,-.13),2.4,20.,6.2),((-202.7,935.4,518.4),(-.93,.3,-.21),2.4,18.,6.2)): d=np.array(d); d/=np.linalg.norm(d); put('footwell_screws',along(np.array(o)+d*.02,d)*flange(r,L,R,4.,3.,1.2,4.8,p=1.8))
    for o,d in(((91.6,1911.2,425.2),(1.,.01,.02)),((-82.5,1912.3,423.2),(-1.,.05,.02))): d=np.array(d); d/=np.linalg.norm(d); put('rear_side_screws',along(np.array(o)+d*.02,d)*flange(2.75,18.,7.5,4.6,2.2,1.,4.8,p=1.8))
def trayscrews():
    w=one(cy(7.5,0,1.3)-cy(3.3,-1,3)); w=fil(w,w.edges().filter_by(GeomType.CIRCLE).filter_by(lambda e:e.radius>6),.3); put('tray_screw_washer',Pos(-27.9,1543.9,397.52)*w); put('tray_screw',Pos(-27.9,1543.9,398.83)*flange(3.,25.,4.7,4.4,2.6,1.,4.8,p=1.,metric=True))
    w=one(cy(6.1,0,1.)-cy(3.1,-1,3)); put('strap_screw_washer',Pos(-42.9,1626.5,421.56)*w); put('strap_screw',Pos(-42.9,1626.5,422.57)*flange(2.85,22.,4.75,4.4,2.9,.9,4.6,p=1.,metric=True))
def clips():     # bright spring clips: a plate behind the wall, a tongue that bulges through the window, two wings that stand up through the slits
    K=[((-5.8,23.9),(10.2,23.9),(0,1)),((-26.5,186.),(-11.7,186.),(0,-1)),((4.1,186.),(19.8,186.),(0,-1))]+[((s*(a+CS[s][0]),b+CS[s][1]),(s*(c+CS[s][0]),d+CS[s][1]),(-s,0)) for a,b,c,d in((66.3,127.7,62.8,112.),(56.5,83.4,53.,67.7)) for s in(1,-1)]; t=.45
    for p,q,a in K:
        p,q,a=[np.array(v,float) for v in(p,q,a)]; m=(q-p)/np.linalg.norm(q-p); n=np.array([-m[1],m[0]]); n*=np.sign(n@a); bx3=lambda c,l,w,z0,z1:None
        pl=lambda A,B,z0,z1:Solid.extrude(Face(Wire.make_polygon([Vector(*(A-n*t/2),z0),Vector(*(B-n*t/2),z0),Vector(*(B+n*t/2),z0),Vector(*(A+n*t/2),z0)],close=True)),Vector(0,0,z1-z0))
        o=.72; A,B=p+n*o,q+n*o; back=pl(A-m*.2,B+m*.2,-10.4,-3.0); back=one(back-pl(A+m*1.9,B-m*1.9,-9.4,-3.9).moved(Location((0,0,0)))) if 0 else back
        W=[]
        for c,s in((p,1),(q,-1)):
            e=np.array([a[1],-a[0]]) ; r=[c-a*2.5-e*t/2,c-a*2.5+e*t/2,c+a*(o+.1)+e*t/2,c+a*(o+.1)-e*t/2]; W.append(Solid.extrude(Face(Wire.make_polygon([Vector(*v,-8.6) for v in r],close=True)),Vector(0,0,8.3)))
        f=lambda k,z:Vector(*((p+q)/2-m*5.5+n*k),z); g=[(o+t/2-.1,-9.9),(3.,-8.3),(3.45,-6.6),(3.,-4.9),(o+t/2-.1,-3.4)]; h=[(k-t,z) for k,z in g]; T=Face(Wire([Edge.make_spline([f(*v) for v in g]),Edge.make_line(f(*g[-1]),f(*h[-1])),Edge.make_spline([f(*v) for v in h[::-1]]),Edge.make_line(f(*h[0]),f(*g[0]))])); T=Solid.extrude(T,Vector(*(m*11.),0))
        put('shift_ring_clips',CAR*one(one(back+W)+T))
def rearbracket():      # gray collar under the rear opening: two side walls with a narrow ledge, rear wall with two lowered corners; points from IMG_0985 and 0987 (0.3 to 1.6 mm apart), upper edges hidden and drawn up to the console
    import trimesh; m=trimesh.load('work/w/c13/out/console_shell.stl')
    def under(x,y):       # underside of the console above a point
        z=[q[2] for q in m.ray.intersects_location([[x,y,470.]],[[0,0,1.]])[0]]; return min(z) if z else None
    YW,T=1944.3,1.5; low=lambda y:467.+(y-1913.)*.55; ext=lambda P,v:Solid.extrude(Face(Wire.make_polygon([Vector(*map(float,p)) for p in P],close=True)),Vector(*v)); L=[]
    for xi,s in((-41.2,-1),(48.2,1)):          # xi: inner edge of the ledge
        xo=xi+s*6.4; ys=(1911.5,YW+T); top=[min(u for u in(under(xo-s*.3,y),under(xo-s*1.8,y)) if u)-.35 for y in ys]
        L.append(ext([(xo,ys[0],low(ys[0])),(xo,ys[1],low(ys[1])),(xo,ys[1],top[1]),(xo,ys[0],top[0])],(-s*T,0,0))); L.append(ext([(xi,ys[0],low(ys[0])),(xi,ys[1],low(ys[1])),(xi,ys[1],low(ys[1])+T),(xi,ys[0],low(ys[0])+T)],(s*6.,0,0)))
    x0,x1=-47.6,54.6; zt=min(under(x,y) for x in np.linspace(x0+.5,x1-.5,9) for y in(YW+.2,YW+T-.2))-.35; z0=low(YW)
    w=ext([(x0,YW,z0),(-31.5,YW,z0),(-22.,YW,494.5),(26.3,YW,494.5),(36.3,YW,z0),(x1,YW,z0),(x1,YW,zt),(x0,YW,zt)],(0,T,0)); b=one([w]+L); H=[(-36.9,500.5),(44.3,500.)]
    b=one(b-[Plane(origin=(x,YW-5,z),x_dir=(1,0,0),z_dir=(0,1,0)).location*cy(r,0,20) for x,z,r in[(*h,3.9) for h in H]+[(-30.3,500.5,1.7)]]); say('bracket top',round(zt,1),b.is_valid); put('rear_bracket',b)
    for x,z in H:       # threaded ends with a plain tip point forward through the wall; their heads behind it are hidden and estimated
        q=Plane(origin=(x,YW,z),x_dir=(1,0,0),z_dir=(0,-1,0)).location; put('rear_bracket_screws',q*one([cy(3.1,-2.,5.2),cy(2.5,5.,7.9),co(2.5,2.1,7.9,8.3),cy(7.,-T-2.6,-T-.03),one(cy(5.,-T-6.,-T-2.5)-cross(4.6,-T-6.,-2.4,1.1)) if 0 else cy(5.,-T-6.,-T-2.5)]+[one(co(3.,3.7,k,k+.5)+co(3.7,3.,k+.5,k+1.)) for k in np.arange(-1.2,4.2,1.)]))
def prism(P,v): return Solid.extrude(Face(Wire.make_polygon([Vector(*map(float,p)) for p in P],close=True)),Vector(*map(float,v)))
def wallz(m,y,z,s=-1,x0=-45.):      # inside face of a tray wall at one point
    h=np.array(m.ray.intersects_location([[x0,y,z]],[[s,0,0]])[0]).reshape(-1,3); return float(h[np.argmin(abs(h[:,0]-x0)),0])
def small():
    import trimesh; m=trimesh.load('work/w/c13/out/console_shell.stl')
    # blue-gray felt in the tray: one strip on the floor along the driver's wall, one on the floor and up the passenger's wall (edges from IMG_0985, surfaces from the console). The torn front ends are drawn whole
    Z=421.52; w1=min(wallz(m,y,Z+.5,1,-20) for y in(1603,1640,1679)); G=prism([(w1-.6,1601.6,Z),(w1-.6,1680.5,Z),(-24.,1680.5,Z),(-23.7,1601.6,Z)],(0,0,.9)); g_=lambda y,z:wallz(m,y,z,1,-30.)
    B=[(g_(y,Z+1)-.22,y) for y in(1601.6,1682.)]; U=[(g_(y,470.)-.22,y) for y in(1601.6,1684.)]; say('felt wall, driver',B,U); q=Solid.loft([Wire.make_polygon([Vector(b[0]-o,b[1],Z),Vector(u[0]-o,u[1],470.),Vector(u[0]-o-.9,u[1],470.),Vector(b[0]-o-.9,b[1],Z)],close=True) for b,u,o in zip(B,U,(0,0))],True); put('tray_felt',one([q,G]))
    Y0,Y1=1603.,1666.2; f=lambda y,z:wallz(m,y,z); zt=470.; L=[]
    B=[(f(y,Z+1)+.22,y) for y in(Y0,Y1)]; U=[(f(y,zt)+.22,y) for y in(Y0,Y1)]; say('felt wall',B,U,[round(f(1635,z),2) for z in(423,435,450,465,470)])
    def sheet(o): return [Wire.make_polygon([Vector(b[0]+o,b[1],Z),Vector(u[0]+o,u[1],zt),Vector(u[0]+o+.9,u[1],zt),Vector(b[0]+o+.9,b[1],Z)],close=True) for b,u in zip(B,U)]
    q=Solid.loft(sheet(0),True); g=prism([(B[0][0]+.5,Y0,Z),(B[1][0]+.5,Y1,Z),(-61.6,Y1,Z),(-60.9,Y0,Z)],(0,0,.9)); put('tray_felt',one([q,g]))
    # flat spring over the step in the tray floor: 2.4 wide, 19 long (IMG_1011 and 0985 agree within 0.5)
    t=.5; P=[(1583.6,417.9),(1585.2,417.06),(1598.1,417.06),(1598.1,421.56),(1603.2,421.56),(1603.2,421.56+t),(1598.1-t,421.56+t),(1598.1-t,417.06+t),(1585.4,417.06+t),(1583.9,418.4)]
    yw=[float(v) for v in np.array(m.ray.intersects_location([[-56.2,1590,419.2]],[[0,1,0]])[0]).reshape(-1,3)[:,1]]; d=min(yw)-.06-1598.1; say('step at',min(yw)); P=[(y+(d if y>1590 else 0),z) for y,z in P]
    b=prism([(-57.4,y,z) for y,z in P],(2.4,0,0)); put('tray_spring',one(fil(b,b.edges().filter_by(Axis.X),.15)) if 0 else b)
    # white cloth patch on the inside of the driver's wall (corners from IMG_1015 and 1016, mean of both)
    x=lambda y,z:float(min(np.array(m.ray.intersects_location([[60.,y,z]],[[1,0,0]])[0]).reshape(-1,3)[:,0])); Q=[(1748.,416.),(1757.,388.),(1766.,381.),(1795.,381.5),(1842.,410.5),(1837.,451.),(1825.5,462.)]; p0=np.array([x(1757,388),1757,388.]); a=np.array([x(1842,410.5),1842,410.5])-p0; c=np.array([x(1825,455),1825,455.])-p0; n=np.cross(a,c); n/=np.linalg.norm(n); n*=-np.sign(n[0]); pl=lambda y,z:p0[0]-(n[1]*(y-p0[1])+n[2]*(z-p0[2]))/n[0]; off=max(pl(y,z)-x(y,z) for y,z in Q); say('patch plane off',round(off,2),[round(pl(y,z)-x(y,z),2) for y,z in Q]); k=-(max(off,0)+.06); put('wall_patch',prism([(pl(y,z)+k,y,z) for y,z in Q],n*.6))
    # round green sticker, 22 mm, on the inside of the driver's side wall ahead of the gauges (one photo: size from the console's surface)
    o=np.array([166.,983.9,515.0]); n=np.array([-.95,-.24,.21]); n/=np.linalg.norm(n); o=np.array([x(984.9,515.4),984.9,515.4]); gap=max((float(np.dot(np.array([x(984.9+dy,515.4+dz),984.9+dy,515.4+dz])-o,n))) for dy,dz in((10,0),(-10,0),(0,10),(0,-10),(7,7),(-7,-7),(7,-7),(-7,7))); say('sticker gap',round(gap,2)); put("wall_sticker",along(o+n*(max(gap,0)+.04),n)*cy(12.,0,.15))
    # foam block behind the rear end of each leather side: driver's seen on bench-IMG_1013, the passenger's is its mirror image
    for s in(1,-1):
        w=max(abs(float(h[0])) for y in(1412,1421,1430) for z in(452,458,467) for h in np.array(m.ray.intersects_location([[s*97.,y,z]],[[-s,0,0]])[0]).reshape(-1,3)); say('block wall',s,round(w,1)); x0=w+.15; b=prism([(x0,1410.8,450.9),(x0,1411.6,468.8),(x0,1429.,468.8),(x0,1429.,450.9)],(5.4,0,0)); b=fil(b,b.edges().filter_by(Axis.X),2.); put('bolster_foam_blocks',b if s>0 else b.mirror(Plane.YZ))
    # yellow tab on the tunnel under the gold screw, with a nut welded below (only its edge shows through the carpet; size estimated)
    t=one(prism([(-38.5,1529.,389.),(-38.5,1559.,389.),(-16.5,1559.,389.),(-16.5,1529.,389.)],(0,0,1.8))-cy(3.3,380,395,-27.9,1543.9)); t=fil(t,t.edges().filter_by(Axis.Z).filter_by(lambda e:e.center().X<-38 or e.center().X>-17),3.); nut=Pos(-27.9,1543.9,383.9)*Solid.extrude(Face(Wire.make_polygon([Vector(5.77*math.cos(a),5.77*math.sin(a),0) for a in np.arange(6)*math.pi/3],close=True)),Vector(0,0,5.05)); put('tunnel_screw_tab',one([t,one(nut-cy(3.02,380,395,-27.9,1543.9))]))
ALL=dict(small=small,trim=trimscrews,ring=ringscrews,bolster=bolsterscrews,foot=footscrews,tray=trayscrews,clips=clips,rear=rearbracket)
if __name__=='__main__':
    for k in sys.argv[1:] or ALL: ALL[k]()
    for n,L in P.items():
        L=[t for q in L for t in solids(q)]; c=L[0] if len(L)==1 else Compound(L); export_step(c,f'work/w/c13/out/{n}.step'); fmesh(c,.04,.25).export(f'work/w/c13/out/{n}.stl'); print(n,len(L),all(q.is_valid for q in L),round(c.volume/1e3,2),flush=True)
