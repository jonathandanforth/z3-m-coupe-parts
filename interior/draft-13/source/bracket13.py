"""The two long steel brackets inside the console, draft 13: bent sheet, 1.5 mm (thickness estimated, edges on the photos read 1.5 to 2). Passenger one measured from below on bench-IMG_1015/1016;
the driver's is its mirror image, as its owner says, moved with the narrower wall and cut lower below the longer shelf (that last point is assumed: it is on no photo)."""
from ccad import *
from trim13 import solids,soft
from console13_sizes import SCF,CUPS
import os

T_=1.5; ST_=.0
def ribbon(path,rad,t):     # closed outline of a bent strip seen from above: lines and arcs, thickness t to the right of the path
    P=Path(path,rad); Q=P.off(t); return P,Q
def outline_w(P,Q,z,dz):      # wire at height z(y)
    f=lambda x,y:(float(x),float(y),z+dz*(float(y)-1300.)); e=P.edges(f)+Path(Q.P[::-1],Q.R[1:-1][::-1]).edges(f); a,b=f(*P.P[-1]),f(*Q.P[-1]); c,d=f(*Q.P[0]),f(*P.P[0]); return Wire.combine(e+[Edge.make_line(Vector(*a),Vector(*b)),Edge.make_line(Vector(*c),Vector(*d))],tol=1e-3)[0]
def plate(C,a,l,pts,rad,t):       # flat piece: outline in (along a, along l) round C, thickness t to both sides
    a=np.array(a,float);a/=np.linalg.norm(a); l=np.array(l,float); l-=a*(a@l); l/=np.linalg.norm(l); n=np.cross(a,l); C=np.array(C,float)-n*t/2; return Solid.extrude(Face(rwire(pts,rad,lambda u,v:tuple(C+a*u+l*v))),Vector(*(n*t)))
