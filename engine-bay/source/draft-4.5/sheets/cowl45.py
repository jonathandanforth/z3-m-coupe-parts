"""cowl cover under the windshield, 4.5: drawn after six photos of a loose cover (cameras solved from its eight clip holes) and photo R; heights from this car's scan.
python3 cowl45.py c(over) g(rilles) p(atterns) d(ividers) s(eal) l(ip)"""
import sys;sys.path[:0]=['work','project/w/s2']
import numpy as np,math,os,shutil
import press
from press import *
from sdfkit import man,unman,save,inpoly
import triangle as TR
OUTN='work/n45/';ip=np.interp
_d=np.load('work/cwbase.npz')
from scipy.interpolate import RectBivariateSpline as RB
_X=np.arange(-690,691,10.);_Y=np.arange(480,831,10.)
def _fit():
    "one calm surface through the valid heights of both sides: few knots, so none of the old ripples stay"
    from scipy.interpolate import LSQBivariateSpline as LS
    Z=.5*(_d['Z']+_d['Z'][:,::-1]);X,Y=np.meshgrid(_X,_Y);r=np.interp(abs(X),[0,300,400,500,600,664],[660,682,704,741,792,846]);lo=np.interp(abs(X),[0,300,345,420,668],[530,540,555,585,592]);k=(Y>lo)&(Y<r-4)&(abs(X)<=676);ok=_d['ok']|_d['ok'][:,::-1]
    u=X/690;v=(Y-600-120*(X/690)**2)/100
    def basis(u,v):
        a=abs(u);c=[a**0,a**2,a**3,a**4,a**6];g=[np.clip(a-t,0,None)**3 for t in(.35,.55,.72)];w=[v**0,v,v**2,v**3];return np.stack([p*q for p in c+g for q in w],-1)
    A=basis(u[k],v[k]);b=Z[k];w=np.where(ok[k],1.,.25);C=np.linalg.lstsq((A*w[:,None]).T@(A*w[:,None])+1e-6*np.eye(A.shape[1]),(A*w[:,None]).T@(b*w),rcond=None)[0]
    for _ in range(6):
        e=A@C-b;q=w/np.maximum(1,abs(e)/2);C=np.linalg.lstsq((A*q[:,None]).T@(A*q[:,None])+1e-6*np.eye(A.shape[1]),(A*q[:,None]).T@(b*q),rcond=None)[0]
    e=abs(A@C-b)[ok[k]];print('calm surface: off the old one by',np.percentile(e,[50,90,99]).round(1))
    return basis,C
_B,_C=_fit()
class _b:
    @staticmethod
    def ev(y,x):
        x=np.asarray(x,float);y=np.asarray(y,float);x,y=np.broadcast_arrays(x,y);a=abs(x);return _B(x/690,(y-600-120*(x/690)**2)/100)@_C
def _rear():
    from scipy.interpolate import make_smoothing_spline as MS
    a=np.array([0,100,200,300,400,450,500,560,600,640,655,664.]);b=np.array([658,659.5,665,680,702.5,718.5,738.5,766.5,789.5,822,836,846.]);f=MS(np.r_[-a[::-1][:-1],a],np.r_[b[::-1][:-1],b],lam=2000.);print('rear edge off by',abs(f(a)-b).max().round(1));return f
