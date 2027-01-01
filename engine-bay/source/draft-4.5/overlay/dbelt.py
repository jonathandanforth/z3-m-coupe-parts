import sys;sys.path.insert(0,'work')
from dr import *
front=np.array([(1080,650),(1100,655),(1130,659),(1150,658),(1200,651),(1250,642),(1300,631),(1350,622),(1400,613)],float)
rear=np.array([(1100,617),(1120,620),(1150,621),(1175,617),(1300,595),(1350,588),(1390,580)],float)
def curve(cx,cz,R,crx,crz,Rc,F,U,h):
    a=np.array((cx,cz),float);b=np.array((crx,crz),float);d=b-a;D=np.linalg.norm(d);e=d/D;n=np.array((-e[1],e[0]));n=n if n[1]<0 else -n;k=(R-Rc)/D;w=e*k+n*np.sqrt(1-k*k)
    t0=np.arctan2(w[1],w[0]);th=np.linspace(t0+(1.9 if e[0]<0 else -1.9),t0,80);Q=np.r_[a+R*np.c_[np.cos(th),np.sin(th)],[a+R*w+(b+Rc*w-a-R*w)*s for s in np.linspace(0.01,1,80)]]
    q=Q[:,1]-P0[2];return np.c_[Q[:,0],P0[1]+q*U[1]/U[2],Q[:,1]]+h*F
def dist(px,cur):
    p=pj(cur);A,B=p[:-1],p[1:];o=[]
    for x in px:
        t=np.clip(((x-A)*(B-A)).sum(1)/(((B-A)**2).sum(1)+1e-9),0,1);dd=x-A-t[:,None]*(B-A);i=np.argmin((dd**2).sum(1));o.append(np.hypot(*dd[i])*np.sign(dd[i,1]))
    return o
if __name__=='__main__':
  for sl in(2.27,4.):
    F,U=ax(sl)
    for crz in(346,357):
        def res(s,full=1):return np.r_[dist(front,curve(s[0],s[1],s[2],-6,crz,70.6,F,U,s[3]+10.4)),dist(rear,curve(s[0],s[1],s[2],-6,crz,70.6,F,U,s[3]-10.4)),(s[2]-69.6)/8.]
        s=least_squares(res,(189,321,69.6,0));print(sl,crz,'pump',s.x.round(1),'rms',np.sqrt((s.fun**2).mean()).round(2),s.fun.round(1))
