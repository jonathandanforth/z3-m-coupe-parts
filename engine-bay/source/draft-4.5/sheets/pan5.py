"""oil pan after the photo of the bare pan (camera solved on 19 bolt holes, under 2 px) and the two photos from below. Drawn in engine coordinates:
u forward, q to the car's left, h up the bores. Heights Z are the car's, because the floor and the inner plate are level in the car."""
import sys,os;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from ef2 import W,Fw,Q,H,O
HF=-60.9;TF=9.
HOLES=[(234,-83),(234,-21),(234,41),(234,104),(179,113),(135,113)]+[(73.5-61.5*i,113) for i in range(7)]+[(167,-110),(105,-112),(43.5,-112)]+[(27-0*i,-112) for i in range(0)]+[(-18-0*i,-112) for i in range(0)]+[(-47-0*i,-112) for i in range(0)]
HOLES=[(234,-83),(234,-21),(234,41),(234,104),(179,113)]+[(135-61.5*i,113) for i in range(8)]+[(167-0*i,-110) for i in range(1)]+[(105,-112),(27,-112)]+[(-51-61.5*i,-112.5) for i in range(5)]+[(-357,-92),(-375,-41),(-375,41),(-354,91)]
RIM=[(245,-80),(245,110),(240,120),(228,123),(-300,123),(-352,123),(-362,97),(-380,73),(-387,0),(-386,-74),(-372,-104),(-352,-122),(176,-122),(236,-93)]
DR=np.load('work/drain.npy')
def fields(h):
    P,lo,n=grid((-393,-172,-268),(250,198,-57),h);u,q,z_=P[...,0],P[...,1],P[...,2];X=(O[0]+q*Q[0]+z_*H[0]).astype('f4');Y=(O[1]+u*Fw[1]+q*Q[1]+z_*H[1]).astype('f4');Z=(O[2]+u*Fw[2]+q*Q[2]+z_*H[2]).astype('f4');return P,lo,n,u,q,z_,X,Y,Z
FL=[tuple(p) for p in np.load('work/panfloor.npy')];Z0=184.
def ip(v,xs,ys):return np.interp(v,xs,ys).astype('f4')
FLR=[(-300,211),(-96,211),(-84,221),(-34,221),(-22,213),(66,213),(84,197),(400,197),(400,900),(-300,900)]
FLK=[(-84,40),(-87,-69),(-90,-101),(-104,-117),(-122,-124),(-137,-139),(-143,-190),(-149,-226),(-160,-241),(-200,-245),(-264,-243),(-311,-215),(-323,-174),(-318,-124),(-326,-94),(-352,-60),(-352,40)]
def two(A,B,pts,s=1.):
    """distance to an outline in two coordinates, looked up from a fine map"""
    from scipy.ndimage import map_coordinates as mc
    a0,b0=float(A.min())-2,float(B.min())-2;a=np.arange(a0,A.max()+3,s);b=np.arange(b0,B.max()+3,s);D=inpoly(*np.meshgrid(a,b,indexing='ij'),pts).astype('f4');return mc(D,[((A-a0)/s).ravel(),((B-b0)/s).ravel()],order=1,mode='nearest').reshape(A.shape)
def floor(Y,t=0.):
    """level of the trough's underside along the car: front sump for the pump, groove over the steering rack, step over the axle carrier, slope to the deep part"""
    return ip(Y,(-240,-96,-84,-34,-22,66,84,240),(211,211,239,239,213,213,197,197))+t
LOW=[(-300,109),(-33,109),(-9,104),(15,93),(29,82),(40,52),(49,23),(60,-8),(76,-22),(300,-27),(300,500),(-300,500)]
def level(X,Y):
    """underside of the trough: free over the front sump, rise over the steering rack, then a curved edge (photo of the bare pan) down to the deeper field behind it"""
    st=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));z=ip(Y,(-300,-98,-85,-43,-31,500),(188,188,221,221,213,213));gx=np.arange(-190,290,1.);gy=np.arange(-250,460,1.);D=inpoly(*np.meshgrid(gx,gy,indexing='ij'),LOW).astype('f4')
    from scipy.ndimage import map_coordinates as mc
    d=mc(D,[(X-gx[0]).ravel(),(Y-gy[0]).ravel()],order=1,mode='nearest').reshape(X.shape);return np.where(d<2,z-16.*st((2-d)/20),z).astype('f4')
