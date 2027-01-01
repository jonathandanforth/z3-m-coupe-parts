"""Draft 4.2, inside of the engine: valves, springs, lifters, bearing ledges and camshafts. Frame and sources as in p3_zn."""
from p3_zn import *
import hlp
R0_,LIFT=18.2,10.2                                # base circle and lift of the cams
DUR,NOSE=math.radians(72),math.radians(45)
_A=2*LIFT/(NOSE*DUR);_Bc=_A*NOSE/(DUR-NOSE)
def lift(a):
    "valve lift at cam angle a from the nose"
    a=abs((a+math.pi)%(2*math.pi)-math.pi)
    if a>=DUR:return 0.
    return LIFT-_A*a*a/2 if a<NOSE else _Bc*(DUR-a)**2/2
def dlift(a):
    a=(a+math.pi)%(2*math.pi)-math.pi;s=1 if a>0 else -1;a=abs(a);return 0. if a>=DUR else (-_A*a*s if a<NOSE else -_Bc*(DUR-a)*s)
def noseoff(sd,i):
    "cam angle by which cylinder i's lobe stands before its lifter (crank angle of peak lift: intake 465, exhaust 255 after firing)"
    return math.radians(((465 if sd>0 else 255)-PH[i]+360)%720-360)/2
def LF(sd,i):return lift(noseoff(sd,i))
VAL=lambda sd:[(i,u,du) for i,u in enumerate(COIL) for du in(-18.6,18.6)]
def ax(sd,i,du):
    """seat point and direction of a valve in the engine frame"""
    return np.array((sd*VQ,VH,COIL[i]+du)),np.array((sd*math.sin(VT),math.cos(VT),0.))
def along(sd,prof,open_=True,x=None):
    o=[]
    for i,u,du in VAL(sd):
        p,d=ax(sd,i,du);o.append(rev(p-d*(LF(sd,i) if open_ else 0),d,prof))
    return EN(*o)
def vprof(r,st=2.98):return [(0,-1.6),(r-1.6,-1.6),(r-.9,-.9),(r-.3,-.4),(r,0),(r,.9),(r-1.9,2.8),(r-4.4,4.4),(7.4,8.6),(4.6,13.5),(st,20),(st,99),(st-.5,99.4),(st-.5,101.),(st,101.4),(st,103.6),(st-.5,104.2),(0,104.2)]
for sd,nm,Nm in((1,'intake','intake'),(-1,'exhaust','exhaust')):
    r=16.5 if sd>0 else 15.25
    part_(f'valves-{nm}',f'{nm.capitalize()} valves',St if sd>0 else '#8d8a86','valve steel',note='Twelve pieces in one file, at the lift they have with cylinder 1 at top dead center.')(lambda sd=sd,r=r:along(sd,vprof(r)))
    part_(f'valve-seats-{nm}',f'Seat rings of the {nm} valves','#9b8f7c','sintered steel',note='Twelve pieces in one file.',bmw='11121435920 11121435921' if sd>0 else '11121435923 11121435924')(lambda sd=sd,r=r:along(sd,[(r-1.7,-.2),(r+.42,-.2),(r+.42,7.),(r-2.6,7.),(r-2.6,2.4)] if 0 else [(r+.05,-.3),(r+.42,-.3),(r+.42,1.55),(r+.05,1.55)],False) if 0 else along(sd,[(r+.03,1.6),(r+.03,1.),(r-1.8,2.9),(r-2.8,4.4),(r-2.8,7.),(r-.3,7.),(r-.3,1.6)] if 0 else [(r-1.75,3.0),(r-.35,1.6),(r-.35,8.6),(r-2.75,8.6),(r-2.75,4.0)],False))
    part_(f'camshaft-{nm}',f'Camshaft, {nm}',St,'chilled cast iron',note='Lobes drawn from a smooth lift curve with 10.2 mm lift; cam timing data is not published. Longer than the P1S bed.')(lambda sd=sd:cam(sd))
