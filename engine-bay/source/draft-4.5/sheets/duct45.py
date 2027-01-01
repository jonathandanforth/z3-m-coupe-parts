"""Cable duct behind the engine, lid, two chrome latches with their screws, and the two foam pads behind it.
Proportions measured on the straightened photo of a like S52 car (clip pitch 87/87/87/79, middle panel 134 wide, front wall
52 deep at the right end, 28-32 in the middle, 38 at the left); height and skew between that photo and the scan of this car."""
import sys
from sdfkit import *
from scipy.interpolate import PchipInterpolator as PC
h=float(sys.argv[1]) if len(sys.argv)>1 else .6
X0,X1=-229.,147.;YB=438.
yF=lambda x:371.+0*x;                                                       # straight across the car: two photos of S52 cars (the scan of this car shows the duct pulled forward at its right end)
zL=lambda x:808.5-(x-X0)*8.5/373.       # front face, top of the lid's lip
CL=(-204.,-127.,-40.,47.,126.);S1,S2=-123.,10.                          # clips; sides of the middle panel
DX=[-228,-222,-190,-166,-150,-94,-88,-12,-6,-1,60,147];DD=[52,53,48,40,35.5,30,27.5,27.5,33,39,38,37]
dep=lambda x:np.interp(x,DX,DD)
def zrear(x):return 779-(x-X0)*2/373.
def lidtop(x,v):
    """height of the lid above v (distance behind the front face): lip, step, crowned face, raised middle panel"""
    z=zL(x);t=np.clip(v/(YB-yF(x)),0,1);side=z+PC([0,6,8,12,20,34,60,92],[0,0,1.2,4.2,6.6,6.2,-4,-22])(np.clip(v,0,92))
    mid=z+PC([0,6,8,12,20,34,60,92],[0,0,1.2,4.6,7.8,9.0,6.,-4.])(np.clip(v,0,92))
    s=lambda e,d:np.clip(.5+(x-e)/d,0,1);w=s(S1,1.6)*(1-s(S2,1.6));return side+(mid-side)*w
def xsd(x):return np.maximum(X0-x,x-X1)
def lid():
    P,lo,n=grid((X0-3,342,768),(X1+3,YB+3,824),h);x,y,z=P[...,0],P[...,1],P[...,2];v=y-yF(x);T=lidtop(x,v);g=.93
    ou=smax(smax((z-T)*g,-(v+2.6),1.6),smax(xsd(x),y-YB,2.),1.6)
    # hollow below: 2.4 wall; the lip stands on the duct's wall
    inn=smax(smax((z-T+2.4)*g,-(v-9.5),1.5),smax(xsd(x)+2.4,y-YB+2.4,1.),1.)
    f=np.maximum(ou,-inn);low=np.where(v<9.5,zL(x)-3.2,np.minimum(zL(x)-3.2,T-2.4));f=np.maximum(f,low-z)
    f=np.maximum(f,-smax(v-9.5-.0,-(v-9.4),.1)) if 0 else f
    rim=np.maximum(np.maximum(ou,(zL(x)-9.)-z),np.maximum(xsd(x),-(np.maximum(xsd(x),np.maximum(-(v-4.),y-YB))+2.4)));rim=np.maximum(rim,-(v-3.4));f=np.minimum(f,np.maximum(rim,z-T+1))
    for c in CL:
        u=x-c
        for s in(-1,1):f=smin(f,smax(smax(abs(u-s*8.6)-2.9,np.maximum(-(v+4.1),v-1.5),.8),np.maximum(z-zL(x)+.3,zL(x)-6.4-z),.8),.5)
    # openings for the ribbed hoses at both ends
    for q in((X1,391.4,777.5,10.4),(X1,414,778.5,11.4)):f=np.maximum(f,-cyl(P,q[:3],(1,0,0),q[3],-9,9))
    f=np.maximum(f,-np.maximum(abs(x-X0)-6,np.maximum(abs(y-405)-27,abs(z-778)-17)))
    # holes for the latch screws
    for c in SC:f=np.maximum(f,-cyl(P,c,(0,0,1),3.4,-60,60))
    return polish(mesh(f,lo,h,n),f,lo,h,n)
