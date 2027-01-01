"""Grip, release button, leather boot and boot frame of the handbrake, draft 13. Brake on, as in the owner's photos.
Measured: cross-section of the grip and the cuff, the two seams with their stitching, outline of the boot on the console (two close-up photos with solved cameras, 3 to 5 mm), slot, clips and tongue seat of the frame (ruler photos, 1 mm).
Estimated: the steel tube inside the grip, the frame under the leather. Wrinkles of the leather are left out on purpose."""
import sys; sys.path.insert(0,'work/w/build')
from handbrake13 import *
import trimesh
import handbrake13 as H
W_=3.
_L=open('work/w/build/console13.py').read().split('\n')
_i=[k for k,l in enumerate(_L) if l.startswith(('FL=Path','ZW=FL','def above','def wellplan','def well(','SL=[(13.9','def slot('))]
_o=[]
for k in _i:
    _o.append(_L[k]); j=k+1
    while _L[k].startswith('def') and _L[j].startswith(' '): _o.append(_L[j]); j+=1
exec('\n'.join(_o))          # floor, well and slot exactly as in the console
# ---------------------------------------------------------------- grip
# Grip axes: z forward along the top face, y up, x toward the passenger; origin midway between the two seams, 1650 mm behind the front axle.
# Read from two close-up photos: the seams are 21 mm apart at the cuff and 29 mm at the front, the top face ends at 95 mm and slopes down to the end at 114 mm.
def l2c(v): return LP.x_dir*v.X+LP.y_dir*v.Y+LP.z_dir*v.Z
gd=Vector(112.2,-6.5,-10.).normalized(); gx=Vector(-gd.Z/math.hypot(gd.X,gd.Z),0,gd.X/math.hypot(gd.X,gd.Z))
GD,GX=l2c(gd),l2c(gx); GP=Plane(origin=car(132.5,20.5,-8.5),x_dir=tuple(GX),z_dir=tuple(GD))
if GP.y_dir.Z<0: GX=GX*-1; GP=Plane(origin=car(132.5,20.5,-8.5),x_dir=tuple(GX),z_dir=tuple(GD))
GL=GP.location; assert GP.y_dir.Z>0
LG=114.
def top(s):      # height of the top face: level, then an arc into the sloping nose
    if s<=92: return 0.
    k=min(1,(s-92)/(LG-92)); return -15.5*(1-math.sqrt(max(0,1-k**2.3)))
def sect(s,g=0.):
    k=max(0,min(1,s/92)); ws,wm=10.5+4.*k,13.9+1.1*k; t,b=top(s),-26.-4.*k; q=max(0,(s-96)/(LG-96)); b+=6.*q**2.5; n_=1-.16*q**2.2; ws*=n_; wm*=n_; H=t-b
    R=[(0,t+1.7),(.5*ws,t+1.3),(.84*ws,t+.55),(ws,t-.75),(ws+.62*(wm-ws),t-.15*H),(wm,t-.42*H),(wm-.3,t-.62*H),(wm-2.4,b+.19*H),(.62*wm,b+.045*H),(.3*wm,b+.006*H),(0,b)]
    i=-nose(s); R=[(x*(1-i/wm),(t+b)/2+(y-(t+b)/2)*(1-i/(H/2+1))) for x,y in R]
    if g:
        o=[]
        for i,(x,y) in enumerate(R):
            p,n=R[max(0,i-1)],R[min(len(R)-1,i+1)]; dx,dy=n[0]-p[0],n[1]-p[1]
            if i in(0,len(R)-1): dx,dy=(1,0) if i==0 else(-1,0)
            l=math.hypot(dx,dy); o.append((x-g*dy/l,y+g*dx/l))
        R=o
    return R+[(-x,y) for x,y in R[1:-1][::-1]]
def nose(s): r=4.2; k=max(0,s-(LG-r)); return -(r-math.sqrt(max(0,r*r-k*k)))*.92      # rounded front edge
def face(s,g=0.): return Pos(0,0,s)*Face(Wire([Spline(*[Vector(x,y,0) for x,y in sect(s,g)],periodic=True)]))
SS=[92,95.5,99,102,104.8,107.2,109.2,110.8,112,112.9,113.5,113.85,LG]
def solidlever():
    w=plan(Pw+Dw[::-1]); return LL*one(prism(UV,RV,-40,20)&w)
CT=math.radians(27.); CS=-8.5; BV=-10.5
def half(s,sg): return Plane(origin=(0,-14,s),z_dir=(0,math.sin(CT),math.cos(CT))).location*Pos(0,0,sg*60)*Box(200,200,120)      # the cuff leans: its lower side sits further forward
def grip():
    g=one(one(loft(Sketch()+[face(s) for s in(-22,35,92)]))+one(loft(Sketch()+[face(s) for s in SS]))); g=one(g&half(CS,1)); e=g.faces().sort_by(Axis.Z)[-1]; say('front',round(e.area))
    g=one(g-Pos(0,BV,70)*Cylinder(8.9,60,align=(Align.CENTER,Align.CENTER,Align.MIN))-Pos(0,BV,40)*Cylinder(5.5,60,align=(Align.CENTER,Align.CENTER,Align.MIN)))
    return one(GL*g-solidlever())
