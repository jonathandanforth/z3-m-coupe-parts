"""Steering column stalks, draft 13.1. Places, directions and sizes were solved together from five photos with matched cameras: IMG_1007 (this car), three photos of a black 1999 M Coupe and one of
a third M Coupe. Errors left in the pictures: 2 pixels or less, 1 to 2 mm. Wiper and turn signal stalk end in the same block, 27.9 x 22 mm and 63 mm long, on either side of the column; the cruise control
block is 28 x 17.6 mm and 49 mm long, its arm enters near the top. All three ends stand equally far back (224 to 226 mm along the column) and lean toward the wheel."""
import sys,math,numpy as np; sys.path[:0]=['work/w/build','work/w/e1']
from build123d import *
src=open('work/w/build/controls.py').read(); a=src.index('# column: from the dash'); src=src[:src.index('# ignition lock: right')]; exec(src[:src.index('for n,t,p,d in STK:')])
SW=Pos(1.6,18.9,6.4)
V=lambda p:Vector(*map(float,p))
def sec(x,w,d,rf,rb,yc=0.,dr=.066):
    """Cross section of a block at x: flat front at z 0, sides opening 3.8 degrees to the back, round back corners."""
    h=w/2; b=h+d*dr*.66; P=[(-h,0),(h,0),(b,-d*.66),(h*.98,-d),(-h*.98,-d),(-b,-d*.66)]
    f=make_face(Polyline(*P,close=True)); v=f.vertices().sort_by(Axis.Y); f=fillet(v[:2],rb); f=fillet(f.vertices().sort_by(Axis.Y)[-2:],rf); return Plane(origin=(x,yc,0),x_dir=(0,1,0),z_dir=(1,0,0))*f
#      x, width, depth, front and back corner radius, offset
SW_=[(-62.5,7.5,8.,1.,3.),(-58,12.8,11.5,1.,4.),(-52,17.4,14.3,1.2,5.),(-44,21.2,17.,1.3,5.8),(-34,24.2,19.4,1.4,6.4),(-17,26.,21.,1.5,6.8),(0,27.9,22.,1.5,6.8)]
SC_=[(-49,10.,7.,1.,2.,7.),(-43,20.6,11.,1.,2.5,2.4),(-36,24.8,14.6,1.,2.6,.9),(-28,27.2,17.2,1.,2.6,0.),(-12,27.7,17.6,1.,2.6,0.),(0,28.,17.6,1.,2.6,0.)]
def block(S,zp,xj,rc=1.3,back=False):
    """x 0 is the end face, the arm side at the first section; printed face at z 0. zp: depth of the parting line, xj: joint lines round the block, or only round its back part."""
    mk=lambda g:one(loft(Sketch()+[sec(q[0]-(0 if g==0 else .01),q[1]-2*g,q[2]-2*g,max(.5,q[3]-g),max(1.5,q[4]-g),q[5] if len(q)>5 else 0.).moved(Location((0,0,-g))) for q in S]))
    h=mk(0); k=mk(.5); h=fil(h,h.faces().sort_by(Axis.X)[-1].edges(),rc); h=fil(h,h.faces().sort_by(Axis.X)[0].edges(),1.8)
    h=one(h-(Pos(-30,0,zp)*Box(90,80,.6)-Pos(-.5,0,0)*k))
    for x in xj: h=one(h-((Pos(x,0,0)*Box(.5,80,80)-k)&(Pos(0,0,zp-50)*Box(300,200,100) if back else Pos(0,0,zp/2)*Box(300,200,-zp))))
    return h
TR=lambda p:Plane(origin=V(p['o']),x_dir=V(p['R'][:,0]),z_dir=V(p['R'][:,2])).location
K=Plane(origin=tuple(c0),x_dir=(-1,0,0),z_dir=tuple((c1-c0).normalized())).location      # column frame: x to the driver's right, y up, z to the wheel
kp=lambda *v:np.array(tuple((K*Pos(*v)).position))
def fr(o,d,z): return K*Plane(origin=V(o),x_dir=V(d),z_dir=V(z)).location
LW=fr((171.7,7.5,223.9),(.918,.098,.384),(-.388,.026,.921)); LT=fr((-154.5,-28.6,224.7),(-.911,.053,.408),(.411,.043,.911)); LC=fr((141.6,-83.5,225.7),(.790,-.185,.584),(-.593,.009,.805))
ax=np.array(tuple((K*Pos(1,0,0)).position))-np.array(tuple(K.position)); Zc=np.array(tuple((K*Pos(0,0,1)).position))-np.array(tuple(K.position)); Yc=np.array(tuple((K*Pos(0,1,0)).position))-np.array(tuple(K.position))
def bent(L,A,B,C,r=3.1,R=9.):
    """Round arm: straight out of its plate, one bend, then into the block at C (block frame)."""
    C=np.array(tuple((L*Pos(*C)).position)); w=FilletPolyline(V(kp(*A)),V(kp(*B)),V(C),radius=R); w=w.wire() if hasattr(w,'wire') else w; return one(sweep(Plane(origin=w@0,z_dir=w%0)*Circle(r),path=w))
