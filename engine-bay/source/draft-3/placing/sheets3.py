"""rebuild the pressed sheets on the new scan: heights from it (both halves averaged), outlines and details carried over through the landmark warp"""
import os,sys,numpy as np
sys.path.insert(0,'/home/user/w/s2');os.chdir('/home/user/w/cad');sys.path.insert(0,'/home/user/w/cad')
import parts_v2c as M,hlp,trimesh,cadquery as cq
from hlp import *
from lm import raw2new,raw2base
from matplotlib.path import Path
OUT='/home/user/w/cad3/out/'
tm=np.load('/home/user/w/s2/topmap.npz');TU,TV,TZ=tm['U'],tm['V'],tm['z']
oldA=M.AP();                                   # as in draft 2.1
oldP=M.PN();M._c.clear();S0old=Surf(np.load('slam2.npy'))
def zold(p):
    a=oldA.z(np.clip(p[:,0],350,718),np.clip(p[:,1],-425,115));b=oldP.z(np.clip(np.abs(p[:,0]),0,704),np.clip(p[:,1],-630,-270));return np.where((p[:,1]<-330)|(p[:,0]<400)&(p[:,1]<-300),b,a)
def Q(p,sym=False):
    """raw plan position -> plan position in the car now"""
    p=np.asarray(p,float).reshape(-1,2);s=np.sign(p[:,0]) if sym else np.ones(len(p));q=np.c_[p[:,0]*s,p[:,1]];r=raw2new(np.c_[q,zold(q)])
    if sym:
        x0=raw2new(np.c_[np.zeros(len(q)),q[:,1],zold(q)])[:,0];r[:,0]-=x0*np.clip(1-q[:,0]/200,0,1);r[:,0]*=s
    return r
def samp(x,y,r=2):
    """median height of the scan around new plan positions"""
    i=np.round(y-TV[0]).astype(int);j=np.round(x-TU[0]).astype(int);o=[]
    for a in range(-r,r+1):
        for b in range(-r,r+1):
            ii,jj=i+a,j+b;ok=(ii>=0)&(ii<len(TV))&(jj>=0)&(jj<len(TU));z=np.full(len(x),np.nan);z[ok]=TZ[ii[ok],jj[ok]];o.append(z)
    return np.nanmedian(np.array(o),0)
inside=lambda poly,x,y:Path(poly).contains_points(np.c_[x,y])
disc=lambda L,x,y:np.any([np.hypot(x-a,y-b)<r for a,b,r in L],0)
ML=([[(635,-45),(605,-95),(560,-108),(560,-125),(580,-150),(592,-230),(585,-300),(650,-300),(660,-200),(668,-50),(680,60),(682,160),(622,160),(630,60)],[(300,-92),(399,-92),(399,-36),(440,-20),(402,20),(398,70),(425,115),(440,160),(300,160)],[(440,128),(540,128),(540,190),(440,190)],[(300,-400),(362,-400),(362,-40),(300,-40)],[(380,-275),(420,-300),(600,-262),(600,-330),(380,-420)]],
    [(489,56,46),(436,85,17),(538,87,17),(489,-1,17),(382,-168,22),(665,-191,17),(665,-243,13),(577,-207,16),(506,-133,20),(448,-263,9)])
MR=([[(720,200),(712,60),(682,-55),(650,-75),(590,-180),(530,-212),(415,-215),(400,-120),(480,-138),(560,-125),(632,-30),(652,60),(655,200)],[(660,-140),(590,-135),(572,-300),(555,-320),(655,-320)],[(300,-50),(412,-50),(412,-420),(300,-420)],[(300,-60),(405,-60),(385,20),(400,90),(440,125),(440,200),(300,200)],[(440,118),(520,110),(560,140),(700,140),(700,200),(440,200)],[(380,-295),(600,-280),(600,-330),(380,-400)]],
    [(489,56,46),(436,85,17),(538,87,17),(489,-1,20),(585,-85,24),(560,-115,28),(672,-247,16),(667,-318,14),(675,-205,18),(507,-133,18)])