def duct():
    P,lo,n=grid((X0-3,341,752),(X1+3,YB+3,809),h);x,y,z=P[...,0],P[...,1],P[...,2];v=y-yF(x);b=zL(x)-dep(x);t=zL(x)-3.35
    ou=smax(smax(-v,b-z,1.6),smax(xsd(x),y-YB,2.),1.6);inn=smax(smax(-(v-2.4),b+2.4-z,1.2),smax(xsd(x)+2.4,y-YB+2.4,1.),1.)
    f=np.maximum(np.maximum(ou,-inn),z-t);f=np.maximum(f,-np.maximum(np.maximum(1.2-v,v-90),(zrear(x)-1.-z)*1.))      # the lid's skirt sits inside, rear wall lower
    for c in CL:
        u=x-c;f=np.maximum(f,-smax(smax(abs(u)-13.2,abs(z-(zL(x)-9))-7.6,1.2),v-1.1,.5))                                  # shallow pocket behind each clip
        w=smax(abs(u)-13.2,abs(z-(zL(x)-9))-7.6,1.2);f=np.minimum(f,np.maximum(np.maximum(w-.6,np.maximum(1.05-v,v-3.2)),z-t))
        hook=smax(smax(abs(u)-3.6,np.maximum(z-(zL(x)-5.2),(zL(x)-14.5)-z),.6),np.maximum(-(v+2.2+np.clip((zL(x)-6-z)*-.0,0,0)-np.clip((z-zL(x)+9),0,4)*.55),v-2.5),.5);f=np.minimum(f,hook)
    for q in((X1,391.4,777.5,10.4),(X1,414,778.5,11.4)):f=np.maximum(f,-cyl(P,q[:3],(1,0,0),q[3],-9,9))
    f=np.maximum(f,-np.maximum(abs(x-X0)-6,np.maximum(abs(y-405)-27,abs(z-778)-17)))
    return polish(mesh(f,lo,h,n),f,lo,h,n)
def lpath(xc):
    """centre line of a latch in y and z: front lip, along the lid, over the rear edge and down to the car's wall"""
    v=np.array([4.5,11,19,27,35,43,51,58]);y=yF(xc)+v;zz=np.array([float(np.max(lidtop(np.array([xc-22,xc,xc+22.]),np.array([q]*3)))) for q in v])+1.3
    a=np.c_[y,zz];s=np.diff(a[-2:],axis=0)[0];e=a[-1]+s/np.linalg.norm(s)*(446-a[-1,0]);r=np.array([[449.5,e[1]-4.5],[451.,e[1]-9],[451.6,770]]);return np.r_[a,[e],r]
def latch(xc,W=50.,hh=.5):
    Q=lpath(xc);P,lo,n=grid((xc-W/2-2,Q[0,0]-4,767),(xc+W/2+2,456,Q[:,1].max()+11),hh);x,y,z=P[...,0],P[...,1],P[...,2]
    D,T,S=poly2(y,z,Q);L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];k=np.floor(np.clip(T,0,len(Q)-1.001)).astype(int);s=L[k]+(T-k)*np.diff(L)[k];nn=D*np.sign(S);t=x-xc
    e=lambda q,w,r:np.clip(.5-(q)/w,0,1)
    st=lambda q,w:(lambda a:a*a*(3-2*a))(np.clip(.5-q/w,0,1))                       # 1 inside, 0 outside
    U=np.where(s>19,abs(abs(t)-15.),abs(np.hypot(t*.86,s-19)-13.));bead=3.6*np.sqrt(np.clip(1-(U/2.7)**2,0,1))
    ton=2.6*st(np.maximum(abs(t)-10.2,np.maximum(9.5-s,s-41)),1.2);dish=st(np.hypot(t,s-19.5)-8.6,1.6)*1.4
    out=6.6*st(W/2-3.4-abs(t),1.6);H=1.5+np.maximum(np.maximum(bead*st(s-52,3),ton-dish),out*st(s-58,6))
    f=smax(np.maximum(-nn,(nn-H)*.72),np.maximum(abs(t)-W/2,np.maximum(.3-s,s-L[-1]+.4)),1.)
    a=scr(xc);f=np.maximum(f,-cyl(P,a[0],a[1],3.3,-9,9));return polish(mesh(f,lo,hh,n),f,lo,hh,n)
