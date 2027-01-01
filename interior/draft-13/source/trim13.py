"""Shifter and switch trim (51 16 2 491 396) and its chrome ring, draft 13: true planes, one arc per fold, true lines and arcs in every outline.
Drawn in the trim's own axes: X to the passenger side, Y toward the dash from the rear seam, Z up from the flat part. Placed in the car by CAR.
Sizes: trim thread's solution from eight photos of loose trims (buttons, posts, ring, clips), checked against the owner's console on the bench (bench-IMG_1011 to 1014).
the owner's trim has lost the rib between the first two openings (two stubs are left); it is drawn whole here."""
from ccad import *
SKEW=math.radians(3.9); SL=math.radians(35.3); FOLD=199.8; PANEL=50.5; T_=2.5; TILT=6.75
from console13_sizes import DX
CAR=Location((.3+DX,1428.1,477.2),(0,0,181.1))*Location((0,0,0),(TILT,0,0))
SWX,SWY,SWT=68.5,45.4,2.7; OW,OL=20.3,39.3           # window switch openings: 137 apart (136 to 141 in four readings)
CS={1:(.35,1.5),-1:(-.46,-2.)}        # the side clips are not opposite each other: passenger's 1.5 forward, driver's 2 rearward (bench-IMG_1015, 1016)
def box(x0,x1,y0,y1,z0,z1): return bx(x0,x1,y0,y1,z0,z1)
def rrect(cx,cy,w,l,r,z0,z1): return rz(rect(cx-w/2,cx+w/2,cy-l/2,cy+l/2),r,z0,z1)
# ---- rounded trapezoid of the shifter opening: offset d to the inside
def trap(d,q=(17.5,191.0,44.6,84.9,46.,41.)):
    y0,y1,x0,x1,r0,r1=q; h=y1-y0; n=np.array([h,-(x1-x0)])/math.hypot(h,x1-x0); f=lambda y:x0+(x1-x0)*(y-y0)/h-d/n[0]
    a,b=y0+d,y1-d; return [(f(a),a),(f(b),b),(-f(b),b),(-f(a),a)],[r0-d,r1-d,r1-d,r0-d]
def tp(d,z0,z1): return rz(*trap(d),z0,z1)
# ---- skin: one ruled loft through four cross-sections; the two outer ones are single arcs, so the sides roll down beside the buttons
def chain(x,edge):
    yf=FOLD-x*math.tan(SKEW); k=PANEL/math.cos(SKEW)*1.; ye,ze=yf+PANEL*math.cos(SL)/math.cos(SKEW),PANEL*math.sin(SL)
    if not edge:
        R=13.; t=R*math.tan(SL/2); a=(yf-t,0.); b=(yf+t*math.cos(SL),t*math.sin(SL)); m=(yf-t+R*math.sin(SL/2),R*(1-math.cos(SL/2))); return [(-4.,0.),a,m,b,(ye,ze)],R,SL,(yf-t,R)
    R=ze*1.0/(1-math.cos(math.radians(52))); y0=ye-R*math.sin(math.radians(52)); f=lambda q:(y0+R*math.sin(q),R-R*math.cos(q)); e=math.radians(52); return [(-4.,0.),(y0,0.),f(e*.3),f(e*.6),(ye,ze)],R,e,(y0,R)
def section(x,edge,t):
    P,R,e,c=chain(x,edge); P=[np.array(p) for p in P]; c=np.array(c); q=lambda p:c+(p-c)*(R+t)/R
    if not edge: n=np.array([math.sin(SL),-math.cos(SL)]); I=[P[0]-[0,t],P[1]-[0,t],q(P[2]),q(P[3]),P[4]+n*t]
    else: I=[P[0]-[0,t],P[1]-[0,t],q(P[2]),q(P[3]),q(P[4])]
    v=lambda p:Vector(float(x),float(p[0]),float(p[1]))
    if not edge:
        s=lambda A:[Edge.make_line(v(A[0]),v(A[1])),Edge.make_three_point_arc(v(A[1]),v(A[2]),v(A[3])),Edge.make_line(v(A[3]),v(A[4]))]
    else:
        m=lambda A,i,k:c+(lambda d:d/np.linalg.norm(d))((A[i]-c)+(A[k]-c))*np.linalg.norm(A[i]-c)
        s=lambda A:[Edge.make_line(v(A[0]),v(A[1])),Edge.make_three_point_arc(v(A[1]),v(m(A,1,3)),v(A[3])),Edge.make_three_point_arc(v(A[3]),v(m(A,3,4)),v(A[4]))]
    o,i=s(P),s(I); return Wire(o+[Edge.make_line(v(P[4]),v(I[4]))]+[Edge.make_line(w@1,w@0) for w in i[::-1]]+[Edge.make_line(v(I[0]),v(P[0]))]) if 0 else Wire.combine(o+[Edge.make_line(v(P[4]),v(I[4]))]+i+[Edge.make_line(v(I[0]),v(P[0]))],tol=1e-3)[0]