def cam(sd):
    be=math.atan2(-math.cos(VT),-sd*math.sin(VT));c=(sd*CQ,CH);z=lambda u:u+7.7;o=[zc(*c,z(-348),z(203.2),13.2)]
    for i,u in enumerate(COIL):
        a0=be+noseoff(sd,i);P=[]                                         # the shaft turns clockwise seen from the front
        for k in range(72):
            a=2*math.pi*k/72;h=R0_+lift(a);g=dlift(a);P.append((c[0]+h*math.cos(a0+a)-g*math.sin(a0+a),c[1]+h*math.sin(a0+a)+g*math.cos(a0+a)))
        for du in(-19.2,19.2):o.append(poly(P,u+du-7.2,u+du+7.2))
        o.append(zc(*c,u-9.8,u+9.8,14.));o+=[zc(*c,u+s*12.1-1.6,u+s*12.1+1.6,13.4) for s in(1,-1)]
    ring=[(0,z(186)),(13.8,z(186)),(15.2,z(191)),(20.2,z(197.2)),(20.2,z(200.2)),(15.4,z(202.4)),(0,z(202.4))] if sd>0 else [(0,z(187)),(14.5,z(187)),(18.2,z(190.5)),(18.2,z(199)),(15.4,z(202.4)),(0,z(202.4))]
    o+=[zc(*c,z(202),z(221.4),14.),hlp_rev(c,ring)]
    sq=lambda r,z0,z1:cq.Workplane('XY').workplane(offset=z0).center(*c).rect(r,r).extrude(z1-z0)
    o+=[cq.Workplane('XY').workplane(offset=z(-89.5)).center(*c).polygon(6,30.6).extrude(11),sq(27.5,z(-362),z(-351)).intersect(zc(*c,z(-364),z(-347),17.8))]
    for a_,b_ in zip(COIL[1:],COIL[:-1]):o.append(cq.Workplane('XY').workplane(offset=a_+26).center(*c).polygon(8,28.9).extrude(b_-a_-52))      # cast flats between the cylinders
    if sd<0:                                                       # flange as in the photo: 66 mm with two flats, four threaded holes on 50.4 mm
        g0=math.radians(5.);fl=zc(*c,z(221.2),z(232.),33.);bx_=cq.Workplane('XY').box(53.,80,40).rotate((0,0,0),(0,0,1),5.).translate((*c,z(226)));o+=[fl.intersect(bx_),zc(*c,z(220.),z(222.),19.2)]
    else:o+=[zc(*c,z(221.2),z(238),13.2),zc(c[0]+0,c[1],z(236),z(262),11.6)]
    w=fuse(o[0],*o[1:]);ct=[zc(*c,z(-370),z(270),5.)]
    if sd<0:ct+=[zc(c[0]+25.2*math.cos(math.radians(a)),c[1]+25.2*math.sin(math.radians(a)),z(218),z(233),3.05) for a in FLB]
    else:ct+=[cut(zc(*c,z(151.8+k),z(153.2+k),20),zc(*c,z(130),z(160),13.4)) for k in(-9.1,)]                                       # oil grooves of the first bearing
    ct+=[cyl((c[0],c[1],u),(0,-1,0),20,1.6) for u in COIL]
    return EN(big(cut(w,*ct)))
FLB=[315.7,45.7,135.7,225.7]                              # bolts of the exhaust sprocket
def hlp_rev(c,p):
    return cq.Workplane(cq.Plane(origin=(c[0],c[1],0),xDir=(1,0,0),normal=(0,-1,0))).polyline(p).close().revolve(360,(0,0,0),(0,1,0))
def springpts(sd,R,wr,L0,z0,n,m):
    Q=[]
    for i,u,du in VAL(sd):
        p,d=ax(sd,i,du);L=L0-LF(sd,i)-2*wr;t=np.linspace(0,1,int(n*m)+1);e=.9/n                       # closed coils at both ends
        z=np.interp(t,[0,e,1-e,1],[0,2*wr*.96,L-2*wr*.96,L]);x=np.cross(d,(0,0,1.));y=np.cross(d,x);a=2*np.pi*n*t;Q.append((p+d*(z0+wr))+np.outer(np.cos(a),x)*R+np.outer(np.sin(a),y)*R+np.outer(z,d))
    return Q
def wires(name,Q,wr,k=6):
    """closed round wires: mesh for the print file, polygon sweep for the STEP"""
    import trimesh,manifold3d as M
    from p3_zk import sweepmesh
    O=np.array(B(0,0,0));W=np.stack([QC,NC,F]);U=M.Manifold();sol=[]
    for q in Q:
        q=O+q@W;U+=sweepmesh('',[q],wr*(1.13 if k<8 else 1.075),k);w=[];s=cq.Edge.makeSpline([V(*p) for p in q[::2]]) if len(q)>3 else None
        pl=cq.Workplane(cq.Plane(origin=tuple(q[0]),normal=s.tangentAt(0).toTuple())).circle(wr);sol.append(pl.sweep(cq.Workplane(obj=cq.Wire.assembleEdges([s])),isFrenet=True))
    g=U.to_mesh();hlp.MESH[name]=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);return compound(sol)
