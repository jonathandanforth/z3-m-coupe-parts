"""exhaust port of the S52 after a look into a stock port (camera solved on the gasket outline, a stud hole and both valve stems), the bare head from below and a flange made for it.
Read off: mouth 42 x 28 mm, its middle 40.1 mm over the head's deck, flange face 81.6 mm from the bores' plane; both throats bored to about 12.3 mm radius, their front lip at h 233.6
(q -37), the floor falling 5 mm from the mouth to the lip, side walls opening toward the valves, the round-nosed wall between the throats. Estimated: the roof and the bosses round the guides."""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
from sdfkit import *
VT=np.radians(19);VQ,VH=19.27,219.66;EF=-81.6;EP=252.9;AX=np.array((0.,-np.sin(VT),np.cos(VT)))
GT=38.5                                              # lower end of the valve guide, along the stem from the seat: the stem is bare up to here in the photo
def curve(sg,n=70):
    from scipy.interpolate import PchipInterpolator as PC
    #      q      u     h      ru    rh
    T=np.array([(-92.,7.,252.9,14.,14.),(-81.6,7.,252.9,14.,14.),(-72,7.8,252.7,14.3,14.1),(-62,10.0,252.2,14.6,14.3),(-52,13.3,251.0,14.4,14.5),(-43,16.5,248.9,13.8,14.3),(-36,18.2,246.0,13.0,13.3),(-31,18.6,242.4,12.3,12.3),(-27.2,18.6,238.,12.3,12.3)])
    s=np.linspace(0,1,n);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(T[:,:3],axis=0),axis=1))];k/=k[-1];c=np.stack([PC(k,T[:,i])(s) for i in range(5)],1);c[:,1]*=sg;return c
def port(h=.55,only=None):
    lo=(-36,-96,209);P,lo,n=grid(lo,(36,-4,272),h);u,q,z=P[...,0],P[...,1],P[...,2];half=u[:,0,0]
    arms=[]
    for sg in(1,-1):
        c=curve(sg);d=np.full(u.shape,1e3,'f4')
        for a in c:
            e=P-np.array((a[1],a[0],a[2]),'f4');d=np.minimum(d,np.sqrt(e[...,0]**2+e[...,1]**2+e[...,2]**2)-np.float32(a[3]))
        arms.append(d)
    b=smin(arms[0],arms[1],7.)
    # the oval mouth runs into the fork: width, middle and half height along q; nothing may stand out past the oval at the flange
    from scipy.interpolate import PchipInterpolator as PC;Q1=q[0,:,0];I=lambda *y:PC([-97,-81.6,-70,-58,-46,-38,0],[*y,y[-1]])(Q1).astype('f4')[None,:,None]
    w,zc,r=I(7,7,8.4,10.8,13.5,15),I(252.9,252.9,252.6,251.9,250.6,249.4),I(14,14,14.3,14.7,15.2,15.)
    st=np.hypot(np.maximum(np.abs(u)-w,0),z-zc)-r;e=np.hypot(np.maximum(np.abs(u)-w,0),np.maximum(np.abs(z-zc)-2.,0))-r+2.;st=np.where(q>-60,st+(np.minimum(e,st)-st)*np.clip((q+60)/14,0,1),st)
    b=smin(b,smax(st,q+47.,7.),5.)
    g=np.clip(q+81.6,0,None);b=smax(b,np.hypot(np.maximum(np.abs(u)-7.-.55*g,0),z-EP+.045*g)-14.-.07*g-np.clip(g-38,0,None)*3,.8)
    # roof over the throats: the outer wall bends down behind the stems
    for sg in(1,-1):
        v=np.array((sg*18.6,-VQ,VH));r=P-v.astype('f4');s=r@AX.astype('f4');rr=np.sqrt(np.maximum((r*r).sum(-1)-s*s,0))
        dome=np.sqrt(rr*rr+np.maximum(s-31.,0)**2*1.9)-12.3
        bore=np.maximum(np.where(s>31,dome,rr-12.3),-4-s);b=smin(b,bore,1.6)
        boss=np.maximum(rr-np.interp(s,[GT-2,GT+9],[7.2,10.5]).astype('f4'),GT-s);b=smax(b,-boss,2.4)
    # round edge at the seats is cut by the seats themselves; the flange end stays open
    return b.astype('f4'),lo,h,n
def solid(nt=9000,h=.55):
    b,lo,h,n=port(h);m=polish(mesh(b,lo,h,n),b,lo,h,n);return m if nt is None else decimate(m,nt)
if __name__=='__main__':
    import time;t=time.time();m=solid(None);print(len(m.faces),m.is_watertight,m.bounds.round(1).tolist(),round(m.volume/1e3,1),round(time.time()-t,1));m.export('work/port_raw.stl')