_r=_rear()
def rear(x):return _r(np.clip(np.abs(np.asarray(x,float)),0,668))
YC=lambda y:np.where(np.asarray(y,float)<520,520-(520-np.asarray(y,float))*.88,y)
from scipy.interpolate import PchipInterpolator as _PC
_yl=_PC([-668,-520,-440,-395,-350,-310,-270,-200,0,100,140,175,210,260,320,400,500,600,668],[600,600,599,592,558,524,514,512,513,514,523,552,588,608,622,627,617,603,600])
def zb(x,y):
    """smooth surface without tray, pockets and recesses"""
    x=np.asarray(x,float);y=np.asarray(y,float);a=np.abs(x);xc=np.clip(a,0,668);yl=_yl(np.clip(x,-668,668));yr=np.minimum(rear(xc),826);yc=np.clip(y,yl,yr)
    z=_b.ev(yc,xc);g=(_b.ev(yr,xc)-_b.ev(yr-6,xc))/6;gx=-.36
    t=np.maximum(yl-y,0);s0=(_b.ev(yl+5,xc)-_b.ev(yl,xc))/5;s1=.72;return z+gx*np.maximum(a-668,0)+g*np.maximum(y-yr,0)-s1*t-(s0-s1)*9*(1-np.exp(-t/9))
RIM=[(139,571),(135,545),(131.5,510),(129.5,490),(124.5,474),(113,461.5),(96,457)]
RIM=[(x,float(YC(y))) for x,y in RIM]
TRAY=RIM+[(-x,y) for x,y in RIM[::-1]]+[(-320,572),(-320,660),(320,660),(320,572)]
FL=[(718,None)]
def smp(P,n=6):
    """rounded curve through points"""
    from scipy.interpolate import PchipInterpolator as PC,make_interp_spline as MI
    p=np.array(P,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];q=np.arange(0,t[-1],n);return np.c_[PC(t,p)(q),]
YF=459.6
FRL=[(703,592),(640,590),(560,592),(470,598),(400,604),(370,602.5),(338,595),(300,581),(268,569),(243,553.5),(222,536.5),(206,517),(194,501),(183,486),(172,472.5),(160,463.5),(148,460.4),(140,YF),(100,YF)]
FRR=[(704,591),(660,593.5),(600,597),(550,602),(500,607),(440,610.5),(402,603.5),(374,586),(354,563),(339,538),(327,514),(315,495.5),(300,484.5),(286,473.5),(273,465.5),(262,461.6),(250,YF+.3),(240,YF),(200,YF)]
END=[(704,592),(699,660),(694.5,700),(688,740),(681,780),(671.5,817),(679,824),(688,836),(685,841),(678,839.5),(672,845),(664,843)]
GL=[(392,613.5,1),(536,612,14),(553,618,8),(555,660,10),(556,684,14),(544,704.5,14),(520,697.5,20),(480,684,30),(446,674,8),(433,671,8),(428,652,4),(418,652,4),(411,664,8),(392,662,1)]
GR_=[(379,632,1),(410,634,10),(450,636,30),(532,636,14),(549,641,10),(554,665,14),(556,684,14),(544,704.5,14),(520,697.5,20),(480,684,30),(446,674,8),(437,670,8),(433,652,7),(414,652,7),(410,664,8),(379,658,1)]
PL=[(257,620,8),(262,601,10),(276,592.5,14),(300,594.5,20),(340,603,30),(371,611,1),(371,657,1),(330,648.5,30),(290,642,20),(262,636,12)]
PR=[(356,650,1),(330,647.5,20),(288,641,20),(263,631,14),(257,606,20),(257.5,560,40),(261,530,20),(270,509,14),(284,503,12),(299,511,12),(312,534,30),(334,572,40),(356,603,1)]
arc=lambda P,s=1:(lines_arcs(P) if s>0 else flip(lines_arcs(P)))
CL={s+n:((-1 if s=='R' else 1)*x,y,a) for s in 'LR' for n,x,y,a in(('i',80,632,1.),('3',287,652,8.),('2',452,691,15.),('o',611,765.5,29.))}
def pocket(X,Y,x,y,a,w=29,h=16.5):
    k=math.radians(a if x>0 else -a);u=(X-x)*math.cos(k)+(Y-y)*math.sin(k);v=-(X-x)*math.sin(k)+(Y-y)*math.cos(k);return u,v,np.maximum(np.abs(u)-w/2,np.abs(v+.6)-h/2)