for sd,nm in((1,'intake'),(-1,'exhaust')):
    part_(f'valve-springs-{nm}',f'Outer springs of the {nm} valves','#6f7f94','spring steel',note='Twelve pieces in one file.')(lambda sd=sd,nm=nm:wires(f'valve-springs-{nm}',springpts(sd,13.2,2.,35.,61.2,5.5,15),2.,8))
    part_(f'valve-springs-inner-{nm}',f'Inner springs of the {nm} valves','#7c8894','spring steel',note='Twelve pieces in one file.')(lambda sd=sd,nm=nm:wires(f'valve-springs-inner-{nm}',springpts(sd,9.2,1.35,34.,61.2,7.,12),1.35,6))
def two(f):return compound([f(1),f(-1)])
def both(prof,open_=True):
    o=[]
    for sd in(1,-1):o+=list(along(sd,prof,open_).solids().vals())
    return compound([cq.Workplane(obj=s) for s in o])
@part_('valve-spring-seats','Lower seats of the valve springs',Zn,'steel',note='24 pieces in one file.')
def _():return both([(6.4,60.05),(15.9,60.05),(15.9,61.),(7.6,61.),(7.6,63.),(6.4,63.)],False)
@part_('valve-retainers','Upper spring plates of the valves',Dk,'steel',note='24 pieces in one file.')
def _():return both([(4.6,96.),(5.4,103.),(7.,103.),(8.,98.4),(15.4,98.4),(15.4,96.4),(11.2,96.3),(11,94.8),(7.4,94.6)])
@part_('valve-keepers','Keepers of the valves',Zn,'steel',note='48 half rings in one file.')
def _():
    o=[]
    for sd in(1,-1):
        for i,u,du in VAL(sd):
            p,d=ax(sd,i,du);p=p-d*LF(sd,i);w=rev(p,d,[(3.03,96.),(4.5,96.),(5.3,102.8),(3.03,102.8),(3.03,101.2),(2.56,100.9),(2.56,99.5),(3.03,99.2)]);c=p+d*99.5
            for s in(1,-1):o.append(w.intersect(cq.Workplane(cq.Plane(origin=tuple(c+np.array((0,0,s*5.12))),xDir=(0,0,1),normal=tuple(d))).rect(10,20).extrude(12,both=True)))
    return EN(*o)
@part_('valve-guides','Valve guides',Al,'sintered metal',note='24 pieces in one file.',bmw='11121735533')
def _():return both([(3.05,24),(4.6,24),(5.5,27),(5.5,70),(4.9,72),(3.05,72)],False)
@part_('valve-stem-seals','Valve stem seals','#4a6b3f','rubber and steel',note='24 pieces in one file.')
def _():return both([(3.02,72.4),(4.4,72.2),(4.95,70.6),(4.95,65),(5.55,65),(5.55,65.) if 0 else (6.1,65),(6.1,73.6),(4.4,75.4),(3.02,75)] if 0 else [(5.52,64.),(6.2,64.),(6.2,73.2),(4.8,75.4),(3.02,75.4),(3.02,73.),(4.2,72.3),(5.52,72.3)],False)
@part_('valve-lifters','Hydraulic valve lifters',St,'steel',note='24 pieces in one file, 33 mm.')
def _():
    t=lift;z=111.4;return both([(0,z),(16.,z),(16.5,z-.5),(16.5,z-9),(16.1,z-9.4),(16.1,z-12.6),(16.5,z-13),(16.5,z-23),(15.55,z-23),(15.55,z-2.6),(9.,z-2.6),(8.9,z-13.5) if 0 else (8.9,z-6.8),(5.6,z-7.15),(0,z-7.15)])