def at(xc,s):
    Q=lpath(xc);L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];k=int(np.searchsorted(L,s))-1;d=(Q[k+1]-Q[k])/(L[k+1]-L[k]);q=Q[k]+d*(s-L[k]);return np.array((xc,q[0],q[1])),np.array((0,-d[1],d[0]))
def scr(xc):return at(xc,19.5)
SX=(-206.,126.);SC=[tuple(scr(c)[0]) for c in SX]
def screws(hh=.28):
    R=[]
    for c in SX:
        p,ax=scr(c);p=p+ax*2.75;P,lo,n=grid(p-14,p+14,hh);q=P-p.astype('f4');a=q@ax.astype('f4');rr=np.sqrt(np.maximum((q*q).sum(-1)-a*a,0));t=q[...,0];w=q@np.cross(ax,(1,0,0)).astype('f4')
        g=smax(rr-7.6,np.maximum(-a,a-1.3),.5);g=smin(g,smax(rr-5.4,np.maximum(-a,a-2.6),.6),.5)            # washer and flange
        hx=np.max([t*np.cos(k*np.pi/3)+w*np.sin(k*np.pi/3) for k in range(6)],0)-4.;g=np.minimum(g,smax(smax(hx,np.maximum(-a,a-6.),.5),(np.hypot(rr,0)+a*1.)-9.6,.5));g=np.maximum(g,-smax(rr-2.2,4.6-a,.3))
        g=np.minimum(g,smax(rr-2.9,np.maximum(-13.5-a,a),.4));R.append(polish(mesh(g,lo,hh,n),g,lo,hh,n))
    return R
def pads(hh=.7):
    R=[]
    for a,b in((-166,-90),(14,86)):
        P,lo,n=grid((a-3,440,764),(b+3,468,802),hh);x,y,z=P[...,0],P[...,1],P[...,2];c=(a+b)/2;w=(b-a)/2;u=(x-c)
        s=smax(abs(u)-w+np.clip((785-z)*.45,0,9),abs(z-783)-14.5,7.);f=smax(s,np.maximum(444.2-y+.012*0,y-455-.0*z),3.);R.append(polish(mesh(f,lo,hh,n),f,lo,hh,n))
    return R
if __name__=='__main__':
    w=sys.argv[2] if len(sys.argv)>2 else 'ldsbp'
    def pr(t):print([q.round(1).tolist() for q in t.bounds],len(t.faces),t.is_watertight,flush=True)
    if 'l' in w:t=lid();pr(t);save(t,'cable-duct-lid',15000,fine=42000)
    if 'd' in w:t=duct();pr(t);save(t,'cable-duct',15000,fine=36000)
    if 's' in w:
        for n,c in zip(('right','left'),SX):t=latch(c);pr(t);save(t,'duct-strap-'+n,16000,fine=36000)
    if 'b' in w:
        r=screws();t=trimesh.util.concatenate([decimate(q,7000) for q in r]);t.export('work/n45/fine/duct-strap-bolts.stl');t.export('work/n45/duct-strap-bolts.stl');pr(t)
    if 'p' in w:
        o=trimesh.load('project/w/d3/stl/cowl-pads.stl').split();r=[decimate(q,3500) for q in pads()]+[q for q in o if q.bounds[0,0]>150];t=trimesh.util.concatenate(r);t.export('work/n45/fine/cowl-pads.stl');t.export('work/n45/cowl-pads.stl');pr(t)