def pocket(F,o):
    """pocket for the oil pump's far foot and its bolt: a cup along the bores under the foot at u 188, q -85, with a short channel for the arm beside it"""
    P,lo,n,u,q,h,X,Y,Z=F
    c=np.maximum(np.hypot(u-188,q+85)-(19.6-o),-(h+109.-o));c=np.maximum(c,h+70)
    b=np.maximum(np.maximum(np.abs(u-187.5)-(16.-o),np.abs(X+3)-(19-o)),np.maximum(208.5+o-Z,Z-232));return smin(c,b,2.)
def body(F,o):
    """outer skin for o=0, inner skin for o=wall"""
    P,lo,n,u,q,h,X,Y,Z=F
    # trough: right wall on the rim, left wall upright in the car, sloping front with a round left corner
    nz=(1+0*o)
    _c.setdefault('fl',level(X,Y)-Z);f=smax(_c['fl']*.96+o,-(q+114.5-o-.10*(-h-61)*1.0),10. if o==0 else 7.)
    # front sump: two photos from below solved together, heights taken from the pan bolts seen beside it. Three level steps across the car, highest on the exhaust side
    st=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));zf=200.5+10.*st((56.5-X)/6)+4.*st((17.5-X)/5)-1.3*np.maximum(Y+97,0);f=smax(f,zf+o-Z,7. if o==0 else 5.)
    wl=st((-88-Y)/16);f=smax(f,(X-(124+15.*wl-o)+(.10-.04*wl)*(300-Z))*.99,(14. if o==0 else 10.)+14.*wl)
    wq=np.clip((q+62)/44,0,1)*np.clip((112-q)/38,0,1);wq=wq*wq*(3-2*wq);sf=.34-.29*wq;fr=(u-(225.5-o)+sf*(-h-68))/np.sqrt(1+sf*sf)         # bulge for the pump's sprocket (u 216, down to h -123);f=smax(f,fr,12. if o==0 else 9.)
    f=smax(f,q-(114.5-o),4.);f=smax(f,u-(225.5-o),4.);f=smax(f,-(u+376.-np.maximum(-h-72,0)*.2-o*1.9),9. if o==0 else 7.)
    # bulge on the left flank beside the pump
    ub=ip(-h,(60,69,85,97,104),(-1,-1,-1,-1,-1));lo_=ip(u[:,0,0],(40,51,57,61,66,72,84,112,125,150,158,165,184,190,194,200,235),(-62,-78,-89,-95,-104,-112,-121,-121.5,-119,-119,-118,-113,-108,-102,-93,-85,-66))[:,None,None]
    b=smax((lo_+o)-h,q-(117.5-o)-.0*h,7.);b=smax(b,(100-X)*.8,6.);b=np.maximum(b,-1e3);b=smax(b,(u-(225.5-o)),4.);f=smin(f,b,8. if o==0 else 5.)
    f=smin(f,pocket(F,o),2.5 if o==0 else 1.5)
    # deep part: floor after the photos from below, front and flank after the photo from the side
    pl=inpoly(X[0],0*X[0],[(-1e3,-1),(-1e3,1),(1e3,1),(1e3,-1)]) if 0 else None
    d=deep(F,o);f=smin(f,d,9. if o==0 else 6.)
    return smax(f,h-(HF-1.) if o==0 else h-0.,.5) if o==0 else f