JOINT=[(672,815),(676,797),(682,770),(686.5,745),(688,700),(691,650),(693.5,610)]
CREST=[(664,813),(650,794),(646.5,768),(655,735),(667,697),(677,660),(684,622)]
def zc(X,Y,det=True):
    S=zb(X,Y);A=np.abs(X);Z=S
    # tray: a floor that falls to the front, steep side walls that run out to nothing at the rear
    fl=740+.752*np.maximum(Y-481,-3)-.0*Y;fl=np.where(Y<481,740+0*Y,fl)+np.maximum(Y-598,0)**2*.06+np.maximum(np.abs(X)-165,0)**2*.03;D=-inpoly(X,Y,TRAY).astype(float);w=(D>-6)&(A<200)&(Y<640)
    wall=S-3.9*np.maximum(D,0);foot=smax(fl,wall,9.);T=smin(S,foot,np.where(Y>560,ip(Y,[556,585],[2.5,11]),2.5));Z=np.where(w&(D>0),T,Z)
    if not det:return Z
    # recess of the two closed mesh fields
    for P,s in((PL,1),(PR,-1)):d=-inpoly(s*X,Y,poly(arc(P))).astype(float);Z=Z-2.3*np.clip(d/1.4,0,1)*(np.abs(X)<374)
    # rounded edge of the two open fields
    for P,s in((GL,1),(GR_,-1)):d=inpoly(s*X,Y,poly(arc(P))).astype(float);Z=Z-1.1*np.clip(1-d/2.6,0,1)**2
    # clip pockets
    for x,y,a in CL.values():
        u,v,d=pocket(X,Y,x,y,a);Z=Z-(2.9+.05*(8-v))*np.clip(.5-d/1.7,0,1)
    # wiper recesses: a dish with a collar round the hole; the right one is closed with a plug
    for s in(1,-1):
        cx,cy=s*601,656;r=np.hypot(X-cx,Y-cy);k=r<60
        if not k.any():continue
        zc0=float(zb(cx,cy));gy=float(zb(cx,cy+10)-zb(cx,cy-10))/20;gx=float(zb(cx+10,cy)-zb(cx-10,cy))/20;pl=zc0-6.5+(X-cx)*gx*1.0+(Y-cy)*gy*.55
        dish=np.where(r<37,smax(pl,S-(37-r)*1.6,3.),S);dish=dish+2.2*np.clip((r-14)/1,0,1)*np.clip((21.5-r)/1.6,0,1)+1.2*np.clip((29.5-r)/1.6,0,1);Z=np.where(k,np.minimum(Z,np.where(r<37,dish,Z)),Z)
    # small bosses and the blanked twin of the drain hole
    r=np.hypot((X+95)/11.5,(Y-496)/15);Z=Z+.8*np.exp(-((r-1.05)/.05)**2)*(D>0)
    # raised crest and joint line at both ends
    d=sdist(A,Y,CREST,False);Z=Z+3.*np.exp(-(d/6.5)**2)*smooth((A-600)/40)*smooth((Y-618)/50)
    d=sdist(A,Y,JOINT,False);Z=Z-.7*np.clip(1-d/1.3,0,1)*smooth((A-600)/40)
    # crease where the soft lip starts
    return Z
def outline():
    a=smp(FRL,9);b=smp(FRR,9)[::-1]*(-1,1);e=np.array(END);LIP=14.6
    xr=np.r_[np.arange(652,0,-9.),0,-np.arange(9,653,9.)];r=np.c_[xr,rear(xr)-LIP*np.interp(abs(xr),[600,652],[1,.75])]
    up=[(x,y) for x,y in END[1:]]
    # left end upwards, rear edge to the right, right end downwards, front edge back to the left
    P=[tuple(p) for p in up]+[tuple(p) for p in r]+[(-x,y) for x,y in up[::-1]]+[tuple(p) for p in b[::1]][0:0]
    P=P+[(-704,591.5)]+[tuple(p) for p in smp(FRR,9)*(-1,1)][1:]+[tuple(p) for p in smp(FRL,9)[::-1]][:-1]+[(704,592)]
    q=[P[0]]
    for p in P[1:]:
        if np.hypot(p[0]-q[-1][0],p[1]-q[-1][1])>2.2:q.append(p)
    return q