def both(x,y,ml,mr):
    l=samp(x,y);r=samp(-x,y)
    for poly in ml[0]:l[inside(poly,x,y)]=np.nan
    for poly in mr[0]:r[inside(poly,x,y)]=np.nan
    l[disc(ml[1],x,y)]=np.nan;r[disc(mr[1],x,y)]=np.nan
    d=abs(l-r);m=np.where(np.isfinite(l)&np.isfinite(r),np.where(d<28,(l+r)/2,np.nan),np.where(np.isfinite(l),l,r));return m
def lay(x0,x1,y0,y1,step,ml,mr,extra,sg,sym=False):
    from scipy.interpolate import RBFInterpolator as RI
    from scipy.ndimage import gaussian_filter as G
    xs=np.arange(x0,x1+step/2,step);ys=np.arange(y0,y1+step/2,step);X,Y=np.meshgrid(xs,ys);p=np.c_[X.ravel(),Y.ravel()];q=Q(p,sym);z=both(q[:,0],q[:,1],ml,mr);k=np.isfinite(z)
    # single wild cells out
    a=p[k];b=z[k]
    if len(extra):e=np.array(extra,float);a=np.r_[a,e[:,:2]];b=np.r_[b,e[:,2]]
    f=RI(a,b,neighbors=36,smoothing=2.,kernel='linear')(p);r=abs(np.where(k,z,f)-f);k&=r<5
    f=RI(np.r_[p[k],a[len(a)-len(extra):]],np.r_[z[k],b[len(b)-len(extra):]],neighbors=36,smoothing=2.,kernel='linear')(p).reshape(X.shape)
    return np.stack([X,Y,G(f,sg/step,mode='nearest')],-1)
cA='/home/user/w/s2/cache/apron3.npy';cP='/home/user/w/s2/cache/panel3.npy'
if '-r' in sys.argv or not os.path.exists(cA):
    ex=[(x,y,471) for x in range(330,350,6) for y in range(-420,120,10)]+[(x,y,473) for x in(362,374) for y in range(-90,120,10)]
    np.save(cA,lay(330,730,-430,125,4,ML,MR,ex,4))
    PM=([[(290,-470),(345,-470),(345,-420),(290,-420)],[(350,-420),(430,-420),(430,-375),(350,-375)]],[(135,-492,17),(261,-496,14),(158,-449,8),(406,-497,16),(588,-390,20),(599,-336,42),(497,-408,24),(669,-310,12),(270,-453,28)])
    np.save(cP,lay(-24,708,-634,-262,4,PM,PM,[],3,True))
newA=np.load(cA);newP=np.load(cP)
# the photo rays keep using the surfaces they were traced on
h0=M.hits;hh=lambda S,k,q,z0=700:h0(oldP if len(S.P[0])>300 and S.P[0,0,0]<100 else S0old if S.P[0,0,0]<100 else oldA,k,q,z0);M.hits=hh
np_load=np.load
def ld(f,*a,**k):return newP if f=='slam2.npy' else newA if f=='apron2.npy' else np_load(f,*a,**k)
M.np=type('N',(),{'__getattr__':lambda s,k:ld if k=='load' else getattr(np,k)})()
_ev=M.even;M.even=lambda S,step,x0,x1,y0,y1,sg:_ev(S,step,x0,x1,y0,y1,SG)
SG=4.5
sm=M.sheetmesh;M.sheetmesh=lambda *a,**k:wm(sm(*a,**k))
SYM=[False]
def wm(m):m.vertices=np.c_[Q(m.vertices[:,:2],SYM[0]),m.vertices[:,2]];return m
import OCP.GeomAPI as GA
def psheet(P,outer,holes,t):
    src=open('/home/user/w/cad/hlp.py').read();return None