XE=(-97.5,-86.,88.,108.)
def skin(t): return Solid.loft([section(x,e,t) for x,e in zip(XE,(1,0,0,1))],True)
PLAN=[(-80.,0.),(80.,0.),(93.6,187.),(107.,252.),(-95.3,252.),(-93.4,187.)]; PR=[0,0,90,0,0,0]
def plan(d,z0,z1):
    c=[(-80.+d,4.),(80.-d,1.),(93.6-d,187.),(107.-d,252.),(-95.3+d,252.),(-93.4+d,187.)]; return rz(c,PR,z0,z1)
# ---- frame of the button panel: u across (passenger), v up the slope from the fold, w out of the face
PF=Plane(origin=(0,FOLD,0),x_dir=(math.cos(SKEW),-math.sin(SKEW),0),z_dir=(-math.sin(SL)*math.sin(SKEW),-math.sin(SL)*math.cos(SKEW),math.cos(SL)))
def pr(cx,cy,w,l,r,a,b): return PF*rrect(cx,cy,w,l,r,a,b)
def pc(cx,cy,r,a,b): return PF*Pos(cx,cy,a)*Cylinder(r,b-a,align=(Align.CENTER,Align.CENTER,Align.MIN))
U5=[-27.31+25.47*i for i in range(5)]; VB=23.68; LI=(-64.3,23.75)
def sw(s): return Location((s*SWX,SWY,0),(0,0,-s*SWT))          # the holes come closer together toward the rear
def soft(s,sel,r,tag=''):
    es=[e for e in s.edges() if sel(e)]
    for k in(1,.8,.6,.4,.25):
        try:
            t=s.fillet(r*k,es)
            if t.is_valid: say(tag,'r',round(r*k,2),len(es)); return t
        except Exception: pass
    say(tag,'not rounded',len(es)); return s
