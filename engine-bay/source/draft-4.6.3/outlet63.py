"""4.6.3: heater outlet at the rear of the cylinder head, measured in photos 1915 and 1917 (two cameras): cast elbow whose ridged neck points to the intake side and 24 deg down, two M6 bolts on tall columns,
engine end of the heater hose and its clamp; screw plug and core plug of the head's rear face. Local axes -> work/p463/{stl,light}"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3','project/w/cad3/sheets','work'];V_=sys.argv[1:];sys.argv=['x']
import numpy as np,trimesh,manifold3d as M
from sdfkit import *
from pump5 import hexbolt
from block45 import C
import cadquery as cq
import rear463 as R_
from lo import lo,L
from dec63 import good,dec
O='work/p463/';unit=lambda v:np.array(v,float)/np.linalg.norm(v)
U0=-360.;PORT=np.array((U0,*R_.FLG['port']));HB=R_.FLG['bolts'];AX=np.array((-373.5,112,233.));D=unit((2.5,18.4,-8.3));E0=AX-D*(112-87.1)/D[1]                  # middle of the elbow
NE=AX+D*(141.5-112)/D[1]                                                                                                                                   # end of the neck
def put(k,n,cs=12000,cl=40000,vol=None):
    m=unman(k) if isinstance(k,M.Manifold) else k
    for d,c in(('stl',cs),('light',cl)):g=good(m,c,vol);g.export(O+f'{d}/{n}.stl');print(n,d,len(g.faces),g.is_watertight,g.bounds.round(1).tolist(),round(g.volume/1e3,2))
def elbow(h=.4):
    P,lo_,n=grid((-393,60,205),(-358.5,148,275),h);u,q,z=P[...,0],P[...,1],P[...,2];D4=D.astype('f4')
    Ps=AX+D*(-1.);B0=np.array((-1.,0,0));Rb=13.;c_=float(-B0@D*-1);th=np.arccos(np.clip(B0@D,-1,1));tl=Rb*np.tan(th/2);a0=E0-B0*tl;a1=E0+D*tl;ce=E0+unit(D-B0)*Rb/np.cos(th/2);bend=[ce+np.cos(w)*(a0-ce)+np.sin(w)*Rb*B0 for w in np.linspace(0,th,26)];path=[PORT+(6,0,0)]+bend+[Ps+D*4]
    A=None;rr=np.linspace(12.,11.2,len(path))
    for i in range(len(path)-1):g_=seg(P,path[i],path[i+1],rr[i],rr[i+1]);A=g_ if A is None else np.minimum(A,g_)
    for a,b in HB:A=smin(A,np.maximum(np.hypot(q-a,z-b)-7.4,np.maximum(u-U0,-373.2-u)),3.)
    a,b=np.array(HB[0]),np.array(HB[1]);c=np.array(R_.FLG['port']);hull2=lambda p,r1,o,r2:seg(np.stack([u*0,q,z],-1),(0,*p),(0,*o),r1,r2)
    fl=np.minimum(hull2(a,8.,c,13.5),hull2(b,8.,c,13.5));A=smin(A,smax(fl,np.maximum(u-U0,U0-6.5-u),1.),2.5)                                                  # flange
    A=np.maximum(A,u-U0);A=np.maximum(A,(P-(Ps+D*3).astype('f4'))@D4)
    I=None;path[-1]=Ps+D*9;rr=np.linspace(8.6,7.5,len(path))
    for i in range(len(path)-1):g_=seg(P,path[i],path[i+1],rr[i],rr[i+1]);I=g_ if I is None else np.minimum(I,g_)
    A=np.maximum(A,-I)
    k=man(polish(mesh(A,lo_,h,n),A,lo_,h,n));T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),D)[:3,:3];T[:,3]=Ps;R=M.Manifold();cy=lambda l,r0,r1,z:M.Manifold.cylinder(l,r0,r1,96).translate((0,0,z))
    Ln=float((NE-Ps)@D);k=k.trim_by_plane(tuple(map(float,-D)),float(-D@Ps));R=cy(Ln+2.,9.3,9.3,-2.)
    # bead at the shoulder, groove, then five ridges that rise toward the engine
    R=R+cy(.7,9.3,10.9,2.2)+cy(1.,10.9,10.9,2.89)+cy(.7,10.9,9.3,3.88)
    for i in range(5):R=R+cy(3.3,10.5,9.3,8.+4.5*i)+cy(.5,9.2,10.5,7.51+4.5*i)
    k=k+(R-M.Manifold.cylinder(60,7.5,7.5,96).translate((0,0,-9))).transform(T)
    for w in range(4):                                                                                       # small nubs at the shoulder, 90 deg apart (two show in photo 1915)
        k=k+M.Manifold.cube((2.6,5.,2.2),True).translate((11.1,0,-1.5)).rotate((0,0,90*w)).transform(T)
    for a,b in HB:k=k-C((-390,a,b),(1,0,0),40,3.3,n=40)-C((-373.,a,b),(-1,0,0),20,7.2,n=64)
    return big(unman(k))
def ringhose(Q,ro,ri,n=72):
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=unit(np.cross(T[0],(0,0,1)));U=[u]
    for t in T[1:]:u=unit(u-t*(u@t));U.append(u)
    U=np.array(U);W=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);R=lambda r:(Q[:,None]+np.asarray(r)[:,None,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3)
    k=len(Q);V=np.r_[R(ro),R(ri)];o=k*n;F=[]
    for j in range(n):
        b=(j+1)%n
        for i in range(k-1):p,q,r_,s_=i*n+j,i*n+b,(i+1)*n+j,(i+1)*n+b;F+=[(p,q,r_),(q,s_,r_),(o+p,o+r_,o+q),(o+q,o+r_,o+s_)]
        e=(k-1)*n;F+=[(j,o+j,b),(b,o+j,o+b),(e+j,e+b,o+e+j),(e+b,o+e+b,o+e+j)]
    m=trimesh.Trimesh(V,F,process=False);m.invert() if m.volume<0 else None;return m
def hose():
    """loop at the valve as it was; from there a new line down to the neck"""
    from scipy.interpolate import CubicSpline
    old=L(np.load(O+'hose_old.npy'));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(old,axis=0),axis=1))];i=int(np.argmin(np.abs(old[:,1]-268)+1e3*(np.arange(len(old))<20)));c0=old[i]
    for s in('light','stl'):
        t=lo('heater-hose-in','project/w/d3/%s/'%s);S=t.sample(300000,);t0=unit(old[i+2]-old[i-2])
        for _ in range(20):
            w=S-c0;h_=w@t0;k=(np.abs(h_)<1.)&(np.linalg.norm(w,axis=1)<16);q=S[k];c0=c0+(q.mean(0)-c0)-((q.mean(0)-c0)@t0)*t0
        r=np.linalg.norm((q-c0)-((q-c0)@t0)[:,None]*t0,axis=1);ro,ri=np.median(r[r>r.mean()]),np.median(r[r<r.mean()]);print('joint',c0.round(1),t0.round(2),'radii',ro.round(2),ri.round(2))
        A0=AX+D*3.5
        K=np.array([A0,AX+D*14,AX+D*25,AX+D*36,NE+D*12,(-371.,166.5,211.),(-378.,184.5,209.3),(-385.3,205.,211.3),(-391.5,229.,215.5),c0-t0*-14 if 0 else c0+t0*12,c0+t0*.0,c0-t0*.8]);s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]
        Q=CubicSpline(s_,K,bc_type=((1,D),(1,-t0)))(np.linspace(0,s_[-1],120 if s=='light' else 60));dd=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];f=np.clip((dd-38)/16,0,1);f=f*f*(3-2*f)
        cur=np.linalg.norm(np.gradient(np.gradient(Q,dd,axis=0),dd,axis=0),axis=1);print('tightest bend',(1/cur[3:-3].max()).round(1),'length',dd[-1].round(0))
        m=ringhose(Q,12.85+(ro-12.85)*f,10.55+(ri-10.55)*f,72 if s=='light' else 44);k=man(t).trim_by_plane(tuple(map(float,-t0)),float(-t0@c0));k=max(k.decompose(),key=lambda x:x.volume());k=k+man(m)
        x=unman(k);b=x.split();print('hose pieces',len(b));g=good(x,30000 if s=='light' else 12500);g.export(O+s+'/heater-hose-in.stl');print('hose',s,len(g.faces),g.is_watertight,g.bounds.round(0).tolist())
def clamp():
    from hlp import worm
    w=worm(AX+D*17,D,12.95,-60,w=8.6,sr=2.7,sl=16,x=(1,0,0));cq.exporters.export(cq.Workplane(obj=w.val() if hasattr(w,'val') else w),O+'_c.stl',tolerance=.03,angularTolerance=.15);c=trimesh.load(O+'_c.stl')
    for s in('light','stl'):
        t=lo('heater-hose-clamps','project/w/d3/%s/'%s);car=trimesh.load('project/w/d3/%s/heater-hose-clamps.stl'%s);P=[];n=0
        for a,b in zip(t.split(only_watertight=False),car.split(only_watertight=False)):
            m=b.bounds.mean(0)
            if m[0]<-50 and m[2]<610:n+=1;continue
            P.append(a)
        g=good(trimesh.Trimesh(c.vertices,c.faces),6000 if s=='light' else 3000,vol=1) ;P.append(g);x=trimesh.util.concatenate(P);x.export(O+s+'/heater-hose-clamps.stl');print('clamps',s,'taken out',n,len(x.faces),trimesh.load(O+s+'/heater-hose-clamps.stl').is_watertight)
def solid(w):cq.exporters.export(w,O+'_p.stl',tolerance=.02,angularTolerance=.12);return man(trimesh.load(O+'_p.stl'))
def rev(pr,o,ax,n=72):
    """profile (s along ax, r) turned about ax"""
    ax=unit(ax);q_=[(r,s) for s,r in pr];q_=q_ if sum(q_[i-1][0]*q_[i][1]-q_[i][0]*q_[i-1][1] for i in range(len(q_)))>0 else q_[::-1];cs=M.CrossSection([q_]);k=M.Manifold.revolve(cs,n);T=np.eye(4)[:3];T[:3,:3]=trimesh.geometry.align_vectors((0,0,1),ax)[:3,:3];T[:,3]=o;k=k.transform(T);return k if k.volume()>0 else None
def plugs():
    """screw plug M12 with sealing ring, and the pressed-in cup that closes the casting hole; both seen in photo 2905"""
    back=np.array((-1.,0,0));q,z=R_.PLUG;o=np.array((R_.ul(z)+.8-.04,q,z))
    k=rev([(1.5,0),(1.5,8.2),(2.1,8.6),(7.,8.6),(7.9,7.7),(7.9,0)],o,back,96)+rev([(1.52,0),(1.52,5.9),(-.6,5.9),(-1.4,5.3),(-13,5.3),(-14,4.3),(-14,0)],o,back,72)
    k=k-M.Manifold.extrude(M.CrossSection.circle(3./np.cos(np.pi/6),6),10.).rotate((0,-90,0)).translate(tuple(o+back*3.3));put(k,'cylinder-head-rear-plug',3000,8000)
    w=rev([(0,6.1),(0,9.3),(.25,9.6),(1.2,9.6),(1.46,9.3),(1.46,6.1)],o,back,96);put(w,'cylinder-head-rear-plug-ring',1500,4000)
    q,z=R_.CORE;o=np.array((R_.ul(z)+.8,q,z));r=12.44
    c=rev([(-.0,r),(-.9,r),(-9.,r),(-9.6,r-.5),(-9.6,0),(-8.1,0),(-8.1,r-2.3),(-7.4,r-1.5),(-.0,r-1.5)],o,back,128);put(c,'cylinder-head-core-plug',4000,10000)
if __name__=='__main__':
    if len(V_)==0:put(elbow(),'heater-outlet')
    k=None
    for a,b in HB:q=solid(hexbolt((-373.05,a,b),(-1,0,0),22,hh=5.8,fl=6.5));k=q if k is None else k+q
    put(k,'heater-outlet-bolts',5000,12000,1)
    if len(V_)==0:hose();clamp()
    plugs()