def patchwarp(P,outer,holes,t):
    from OCP.TColStd import TColStd_HArray2OfReal
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeWire
    from OCP.GCE2d import GCE2d_MakeSegment
    from OCP.gp import gp_Pnt2d,gp_Vec,gp_Pnt
    from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
    from OCP.ShapeFix import ShapeFix_Face
    xs,ys=P[0,:,0],P[:,0,1];A=TColStd_HArray2OfReal(1,len(xs),1,len(ys))
    for i in range(len(xs)):
        for j in range(len(ys)):A.SetValue(i+1,j+1,float(P[j,i,2]))
    g=hlp.GeomAPI_PointsToBSplineSurface();g.Interpolate(A,float(xs[0]),float(xs[1]-xs[0]),float(ys[0]),float(ys[1]-ys[0]));S=g.Surface();u0,u1,v0,v1=S.Bounds()
    a=S.Value(u0,v0);b=S.Value(u1,v1);sx=(u1-u0)/(b.X()-a.X());sy=(v1-v0)/(b.Y()-a.Y());m=lambda x,y,ax=a.X(),ay=a.Y():gp_Pnt2d(u0+(x-ax)*sx,v0+(y-ay)*sy)
    nu,nv=S.NbUPoles(),S.NbVPoles();pl=np.array([[(lambda p:(p.X(),p.Y(),p.Z()))(S.Pole(i+1,j+1)) for j in range(nv)] for i in range(nu)]);q=Q(pl.reshape(-1,3)[:,:2],SYM[0]).reshape(nu,nv,2)
    for i in range(nu):
        for j in range(nv):S.SetPole(i+1,j+1,gp_Pnt(float(q[i,j,0]),float(q[i,j,1]),float(pl[i,j,2])))
    def wire(p):
        w=BRepBuilderAPI_MakeWire();p=list(p);ar=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))
        if ar<0:p=p[::-1]
        for c,d in zip(p,p[1:]+p[:1]):w.Add(BRepBuilderAPI_MakeEdge(GCE2d_MakeSegment(m(*c),m(*d)).Value(),S).Edge())
        return w.Wire()
    f=hlp.BRepBuilderAPI_MakeFace(S,wire(outer),True)
    for h in holes:f.Add(hlp.TopoDS.Wire_s(wire(h).Reversed()))
    fx=ShapeFix_Face(f.Face());fx.Perform();F=fx.Face();hlp.BRepLib.BuildCurves3d_s(F);return cq.Workplane(obj=cq.Shape.cast(BRepPrimAPI_MakePrism(F,gp_Vec(0,0,-t)).Shape()))
M.patchsheet=patchwarp
def save(n,w,mesh=None):
    s=w.val();cq.exporters.export(w,OUT+n+'.step');m=mesh
    if m is None:cq.exporters.export(w,OUT+n+'.stl',tolerance=.05,angularTolerance=.2);m=trimesh.load(OUT+n+'.stl')
    else:m.export(OUT+n+'.stl')
    print(n,'valid',s.isValid(),'solids',len(w.solids().vals()),'tight',m.is_watertight,len(m.faces),'volume ratio %.3f'%(m.volume/s.Volume()),m.bounds.round(0).tolist())
if __name__=='__main__':
    import parts_v2d,preg;R=preg.R
    for n in sys.argv[1:]:
        if n[0]=='-':continue
        if n.startswith('paint-plate'):
            w=R[n]['fn']();b=w.val().BoundingBox();g=np.array([(x,y) for x in np.linspace(b.xmin,b.xmax,12) for y in np.linspace(b.ymin,b.ymax,5)]);C=np.linalg.lstsq(np.c_[g,np.ones(len(g))],Q(g),rcond=None)[0].T
            from OCP.gp import gp_GTrsf
            from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform as GT
            t=gp_GTrsf();[t.SetValue(i+1,j+1,float(v)) for i,row in enumerate([[C[0,0],C[0,1],0,C[0,2]],[C[1,0],C[1,1],0,C[1,2]],[0,0,1,0]]) for j,v in enumerate(row)]
            q=cq.Shape.cast(GT(w.val().wrapped,t,True).Shape());w=cq.Workplane(obj=q.Solids()[0]);save(n,w);continue
        SYM[0]=n=='front-panel';w=R[n]['fn']();save(n,w,hlp.MESH.get(n))