solids=lambda o:o.solids() if hasattr(o,'solids') else [o]
def trim():
    S=one(skin(T_)&plan(0,-20,60)); say('skin',S.is_valid,round(S.volume/1e3,1))
    # side edges and rear edge turned down
    sk=one(one(skin(7.5)&plan(0,-20,60))-plan(2.2,-30,70)); S=one(S+[q for q in solids(sk)]); say('skirt',S.is_valid)
    S=soft(S,lambda e:e.length>8 and abs(e.center().X)>78 and abs(abs((e@.5).X)-abs(float(np.interp((e@.5).Y,[0,187,252],[80,93.6,107] if (e@.5).X>0 else [80,93.4,95.3]))))<1.2 and e.center().Z>-1.2+max(0,0),1.3,'side edges') if 0 else S
    A=[];C=[]
    A.append(one(PF*box(-130,130,PANEL-1.9,PANEL,-4.3,-.5)&plan(0,-20,60)))                         # rim along the front edge
    A.append(one(rz([(-91,203.9),(91,191.8),(91,193.6),(-91,205.7)],0,-6.3,-2.0)&plan(3,-20,0)))        # rib under the fold
    # shifter opening: wall, flange for the boot, pockets for the ring's screws, slits and windows for its clips
    A+=[tp(7.7,-13.2,-2.2)-tp(9.8,-14,0),tp(7.7,-13.2,-11.1)-tp(14.4,-14,0)]; C.append(tp(10.,-2.7,5))
    RS=[(19.5,23.3),(49.9,53.3),(60.6,97.6),(69.5,141.7),(33.5,185.6)]; RS+=[(-x,y) for x,y in RS]
    for x,y in RS: A.append(hz_(x,y,3.9,-7.5,-2.2)); C+=[hz_(x,y,3.05,-1.5,4),hz_(x,y,1.3,-7.,0)]
    C+=[box(x-.87,x+.87,y-3.05,y+3.05,-5,3) for x,y in((-5.8,23.9),(10.2,23.9),(-26.5,186.),(-11.7,186.),(4.1,186.),(19.8,186.))]+[box(s*(x+CS[s][0])-3.05,s*(x+CS[s][0])+3.05,y+CS[s][1]-.87,y+CS[s][1]+.87,-5,3) for s in(1,-1) for x,y in((66.3,127.7),(62.8,112.),(56.5,83.4),(53.,67.7))]
    C+=[box(x-6.25,x+6.25,y-3.1,y+3.1,-10.9,-2.6) for x,y in((2.2,25.6),(-19.1,184.),(12.,184.))]+[box(s*(x+CS[s][0])-4.9,s*(x+CS[s][0])+4.9,y+CS[s][1]-6,y+CS[s][1]+6,-10.9,-2.6) for s in(1,-1) for x,y in((60.9,119.8),(50.6,75.6))]
    # window switch sleeves with their thin ledges
    for s in(1,-1):
        L=sw(s); i,o=-s,s                     # i: toward the shifter
        x=sorted((i*(OW/2+2.3),o*(OW/2+3.2))); b=rz([(x[0],-OL/2-2.7),(x[1],-OL/2-2.7),(x[1],OL/2+1.9),(x[0],OL/2+1.9)],3.,-13.1,-2.2); lo=sorted((o*6.7,o*16)); b=b-box(*lo,-25,25,-14,-10.9)
        b=b-rrect(0,0,OW,OL,1.,-20,0); lips=[box(*sorted((i*(OW/2),o*(OW/2-2.5))),*y,-13.1,-11.5) for y in((OL/2-1.35,OL/2+.3),(-OL/2-.3,-OL/2+1.35))]
        A+=[L*q for q in solids(one(one(b)+lips))]; C.append(L*rrect(0,0,OW,OL,2.,-3.,5))
    # screw posts in front of the switches
    for s in(1,-1): A+=[hz_(s*70.5,79,3.4,-14.9,-2.2),hz_(s*70.5,79,5.7,-4.4,-2.2)]; C.append(hz_(s*70.5,79,1.6,-16,-4.7))
    # rails under both sides that hook under the leather, longer on the driver's side
    dr=lambda y:-float(np.interp(y,[0,187],[80,93.4])); pa=lambda y:float(np.interp(y,[0,187],[80,93.6]))
    A+=[rz([(dr(68)+1.2,68.3),(dr(68)-1.,68.3),(dr(185)-1.,185.),(dr(185)+1.2,185.)],0,-9.2,-2.2),rz([(pa(68)-1.2,68.3),(pa(68)+1.,68.3),(pa(176)+1.,176.),(pa(176)-1.2,176.)],0,-9.2,-2.2)] if 0 else []
    A+=[rz([(-81.,28.3),(-84.6,28.3),(-95.6,185.),(-88.,185.),(-82.,71.7),(-83.6,67.)],0,-9.2,-7.2),rz([(81.,28.3),(84.6,28.3),(92.1,134.8),(83.8,134.8),(82.,71.7),(83.6,67.)],0,-9.2,-7.2)]
    # three tongues at the rear with a cross rib each
    for x in(65.8,-.65,-65.8): A+=[box(x-5.4,x+5.4,-5.2,4.1,-7.8,-5.9),box(x-5.4,x+5.4,1.9,4.1,-7.8,-2.2),box(x-.8,x+.8,2.,21.8,-6.5,-2.2),box(x-4.9,x+4.9,12.3,13.8,-6.5,-2.2)]
    # button panel: pockets with a smaller window behind, grid of walls, lighter seat, two screw posts, tube beside the lighter
    A+=[pr(23.63,23.9,128.6,45,0,-4.4,-1.8),pc(*LI,16.1,-13.2,-2.)]
    A+=[PF*box(x-.87,x+.87,1.6,46.2,-8.7,-2.) for x in np.linspace(-40.05,87.31,6)]
    for c,d,w in((-87.1,26.2,-2.2),(90,24.2,-3.8)): A+=[pc(c,d,3.25,-19,w),PF*box(c-.6,c+.6,d-6.5,d+6.5,-19,w)]; C.append(pc(c,d,1.6,-20,-4.5))
    A.append(one(pc(-50.7,4.8,4,-24.2,-2.)-pc(-50.7,4.8,3.2,-30,-2.6)))        # tube for the lamp that lights the lighter's ring, open toward the ring
    q=np.array([-64.3,23.75])-np.array([-50.7,4.8]); q=q/np.linalg.norm(q); g=math.degrees(math.atan2(q[1],q[0])); C.append(PF*Pos(-50.7,4.8,0)*Rot(0,0,g)*box(1.,8.4,-1.7,1.7,-17.,-3.)); C.append(PF*Pos(-50.7,4.8,0)*Rot(0,0,g)*box(1.,8.4,-1.7,1.7,-25,-17.) if 0 else PF*Pos(-50.7,4.8,0)*Rot(0,0,g)*box(1.,5.,-.9,.9,-25,-16.5))
    C+=[pr(u,VB,22.8,42,1.6,-2.4,3) for u in U5]+[pr(u,VB,20.8,36.8,.8,-9.5,3) for u in U5]+[pc(*LI,13.6,-14.5,3)]
    ch=lambda w,l,r,cx,cy:[one(Solid.loft([rwire(rect(cx-w/2,cx+w/2,cy-l/2,cy+l/2),r,lambda a,b:tuple(PF.from_local_coords(Vector(a,b,-.6)))),rwire(rect(cx-w/2-.7,cx+w/2+.7,cy-l/2-.7,cy+l/2+.7),r+.7,lambda a,b:tuple(PF.from_local_coords(Vector(a,b,.1))))],True))]
    for u in U5: C+=ch(22.8,42,1.6,u,VB)
    C.append(box(-109,109,-1.65,-.55,-.65,2))
    Q=[q for a in A for q in solids(a)]
    for i in range(0,len(Q),12):
        n=one(S+Q[i:i+12])
        if n.volume<S.volume: say('group',i,'again one by one'); n=S
        if n is S:
            for q in Q[i:i+12]:
                m=one(n+q); n=m if m.volume>=n.volume-.5 else (say('left out',q.center()),n)[1]
        S=n
    say('adds',S.is_valid,round(S.volume/1e3,1)); S=one(S-C); say('cuts',S.is_valid,round(S.volume/1e3,1),len(S.faces())); return S