NY,NX=[1117,1137,1157,1180,1194,1209,1230,1281,1334,1363,1385],[9.,8.,6.2,2.6,.1,.0,1.2,3.2,2.4,2.1,1.95]        # how much closer the driver's one sits: the shell is 2 to 6 mm narrower there, and the trim's screw post needs room
CREASE=[(1100,497.),(1170,497.6),(1184,498.4),(1194,491.7),(1202,479.5),(1209.6,449.),(1222,447.5)]                       # lower edge of the web ahead of its front bend
TOPE=[(1100,478.),(1150,498.9),(1164,506.),(1182,513.5),(1197,513.5),(1206,511.),(1214,505.),(1220,496.5),(1231,486.8),(1252.7,481.2),(1283,474.4),(1326,470.),(1332,461.6),(1358.,459.),(1365,469.4),(1420,469.4)]       # upper edge: runs out into the arm ahead of the gauges
def bracket(s):
    # one upright web: from the gauge panel back along the wall, round the shelf in a U, to the rear screw of the leather side. Lower edge, bends and upper edge triangulated on bench-IMG_1015 and 1016
    nar=lambda y:0 if s<0 else float(np.interp(y,NY,NX)); rx=CUPS[s][1][0]; e0=-82.6-.09*(1381-rx) if s<0 else -(abs(float(wx(1,rx,460)))-CUPS[1][1][4]-2.-.1-.0)
    B=[(-98.,1150.),(-96.9,1209.4),(-87.,1281.),(-67.4,1284.4),(-66.1,1325.8),(-86.1,1334.),(-86.8,1361.5),(-83.3,1371.),(-81.6,1391.)]; DT=[2.,1.,9.2,0,0,3.5,2.5,2.,2.]; HT=92.; R=[14.,5.,5.,5.,5.,8.,8.]
    bot=[(x+nar(y),y) for x,y in B]
    if s>0: k=rx-1381.; bot[-3]=(bot[-3][0]+1.2,bot[-3][1]+k); bot[-2]=(e0+T_-.085*(-10),1371.+k); bot[-1]=(e0+T_-.085*(10)*-1*-1,1391.+k)
    else: bot[-2]=(-(abs(float(wx(-1,1371.,460)))-CUPS[-1][1][4]-1.85)+T_,1371.); bot[-1]=(-(abs(float(wx(-1,1391.,460)))-CUPS[-1][1][4]-1.85)+T_,1391.)
    if s>0: bot[-2]=(-(abs(float(wx(1,1371.+k,460)))-CUPS[1][1][4]-1.85)+T_,1371.+k); bot[-1]=(-(abs(float(wx(1,1391.+k,460)))-CUPS[1][1][4]-1.85)+T_,1391.+k)
    top=[(x+d,y) for (x,y),d in zip(bot,DT)]
    def wire(P,Q,z0,dz): return outline_w(P,Q,z0,dz)
    wb=wire(*ribbon(bot,R,-T_),438.4,-.124); wt=wire(*ribbon(top,R,-T_),438.4+HT,-.124); b=one(Solid.loft([wb,wt],True)); say('web',b.is_valid,[round(v,1) for v in(*b.bounding_box().min,*b.bounding_box().max)])
    ext=lambda Q,r:Solid.extrude(Face(rwire(Q,r,lambda y,z:(-140.,y,z))),Vector(120,0,0)); te=[tuple(q) for q in TOPE]
    if s>0:       # the driver's shelf is longer: the edge is drawn just below that shelf's gussets
        zs=lambda y:469.1-.118*(y-1349.3)-5.6; te=[q for q in te if q[0]<1190]+[(1194.,513.),(1198.6,500.),(1211.6,498.5),(1213.2,zs(1213.2)),(1284.,zs(1284.)),(1327,469.6),(1332,461.2),(1360.,458.),(1368,470.),(1420,470.)]
    b=one(b-ext(te+[(1420,640),(1100,640)],[0]+[2.]*(len(te)-2)+[0,0,0])); b=one(b-ext(CREASE+[(1222,380),(1100,380)],[0,10,3,4,4,3.,0,0,0]))
    ye=rx+9.5; zc=CUPS[s][1][1]; b=one(b-(ext([(ye-30,380),(ye+30,380),(ye+30,500),(ye-30,500)],0.)-ext([(ye-60,380.),(ye-9.,420.),(ye,zc-10),(ye,zc+9.4),(ye-60,zc+9.4)],[0,0,11.,9.,0])))         # rounded rear end
    b=one(b-cyl((-120,rx,zc),(1,0,0),2.7,60)); hy=CUPS[s][0]; b=one(b-cyl((-120,hy[0],hy[1]+1.6),(1,0,0),5.25,60)); strip0=b; say('cut',b.is_valid,round(b.volume/1e3,1))          # rear screw; wide hole that lets the screwdriver through to the middle screw
    # the sheet turned out along the web's lower edge widens forward, climbs beside the gauges and becomes the long arm to the footwell screw; inner and outer edge triangulated up to Y 1120, from there it follows the side wall
    w0=lambda y,z,o:np.array([-(abs(float(wx(s,y,z)))-o),y,z])
    def nrm(y,z): gy=(w0(y+2,z,0)-w0(y-2,z,0))/4; gz=(w0(y,z+2,0)-w0(y,z-2,0))/4; n=np.cross(gy,gz); n/=np.linalg.norm(n); return n*np.sign(n[0])      # into the car's middle
    sec=[((-97.6,1206.6,463.),(-98.8,1210.3,465.)),((-98.,1201.4,480.5),(-102.,1208.,484.)),((-98.1,1194.,491.7),(-104.3,1200.,497.)),((-97.7,1183.,497.9),(-106.,1187.,502.)),((-96.9,1168.,497.3),(-109.5,1172.,507.5)),((-95.9,1151.,497.3),(-113.6,1161.5,524.)),((-97.2,1137.,501.5),(-117.6,1149.5,541.)),((-102.,1127.5,526.),(-121.2,1137.,557.5)),((-108.,1117.5,553.),(-124.6,1122.5,573.5))]; W=[]
    for c,o in sec:
        c,o=np.array(c)+[nar(c[1]),0,0],np.array(o)+[nar(o[1]),0,0]; lim=(CUPS[s][0][4]+(3.3 if s<0 else 2.1)) if 1176<o[1]<1210 else 11.7; u=o-c; n=np.cross(u,[0,-.77,.6]); n/=np.linalg.norm(n); n*=np.sign(n[2])
        o[0]=max(o[0],-(abs(float(wx(s,o[1],o[2])))-lim)+T_*max(0,-n[0])); W.append((c,o))
    dy=SCF[s][1][0]-SCF[-1][1][0]; C=[(1096+.45*dy,589.,13.4,25.),(1075+.7*dy,600.5,13.2,24.),(1052+.9*dy,598.5,11.6+T_/2,22.),(*SCF[s][1],9.5+T_/2,20.)]; K=[w0(y,z,o) for y,z,o,_ in C[:2]]+[w0(y,z,0)+nrm(y,z)*o for y,z,o,_ in C[2:]]
    for k,p in enumerate(K):
        t=(K[k+1] if k<len(K)-1 else K[k])-(K[k-1] if k else (W[-1][0]+W[-1][1])/2); t/=np.linalg.norm(t); m=nrm(p[1],p[2]); l=np.cross(m,t); l/=np.linalg.norm(l); l*=np.sign(l[2]); wd=C[k][3]; W.append((p-l*wd/2,p+l*wd/2))
        if k==len(K)-1: m=np.cross(t,l); m*=np.sign(m[0]); l0,t0,m0=l,-t,m
    S_=[]; nl=None      # each cross-section: inner edge, outer edge, the same two moved by the sheet's thickness, always to the same side
    for k,(c,o) in enumerate(W):
        a,b_=W[max(k-1,0)],W[min(k+1,len(W)-1)]; t=(b_[0]+b_[1]-a[0]-a[1]); n=np.cross(t,o-c); n/=np.linalg.norm(n); 
        if n@(np.array([-.5,-.3,.8]) if nl is None else nl)<0: n=-n
        nl=n; f=.5 if k>=len(W)-4 else 0.; S_.append((c-n*f*T_,o-n*f*T_,o+n*(1-f)*T_,c+n*(1-f)*T_))
    if os.environ.get('DBG'): print([[np.round(q,1).tolist() for q in k] for k in S_])
    tw=Solid.loft([Wire.make_polygon([Vector(*q) for q in k],close=True) for k in S_],False); E=K[-1]; say('arm',tw.is_valid,round(tw.volume/1e3,1))
    arm=plate(E,-t0,l0,[(-.5,-10),(10,-10),(10,10),(-.5,10)],[0,9.9,9.9,0],T_)
    # stiffening bead pressed into the front arm
    bd=[w0(y,z,o)+nrm(y,z)*(-.9) for y,z,o in((1045+dy,597.2,13.2),(1058+.9*dy,599.4,13.3),(1075+.7*dy,600.5,13.2),(1090+.6*dy,596.,13.3))]; pth=Spline(*[Vector(*p) for p in bd]); rod=sweep(Plane(origin=pth@0,z_dir=pth%0)*Circle(4.2),path=pth); rod=one(rod+[Pos(*(pth@q))*Sphere(4.2) for q in(0,1)])
    try: tw=one(tw+one(rod-tw)) if 0 else one(tw+rod)
    except Exception: say('no bead')
    print('tw+rod',tw.is_valid)
    rod2=sweep(Plane(origin=pth@0,z_dir=pth%0)*Circle(2.6),path=pth); rod2=one(rod2+[Pos(*(pth@q))*Sphere(2.6) for q in(0,1)])
    tw=one(tw-rod2)-Plane(origin=tuple(E),z_dir=tuple(m0))*Cylinder(3.3,24)
    cp=CUPS[s][2]; yc=cp[0]; hq=w0(yc,cp[1],0)+nrm(yc,cp[1])*(15.7+T_/2); r0=w0(1094+.5*dy,594.,13.4); d=hq-r0; L_=float(np.linalg.norm(d)); d/=L_; n=nrm(yc,cp[1]); lug=plate(r0,d,np.cross(n,d),[(-4,-17),(L_*.55,-10),(L_+9.5,-9.5),(L_+9.5,9.5),(L_*.55,10),(-4,14)],[0,20,9.4,9.4,20,0],T_); lug=one(lug-Plane(origin=tuple(hq),z_dir=tuple(n))*Cylinder(3.,24))
    arm=one(arm-Plane(origin=tuple(E),z_dir=tuple(m0))*Cylinder(3.3,24)); print('parts',tw.is_valid,arm.is_valid,lug.is_valid,b.is_valid)
    for nm,p in(('arm',arm),('lug',lug)): tw=one(tw+solids(p)); print(nm,tw.is_valid)
    tw=one(tw-cyl((-120,hy[0],hy[1]+1.6),(1,0,0),5.25,60)); b=one(b+solids(tw)); print('strip',b.is_valid)
    if not b.is_valid: b=one(b.fix()); print('fixed',b.is_valid)
    say('bracket',s,b.is_valid,round(b.volume/1e3,1),len(b.faces()),len(b.solids()))
    if s>0: b=one(b.mirror(Plane.YZ)); return b
    return b
if __name__=='__main__':
    O='work/w/c13/out/'
    import sys
    for s,n in((-1,'bracket_passenger'),(1,'bracket_driver')):
        if len(sys.argv)>1 and sys.argv[1]!=n: continue
        b=bracket(s)
        if len(sys.argv)>2: continue
        sh=import_step(O+'console_shell.step').solids()[0]; b=one(b-sh); say('fitted to the shell',b.is_valid,round(b.volume/1e3,1))        # takes off the last tenths where the sheet lies against the plastic
        export_step(b,O+n+'.step'); export_stl(b,O+n+'.stl',.05,.12)
    say('saved')
