"""Draft 4.1, what holds the cowl cover: eight push clips, their rubber grommets and the metal edge under the windshield,
the rails and end walls of the two air intakes. Clip places: scan of this car (six of eight), photo for the rest."""
from p3_zk import *
from p3_zk import cut,fuse,big
import numpy as np
S10='scan of this car for the places, photos of a public repair write-up for the shape; BMW lists the grommet at 9 mm'
K=np.load('/home/user/w/s2/clips42.npy').reshape(-1,4,3) if os.path.exists('/home/user/w/s2/clips42.npy') else np.zeros((8,4,3))
FD=-3.8                                            # floor of the pocket below the cover's surface
def kf(i):o,u,v,n=K[i];return VF(o,n,u)
def body(f):
    p=f.poly(rnd([(-8.2,-5.),(8.2,-5.),(8.2,5.),(-8.2,5.)],1.2),FD+.05,FD+1.75);b=f.cyl(0,0,FD-10.5,FD+.2,3.1);tip=rev(f.P(0,0,FD-10.5),-f.n,[(0,-.1),(3.1,-.1),(3.35,.9),(1.9,4.2),(0,4.2)])
    r=fuse(p,b,tip);h=[f.poly([(-1.65,-1.65),(1.65,-1.65),(1.65,1.65),(-1.65,1.65)],FD-9,FD+3),f.poly([(-.55,-5),(.55,-5),(.55,5),(-.55,5)],FD-16,FD-1.6),f.poly([(-5,-.55),(5,-.55),(5,.55),(-5,.55)],FD-16,FD-1.6)]
    h.append(f.poly([(-6.6,-5.2),(-3.4,-5.2),(-3.4,-4.),(-6.6,-4.)],FD+.9,FD+3));return big(cut(r,*h))
def pin(f):
    z0=FD+1.8;H=[(-8.2,-4.8),(-2.2,-4.8),(-2.2,-3.),(2.2,-3.),(2.2,-4.8),(8.2,-4.8),(8.2,4.8),(2.2,4.8),(2.2,3.),(-2.2,3.),(-2.2,4.8),(-8.2,4.8)]
    h=f.poly(rnd(H,.55),z0,z0+2.5);h=fil(h,.6,cq.selectors.DirectionMinMaxSelector(cq.Vector(*f.n),True));s=f.poly([(-1.45,-1.45),(1.45,-1.45),(1.45,1.45),(-1.45,1.45)],FD-8.6,z0+.2);t=rev(f.P(0,0,FD-8.6),-f.n,[(0,-.1),(1.6,-.1),(1.75,.5),(.8,2.6),(0,2.6)]);return big(fuse(h,s,t))
NM=('right-outer','right-2','right-3','right-inner','left-inner','left-3','left-2','left-outer');TT_=('right, at the corner','right, second','right, third','right of the middle','left of the middle','left, third','left, second','left, at the corner')
CK='#3b3e44'
for i in range(8):
    part(f'cowl-clip-{NM[i]}',f'Push clip of the cowl cover, {TT_[i]}: plate with split barrel (51718195811)',A7,CK,'plastic','detailed',S10,note='No sizes are published; taken from the pocket in the photo.')(lambda i=i:body(kf(i)))
    part(f'cowl-clip-pin-{NM[i]}',f'Push clip of the cowl cover, {TT_[i]}: T-shaped pin',A7,CK,'plastic','detailed',S10,note='No sizes are published; taken from the pocket in the photo.')(lambda i=i:pin(kf(i)))
FL=FD-2.4-.6                                       # top of the metal edge below the clips
def grom(f):return rev(f.P(0,0,FL),f.n,[(3.3,-2.6),(5.6,-2.6),(5.6,-1.5),(4.4,-1.5),(4.4,0.02),(5.7,.02),(5.4,.5),(3.6,.55),(3.3,.3)])
@part('cowl-clip-grommets','Eight rubber grommets in the metal edge under the cowl cover (51718186501)',A7,'#2f3136','rubber','detailed',S10,note='Eight pieces in one file.')
def _():return compound([grom(kf(i)) for i in range(8)])
@part('cowl-flange','Metal edge under the windshield that the push clips press into',A7,'#8f959b','painted sheet steel','detailed',S10,note='The strip that shows with the cover off; its joint with the body is hidden.')
def _():
    from scipy.interpolate import PchipInterpolator as PI
    P=K[:,0]+K[:,3]*FL;N_=K[:,3];X_=P[:,0];xs=np.linspace(-630,630,64);ex=np.clip(xs,X_[0]-60,X_[-1]+60);f=lambda c:PI(X_,c,extrapolate=True)(ex);Y_,Z_=f(P[:,1]),f(P[:,2])
    sl=lambda c:np.clip(PI(X_,c)(np.clip(xs,X_[0],X_[-1])),-9,9);gy=-N_[:,1]/N_[:,2];g=sl(gy);w=[];t=1.2
    for x,y,z,s in zip(xs,Y_,Z_,g):
        q=lambda d,h:(y+d,z+d*s+h);p=[q(-12.4,-5.5),q(-11.8,-2.),q(-10.6,-.4),q(-8.8,0),q(9.4,0),q(9.4,-t),q(-8.6,-t),q(-9.8,-t-.35),q(-10.6,-2.7),q(-11.2,-5.7)];w.append(cq.Wire.makePolygon([V(float(x),float(a),float(b)) for a,b in p],close=True))
    r=cq.Workplane(obj=cq.Solid.makeLoft(w,True));return big(cut(r,*[kf(i).cyl(0,0,FL-8,FL+4,4.45) for i in range(8)]))