def wiper(): return one(LW*block(SW_,-16.3,(-24.7,))+bent(LW,(52,-18.2,171.6),(91.5,-17.2,171.),(-54,-2.3,-3.8))),LW
def turn(): return one(LT*block(SW_,-16.3,(-24.7,))+bent(LT,(-50,-11.5,171.),(-75.,-13.,170.5),(-54,-2.3,-3.8))),LT
def cruise(): return one(LC*block(SC_,-13.,(-11.,-16.5),.9,True)+bent(LC,(57,-56,166.),(83.5,-64.4,168.),(-40,7.,-6.),3.)),LC
# the windows of column covers draft 5.5: middle of the opening on the outer face, slopes dx/dy and dx/dz of the wall there, plate height
WIN=[(82.8,-17.,170.5,-.114,-.125,34.),(-65.2,-13.5,171.,.062,.091,38.),(84.9,-60.2,169.7,.087,-.142,35.)]
def plates(arms):
    """Three grey plates that the stalks carry 3.4 mm behind the outer face of the covers, each larger than its window (18.5 wide), with a hole for its arm."""
    o=[]
    for (x,y,z,sy,sz,h),s in zip(WIN,arms):
        g=1 if x>0 else -1; n=Vector(1,-sy,-sz).normalized()*g; P=K*Plane(origin=Vector(x,y,z)-n*3.4,x_dir=Vector(sz,0,1),z_dir=n).location; o.append(one(P*extrude(RectangleRounded(22.5,h,3.),-1.6)-s))
    return o
def tx(s,x,y,size): return [z for z in (Pos(x,y,-.15)*extrude(Text(s,font_size=size,font_path=FB,align=(Align.CENTER,Align.CENTER)),.27)).solids()]
def arrow(x,y,a,k=1.):
    o=[(5,0),(1,4),(1,1.9),(-3.4,1.9),(-3.4,-1.9),(1,-1.9),(1,-4)]; f=make_face(Polyline(*[(u*k,v*k) for u,v in o],close=True)); g=make_face(Polyline(*[(u*k*.68+.05*k,v*k*.62) for u,v in o],close=True)); return [z for z in (Pos(x,y,-.15)*Rot(0,0,a)*extrude(f-g,.27)).solids()]
def fan(x,y,k=1.,spray=False):
    """Windscreen outline with a wiper: arc band, two short sides, one rod."""
    import math
    P=lambda r,a:(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)))
    o=[P(5.2,w) for w in range(40,141,10)]+[P(2.2,w) for w in range(140,39,-20)]; i=[P(4.65,w) for w in range(46,135,11)]+[P(2.75,w) for w in range(130,49,-20)]
    f=make_face(Polyline(*[(u*k,(v-3.6)*k) for u,v in o],close=True))-make_face(Polyline(*[(u*k,(v-3.6)*k) for u,v in i],close=True)); g=[f]
    if spray: g+=[Pos(u*k,v*k)*Circle(.32*k) for u,v in((-1.1,2.5),(0,2.9),(1.1,2.5))]
    else: g+=[make_face(Polyline(*[(u*k,v*k) for u,v in((-.1,-3.),(.35,-2.85),(-1.45,1.75),(-1.9,1.6))],close=True))]
    return [z for h in g for z in (Pos(x,y,-.15)*extrude(h,.27)).solids()]
def marks(Lw,Lc):
    """Cruise control: places from a photo taken on the driver's seat, 1 mm. Wiper: the windscreen sign from a photo taken on the driver's seat (place and size within 1 mm); the other four marks stand where IMG_1007 shows light spots, their wording can't be read there and is assumed."""
    W=tx('II',-19.5,3.,3.2)+tx('I',-19.5,-1.,3.2)+tx('INT',-19.5,-5.1,2.8)+fan(-7.7,2.2,1.13)+fan(-8.3,-6.6,.6,True)
    C=tx('OFF',-22.6,6.6,2.9)+tx('RESUME',-18.7,.1,2.9)+tx('OFF',-23.2,-5.6,2.9)+arrow(-32.5,6.1,50,.42)+arrow(-34.2,-4.6,0,.5)
    return [Lw*z for z in W]+[Lc*z for z in C]
def ALL():
    """name -> solid (car coordinates) of the three stalks, and the list of marks."""
    w,Lw=wiper(); c,Lc=cruise(); t_,LT=turn()          # seen from the seat the left block is upside down, its lettering is not
    o={'wiper_stalk':w,'cruise_control_stalk':c,'turn_signal_stalk':t_,'stalk_window_plates':Compound(children=plates([w,t_,c]))}
    mk=marks(Lw,Lc); T=[LT*(Rot(0,0,180)*z) for z in arrow(20.5,0,180,.85)+arrow(10.5,0,0,.85)+tx('R',15.5,7.,4.4)+tx('L',15.5,-7.,4.4)]
    return o,T+mk
if __name__=='__main__':
    from surfmesh import fmesh
    o,mk=ALL()
    for n,s in o.items():
        export_step(s,f'work/w/c13/st_{n}.step'); m=fmesh(s,.03,.15); m.export(f'work/w/c13/st_{n}.stl'); b=s.bounding_box(); print(n,all(z.is_valid for z in s.solids()),m.is_watertight,round(sum(z.volume for z in s.solids())/1e3,2),[round(v,1) for v in(*b.min,*b.max)])
    c=Compound(children=mk); export_step(c,'work/w/c13/st_stalk_markings.step'); fmesh(c,.03,.2).export('work/w/c13/st_stalk_markings.stl'); print('marks',len(mk),all(z.is_valid for z in mk))
