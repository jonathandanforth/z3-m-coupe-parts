import contextlib,io,sys
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('j2.py').read().rsplit("if __name__=='__main__':",1)[0])
from pose import PIV
def newplace(w):
    y=w[n0+5:n0+11]; wh=w[n0+11:n0+18]; X,n=torus(wh); cw=mid+wh[:3]
    Rc=rot(y[:3])@PL[:3,:3]; t=(toc(np.zeros((1,3)))[0]-PIV)@rot(y[:3]).T+PIV+y[3:6]   # covers' frame in the camera world
    v=np.cross(n,ax); s_=np.linalg.norm(v); Q=rot(v/s_*np.arcsin(s_)) if s_>1e-9 else np.eye(3)   # turn the fitted wheel onto the interior's wheel
    T=np.eye(4); T[:3,:3]=Q@Rc; T[:3,3]=Q@(t-cw)+mid-SH; return T
A_=lambda n:(round(float(np.degrees(np.arctan2(n[0],n[1]))),2),round(float(np.degrees(np.arcsin(n[2]))),2))
if __name__=='__main__':
    LR=np.array((254.3389,1148.2753,669.1128)); LA=np.array((-0.6725,0.7096,0.2128)); np.set_printoptions(precision=2,suppress=True)
    for f in sys.argv[1:]:
        w=np.load(f); Jn.CUR[:]=w[n0:n0+5]; s,_=Jn.split(w[:n0]); T=newplace(w); D=T@np.linalg.inv(PL); rv=np.degrees(cv2.Rodrigues(D[:3,:3])[0].ravel()); c0=np.array([0,60,0,1.])
        al=np.linspace(0,2*np.pi,49)[:-1]; H=BRs(s,al) if 0 else s.rs(s.hu+s.hr*np.cos(al),np.maximum(s.hv+s.hr*np.sin(al),-.99*float(s.dR(s.hu)))); H=H@T[:3,:3].T+T[:3,3]; Ho=s.rs([s.hu],[s.hv])[0]@T[:3,:3].T+T[:3,3]
        print(f,'axis',A_(T[:3,1]),'turn from 5.7',rv,'shift at u60',((T-PL)@c0)[:3],'| hole centre - lock rim: along lock axis',round(float((Ho-LR)@LA),1),'across',((Ho-LR)-LA*((Ho-LR)@LA)).round(1)); q=(LR-T[:3,3])@T[:3,:3]; print('   lock rim in covers frame',q,'hole u v',round(s.hu,1),round(s.hv,1))
