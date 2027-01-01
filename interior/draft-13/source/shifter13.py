"""Shift lever, rubber dust boot, foam pad, leather boot with stitching, draft 13 (final car coordinates).
Lever and dust boot: clean bodies from the scan of 27 December with the boot off (shifter.py), checked against the scan of 31 December with the console out: 2 to 3 mm.
Leather boot: outline from the chrome ring, height profile from the first console scan of 27 December (boot on, about 4 mm); it hangs slack in a trough round the lever. Wrinkles are left out.
Foam pad: known from the owner's words only; size estimated from the space it fills."""
import sys; sys.path.insert(0,'work/w/build')
from ccad import *
import numpy as np,math,trimesh
from surfmesh import fmesh
from stitch import stitches
OUT='work/w/c13/out/'; DG=(0,26,-4)
def out(n,P):
    c=P[0] if len(P)==1 else Compound(P); export_step(c,OUT+n+'.step'); m=fmesh(c,.04,.2); m.export(OUT+n+'.stl'); say(n,all(p.is_valid for p in P),len(P),'solids',round(sum(p.volume for p in P)/1e3,2),'cm3 wt',m.is_watertight)
B0=Vector(0,1322.,519.5); AX=Vector(7,10,66).normalized()                      # lower edge of the knob's collar, and the lever's direction
N=Vector(0,.1155,.9933).normalized(); RT=642.957                                 # plane of the trim's deck; top of the ring along N
LF=lambda z:B0+AX*((z-B0.Z)/AX.Z)
def ringpath(h=6.):
    m=trimesh.load(OUT+'shift_ring.stl'); n=np.array([*N]); s=m.section(plane_normal=n,plane_origin=n*(RT-11+h)); c=min([q for q in s.discrete if np.ptp(q[:,0])>100],key=lambda q:np.ptp(q[:,0])); c=np.array(c); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; u=np.linspace(0,L[-1],900)[:-1]; return np.c_[[np.interp(u,L,c[:,i]) for i in range(3)]].T
def boot():
    R=ringpath(); cen=LF(478.); M=48; PH=np.linspace(0,2*np.pi,M,endpoint=False); xy=R[:,:2]-np.array([cen.X,cen.Y]); an=np.arctan2(xy[:,1],xy[:,0]); rr=np.hypot(*xy.T); o=np.argsort(an); an,rr=an[o],rr[o]; g=np.radians(np.arange(0,360,1.5)); rr=np.interp(g,np.r_[an-2*np.pi,an,an+2*np.pi],np.r_[rr,rr,rr]); rr=np.minimum(rr,sum(np.roll(rr,k) for k in(-2,-1,0,1,2))/5+.15); an=g
    rf=lambda p:float(np.interp(p,np.r_[an-2*np.pi,an,an+2*np.pi],np.r_[rr,rr,rr])); dk=lambda x,y,t:(RT-t-N.Y*y)/N.Z     # height of a point t below the ring's top
    # (share of the way from sleeve to ring, depth below the ring's top)
    T=[(0,None,15.2,518.5),(0,None,16.3,509.),(0,None,18.6,498.),(0,None,21.6,487.),(0,None,24.6,477.),(.03,24.,0,0),(.11,28.3,0,0),(.22,28.6,0,0),(.34,22.8,0,0),(.47,15.6,0,0),(.60,9.8,0,0),(.72,6.,0,0),(1,4.3,5.6,0),(1,5.3,2.5,0),(1,7.6,.7,0),(1,11.6,0.,0)]
    from scipy.interpolate import PchipInterpolator as PI
    def pt(p,f,t,r,z):
        c,s=math.cos(p),math.sin(p)
        if t is None: q=LF(z); ex,ey=q.X-cen.X,q.Y-cen.Y; h=ex*c+ey*s; k=h+math.sqrt(max(0,h*h-ex*ex-ey*ey+r*r)); return Vector(cen.X+k*c,cen.Y+k*s,z)
        R1=rf(p)-.7; q=26.+(R1-26.)*f if f<1 else R1-r; x,y=cen.X+q*c,cen.Y+q*s; return Vector(x,y,dk(x,y,t))
    S=[]
    for a,b,n in((-134.5,-37.,10),(-37.,225.5,25)):      # front panel and the large panel round the sides and the back, sewn together at the two front corners
        W_=[]
        for p in np.radians(np.linspace(a,b,n)):
            K=np.array([[*pt(p,*q)] for q in T]); u=np.array([math.cos(p),math.sin(p),0]); r=(K-np.array([*cen]))@u; z=K[:,2]; L=np.r_[0,np.cumsum(np.hypot(np.diff(r),np.diff(z)))]; U=np.linspace(0,L[-1],18); r,z=PI(L,r)(U),PI(L,z)(U); dr,dz=np.gradient(r,U),np.gradient(z,U); l=np.hypot(dr,dz); ri,zi=r+1.2*dz/l,z-1.2*dr/l
            lx=ly=np.zeros(len(U)); V=lambda r,z:[Vector(float(cen.X+q*u[0]+i),float(cen.Y+q*u[1]+j),float(h)) for q,h,i,j in zip(r,z,lx,ly)]
            A,B=V(r,z),V(ri,zi)[::-1]; W_.append(Wire([Edge.make_spline(A),Edge.make_line(A[-1],B[0]),Edge.make_spline(B),Edge.make_line(B[-1],A[0])]))
        q=Solid.make_loft(W_,False); q=q if q.volume>0 else Solid(q.wrapped.Reversed()); say('panel',q.is_valid,round(q.volume),q.bounding_box().max); S.append(q)
    return S
def seams(sh):
    m=trimesh.load(OUT+'shifter_boot.stl'); R=[]
    cen=LF(478.); up=np.array([0,0,1.])
    for an in(-37.,-134.5):      # the two front corners, two rows each, along the joint of the panels
        u=np.array([math.cos(math.radians(an)),math.sin(math.radians(an)),0]); w=np.array([-u[1],u[0],0])
        for o in(-2.6,2.6):
            O=np.array([np.array([cen.X,cen.Y,0])+u*k+w*o for k in np.linspace(27.,63.,26)])+up*515; L,i,t=m.ray.intersects_location(O,np.tile(-up,(26,1)),multiple_hits=False); k=np.argsort(i); q,n=L[k],m.face_normals[t[k]]; R+=stitches([tuple(a) for a in q+n*.03],[tuple(a) for a in n],0,4.6,3.2,.8,.6,.25)
    return R
def foam():      # fills the space between the rubber boot and the leather, hole for the lever
    c=Pos(3,1322,0)*one(extrude(RectangleRounded(104,118,30),18)); c=Pos(0,0,441)*c; l=Plane(origin=LF(430.),z_dir=tuple(AX)).location*Cylinder(29,120); return one(c-l)
if __name__=='__main__':
    w=sys.argv[1:] or ['lever','boot','foam','seams']
    if 'lever' in w:
        import shifter as S
        out('shift_lever',[one((Pos(*DG)*(S.LP*S.lever)))]); out('shift_dust_boot',[one(Pos(*DG)*S.boot)])
    if 'boot' in w: out('shifter_boot',boot())
    if 'foam' in w: out('shifter_foam',[foam()])
    if 'seams' in w: out('shifter_boot_stitching',seams(None))