def button():
    b=Cylinder(8.6,34,align=(Align.CENTER,Align.CENTER,Align.MIN)); b=fil(b,b.faces().sort_by(Axis.Z)[-1].edges(),3.2,'button'); return one(GL*(Pos(0,BV,LG-28.5)*b))
def cuff():
    o=one(loft(Sketch()+[face(s,6.2) for s in(-30,0,30)])); o=one(one(o&half(CS-5.,1))&half(CS+5.,-1)); f=[x for x in o.edges() if x.length>60]; o=fil(o,f,4.6,'cuff')
    i=one(loft(Sketch()+[face(s,.05) for s in(-30,0,30)])); return one(one(GL*o-GL*i)-solidlever())
# ---------------------------------------------------------------- sleeve over the lever: rounded sections across the lever
SEC=[(128.,5.5,-7.9,34.5,31.5,10.5),(104.,-5.5,-6.4,39.,33.5,11.),(72.,-15.,-3.6,52.,31.5,9.5),(46.,-23.,-1.3,67.,31.,9.),(18.,-29.,.9,81.,31.,9.)]    # u, v of the middle, w of the middle, height, width, corner
def sleeve(g=0.):
    F=[]
    for k,(u,v,w,h,b,r) in enumerate(SEC):
        q=u+(0 if not g else (1. if k==0 else -1. if k==len(SEC)-1 else 0)); F.append(Plane(origin=(q,v,w),x_dir=(0,0,1),z_dir=(1,0,0)).location*RectangleRounded(b-2*g,h-2*g,r-g))
    return one(loft(Sketch()+F))
# ---------------------------------------------------------------- pan of the boot: one smooth surface over the slot
YC=[1477.,1480,1485.5,1495,1515,1545,1575,1605,1635,1665,1695,1725,1752,1775,1791,1802,1810.]
ZC=[1.6,5.5,8.,9.5,11.,12.5,14.5,20.,33.,46.,51.,48.,36.,25.,16.5,9.5,3.]
XL=[57,65,71.5,75.5,77.,79.,80.5,80.5,80.5,80.5,80.5,80.5,80.5,80,78,73,64]; XR=[33,24,18.5,15.8,14.6,14.1,14.,14.,14.,14.,14.,14.,13.6,14.,17,24,37]
def wr(y): return 1.6-.0+0
CR=lambda y:float(np.interp(y,[1476,1484,1590,1640],[.1,.85,.85,0]))      # the seam along the middle of the front part lies in a small valley
def panface(d=0.):
    from scipy.interpolate import PchipInterpolator as PI
    f=lambda A,q:PI(YC,A)(q); yd=np.linspace(YC[0],YC[-1],4000); zd=f(ZC,yd)+np.array([ZW(y) for y in yd]); L=np.r_[0,np.cumsum(np.hypot(np.diff(yd),np.diff(zd)))]; Yq=np.interp(np.linspace(0,L[-1],60),L,yd); zc,xl,xr=f(ZC,Yq),f(XL,Yq),f(XR,Yq); G=[]
    for y,h,a,b in zip(Yq,zc,xl,xr):
        m,k=(a+b)/2,(a-b)/2; row=[]; t_=min(1,max(0,(h-14)/30)); p=3.2-1.1*t_                # low parts are flat on top, the raised part is rounder
        for t in np.r_[np.linspace(-math.pi/2,-.2,11),-.13,-.065,0,.065,.13,np.linspace(.2,math.pi/2,11)]:
            s,c=math.sin(t),math.cos(t); x=m+k*np.sign(s)*abs(s)**(2/p if p>2 else 1); z=ZW(y)+2.1+(h-d)*abs(c)**(2/p)-CR(y)*math.exp(-(x-m)**2/6.); row.append(Vector(float(x),float(y),float(z)))
        G.append(row)
    return Face.make_surface_from_array_of_points(G,tol=.05,smoothing=None,min_deg=3,max_deg=5)
def pan():
    F=panface(); c=F.center(); n=F.normal_at(F.position_at(.5,.5)); A=[Solid.thicken(F,g) for g in(1.3,-1.3)]; say('both',[(round(q.volume),q.is_valid,round(q.bounding_box().max.Z,1)) for q in A]); ok=[q for q in A if q.is_valid and q.volume>F.area*1.1]; t=min(ok,key=lambda q:q.bounding_box().max.Z); say('pan',t.is_valid,round(t.volume/1e3,1)); return t
