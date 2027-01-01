"""The two long steel brackets inside the console, draft 13: bent sheet, 1.8 mm (thickness estimated). Passenger one measured from below on bench-IMG_1015/1016;
the driver's is its mirror image, moved to the driver side's screw hole (not seen on any photo)."""
from ccad import *
from trim13 import solids,soft
from console13_sizes import SCF,CUPS
import os
YJ=float(os.environ.get('YJ',1190)); SW=float(os.environ.get('SW',.5)); ST_=float(os.environ.get('ST',.3))
EX=float(os.environ.get('EX',0)); OX=float(os.environ.get('OX',-.9)); T_=1.8; H=32.        # height of the strip beside the ledge
def ribbon(path,rad,t):     # closed outline of a bent strip seen from above: lines and arcs, thickness t to the right of the path
    P=Path(path,rad); Q=P.off(t); return P,Q
def outline_w(P,Q,z,dz):      # wire at height z(y)
    f=lambda x,y:(float(x),float(y),z+dz*(float(y)-1300.)); e=P.edges(f)+Path(Q.P[::-1],Q.R[1:-1][::-1]).edges(f); a,b=f(*P.P[-1]),f(*Q.P[-1]); c,d=f(*Q.P[0]),f(*P.P[0]); return Wire.combine(e+[Edge.make_line(Vector(*a),Vector(*b)),Edge.make_line(Vector(*c),Vector(*d))],tol=1e-3)[0]
def plate(C,a,l,pts,rad,t):       # flat piece: outline in (along a, along l) round C, thickness t to both sides
    a=np.array(a,float);a/=np.linalg.norm(a); l=np.array(l,float); l-=a*(a@l); l/=np.linalg.norm(l); n=np.cross(a,l); C=np.array(C,float)-n*t/2; return Solid.extrude(Face(rwire(pts,rad,lambda u,v:tuple(C+a*u+l*v))),Vector(*(n*t)))