def hz_(x,y,r,z0,z1): return cyl((x,y,z0),(0,0,1),r,z1-z0)
RSC=[(19.5,23.3),(49.9,53.3),(60.6,97.6),(69.5,141.7),(33.5,185.6)]; RSC+=[(-x,y) for x,y in RSC]
def ring():      # chrome: crowned band, turned down inside the opening, ten countersunk holes
    b=one(tp(0,.02,3.5)-tp(10.9,-1,9)); b=soft(b,lambda e:e.center().Z>3.4,1.7,'ring crown'); k=one(tp(10.3,-6.5,1.5)-tp(12.3,-9,9)) ; b=one(b+k) if 0 else b
    s=one(tp(10.15,-7.,2.6)-tp(11.95,-9,9)); b=one(b+s)
    for x,y in RSC: b=one(b-[hz_(x,y,1.7,-9,9),Pos(x,y,2.3)*Cone(1.7,3.2,1.5,align=(Align.CENTER,Align.CENTER,Align.MIN)),hz_(x,y,3.2,3.79,9)])
    b=one(b); say('ring',b.is_valid,round(b.volume/1e3,2)); return b
if __name__=='__main__':
    O='work/w/c13/out/'
    for n,f in(('trim',trim),('shift_ring',ring)): s=f(); export_step(s,O+n+'_own.step'); c=s.moved(CAR); export_step(c,O+n+'.step'); export_stl(c,O+n+'.stl',.05,.12)
    say('saved')