def rings(): pass
# ---------------------------------------------------------------- plastic frame that holds the boot in the slot
def frame():
    inwell=one(well(0))
    fl_=one((slot(8.5,380,540)&above(FL.off(-.05),-20,149))-above(FL.off(-1.8),-21,150)); fl_=one(fl_&inwell); fl_=one(fl_&bx(14.3,100,1492,1820,380,560))      # no lip on the passenger side: there the slot touches the wall
    fp=[(x-.8,y) for x,y in zip(XL,YC)]+[(x+.8,y) for x,y in zip(XR[::-1],YC[::-1])]; fl_=one(fl_&Solid.extrude(Face(Wire.make_polygon([Vector(x,min(max(y,1479.5),1804.5),380) for x,y in fp],close=True)),Vector(0,0,180)))      # the leather covers the lip
    sk=one((slot(-.7,380,540)&above(FL.off(8.5),-20,149))-above(FL.off(-1.),-21,150)); f=one(one(fl_+sk)-slot(-3.,370,550)); f=one(f-bx(58,70,1662,1693,400,430)); A=[]      # room for the driver side cable nuts
    for x,y,g in((14.6,1512.5,-1),(61.4,1513.5,1),(14.6,1556,-1),(62.5,1555.5,1)): z=ZW(y)-W_; A.append(Pos(x+g*.35,y,z-3.6)*Box(1.9,9,2.2))
    zr=ZW(1806); A.append(Pos(43.5,1804.,zr-5.8)*Box(14.6,10.5,1.9)); f=one(f+A); say('frame',f.is_valid,len(f.faces())); return f
# ---------------------------------------------------------------- stitching
def seams():
    from stitch import stitches
    R=[]; gm=trimesh.load('work/w/c13/out/handbrake_grip.stl'); bm=trimesh.load('work/w/c13/out/handbrake_boot.stl')
    def onto(m,P,g=.03): q,_,t=trimesh.proximity.closest_point(m,np.array([list(p) for p in P])); n=m.face_normals[t]; return [tuple(a) for a in q+n*g],[tuple(a) for a in n]
    G=lambda x,y,s:GL.position+GP.x_dir*x+GP.y_dir*y+GP.z_dir*s
    for sx in(-1,1):        # grip: the ridge where the top meets the side, a stitched row above and below it
        S=np.r_[np.linspace(-4,92,33),np.linspace(95,109,8)]
        for o in(-1,0,1):
            Q=[]
            for s in S: c=sect(s); p=[(c[1][0]*.45+c[2][0]*.55,c[1][1]*.45+c[2][1]*.55),c[3],(c[4][0]*.75+c[5][0]*.25,c[4][1]*.75+c[5][1]*.25)][o+1]; Q.append(G(sx*p[0],p[1],s))
            P,N=onto(gm,Q,.03 if o else -.15)
            if o: R+=stitches(P,N,0,5.2,3.6,.9,.7,.25)
            else: e=Edge.make_spline_approx([Vector(*p) for p in P],tol=.08,min_deg=3,max_deg=5); R.append(Solid.sweep(Face(Wire.make_circle(.55,Plane(origin=e@0,z_dir=e%0))),Wire([e])))
    U_=np.linspace(112,30,24); I=lambda k,u:float(np.interp(u,[q[0] for q in SEC][::-1],[q[k] for q in SEC][::-1]))
    for sx in(-1,1):        # sleeve: along the two upper corners
        for o in(-.38,.38):
            Q=[]
            for u in U_: rr=I(5,u); an=math.pi/4+o; Q.append(car(u,I(1,u)+I(3,u)/2-rr+rr*math.sin(an),I(2,u)+sx*(I(4,u)/2-rr+rr*math.cos(an))))
            P,N=onto(bm,Q); R+=stitches(P,N,0,5.2,3.6,.9,.7,.3)
    return R
if __name__=='__main__':
    w=sys.argv[1:] or ['grip','boot','frame','seams']
    if 'grip' in w: out('handbrake_grip',[grip()]); out('handbrake_button',[button()]); out('handbrake_boot_cuff',[cuff()])
    if 'boot' in w:
        so=LL*sleeve(); si=LL*sleeve(1.3); p=pan(); a=one(so-si); say('sleeve',a.is_valid); cf=GL*one(one(loft(Sketch()+[face(s_,6.3) for s_ in(-60,0,60)]))&half(CS-1.5,1)); P_=(a-cf-p).solids(); say('pieces',[round(q.volume) for q in P_]); a=max([q for q in P_ if q.volume>500],key=lambda q:(q.center()-LP.origin).dot(LP.x_dir)); p2=one(p-so); out('handbrake_boot',[a,p2])      # two panels of leather that are sewn together here
    if 'frame' in w: out('handbrake_boot_frame',[frame()])
    if 'seams' in w: out('handbrake_stitching',seams())