def bracket(s):
    # part beside the ledge: straight, round the ledge in a U, straight to the rear screw. Foot line and top line differ a little: the sheet leans in
    bot=[(-103.5,1186),(-88.2,1296.5),(-71.5,1299.5),(-69.5,1332.5),(-84.2,1336.5),(-79.6,1402.)]; top=[(-97.6,1186),(-84.,1296.5),(-71.5,1299.5),(-70.5,1332.5),(-81.,1336.5),(-77.,1402.)]; R=[5.,5.,5.,5.]
    nar=lambda y:0 if s<0 else float(np.interp(y,[1186,1215,1300,1400],[7.9,6.2,2.9,1.5])); bot=[(x+nar(y),y) for x,y in bot]; top=[(x+nar(y),y) for x,y in top]      # the driver side of the shell is a little narrower
    wb=outline_w(*ribbon(bot,R,-T_ if 1 else T_),446.8,-.118); wt=outline_w(*ribbon(top,R,-T_),446.8+H,-.118); b=Solid.loft([wb,wt],True); b=one(b); b=one(b-Pos(-90,1087.5,460)*Box(80,200,200)); strip0=b      # flat front end at Y 1187.5
    
    hy=(CUPS[1][0],CUPS[0][0]) if s>0 else (CUPS[1][0],CUPS[0][0]+11*max(0,min(1,(1290-CUPS[0][0])/120)))
    b=one(b-cyl((-120,hy[0],CUPS[1][1]),(1,0,0),2.7,60))                                   # rear screw of the bolster
    c=np.array([-97.6+.123*(hy[1]-1186)+nar(hy[1]),hy[1],CUPS[0][1]-1.]); u=np.array([.123,1,0]); u/=np.linalg.norm(u); v=np.array([.14,0,1.]); b0=b; ear=plate(c,u,v,[(-9,-14),(9,-14),(9,9 if s<0 else 4.4),(-9,9 if s<0 else 4.4)],[0.3,.3]+([8.7,8.7] if s<0 else [4.,4.]),T_+EX) if os.environ.get('NE')!='1' else Pos(c[0],c[1],c[2])*Box(.5,.5,.5); b=one(one(b+ear)-cyl((-120,hy[1],CUPS[0][1]),(1,0,0),2.7,60))      ; say('ear adds',round((b.volume-b0.volume),0))     # middle screw
    # front part: a band that follows the side wall 12 mm inside it, from the strip up along the ridge and forward to the footwell screw, with a lug to the bolster's front screw
    w0=lambda y,z,o:np.array([-(abs(float(wx(s,y,z)))-o),y,z])
    def nrm(y,z): gy=(w0(y+2,z,0)-w0(y-2,z,0))/4; gz=(w0(y,z+2,0)-w0(y,z-2,0))/4; n=np.cross(gy,gz); n/=np.linalg.norm(n); return n*np.sign(n[0])      # into the car's middle
    dy=SCF[s][1][0]-SCF[-1][1][0]; Yj=1188. if s<0 else YJ; zb=446.8-.118*(Yj-1300); cb=np.array([-103.2+nar(1186),Yj,zb]); ct=np.array([-97.4+nar(1186),Yj,zb+H]); up=(ct-cb)/H
    C=[(*SCF[s][1],11.2+(.5 if s<0 else 0),20.,0),(1052+.9*dy,598.5,12.,22.,0),(1075+.7*dy,600.5,13.2,24.,0),(1101+.45*dy,590.,13.2,24.,0),(1122+.3*dy,567.,12.5,22.,0),(1140+.15*dy,539.,12.8,21.,0),(1157,513.,13.5+(1.8 if s>0 else 0),26.,0)]
    K=[w0(y,z,o) for y,z,o,_,_ in C]; q_=SCF[s][1]; K[0]=w0(*q_,0)+nrm(*q_)*(9.2+T_/2); K[1]=w0(C[1][0],C[1][1],0)+nrm(C[1][0],C[1][1])*(9.3+T_/2); print('screw',K[0]); K=K+[(cb+ct)/2+np.array([OX,0,0])]; sec=[]; 
    for k,p in enumerate(K):
        if k==len(K)-1: l,m,wd=up,np.array([1.,0,0]),H-SW
        else:
            t=K[k+1]-(K[k-1] if k else K[k]); t/=np.linalg.norm(t); m=nrm(p[1],p[2]); l=np.cross(m,t); l/=np.linalg.norm(l); l*=np.sign(l[2] if abs(l[2])>.2 else -1); m=np.cross(t,l); m*=np.sign(m[0]); wd=C[k][3]
            if k==0: l0,t0,m0=l,t,m
        m=m-l*(m@l); m/=np.linalg.norm(m); sec.append(Wire.make_polygon([Vector(*(p+l*a*wd/2+m*q*(T_ if k<len(K)-1 else T_-ST_)/2)) for a,q in((-1,-1),(1,-1),(1,1),(-1,1))],close=True))
    ef=sorted(strip0.faces(),key=lambda f:f.center().Y)[0]; V=[v.center() for v in ef.vertices()]; zm=sum(v.Z for v in V)/4; lo_,hi_=sorted([v for v in V if v.Z<zm],key=lambda v:v.X),sorted([v for v in V if v.Z>zm],key=lambda v:v.X)
    sec[-1]=Wire.make_polygon([lo_[0],hi_[0],hi_[1],lo_[1]],close=True)      # ends exactly on the strip's front face
    print([[tuple(round(c,1) for c in v) for v in w.vertices()] for w in sec[-2:]],len(V))
    if os.environ.get('DBG'): import pickle; pickle.dump([[tuple(v) for v in w.vertices()] for w in sec],open('work/w/c13/sec.pkl','wb')); raise SystemExit
    tw=Solid.loft(sec,False); E=K[0]; print('loft',tw.is_valid)
    arm=plate(E,-t0,l0,[(-.5,-10),(10,-10),(10,10),(-.5,10)],[0,9.9,9.9,0],T_)
    # stiffening bead pressed into the front arm
    bd=[w0(y,z,o)+nrm(y,z)*(-.9) for y,z,o in((1045+dy,596.8,11.7),(1058+.9*dy,599.4,12.4),(1075+.7*dy,600.5,13.2),(1090+.6*dy,596.,13.3))]; pth=Spline(*[Vector(*p) for p in bd]); rod=sweep(Plane(origin=pth@0,z_dir=pth%0)*Circle(4.2),path=pth); rod=one(rod+[Pos(*(pth@q))*Sphere(4.2) for q in(0,1)])
    try: tw=one(tw+one(rod-tw)) if 0 else one(tw+rod)
    except Exception: say('no bead')
    print('tw+rod',tw.is_valid)
    rod2=sweep(Plane(origin=pth@0,z_dir=pth%0)*Circle(2.6),path=pth); rod2=one(rod2+[Pos(*(pth@q))*Sphere(2.6) for q in(0,1)])
    tw=one(tw-rod2)-Plane(origin=tuple(E),z_dir=tuple(m0))*Cylinder(3.3,24)
    cp=CUPS[2]; yc=cp[0]+(0 if s>0 else 11); hq=w0(yc,cp[1],0)+nrm(yc,cp[1])*(14.95+T_/2); r0=w0(1094+.5*dy,594.,13.4); d=hq-r0; L_=float(np.linalg.norm(d)); d/=L_; n=nrm(yc,cp[1]); lug=plate(r0,d,np.cross(n,d),[(-4,-17),(L_*.55,-10),(L_+9.5,-9.5),(L_+9.5,9.5),(L_*.55,10),(-4,14)],[0,20,9.4,9.4,20,0],T_); lug=one(lug-Plane(origin=tuple(hq),z_dir=tuple(n))*Cylinder(3.,24))
    arm=one(arm-Plane(origin=tuple(E),z_dir=tuple(m0))*Cylinder(3.3,24)); print('parts',tw.is_valid,arm.is_valid,lug.is_valid,b.is_valid)
    for nm,p in(('arm',arm),('lug',lug)): tw=one(tw+solids(p)); print(nm,tw.is_valid)
    b=one(b+solids(tw)); print('strip',b.is_valid)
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
        export_step(b,O+n+'.step'); export_stl(b,O+n+'.stl',.05,.12)
    say('saved')