_c={}
def deep(F,o):
    P,lo,n,u,q,h,X,Y,Z=F
    # plan outline of the floor (nearly constant along Z), walls with draft
    if 'fe' not in _c:
        gx=np.arange(-140,300,1.);gy=np.arange(80,460,1.);A,B=np.meshgrid(gx,gy,indexing='ij');_c['g']=(gx,gy);_c['fe']=inpoly(A,B,FL).astype('f4')
        from scipy.ndimage import map_coordinates as mc
        _c['E']=mc(_c['fe'],[(X-gx[0]).ravel(),(Y-gy[0]).ravel()],order=1,mode='nearest').reshape(X.shape)
    dz=np.maximum(Z-Z0,0);t=dz
    front=191-.30*dz-Y;                                                                        # front wall, slightly sloping
    _c.setdefault('fk',two(u,h,FLK));fr2=_c['fk'];front=np.where(X>95,np.minimum(front,-1.),front);fk=np.where(X>140,fr2,np.where(X>95,fr2-(140-X)*.9,-1e3))
    flank=(q-(117.5+.245*(-h-72)))*.97                                                          # left flank
    fl2=X-262-(-Z+Z0)*0-.02*dz
    rearw=-(u+373.-np.maximum(-h-72,0)*.20)/1.02
    side=(-(q+114.5)+.10*(-h-61));sl=((-4-X)*.52-(Z-Z0))/1.127                                    # toward the exhaust: slopes up to the rim
    f=smax(front+o,flank+o,9. if o==0 else 7.);f=smax(f,rearw+o*1.3,9. if o==0 else 7.);f=smax(f,fk+o,9. if o==0 else 6.);f=smax(f,smax(side+o,sl+o,10.),6.)
    return smax(f,(Z0+(3. if o==0 else 7.5))-Z,7. if o==0 else 6.)
