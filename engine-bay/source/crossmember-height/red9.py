"""Photo from below of a complete car: engine (oil pan bolts, toothed ring of the crank pulley) against the middle of the front crossmember. Result: height h of the plate's underside at the holes, master heights."""
import sys,numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
L=np.array([1396,587,1421,596,1448,605.5,1475.5,612,1507,613,1539,611,1571,607,1600,600.5,1628,593],float).reshape(-1,2)
HY=sys.argv[1] if len(sys.argv)>1 else 'B';SE=float(sys.argv[2]) if len(sys.argv)>2 else 8.;K=float(sys.argv[3]) if len(sys.argv)>3 else 4.;USE=sys.argv[4] if len(sys.argv)>4 else 'bolts,ring'
PB=dict(A=((-65,-143,206),(-67,-81,202)),B=((-46,-208,237),(-65,-143,206)))[HY]
PP=[((110.5,31,0),(1047,203.5)),((0,39,0),(1361.5,156)),((-110.5,31,0),(1703,155)),((135.3,66,-8.5),(932.5,129.5)),((-135.3,66,-8.5),(1772.5,66)),((217,64,-5),(720.5,135.5)),((-217,64,-5),(2055,28.5))]
ax=np.array([0,-1,.0501]);ax/=np.linalg.norm(ax);cc=np.array([-6.,-287.,335.5+.0501*(287+75)])   # toothed ring: centre on the crank axis, rear or front edge below
e1=np.array([1.,0,0]);e2=np.cross(ax,e1)
def proj(c,X):
    X=np.atleast_2d(X);R=Ro.from_rotvec(c[:3]).as_matrix();q=(X-c[3:6])@R.T;a=q[:,0]/q[:,2];b=q[:,1]/q[:,2];s=1+c[7]*(a*a+b*b);return np.c_[1468+c[6]*a*s,c[8]+c[6]*b*s]
FZ=float(sys.argv[5]) if len(sys.argv)>5 else 208.
t=np.linspace(0,2*np.pi,721)
def ring(c,d,y):
    C=cc+ax*((-y-287.)/1)*1+d;P=C+96.8*(np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2);p=proj(c,P);i=np.hypot(*(L[:,None]-p[None]).transpose(2,0,1)).argmin(1);tn=np.roll(p,-1,0)-p;tn=tn[i]/np.linalg.norm(tn[i],axis=1)[:,None];e=L-p[i];return e[:,0]*-tn[:,1]+e[:,1]*tn[:,0]
S=np.array([.1,.1,.1,100,100,100,300,.05,300])
def parts(x,YR):
    c=x[:9]*S;h,dY,kz,ky,fz,ey,ez,ex=x[9:17]*10;r={}
    r['plate']=np.array([proj(c,np.array(a)+[0,dY,h])[0]-m for a,m in PP])
    r['rack']=np.array([proj(c,[s*117,ky+dY,kz])[0]-m for s,m in((1,(1073,300.5)),(-1,(1735,258)))])
    r['FB']=proj(c,[-395,-68,fz])[0]-np.array([2545,130.])
    d=np.array([ex,ey,ez]);r['bolts']=np.array([proj(c,np.array(a)+d)[0]-m for a,m in zip(PB,((1627,535),(1664,418)))]);r['ring']=ring(c,d,YR);return c,(h,dY,kz,ky,fz,ey,ez,ex),r
def fit(YR,fz=None):
    def f(x):
        c,v,r=parts(x,YR);h,dY,kz,ky,fz_,ey,ez,ex=v
        o=[r['plate'].ravel()/K,r['rack'].ravel()/K,r['FB']/K]+[r[k].ravel()/K for k in USE.split(',') if k]
        pr=[dY/3,(ky+17)/5,ey/SE,ez/SE,ex/4,(c[7]-.01)/.02,(c[8]-714)/200,(c[6]-2170)/170,(fz_-FZ)/6]
        return np.concatenate(o+[np.array(pr)])
    b=None
    for h0 in(13.,10.):
        x0=np.r_[np.array([.27,-1.645,2.578,-180,440,-470,2170,.01,714])/S,h0,0,h0,-1.7,21,0,0,0]
        s=least_squares(f,x0,loss='soft_l1',x_scale='jac',max_nfev=800)
        if b is None or s.cost<b.cost:b=s
    sd=np.sqrt(np.diag(np.linalg.pinv(b.jac.T@b.jac)));return b,sd
if __name__=='__main__':
    for YR in(-236,-240):
        b,sd=fit(YR);c,v,r=parts(b.x,YR)
        print(HY,'SE',SE,'K',K,USE,'ring Y',YR,'cost',round(b.cost,2),'h',round(v[0],1),'+-',round(sd[9]*10,1),'rack bolt z',round(v[2],1),'FB z',round(v[4],1),'+-',round(sd[13]*10,1),'engine d(y,z,x)',np.round(v[5:],1),'cam',c[3:].round(2).tolist())
    print({k:np.round(q,1).tolist() for k,q in r.items()});np.save('red8.npy',b.x)
