"""stock valve cover in one piece, redrawn from four matched photos of one S52 engine (rim of the head from above, hood from both front corners, box and back from the rear). Local axes: u forward, q to the intake side, h up"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh,cv2
from scipy.spatial import ConvexHull
from scipy.ndimage import gaussian_filter,distance_transform_edt as edt
from sdfkit import mesh,smin,smax
H0=float(sys.argv[1]) if len(sys.argv)>1 and __name__=='__main__' else 1.
ZB=351.4;ZF=369.
BI=[(-357.,115.6),(-195.3,115.5),(-11.4,115.),(172.,114.6)];BE=[(-357.,-118.6),(-195.4,-124.5),(-10.5,-123.8),(171.5,-123.6)];B5=[(274.,136.4),(272.5,-143.4)];BF=(298.3,-10.4)
# edge of the rim, half an ear: along the cover from the bolt, out from the bolt's centre line
EAR=[(-20.,5.6),(-15.5,7.6),(-11.5,11.3),(-7.,14.2),(-2.5,15.4),(2.5,15.4),(7.,14.2),(11.5,11.3),(15.5,7.6),(20.,5.6)]
def outline():
    a=[]
    for b in BI[1:]:a+=[(b[0]+d,121.2-5.6+o) for d,o in EAR]
    R=[(-379.3,119.)]+[(-376.,120.4),(-371.5,121.6),(-368.,124.2),(-364.,128.),(-359.5,130.6),(-354.5,130.6),(-349.,128.6),(-344.,125.),(-339.5,122.3),(-334.,121.3)]
    I=R+a[:-4]+[(184.,127.3),(190.,125.5),(195.6,125.5),(204.,129.),(213.,134.),(219.,138.),(226.,140.5),(240.,142.5),(252.,145.6),(262.,147.),(276.,146.),(288.,138.5),(305.,126.5),(319.,117.5),(328.,110.),(334.,103.),(337.,96.)]
    F=[(337.8,86.),(337.8,32.),(336.5,26.5),(333.,20.),(296.,-36.),(292.6,-43.),(291.9,-50.),(291.6,-122.),(290.4,-134.),(286.5,-143.),(281.,-148.),(274.,-149.6),(267.,-149.),(261.,-146.2),(255.,-143.2),(246.,-142.3),(228.,-141.8),(220.,-139.6),(212.,-135.),(201.,-129.8),(194.,-127.2),(189.,-127.)]
    X=[]
    for b in BE[:0:-1]:
        e=[(b[0]-d,-(121.2-5.6+o)-.6) for d,o in EAR];X+=e[3:] if b[0]>100 else e
    X=X+[(-334.,-121.3),(-340.,-121.9),(-345.,-124.4),(-350.5,-128.4),(-355.,-130.2),(-359.5,-130.),(-364.,-127.8),(-367.5,-124.8),(-371.5,-117.),(-375.,-108.),(-378.,-100.5),(-379.3,-95.)]
    return np.array(I+F+X,float)
def raster(pts,lo,n,h,ss=4):
    m=np.zeros((int(n[1])*ss,int(n[0])*ss),'u1');p=(np.array(pts)-np.array(lo[:2]))/h*ss+ss/2-.5;cv2.fillPoly(m,[np.round(p*256).astype('i4')],1,shift=8);d=(edt(1-m)-edt(m)).astype('f4');d=np.where(d>0,d-.5,d+.5);return gaussian_filter(d,1.2)[ss//2::ss,ss//2::ss].T*h/ss
class Field:
    def __init__(s,lo,hi,h):s.h=h;s.lo=np.array(lo,float);s.n=((np.array(hi,float)-s.lo)/h).astype(int)+1;s.ax=[(s.lo[i]+h*np.arange(s.n[i])).astype('f4') for i in range(3)];s.f=np.full(s.n,60.,'f4')
    def box(s,lo,hi,pad=6.):
        i=[slice(max(int((lo[k]-pad-s.lo[k])/s.h),0),min(int((hi[k]+pad-s.lo[k])/s.h)+2,int(s.n[k]))) for k in range(3)];return tuple(i),[s.ax[0][i[0]][:,None,None],s.ax[1][i[1]][None,:,None],s.ax[2][i[2]][None,None,:]]
    def add(s,g,lo,hi,r=0.,pad=6.):
        i,X=s.box(lo,hi,pad);d=np.broadcast_to(g(*X),s.f[i].shape);s.f[i]=smin(s.f[i],d,r) if r else np.minimum(s.f[i],d)
    def cut(s,g,lo,hi,r=0.,pad=6.):
        i,X=s.box(lo,hi,pad);d=np.broadcast_to(g(*X),s.f[i].shape);s.f[i]=smax(s.f[i],-d,r) if r else np.maximum(s.f[i],-d)
def hull(P):
    P=np.array(P,float);E=ConvexHull(P,qhull_options='QJ Pp').equations;E=np.unique(E.round(4),axis=0).astype('f4')
    def g(u,q,z):
        d=None
        for a,b,c,e in E:k=a*u+b*q+c*z+e;d=k if d is None else np.maximum(d,k)
        return d
    return g,P.min(0),P.max(0)
def prism(poly,u0,u1):return hull([(u,q,z) for u in(u0,u1) for q,z in poly])
def tube(a,ax,r,l):
    a=np.array(a,float);ax=np.array(ax,float)/np.linalg.norm(ax)
    def g(u,q,z):
        x,y,w=u-a[0],q-a[1],z-a[2];t=x*ax[0]+y*ax[1]+w*ax[2];p=np.sqrt(np.maximum(x*x+y*y+w*w-t*t,0));return np.maximum(p-r,np.maximum(-t,t-l))
    e=a+ax*l;return g,np.minimum(a,e)-r,np.maximum(a,e)+r
def tri3(p,q,r,n,t):
    """flat three-cornered rib of thickness t, normal n"""
    n=np.array(n,float)/np.linalg.norm(n)*t/2;return hull([np.array(x,float)+s*n for x in(p,q,r) for s in(1,-1)])
BOREU=[143.4-91*i for i in range(6)];FLOOR=390.;PLANE=lambda q:423.9-.4137*(q-50.)
BS,BO=4.,1.3
LO0=lambda lo:lo[0]
MOUNT=((100.5,-3.),(-263.8,-4.3))
CAPC=np.array((70.9,92.,441.));CAPA=np.array((0,.5,.866));CAPD=12.
WALL=331.8;CONE=(63.,356.)
def cone(u,q,z):
    """round hood over the wheel of the intake camshaft: a cone about that camshaft, cut flat at the front"""
    k=.635;d=(np.hypot(q-CONE[0],np.maximum(z-CONE[1],0))-36.-k*(WALL-u))/np.hypot(1,k);return np.maximum(np.maximum(d,u-WALL),268.-u)
SIDE=[(x,y,z) for z in(330.,369.) for x,y in((331.,92.),(317.4,112.7),(288.,124.7),(270.,128.),(270.,70.))]+[(288.,121.7,380.),(283.8,106.,396.5),(312.5,96.2,396.),(270.,108.,397.),(270.,70.,410.),(300.,75.,406.),(322.,84.,384.)]
RIM=[(212.,432.),(-219.,432.),(-285.,428.),(-330.,424.3),(-349.,421.),(-364.,415.3),(-378.5,410.)]
def outer(h,lo,hi):
    S=Field(lo,hi,h)
    S.add(*prism([(-108.,330),(108.,330),(108.,381.),(105.,FLOOR),(-103.5,FLOOR),(-108.,381.)],-347.,212));S.add(*prism([(-70.,330),(108.,330),(108.,381.),(105.,FLOOR),(-70.,FLOOR)],-376.5,-340.))                      # everything below the trough's floor
    S.add(*prism([(42.6,330),(108.,330),(108.,382.),(104.9,400.6),(103.9,401.6),(50.,423.9),(42.6,423.9)],-216.6,212))              # box on the intake side, two levels
    S.add(*hull([(x,q,z) for x in(-376.5,-219.8) for q,z in((42.6,330),(112.,381.),(112.2,387.6),(111.,389.7),(50.,417.2),(42.6,417.2),(108.,378.))]+[(-216.,42.6,417.),(-216.,104.,392.),(-216.,104.,378.),(-216.,42.6,378.)]))
    for s,a in((1,-376.5),(-1,-347.)):S.add(*prism([(s*100.,377.),(s*112.,380.6),(s*112.,382.7),(s*107.6,384.6),(s*100.,386.)],a,203.))          # ridge above the ribs
    S.add(*prism([(-100.,377.),(-112.,381.),(-112.,382.5),(-104.6,389.6),(-103.,390.),(-95.,390.)],-347.,205.))                     # sloping wall up to the ledge for the coil wiring
    for (x1,z1),(x0,z0) in zip(RIM,RIM[1:]):S.add(*hull([(x,q,z) for x,t in((x0-.01,z0),(x1,z1)) for q,z in((42.6,384),(46.4,384),(42.6,t),(46.,t))]))           # raised edge of the trough
    S.add(*prism([(-64.5,384.),(-84.8,384.),(-84.,390.),(-80.8,400.6),(-79.3,402.2),(-68.,406.),(-66.,405.6),(-64.5,404.)],-277.,206.),r=1.)          # the wall of blocks beside the coils
    REAR_=[(-64.5,384.),(-105.,384.),(-105.,388.),(-103.6,390.),(-99.4,402.6),(-97.,404.),(-68.,406.),(-66.,405.6),(-64.5,404.)];S.add(*hull([(x,q,z) for x in(-347.,-292.) for q,z in REAR_]+[(-277.,q,z) for q,z in((-64.5,384.),(-84.8,384.),(-84.,390.),(-80.8,400.6),(-79.3,402.2),(-68.,406.),(-66.,405.6),(-64.5,404.))]))
    for x in(77.2,-100.,-263.):S.cut(*tube((x,-85.,FLOOR+1.),(0,0,1),9.,30.),r=1.5)                                              # round hollows and sloped gaps for the wires
    for x0,x1,s in((114.,126.,1),(34.,45.,-1),(-67.,-55.,1),(-243.,-231.,1)):
        m,e=(x1,x0) if s>0 else (x0,x1);S.cut(*hull([(e,q,z) for q in(-74.5,-92.) for z in(FLOOR+.6,412.)]+[(m+s*6.,-92.,z) for z in(FLOOR+.6,412.)]+[(m,-74.5,z) for z in(FLOOR+.6,412.)]),r=1.)
    S.add(*hull([(x+max(z-369.,0)*.15,q,z) for x in(-379.3,-374.3) for q,z in((57.,330),(57.,369),(59.,412.),(-48.,411.),(-58.,408.5),(-66.,403.),(-69.,397.),(-71.5,369),(-71.5,330))]));S.add(*prism([(-64.5,330.),(-72.,330.),(-71.5,402.),(-69.,405.5),(-66.,405.6),(-64.5,404.)],-375.,-340.));S.add(*prism([(-64.5,330.),(-72.,330.),(-71.5,397.),(-64.5,397.)],-379.,-340.))           # back wall
    S.add(*hull([(x,q,z) for x in(92.8,109.6) for q,z in((100.,330),(112.3,330),(112.3,397.8),(111.,399.2),(100.,404.))]+[(113.,q,z) for q,z in((104.,330),(104.,401.6))]))       # pier beside the filler neck
    S.add(*tube((71.,90.5,330.),(0,0,1),21.8,72.),r=1.5)
    n=np.array((0,-CAPA[2],CAPA[1]));c=CAPC-CAPA*CAPD;k=np.linspace(0,2*np.pi,40,endpoint=False)
    S.add(*hull([c+np.array((3.5,-3.,0))+36.*(np.cos(a)*np.array((1.,0,0))+np.sin(a)*n) for a in k]+[(73.5+27.*np.cos(a),87.+24.*np.sin(a),397.) for a in k]),r=2.)
    for c in BOREU:S.cut(*tube((c,0,352),(0,0,1),17.6,60))
    # hood, its edges rounded like a casting, and the round bulge over the chain wheel in front of it
    T=Field(lo,hi,h)
    T.add(*hull([(202.5,-129.,330),(202.5,-129.5,389),(202.5,-117,410.5),(202.5,-50,427.3),(202.5,48,426.),(202.5,128.,395.6),(202.5,130.5,392),(202.5,130.5,330),(284.5,-114.,330),(284.5,-114.5,369),(284.5,-108.5,401.8),(284.5,-51,423.3),(284.5,45.5,421.8),(284.5,100.,402.5),(284.5,126.,394),(284.5,127.,369),(284.5,127.,330),(240.,136.5,399),(240.,138.5,394),(240,138.5,330),(228,135.5,399.5)]))
    T.add(*hull([(202.5,q,z) for q,z in((-47.5,438.9),(45.,438.9),(-50,420),(47.5,420))]+[(284.5,q,z) for q,z in((-51.5,427),(46.,427),(-52.5,415),(47,415))]))
    k=int((212-LO0(lo))/h);T.f=gaussian_filter(T.f,1.5/h)-.35
    Q=Field(lo,hi,h);Q.add(cone,(268,-10,330),(332,140,430),pad=6);Q.add(*hull(SIDE),r=2.,pad=6);Q.f=gaussian_filter(Q.f,1./h)-.2
    T.f=smin(T.f,Q.f,4.);i=S.box((202.5,-156,330),(342,154,456),0)[0];S.f[i]=np.minimum(S.f[i],np.maximum(T.f[i],202.5-S.ax[0][i[0]][:,None,None]));del T,Q
    # the seam with a raised lip behind the hood
    i,(u,q,z)=S.box((203,-135,372),(209,140,442),0);f=S.f[i];d=np.maximum(f,-(f+2.));S.f[i]=np.maximum(f,-np.maximum(np.maximum(d-.0,-(f+2.)),np.abs(u-205.9)-.9))
    return S
def ribs():
    """thin ribs, plates, open frames, tabs and pins of the cover as exact bodies"""
    import manifold3d as M
    A=[];C=[];w=2.4;H=lambda P:M.Manifold.hull_points(np.array(P,float))
    def T3(p,q,r,n,t):n=np.array(n,float)/np.linalg.norm(n)*t/2;return H([np.array(x,float)+s*n for x in(p,q,r) for s in(1,-1)])
    for s_,X_ in((1,(-341.,-300.8,-248.7,-136.2,-74.,47.,109.8,154.)),(-1,(-333.,-248.5,-135.,-72.7,46.5,122.8,154.))):                 # sloping ribs from the ridge to the lip
        for x in X_:A.append(H([(x+e,s_*a,b) for e in(-w/2,w/2) for a,b in((106.,381.),(112.3,381.),(128.,359.6),(128.,357.),(106.,357.))]))
    for s_,X_ in((1,(-308.8,-218.,-152.,-65.5,31.,66.,84.5)),(-1,(-312.,-227.,-157.,-67.,30.,106.))):                                   # small plates and two open frames a side, they hold the wiring channels
        for x in X_:A.append(H([(x+e,s_*a,b) for e in(-1.5,1.5) for a,b in((106.,381.5),(116.6,381.5),(117.6,380.5),(117.6,369.5),(106.,368.))]))
    for s_,X_ in((1,(123.5,-265.3)),(-1,(72.,-273.5))):
        for x in X_:
            A.append(H([(x+e,s_*a,b) for e in(-8.5,8.5) for a in(106.,117.8) for b in(369.,383.)]));C.append(H([(x+e,s_*a,b) for e in(-6.2,6.2) for a in(112.4,115.6) for b in(360.,390.)]));C.append(H([(x+e,s_*a,b) for e in(-4.,4.) for a in(112.4,120.) for b in(371.,380.)]))
    for x,y,t in((236.,-141.,393.),(252.5,-141.5,395.)):A.append(H([(x+s,a,b) for s in(1,-1) for a,b in((-110.,t+3),(-112,ZF-2),(y,ZF-2))]))
    for y in(-94.,-57.,-30.5):A.append(T3((283.,y,382),(283.,y,ZF-2),(290.3,y,ZF-2),(0,1,0),w))
    A.append(T3((257.,-117.,390.),(262.,-117.,ZF-2),(290.3,-117.,ZF-2),(0,1,0),w))                                      # from the falling corner of the hood to the rim
    for y,t in((39.1,380.5),(59.5,388.),(79.5,382.2)):A.append(T3((WALL-1.,y,t+2.),(WALL-1.,y,ZF-2),(337.,y,ZF-2),(0,1,0),w))
    for x,x1,y1 in((249.4,255.8,146.9),(287.,288.3,133.9)):A.append(H([(x+e,121.,z) for e in(-w/2,w/2) for z in(ZF-2,379.)]+[(x1+e,y1,ZF-2) for e in(-w/2,w/2)]))
    for y in(44.,-21.5):A.append(H([(x,y+e,z) for x,t in((-375.,397.),(-380.,394.)) for e in(-4.,4.) for z in(t-.01,t)]+[(x,y+e,356.) for x in(-376.,-381.8) for e in(-4.,4.)]))                # two uprights on the back
    for x in(143.5,-84.5,-260.8):                                                                                       # tabs on the edge of the ledge, they snap over the channel of the coil wiring
        A.append(H([(x+e,a,b) for e in(-5.2,5.2) for a in(-103.,-105.4) for b in(387.,402.)]));A.append(H([(x+e,a,b) for e in(-5.2,5.2) for a,b in((-104.5,402.4),(-104.5,399.8),(-101.2,401.4),(-101.2,402.4))]))
    for i in range(5):
        c=(BOREU[i]+BOREU[i+1])/2
        for d,y in((-15.,-27.5),(-8.,-14.5),(7.5,-19.5),(-10.,25.3),(4.5,22.)):A.append(H([(c+d+e*a,y+g*a,z) for a,z in((1.6,FLOOR+2.),(.9,FLOOR+10.5)) for e in(-1,1) for g in(-1,1)]))
    return M.Manifold.batch_boolean(A,M.OpType.Add)-M.Manifold.batch_boolean(C,M.OpType.Add)
def build(h):
    lo,hi=(-384,-156,330.),(342,154,456);S=outer(h,lo,hi);n,LO=S.n,S.lo;u,q,z=[a.astype('f4') for a in(S.ax[0][:,None,None],S.ax[1][None,:,None],S.ax[2][None,None,:])]
    S.f=gaussian_filter(S.f,.75/h*1.)
    # wells round the cover bolts, wider above the ridge on the intake side
    for (x,y),r in [(b,16.6) for b in BI]+[(b,16.) for b in BE]+[(B5[0],17.6),(B5[1],16.),(BF,14.4)]:S.cut(*tube((x,y,ZF-9),(0,0,1),r,80),r=1.2)
    for x,y in BI[1:]:S.cut(*tube((x,y,384.6),(0,0,1),20.2,60),r=1.5)
    S.cut(*hull([(-45.6+a,q,z+b) for a,b in((-2.6,-5.),(2.6,-5.),(4.,6.),(-4.,6.)) for q,z in((50.5,423.7),(106.,400.8))]),pad=3);S.cut(*hull([(-45.6+a,q,z) for a in(-2.8,2.8) for q in(103.4,113.) for z in(385.,412.)]),pad=3)
    for x,y in((-191.,77.4),(150.,77.4)):S.cut(*tube((x,y,PLANE(y)-1.8),(0,.4137,1),4.4,8),pad=3);S.cut(*tube((x,y,PLANE(y)-.9),(0,.4137,1),8.,8),pad=3)
    f=S.f;inner=f+3.
    R=raster(outline(),LO,n,h)[:,:,None];print('outline area cm2',round(float((R<0).sum()*h*h/100),1))
    sh=np.maximum(f,-inner);del inner
    inside=R+16.                                                                                                       # inner edge of the rim
    fl=np.minimum(np.maximum(np.maximum(np.maximum(R,-inside),-(f+3.)),z-ZF),np.maximum(np.maximum(R,-(R+11.5)),z-(ZB+8.)));fl=np.maximum(fl,ZB-z);shelf=np.maximum(np.maximum(R,-(f+1.5)),np.maximum(ZF-3.2-z,z-ZF))       # rim, and its top plate up to the walls
    web=np.maximum(np.minimum(np.maximum(np.abs(u+77.)-264.,np.abs(q-.0)-127.8),60.),np.abs(z-357.6)-1.9);web=np.maximum(web,110.-np.abs(q));fl=np.minimum(fl,web)                          # overhanging lip along both sides, stiffened by the ribs
    g=np.maximum(np.abs(R+6.2)-2.1,z-(ZB+4.2));fl=np.maximum(fl,-g)                                                     # groove for the rubber gasket
    K=Field(lo,hi,h);K.f=np.minimum(np.minimum(np.maximum(sh,ZB-z),fl),shelf);del sh,fl,shelf
    for (x,y) in BI+BE+B5+[BF]:
        i,X=K.box((x-17,y-17,ZB),(x+17,y+17,ZF),0);g=tube((x,y,ZB),(0,0,1),17.,ZF-ZB)[0](*X);K.f[i]=np.minimum(K.f[i],np.maximum(g,R[i[0],i[1]]));K.add(*tube((x,y,ZB),(0,0,1),13.2,ZF+1.6-ZB),r=1.);K.cut(*tube((x,y,ZB-3),(0,0,1),4.1,40));K.cut(*tube((x,y,ZF-.2),(0,0,1),12.6,3.5)) if 0 else None
    for c in BOREU:                                                                                                    # wells of the spark plugs, down to the head
        K.add(*tube((c,0,355.9),(0,0,1),20.9,FLOOR-355.9),pad=3);K.cut(*tube((c,0,350),(0,0,1),17.6,50),pad=3)
        k=tube((c,0,353),(0,0,1),20.1,6.2);k2=tube((c,0,353),(0,0,1),18.3,6.2);K.cut(lambda u,q,z:np.maximum(k[0](u,q,z),-k2[0](u,q,z)+0*z),k[1],k[2],pad=3)
    for y in(67.3,-67.3):                                                                                              # half-round tongues at the back, they close the camshaft bearings
        a=tube((-379.3,y,362.2),(1,0,0),23.4,9.);K.add(lambda u,q,z:np.maximum(a[0](u,q,z),z-360.),a[1],a[2],pad=3);b=tube((-376.,y,362.2),(1,0,0),30.,3.);c_=tube((-376.,y,362.2),(1,0,0),21.4,3.);K.cut(lambda u,q,z:np.maximum(np.maximum(b[0](u,q,z),-c_[0](u,q,z)),z-354.4),b[1],b[2],pad=2)
    w=2.4
    # thin ribs, plates, frames and tabs are added as exact bodies afterwards: ribs()
    # raised pads between the plugs, each with five pins, and the seats of the two rubber mounts
    for i in range(5):
        c=(BOREU[i]+BOREU[i+1])/2;i_,X=K.box((c-26,-31,FLOOR-2),(c+26,43,FLOOR+3),2);p=prism([(-29.5,FLOOR-2),(41.,FLOOR-2),(41.,FLOOR+3),(-29.5,FLOOR+3)],c-25.,c+25.)[0](*X)
        for b in(BOREU[i],BOREU[i+1]):p=np.maximum(p,24.5-np.hypot(X[0]-b,X[1]))
        K.f[i_]=np.minimum(K.f[i_],p)
    for c,y in(MOUNT):
        K.add(*tube((c,y,FLOOR-14.),(0,0,1),7.,14.),pad=2);K.cut(*tube((c,y,FLOOR-11.),(0,0,1),3.,20.),pad=2)
    # oil filler neck under the cap, and the vent neck
    c=CAPC-CAPA*CAPD;i,(x,y,t)=K.box(c-60,c+50,0);w_=(x-c[0])*CAPA[0]+(y-c[1])*CAPA[1]+(t-c[2])*CAPA[2];rr=np.sqrt(np.maximum((x-c[0])**2+(y-c[1])**2+(t-c[2])**2-w_*w_,0))
    K.f[i]=np.minimum(K.f[i],np.maximum(np.abs(rr-28.)-3.,np.maximum(-w_-5.,w_-4.)));K.f[i]=np.maximum(K.f[i],-np.maximum(rr-25.2,np.maximum(-w_-30.,w_-40)))
    v=np.array((207.6,126.,398.));ax=np.array((.19,-.752,.632));ax/=np.linalg.norm(ax);K.add(*tube(v-ax*1.5,ax,11.5,26),r=2.,pad=6)
    i,X=K.box(v-45,v+45,0);g,_,_=tube(v-ax*4,ax,8.6,34);K.f[i]=np.maximum(K.f[i],-g(*X))
    # nothing below the joint but the tongues
    i,(x,y,t)=K.box((-366,-156,330),(342,154,ZB),0);K.f[i]=np.maximum(K.f[i],ZB-t)
    t=mesh(K.f,K.lo,h,n);return t
if __name__=='__main__':
    os.makedirs('work/p463',exist_ok=True);t=build(H0);t.export('work/p463/vcov_raw.stl');print('cover',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1),'cm3')