# ---- rims and end walls of the air intakes
from scipy.interpolate import RegularGridInterpolator as RGI_
_g=np.load('/home/user/w/s2/coverz42.npz');_cz=RGI_((_g['y'],_g['x']),_g['z'],bounds_error=False,fill_value=None);czf=lambda x,y:float(_cz((y,x)))
S11='photo of a like car for shape and place, scan of this car for the height'
def rail(P,sec):
    """bar along points on the cover; sec(i) gives (across, up) points"""
    P=np.array(P,float);T=np.gradient(P,axis=0);w=[]
    for i,(p,t) in enumerate(zip(P,T)):
        t=t/np.hypot(*t[:2]);n=np.array((-t[1],t[0]));z=czf(*p[:2]);w.append(cq.Wire.makePolygon([V(float(p[0]+n[0]*a),float(p[1]+n[1]*a),z+b) for a,b in sec(i)],close=True))
    return cq.Workplane(obj=cq.Solid.makeLoft(w,True))
def intake(s,xi):
    """rim behind the opening and the wall at its inner end; s=-1 car's right"""
    R=[(557,701.6),(550,702.5),(538,703),(520,701),(500,695.8),(480,690.6),(460,682.4),(440,673.4),(420,664.4),(400,655.6)]+([(377,646.4),(360,641.5)] if s<0 else [])
    if s>0:R=R[:-1]+[(407,658.6),(396,654.6)]
    m=len(R)-1;h=lambda i:min(5.2,1.2+2.*min(i,m-i+4))
    rl=rail([(s*a,b) for a,b in R],lambda i:[(-1.9,-.8),(1.9,-.8),(1.5,h(i)-.5),(.9,h(i)),(-.9,h(i)),(-1.5,h(i)-.5)])
    x0,x1=xi;y1=646.5 if s<0 else 664.;y0=606. if s<0 else 640.
    Y=np.linspace(y0,y1,9);w=[];xm=s*(x0+x1)/2;hw=(x1-x0)/2
    for y in Y:
        zl,zr=czf(xm-hw,y),czf(xm+hw,y);zt=max(zl,zr)+min(7.5,1.4+.5*(y-y0));w.append(cq.Wire.makePolygon([V(xm-hw,float(y),zl-.8),V(xm+hw,float(y),zr-.8),V(xm+hw-.8,float(y),zt-2),V(xm+hw-2.6,float(y),zt),V(xm-hw+2.6,float(y),zt),V(xm-hw+.8,float(y),zt-2)],close=True))
    return big(fuse(rl,cq.Workplane(obj=cq.Solid.makeLoft(w,True))))
LUG=[(-560.5,699.5),(-419,654.6)]
def lugs():
    o=[]
    for x,y in LUG:
        n=unit((-(czf(x+6,y)-czf(x-6,y))/12,-(czf(x,y+6)-czf(x,y-6))/12,1));p=np.array((x,y,czf(x,y)));o.append((p,n))
    return o
@part('cowl-intake-rim-right','Rim and end wall of the right air intake in the cowl cover',A7,CK,'plastic','detailed',S11,note='On the car this is one piece with the mesh, held by two screws.')
def _():
    w=intake(-1,(345,362));L=[rev(p,n,[(2.1,-.6),(8.6,-.6),(8.6,1.4),(7.9,2),(5.2,2),(5.2,1.3),(2.1,1.3)]) for p,n in lugs()]
    for l in L:w=fuse(w,l)
    return big(w)
@part('cowl-intake-rim-left','Rim and end wall of the left air intake in the cowl cover',A7,CK,'plastic','approximate',S11,note='Partly hidden in the photo; drawn like the right one.')
def _():return intake(1,(386,403))
@part('cowl-intake-screws','Two screws of the right air intake',A7,'#2d2f33','steel','detailed',S11,note='Two pieces in one file.')
def _():
    o=[]
    for p,n in lugs():
        s=rev(p,n,[(0,-7),(.6,-7),(1.7,-5.6),(1.7,1.3),(4.,1.35),(4.2,2.),(3.4,3.4),(1.8,4.0),(0,4.1)]);f=VF(p,n,(1,0,0));o.append(cut(s,f.poly([(-2.2,-.5),(2.2,-.5),(2.2,.5),(-2.2,.5)],2.4,6),f.poly([(-.5,-2.2),(.5,-2.2),(.5,2.2),(-.5,2.2)],2.4,6)))
    return compound(o)