seg=lambda q:[('l',np.array(q[k],float),np.array(q[(k+1)%len(q)],float)) for k in range(len(q))]
def cover(cap=17500,out='cowl-cover',tri=False):
    O=outline();H=[arc(GL),arc(GR_,-1)]
    for x,y,a in CL.values():k=math.radians(a if x>0 else -a);H.append(track(x,y,math.cos(k),math.sin(k),12,8.4))
    H+=[circ(601,656,14),circ(-601,656,18.6),circ(612.5,630.5,2.3),circ(-611.5,630.5,2.3),track(95,496,0,1,28,22),circ(22.5,481.5,2.2),circ(-20.5,481.5,2.2)]
    cr=[]
    R=[(x,y) for x,y in TRAY[:len(RIM)*2]]
    from hlp import sdist as _
    for o in(0,1.5,4,7,10,13):
        q=[]
        for x,y in smp(RIM,6):q.append((x-o*(1 if y>480 else .7)*np.clip((571-y)/40,0,1),y+(o if y<478 else 0)))
        cr.append(np.array(q));cr.append(np.array(q)*(-1,1))
    for y in(466.5,469,472,476,480,481.5,484):cr.append(np.c_[np.linspace(-92,92,40),np.full(40,y)])
    for y in(560,570,578,586,592,598,604,612):cr.append(np.c_[np.linspace(-165,165,60),np.full(60,y+0.)])
    for x,y,a in CL.values():
        for g in(0,1.2):
            w,h=29+2*g-.4,16.5+2*g-.4;k=math.radians(a if x>0 else -a);L=[]
            for u,v in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)):L.append((u*w/2,v*h/2-.6))
            L=np.array(L);L=np.vstack([np.linspace(L[i],L[i+1],9)[:-1] for i in range(4)]+[L[-1:]]);cr.append(np.c_[x+L[:,0]*math.cos(k)-L[:,1]*math.sin(k),y+L[:,0]*math.sin(k)+L[:,1]*math.cos(k)])
    for s in(1,-1):
        for r in(20.5,23,28.5,31,34,37.2,39):cr.append(np.array(ring2(s*601,656,r,30)))
        for o in(-9,-5,0,5,9):cr.append(np.array([(s*(x+o),y) for x,y in smp(CREST,8)]))
        for o in(-1.4,0,1.4):cr.append(np.array([(s*(x+o),y) for x,y in smp(JOINT,8)]))
    for P,s in((PL,1),(PR,-1)):
        q=np.array(poly(arc(P,s)));cr.append(np.r_[q,q[:1]])
        import manifold3d as M
        ccw=lambda p:p if sum(p[k-1][0]*p[k][1]-p[k][0]*p[k-1][1] for k in range(len(p)))>0 else p[::-1]
        g=M.CrossSection([np.array(ccw([tuple(map(float,t)) for t in q]))]).offset(-1.4,M.JoinType.Round,2.,24).to_polygons()[0];cr.append(np.r_[g,g[:1]])
    if tri:return trimesher(O,H,cr,2.4)
    press.OUT=OUTN if cap<20000 else OUTN+'fine/'
    return make(out,zc,(-712,712,452,862),seg(O),H,2.4,cr,cap=cap,sg=1.1,step=1.5,tol=.05)
