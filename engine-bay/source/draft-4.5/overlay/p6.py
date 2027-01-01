"""photo 6 of the taken-apart S52: pose of the A/C tensioner pulley (70 mm across, 24.5 wide, rim 0.8) and planes behind it"""
import numpy as np
from scipy.optimize import least_squares
z=lambda p:np.array(p,float)/4+np.array((40,580))
fr=z([(128,380),(150,290),(215,185),(310,115),(430,88),(540,100),(630,150),(680,220),(693,300),(160,470),(210,540)])
re=z([(775,390),(755,470),(700,545),(615,610),(765,300),(730,235)])
W,H=1536,2048;f=1540.;c0=np.array((W/2,H/2))
def basis(n):
    n=n/np.linalg.norm(n);a=np.cross(n,(0,1,0.));a/=np.linalg.norm(a);return a,np.cross(n,a),n
def prj(P):return f*P[...,:2]/P[...,2:]+c0
def circ(v,h,R):
    a,b,n=basis(np.r_[v[3:5],1.]);t=np.linspace(0,2*np.pi,400);return prj(v[:3]+h*n+R*(np.cos(t)[:,None]*a+np.sin(t)[:,None]*b))
def dist(px,p):
    d=((px[:,None]-p)**2).sum(-1);i=d.argmin(1);q=p[i];t=p[(i+1)%len(p)]-p[i-1];s=(px-q)[:,0]*t[:,1]-(px-q)[:,1]*t[:,0];return s/np.linalg.norm(t,axis=1)
def res(v):return np.r_[dist(fr,circ(v,0,34.2)),dist(re,circ(v,24.5,35))]   # n points away from the camera (into the part)
best=None
for a in(-.8,0,.8):
    for b in(-.8,0,.8):
        s=least_squares(res,np.array(((142-c0[0])/f*770,(658-c0[1])/f*770,770,a,b)),x_scale=(10,10,50,.1,.1))
        if best is None or s.cost<best.cost:best=s
v=best.x;
def ondepth(px,h):
    a,b,n=basis(np.r_[v[3:5],1.]);d=np.c_[(np.atleast_2d(px)-c0)/f,np.ones(len(np.atleast_2d(px)))];o=v[:3]+h*n;t=(o@n)/(d@n);q=d*t[:,None]-o;return np.c_[q@a,q@b]
def to(P):
    a,b,n=basis(np.r_[v[3:5],1.]);P=np.atleast_2d(np.asarray(P,float));return prj(v[:3]+P[:,:1]*a+P[:,1:2]*b+P[:,2:]*n)
if __name__=='__main__':
    print(v.round(3),'rms',np.sqrt((res(v)**2).mean()).round(2));a,b,n=basis(np.r_[v[3:5],1.]);print(a.round(2),b.round(2),n.round(2))
    print(res(v).round(1))
    for nme,p in dict(boltcyl=(375,600),cylBack=(560,900),earF=(768,650),lowF=(430,1480),lowBack=(765,1840),hexL=(160,1370),engF=(1125,585),engB=(1250,770),flF=(1000,1250),flL=(690,1650),top=(840,150),r1=(880,480),r2=(955,930),arm=(1300,1240),armL=(1390,1300),armB=(960,1690),dark=(200,1120),fork=(660,950),bA=(430,1000),bB=(200,1260)).items():print(nme,*[(h,ondepth(z(p),h)[0].round(0).tolist()) for h in(-20,0,30,60,100)])