def main(h=1.4,out='oil-pan'):
    F=fields(h);P,lo,n,u,q,hh,X,Y,Z=F;U,Qq=u[...,0],q[...,0]
    A=body(F,0.);rim=inpoly(U,Qq,RIM);rl=smax(rim[...,None],np.maximum(hh-HF,-(hh-(HF-TF))),1.6);A=smin(A,rl,3.)
    # bolt bosses: half round pillars under the rim that fade into the wall
    for a,b in HOLES:
        if a<-340:continue
        A=smin(A,np.maximum(np.hypot(u-a,q-b)-9.6,np.maximum(hh-HF-.0,(HF-26)-hh+np.maximum(0,(np.hypot(u-a,q-b)-3)*.8))),3.5) if abs(b)>105 else A
    A=smax(A,-np.maximum(np.hypot(u-234,q+83)-10.5,hh-(HF-TF)),3.)                       # room for the corner bolt
    # flutes on the left flank, sensor boss, round relief, two ribs, clip, foot
    fq=lambda hv:117.5+.245*(-hv-72)
    def bump(a0,a1,r,dep):
        """raised rib on the flank between (u,h) points"""
        p0=np.array((a0[0],fq(a0[1])-r+dep,a0[1]),'f4');p1=np.array((a1[0],fq(a1[1])-r+dep,a1[1]),'f4');return seg(P,p0,p1,r)
    A=smin(A,bump((-153,-152),(-158,-220),12,4.),6.);A=smin(A,bump((-172,-120),(-181,-200),9,3.4),6.)
    SB=np.array((-203.,fq(-139)+3.,-139.));sn=np.array((0,.96,.28));sn/=np.linalg.norm(sn)
    A=smin(A,cyl(P,SB,sn,15.2,-22,0,1.2),4.);pad=np.maximum(np.maximum(np.abs(u+201)-14.5,np.abs(hh+113)-11),np.maximum(q-(fq(hh)+2.2),fq(hh)-8-q));A=smin(A,pad,3.)
    A=smin(A,bump((-207,-156),(-211,-196),2.6,3.2),4.);A=smin(A,bump((-222,-158),(-227,-196),3.4,2.2),5.)
    rel=seg(P,(-265,fq(-112)+8.5,-112),(-271,fq(-152)+8.5,-152),14.);A=smax(A,-rel,4.)
    rg=np.abs(np.hypot(u+268,hh+150)-23.)-3.2;A=smin(A,np.maximum(np.maximum(rg,np.maximum(q-(fq(hh)+2.6),fq(hh)-6-q)),hh+154),4.)
    A=smin(A,bump((-302,-112),(-303,-117),7,3.),5.);k=np.maximum(np.maximum(np.abs(u+195)-10.5,np.abs(hh+223)-12.5),q-(fq(hh)+4.5));k=np.maximum(k,-np.maximum(np.abs(u+196)-2.6,np.maximum(hh+226,-(hh+260))));A=smin(A,np.maximum(k,(fq(hh)-14)-q),1.4)
    # stub under the front bulge and the lug on the rim
    A=smin(A,seg(P,(148,108,-96),(143,111,-127),12.5,9.) if 0 else np.maximum(seg(P,(149,104,-98),(147,111,-150),15.,8.5),-140.-hh),5.)
    lug=np.maximum(np.maximum(np.abs(u+55)-15+np.maximum(0,(-hh-72))*.5,-(hh+84)),np.maximum(q-126,98-q));A=smin(A,np.maximum(lug,hh-HF),2.5)
    # boss with a flat side and a small block under the front sump (dark red car from below)
    # cooling fins, 10.6 mm apart, running along the car, with the free fields seen from below
    from tri2 import ray
    cu=np.load('work/camun.npy')
    def pt(x,y):d=ray(cu,(440+x/3,80+y/3),1466,1100);t=(Z0-cu[6])/d[2];return tuple((cu[4:7]+t*d)[:2])
    E=_c['E'];pit=10.6;ph=np.abs(((X+3)%pit)-pit/2);w2=np.abs(((X+3)%(2*pit))-pit);rear=(Y>pt(1300,1352)[1])&(X>88);d_=np.where(rear,w2-3.,ph-1.8);dx,dy=DR[:2];rr=(X>pt(1487,1300)[0]-14)&(Y>pt(1487,1250)[1]-2)&(X>178)
    keep=np.maximum(np.maximum(np.maximum(E+6.,-(u+366.-np.maximum(-hh-72,0)*.2)),15.5-np.hypot(X-dx,Y-dy)),np.where(rr,1e2,-1e2));fin=np.maximum(np.maximum(d_*.93,keep),np.maximum(Z0-2.6-Z+np.maximum(0,(198-Y))*.35,Z-(Z0+7)));fin=np.maximum(fin,A-3.);A=smin(A,fin,1.6)
    A=smin(A,np.maximum(np.hypot(X-dx,Y-dy)-14.,np.maximum(Z0-3.4-Z,Z-Z0-12)),2.)
    # ribs from the floor up to the exhaust side rim, lug
    for a,b in(((-72,205),(-8,262)),((-72,300),(-6,352)),((-70,360),(-20,392))):
        a=np.array(a,float);b=np.array(b,float);d=(b-a)/np.linalg.norm(b-a);s=(X-a[0])*d[0]+(Y-a[1])*d[1];r=np.abs(-(X-a[0])*d[1]+(Y-a[1])*d[0]);zs=Z0+3+np.maximum(-4-X,0)*.52;rb=np.maximum(np.maximum(r-3.3,np.maximum(-s,s-np.linalg.norm(b-a))),np.maximum(zs-6.5-Z,Z-zs-8));rb=np.maximum(rb,np.maximum(hh+66,-(q+116)));A=smin(A,rb,2.5)
    # gearbox flange: a wing on each side with webs running forward
    for sg,tip in((1,(150,-80)),(-1,(-160,-80))):
        w=inpoly(q[0],hh[0],[(sg*108,-62),(sg*126,-64),(sg*150,-66),(sg*160,-74),(sg*158,-88),(sg*140,-102),(sg*118,-122),(sg*100,-122)][::1]);pl=np.maximum(np.broadcast_to(w,X.shape),np.maximum(-368.-u,u+356.5));A=smin(A,smax(pl,np.broadcast_to(w,X.shape)-0,.5),2.5)
        ln=np.maximum(np.maximum(-368.-u,u+286.),np.maximum(sg*q-(118+(-286-u)*.46),100-sg*q));top=np.maximum(ln,np.maximum(hh+64,-(hh+70)));A=smin(A,top,2.)
        for v0,v1 in(((-300,112),(-362,146)),((-330,108),(-362,122))):
            a=np.array(v0,float);b=np.array(v1,float);d=(b-a)/np.linalg.norm(b-a);s=(u-a[0])*d[0]+(sg*q-a[1])*d[1];r=np.abs(-(u-a[0])*d[1]+(sg*q-a[1])*d[0]);L=np.linalg.norm(b-a);rb=np.maximum(np.maximum(r-2.8,np.maximum(-s,s-L)),np.maximum(hh+66,-(hh+72+s/L*26)));A=smin(A,rb,2.5)
    if 1: # window in the far wing
        A=smax(A,-np.maximum(np.hypot((u+338)/1.35,q+131)-6.5,np.abs(hh+67)-9),1.)
    # hollow
    I=body(F,5.4);I=smin(I,np.maximum(np.maximum(u-(227.6-.75*np.maximum(-61.-hh,0)),200.-u),np.maximum(-80.-q,q-107.)+np.maximum(0,-62-hh)*.3),3.)                       # front rim widens toward the top
    I=smax(I,4.8-rel,4.);A=smax(A,-I,1.2)
    # bosses inside the exhaust side wall, ledge posts for the inner plate
    for a in(-172,-234,-297):A=smin(A,np.maximum(np.hypot(u-a,q+108)-9.5,np.maximum(hh-HF,-(hh+80)+np.maximum(0,np.hypot(u-a,q+108)-5)*.9)),3.)
    A=np.maximum(A,hh-HF)
    # rib inside the front wall and the pocket beside it (seen in the photo)
    t=mesh(A,lo,h,n);t=polish(t,A,lo,h,n);print('raw',t.is_watertight,len(t.faces),round(t.volume/1e3,1))
    k=man(t);cy=lambda a,b,c,r,L:M.Manifold.cylinder(L,r,r,40).translate((a,b,c))
    for a,b in HOLES:k=k-cy(a,b,-100 if a>-340 else -73,3.5,60 if a>-340 else 30)
    for s_,(a,b) in((1,(146,-80)),(-1,(-150,-80))):k=k-M.Manifold.cylinder(30,5.5,5.5,40).rotate((0,90,0)).translate((-378,a,b))
    ax=sn;c_=M.Manifold.cylinder(60,9,9,48).translate((0,0,-50));z=np.cross((0,0,1.),ax);import math;ang=math.degrees(math.acos(ax[2]));
    R=trimesh.transformations.rotation_matrix(math.radians(ang),z);sh=trimesh.creation.cylinder(9.,60,sections=48,transform=trimesh.transformations.translation_matrix(SB)@R);k=k-man(sh);sh=trimesh.creation.cone(11.6,11.6,sections=48);sh.apply_transform(trimesh.transformations.translation_matrix(SB+ax*2.6)@R@trimesh.transformations.rotation_matrix(math.pi,(1,0,0)));k=k-man(sh)
    lz=np.array([0,0,1.]);A_=np.c_[Fw,Q,H].T
    dr=trimesh.creation.cylinder(5.6,60,sections=48);dr.apply_translation((dx,dy,Z0));s2=trimesh.creation.cylinder(9.8,6,sections=48);s2.apply_translation((dx,dy,Z0-3.4-3+1.2))
    for m in(dr,s2):
        v=m.vertices-O;m.vertices=np.c_[v@Fw,v@Q,v@H];m.invert() if m.volume<0 else None;k=k-man(m)
    np.save('work/drain.npy',np.array((dx,dy,Z0-3.4+1.2)));t=big(unman(k));t.export('work/lo_pan5.stl');return t
def tocar(t):
    t=t.copy();t.vertices=np.array(W(0.,0,0))+t.vertices@np.c_[Fw,Q,H].T;t.invert() if t.volume<0 else None;return t
if __name__=='__main__':
    t=main(float(sys.argv[1]) if len(sys.argv)>1 else 1.4);print('pan',t.is_watertight,len(t.faces),round(t.volume/1e3,1))
    if len(sys.argv)>2:save(tocar(t),'oil-pan',19400,fine=110000)