def trimesher(O,H,cr,t,err=.05,rounds=7,zf=None,dom=(-712,712.5,450,864.5),lg=.8):
    "mesh of the cover: outline, holes and creases are kept as edges, triangles get smaller where the surface bends"
    from scipy.interpolate import RectBivariateSpline as RS
    from scipy.ndimage import gaussian_filter as GF
    st=1.;xs=np.arange(dom[0],dom[1],st);ys=np.arange(dom[2],dom[3],st);X,Y=np.meshgrid(xs,ys);Z=GF((zf or zc)(X,Y),lg);f=RS(ys,xs,Z,kx=3,ky=3,s=0);from press import under
    h=.5;U=under(lambda a,b:f(b,a).T,xs,ys,t)[...,2];g=RS(ys,xs,U,kx=1,ky=1,s=0)
    V=[];S=[];Hc=[]
    def add(q,cl):
        q=np.asarray(q,float);b=sum(map(len,V));n=len(q);V.append(q);S.extend([(b+i,b+(i+1)%n) for i in range(n if cl else n-1)])
    def dens(p,e,cl):
        o=[];p=np.asarray(p,float);r=np.roll(p,-1,0) if cl else p[1:]
        for u,v in zip(p,r):n=max(1,int(math.ceil(np.hypot(*(v-u))/e)));o+=[u+(v-u)*i/n for i in range(n)]
        return o+([] if cl else [p[-1]])
    from matplotlib.path import Path
    o=dens(O,5,True);pin=Path(o);hs=[dens(poly(h),4,True) for h in H];ph=[Path(h) for h in hs]
    add(o,True)
    for h in hs:add(h,True);Hc.append(np.mean(h,0))
    from scipy.spatial import cKDTree
    q=np.vstack([dens(c,3,False) for c in cr]) if len(cr) else np.zeros((0,2));k=inpoly(q[:,0],q[:,1],o)<-1.
    for h in hs:
        c=np.mean(h,0);r=np.ptp(np.array(h),0).max();n=np.where(k&(np.hypot(*(q-c).T)<r+3))[0]
        if len(n):k[n]&=inpoly(q[n,0],q[n,1],h)>.7
    q=q[k];t=cKDTree(q);keep=np.ones(len(q),bool)
    for i,j in t.query_pairs(.7):
        if keep[i]:keep[j]=False
    if len(q):V.append(q[keep])
    m=TR.triangulate(dict(vertices=np.vstack(V),segments=np.array(S),holes=np.array(Hc)),'pq25a160')
    for r in range(rounds):
        v=m['vertices'];T=m['triangles'];zz=f.ev(v[:,1],v[:,0]);P=v[T];zt=zz[T];E=np.zeros(len(T))
        for w in((1/3,1/3,1/3),(.5,.5,0),(0,.5,.5),(.5,0,.5),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)):
            w=np.array(w);c=(P*w[None,:,None]).sum(1);E=np.maximum(E,abs(f.ev(c[:,1],c[:,0])-zt@w))
        a_=P[:,1]-P[:,0];b_=P[:,2]-P[:,0];A=.5*abs(a_[:,0]*b_[:,1]-a_[:,1]*b_[:,0]);k=(E>err)&(A>.35);print('   round',r,len(T),'to split',k.sum(),'worst %.2f'%E.max())
        if not k.any():break
        ar=np.where(k,np.maximum(A/3,.3),-1.);m=TR.triangulate(dict(vertices=v,segments=m['segments'],holes=np.array(Hc),triangles=T,triangle_max_area=ar[:,None]),'prq20a')
    v=m['vertices'];T=m['triangles'];n=len(v);e=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);s=set(map(tuple,e.tolist()));B=np.array([(i,j) for i,j in s if (j,i) not in s])
    W=np.r_[np.c_[v,f.ev(v[:,1],v[:,0])],np.c_[v,g.ev(v[:,1],v[:,0])]];F=np.vstack([T,T[:,::-1]+n,np.c_[B[:,1],B[:,0],B[:,0]+n],np.c_[B[:,1],B[:,0]+n,B[:,1]+n]]);q=trimesh.Trimesh(W,F,process=True)
    if q.volume<0:q.invert()
    return q