FJ=211.+7.7;JR=[COIL[i] for i in range(6)]+[FJ];SG=21.2                  # front bearing; studs stand 21 mm beside the shaft
def ledge(sd):
    """bearing ledge as in the photo: twelve lifter bores 37.2 mm apart, waisted windows over the head bolts, closed frame in front, rounded at the rear, oil slots in the sole"""
    q=lambda a:sd*a;u0,u1=-340.8,225.7;h0,h1=300.1,343.9;c0=61.;sc=lambda p:[(c0*sd+sd*a,b) for a,b in p]
    # outline seen from below: x = q, y = u
    ou=[(-27,u0+9),(-22,u0),(22,u0),(27,u0+9),(27,u1),(-27,u1)];pl=lambda p,z0,z1,r=0:cq.Workplane(cq.Plane(origin=(0,z0,0),xDir=(1,0,0),normal=(0,1,0))).polyline([(c0*sd+sd*a,-b) for a,b in (rnd(p,r) if r else p)]).close().extrude(z1-z0)
    w=pl(ou,h0,h1,3);ct=[]
    for i,u,du in VAL(sd):p,d=ax(sd,i,du);ct.append(cyl(p+d*70,d,80,16.56))
    for u in COIL:
        for du in(-19.2,19.2):ct.append(cq.Workplane('XY').box(60,40,17.4).translate((sd*62,334+20-1.5,u+du)))
    hg=lambda u:[(-21,u-8.4),(-13,u-8.4),(-7,u-5.2),(0,u-6.6),(7,u-5.2),(13,u-8.8),(21,u-8.8),(21,u+8.8),(13,u+8.8),(7,u+5.2),(0,u+6.6),(-7,u+5.2),(-13,u+8.4),(-21,u+8.4)]
    for u in COIL[:-1]:ct.append(pl(hg(u-45.5),h0-2,h1+2,1.6));ct.append(cyl((sd*43.5,290,u-45.5),(0,1,0),80,9.6))
    ct.append(pl([(-21,u1-38),(21,u1-38),(21,u1-25),(8,u1-22),(-12,u1-22),(-21,u1-25)],h0-2,h1+2,1.6));ct.append(cyl((sd*43.5,290,196.6),(0,1,0),36,9.6))
    ct.append(zc(sd*CQ,CH,u0-2,u1+2,14.2))
    for u in JR:ct.append(zc(sd*CQ,CH,u-10.6,u+10.6,14.04))
    ct.append(zc(sd*CQ,CH,186+7.7,204.+7.7,19.));ct.append(zc(sd*CQ,CH,-94.+7.7,-78.+7.7,16.4))
    # oil slots pressed into the sole beside each pair of bores
    for i,u in enumerate(COIL):
        for a,b,cq_,le in((23.2,18.6,1,16),(23.2,-16.,1,17),(-23.2,-18.6,1,17),(-23.2,16.,1,13)):ct.append(cq.Workplane(cq.Plane(origin=(c0*sd+sd*a,h0-1,u+b),xDir=(0,0,1),normal=(0,1,0))).slot2D(le,4.6).extrude(5.))
    for u in JR:
        for a in(-SG,SG):ct.append(cyl((sd*(CQ+a),290,u),(0,1,0),80,3.6))
    return EN(big(cut(w,*ct)))
for sd,nm in((1,'intake'),(-1,'exhaust')):
    part_(f'bearing-ledge-{nm}',f'Bearing ledge of the {nm} camshaft','#aeb1b0','cast aluminum',note='Holds twelve lifters and seven camshaft bearings. Longer than the P1S bed.',bmw='11121740428' if sd>0 else '11121436224')(lambda sd=sd:ledge(sd))
def lbolt_(p):
    p=np.array(p,float);n=np.array((0,1.,0));return [cut(cyl(p+n*.0,n,2.4,7.4),cyl(p-n,n,6,5.3)),fuse(cyl(p+n*2.45,n,1.8,6.9),star(p+n*4.1,6.6,5.55),cyl(p-n*126,n,130,4.4))]
def star(p,h,r):
    """outside six-lobe head of the head bolts"""
    a=np.linspace(0,2*np.pi,72,endpoint=False);k=r*(.925+.075*np.cos(6*a));return cq.Workplane('XZ',origin=(p[0],p[1],p[2])).polyline([(x,y) for x,y in zip(k*np.cos(a),k*np.sin(a))]).close().extrude(-h)
if __name__=='__main__':
    for sd in(1,-1):print(sd,[round(math.degrees(noseoff(sd,i))) for i in range(6)],[round(LF(sd,i),1) for i in range(6)])
    print('nose curvature',R0_+LIFT-_A)