def plate(P,holes,top,bot,a=6.,edge=2.,cons=()):
    """closed solid over a plan outline: P list of points, top and bot functions of x,y"""
    def dens(p):
        p=np.array(p,float);o=[]
        for u,v in zip(p,np.roll(p,-1,0)):
            n=max(1,int(math.ceil(np.hypot(*(v-u))/edge)));o+=[u+(v-u)*i/n for i in range(n)]
        return np.array(o)
    V=[];S=[];Hc=[]
    for j,q in enumerate([P]+list(holes)):
        d=dens(q);n=len(d);b=sum(map(len,V));V.append(d);S+= [(b+i,b+(i+1)%n) for i in range(n)]
        if j:Hc.append(d.mean(0))
    for c in cons:
        d=dens(c);n=len(d);b=sum(map(len,V));V.append(d);S+=[(b+i,b+(i+1)%n) for i in range(n)]
    g=dict(vertices=np.vstack(V),segments=np.array(S))
    if Hc:g['holes']=np.array(Hc)
    t=TR.triangulate(g,f'pq28YYa{a}');v=t['vertices'];T=t['triangles'];n=len(v)
    e=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);s=set(map(tuple,e));B=np.array([(i,j) for i,j in s if (j,i) not in s])
    zt=top(v[:,0],v[:,1]);zu=bot(v[:,0],v[:,1]);W=np.r_[np.c_[v,zt],np.c_[v,np.minimum(zu,zt-.3)]];F=np.vstack([T,T[:,::-1]+n,np.c_[B[:,1],B[:,0],B[:,0]+n],np.c_[B[:,1],B[:,0]+n,B[:,1]+n]]);m=trimesh.Trimesh(W,F,process=True)
    if m.volume<0:m.invert()
    return m
def out(m,n,cap=17500,fine=60000):
    print(n,m.is_watertight,len(m.faces),m.bounds.round(1).tolist())
    if len(m.faces)<=cap:m.export(OUTN+n+'.stl');m.export(OUTN+'fine/'+n+'.stl')
    else:save(m,n,cap,fine)
def cells(P,s,p=10.,w=1.7,grow=3.,mn=5,x0=0,y0=0,cut=-.5):
    import manifold3d as M
    ccw=lambda q:q if sum(q[k-1][0]*q[k][1]-q[k][0]*q[k-1][1] for k in range(len(q)))>0 else q[::-1];CS=lambda q:M.CrossSection([np.array(ccw([tuple(map(float,t)) for t in q]),float)])
    g=CS(poly(arc(P,s)));o=g.offset(grow,M.JoinType.Miter,2.);i=g.offset(cut,M.JoinType.Miter,2.);H=[]
    a=o.bounds()
    for m in range(int(a[0]//p)-1,int(a[2]//p)+2):
        for n in range(int(a[1]//p)-1,int(a[3]//p)+2):
            u,v=m*p+x0,n*p+y0;x=CS([(u,v),(u+p-w,v),(u+p-w,v+p-w),(u,v+p-w)])^i
            if x.is_empty() or x.area()<mn or x.offset(-.6,M.JoinType.Miter,2.).is_empty():continue
            q=x.simplify(.2).to_polygons()
            if len(q)==1:H.append(q[0])
    return o.simplify(.2).to_polygons()[0],H
def grille(n,P,s):
    o,H=cells(P,s,grow=3.);print(n,len(H),'openings');m=plate(o,H,lambda x,y:zc(x,y,False)-2.6-1.1,lambda x,y:zc(x,y,False)-2.6-3.3,a=14,edge=6);out(m,n)
def pattern(n,P,s):
    Q=[(p[0],p[1],p[2]) for p in P];o,H=cells(Q,s,grow=-1.6,cut=-2.9);print(n,len(H));m=plate(o,H,lambda x,y:zc(x,y,False)-.35,lambda x,y:zc(x,y,False)-2.28,a=14,edge=5);out(m,n)
def puff(P,h,r,base=lambda x,y:zc(x,y,False),a=2.2,edge=1.6,low=.9,lift=.06,hf=None):
    q=np.array(poly(lines_arcs(P)))
    def top(x,y):d=-inpoly(x,y,q).astype(float);k=np.clip(d/r,0,1);H=hf(x,y) if hf else h;return base(x,y)+low+(H-low)*np.sqrt(np.maximum(1-(1-k)**2,0))
    import manifold3d as M
    ccw=lambda p:p if sum(p[k-1][0]*p[k][1]-p[k][0]*p[k-1][1] for k in range(len(p)))>0 else p[::-1];g=M.CrossSection([np.array(ccw([tuple(map(float,t)) for t in q]))])
    return plate(q,[],top,lambda x,y:base(x,y)+lift,a,edge,[c for o in(.12,.45,1.,1.8,r) for c in g.offset(-o,M.JoinType.Miter,2.).simplify(.02).to_polygons()])
def dividers():
    import manifold3d as M
    B=lambda x,y:zc(x,y,False)
    # left: box between the closed and the open field, higher at its rear end
    hl=lambda x,y:1.+(8+6*smooth((y-634)/10))*smooth((y-618)/4);L=puff([(371.8,592.5,3),(393,592.5,3),(393,662,5),(371.8,659,5)],0,3.2,hf=hl);out(L,'cowl-intake-rim-left')
    # right: box, and the rain hood that reaches forward over the open field: fixed along its rear edge, open underneath
    hr=lambda x,y:np.where(1,10+16*smooth((y-628)/16)-9*smooth((y-655)/10),0)
    out(puff([(-355.8,581,3),(-355.8,668,5),(-378.4,671,5),(-378.4,585,3)],0,3.2,hf=hr),'cowl-intake-rim-right')
    hood()
def hood():
    import manifold3d as M
    ry=lambda x:ip(-x,[378,420,470,520,556,570],[671,680,696,712.5,725,727]);fy=lambda x:ip(-x,[378,420,460,500,538,553,570],[636.5,647.5,662.5,680.5,696.5,703,712])
    zt=lambda x,y:np.maximum(zb(x,ry(x))+3.+.42*np.maximum(ry(x)-y-5,0)*smooth((556+x)/12)-.5*np.maximum(ry(x)-y,0)*(1-smooth((556+x)/12)),zb(x,y)+2.9)
    P=[(-379.2,636.5,1),(-420,647.5,30),(-460,662.5,30),(-500,680.5,30),(-538,696.5,20),(-552,701.5,4),(-556,697,5),(-567,697,6),(-571,708,7),(-565,724,6),(-556,725,5),(-520,712.5,60),(-470,696,60),(-420,680,40),(-379.2,671,1)]
    q=np.array(poly(lines_arcs(P)));g=M.CrossSection([q if sum(q[k-1][0]*q[k][1]-q[k][0]*q[k-1][1] for k in range(len(q)))>0 else q[::-1]])
    def top(x,y):d=np.clip(-inpoly(x,y,q).astype(float)/1.6,0,1);return zt(x,y)-1.2*(1-np.sqrt(np.maximum(1-(1-d)**2,0)))
    def bot(x,y):r=np.minimum(zt(x,y)-2.6,1e9);sk=np.clip((-x-553)/4,0,1);k=np.maximum(sk,smooth((y-ry(x)+9)/4));return np.where(k>0,r*(1-k)+(zb(x,y)+.08)*k,r)
    m=plate(q,[],top,bot,5.,2.,[c for o in(.15,.6,1.6) for c in g.offset(-o,M.JoinType.Miter,2.).simplify(.02).to_polygons()]);out(m,'cowl-intake-hood')
def lip():
    """soft strip along the glass"""
    xr=np.r_[np.arange(650,0,-7.),0,-np.arange(7,651,7.)];f=lambda x:14.6*np.interp(abs(x),[600,652],[1,.75]);A=np.c_[xr,rear(xr)];B=np.c_[xr,rear(xr)-f(xr)+.25][::-1]
    P=np.vstack([A,B]);tp=lambda x,y:zb(x,y)+.55-.5*np.clip((y-rear(x)+2.5)/2.5,0,1);out(plate(P,[],tp,lambda x,y:zb(x,y)-2.2+1.*np.clip((y-rear(x)+6)/6,0,1),a=9,edge=4),'cowl-glass-lip')
SEALP=[(-704,583),(-640,586),(-560,590.5),(-500,594.5),(-440,597),(-404,590),(-378,572),(-357,547),(-341,519),(-324,497),(-303,487),(-278,482.5),(-250,481.5),(-200,482.5),(-150,485),(-100,487),(-50,488),(0,488),(50,488),(100,488.5),(135,491),(157,500),(171,520),(182,542),(197,560),(219,573),(246,583),(284,595),(322,603),(352,607),(385,607.5),(420,603),(460,599),(500,597),(560,594),(620,589),(690,583)]
SPROF=[(-9.6,-8.2),(-10.4,-7.2),(-10.4,-3.6),(-9.4,-2.2),(-7.6,-2.)]+[(9*math.cos(math.radians(t)),1+9*math.sin(math.radians(t))) for t in range(196,99,-12)]+[(-.7,8.9),(0,8.5),(.7,8.9)]+[(9*math.cos(math.radians(t)),1+9*math.sin(math.radians(t))) for t in range(76,-62,-12)]+[(5.2,-6.4),(5.6,-7.4),(4.6,-8.2)]
def sealz(x,y):
    "height of the middle of the bulb: the foot rests on the cover or, at the right end, beside it"
    return np.maximum(zb(x,y)+9.0,ip(x,[-704,-640,-560,-500,-440,-378,-324,-250,-150,0,100,157,197,246,322,385,460,560,690],[756,764,776,784,790,794,793,792,796,799,797,796,800,804,807,801,792,783,756]))
def seal():
    p=smp(SEALP,5);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    from scipy.ndimage import gaussian_filter1d as g1
    p=np.c_[g1(p[:,0],1.6,mode='nearest'),g1(p[:,1],1.6,mode='nearest')];d=np.gradient(p,axis=0);d/=np.hypot(*d.T)[:,None];n=np.c_[-d[:,1],d[:,0]];z=g1(sealz(p[:,0],p[:,1]),4,mode='nearest');q=np.array(SPROF);k=len(q);N=len(p)
    V=np.array([[*(p[i]+n[i]*u),z[i]+h] for i in range(N) for u,h in q]);F=[]
    for i in range(N-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[(a,b,b+k),(a,b+k,a+k)]
    from mapbox_earcut import triangulate_float64 as ec
    c=ec(q,np.array([k])).reshape(-1,3);F+=[tuple(r) for r in c]+[tuple(r[::-1]+(N-1)*k) for r in c];m=trimesh.Trimesh(V,F,process=True);trimesh.repair.fix_normals(m)
    if m.volume<0:m.invert()
    out(m,'cowl-seal',17500,40000);return m
if __name__=='__main__':
    k=sys.argv[1]
    if 'c' in k:cover(17500)
    if 't' in k:out(cover(tri=True),'cowl-cover',17500,90000)
    if 'g' in k:grille('cowl-grille',GL,1);grille('cowl-grille-right',GR_,-1)
    if 'p' in k:pattern('cowl-pattern-left',PL,1);pattern('cowl-pattern-right',PR,-1)
    if 'd' in k:dividers()
    if 'l' in k:lip()
    if 's' in k:seal()
