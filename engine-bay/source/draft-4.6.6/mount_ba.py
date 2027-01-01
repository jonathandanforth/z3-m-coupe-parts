# size of the rubber mount 11812283798 from two shop photos; scale = the M10 threads
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
t=np.linspace(0,2*np.pi,121)[:-1]
circ=lambda r,z:np.c_[r*np.cos(t),r*np.sin(t),np.full(120,z)]
C0={1:(865,693),2:(769,600)}
def proj(c,i,P):
    R=Ro.from_rotvec(c[:3]).as_matrix();Q=P@R.T+[c[3],c[4],c[5]];s=c[6]
    return np.c_[C0[i][0]+s*Q[:,0]/Q[:,2]*1000,C0[i][1]+s*Q[:,1]/Q[:,2]*1000]
# radii: Rt top plate, Rl ledge, Rc cylinder, Rf flange, Rp bottom plate; heights from the bottom plate's face
N=['H','Rt','Rl','zl','Rc','zc','Rf','zf','Rp','zp','L1','L2','px','py','pa','ex','ey']
x0=np.array([70,24,37,58,46,42,51,10,40,3,38,24,0,0,0,0,0],float)
def model(x):
    q=dict(zip(N,x[:17]));c1=x[17:24];c2=x[24:31];r=[];nm=[]
    def a(n,v,w,s=3):r.append((v-w)/s);nm.append((n,round(v,1),w))
    def ext(c,i,rad,z,lab,**k):
        p=proj(c,i,circ(rad,z))
        for kk,w in k.items():a(f'{i}{lab}{kk}',dict(l=p[:,0].min(),r=p[:,0].max(),t=p[:,1].min(),b=p[:,1].max())[kk],w)
    H=q['H']
    ext(c1,1,q['Rt'],H,'top',l=578,r=1052,t=314,b=531);ext(c1,1,q['Rl'],q['zl'],'ledge',l=460,r=1172,b=688);ext(c1,1,q['Rc'],q['zc'],'cyl',l=372,r=1268,b=868)
    ext(c1,1,q['Rf'],q['zf'],'fl',l=330,r=1326,b=1158)
    ax=lambda c,i,z:proj(c,i,np.array([[q['ex']*(z<2),q['ey']*(z<2),z]],float))[0]
    for c,i,z,w in((c1,1,H+q['L1']-2.5,(805,203)),(c1,1,H+1,(812,420)),(c1,1,-q['L2'],(775,1203)),(c2,2,-q['L2'],(1086,655)),(c2,2,-1,(925,632)),(c2,2,H+q['L1'],(213,505)),(c2,2,H+q['L1']-14,(300,505))):
        p=ax(c,i,z);a(f'{i}ax{z:.0f}x',p[0],w[0],4);a(f'{i}ax{z:.0f}y',p[1],w[1],4)
    def wid(c,i,z,w,lab):
        o=np.array([q['ex'],q['ey'],0])*(z<2);e=proj(c,i,circ(5,z)+o);b=proj(c,i,np.array([[0,0,z-3],[0,0,z+3.]])+o);d=b[1]-b[0];d/=np.linalg.norm(d);n=np.array([-d[1],d[0]]);a(f'{i}w{lab}',np.ptp(e@n),w,1.5)
    wid(c1,1,H+4,97,'base');wid(c1,1,H+q['L1']-6,97,'tip');wid(c2,2,-q['L2']+4,86,'s');wid(c2,2,H+q['L1']-8,86,'u')
    ext(c2,2,q['Rp'],0,'pl',b=918,r=1112,l=752);ext(c2,2,q['Rp'],0,'pl2',t=208);ext(c2,2,q['Rf'],q['zf'],'fl',t=84,b=1033);ext(c2,2,q['Rc'],q['zc'],'cyl',t=127)
    P=proj(c2,2,np.array([[q['px'],q['py'],0],[q['px'],q['py'],-5.]]));a('pinx',P[1,0],1087,4);a('piny',P[1,1],463,4);a('pinbx',P[0,0],1050,6);a('pinby',P[0,1],478,6)
    s=c1[6:7]/1;r+=[(c1[5]-500)/300,(c2[5]-500)/300,x[14]]
    return np.array(r),nm,q
best=None
def fr(z,roll):
    z=np.array(z,float);z/=np.linalg.norm(z);a=np.cross(z,[0.3,.5,.8]);a/=np.linalg.norm(a);b=np.cross(z,a);R=np.c_[a,b,z];return Ro.from_matrix(R@Ro.from_euler('z',roll).as_matrix()).as_rotvec()
lo=np.full(31,-np.inf);lo[:12]=[40,15,20,20,30,15,35,2,25,0,15,10];hi=np.full(31,np.inf);hi[:12]=[95,40,50,90,60,80,70,30,55,10,60,45]
for roll in(0,3.14):
  for sx in(0,1.57,3.14,4.7):
      c1=np.r_[fr((0,-.87,-.45),sx),0,20,500,2*4.9*.5];c2=np.r_[fr((-.8,-.15,.5),roll),20,0,500,2*4.5*.5]
      f=least_squares(lambda x:model(x)[0],np.r_[x0,c1,c2],loss='soft_l1',max_nfev=300,x_scale='jac',bounds=(lo,hi))
      if best is None or f.cost<best.cost:best=f
      print(roll,sx,round(f.cost,1))
r,nm,q=model(best.x);print({k:round(v,1) for k,v in q.items()});print('ecc',np.hypot(q['ex'],q['ey']).round(1),'pin to stud',np.hypot(q['px']-q['ex'],q['py']-q['ey']).round(1),'pin dist',np.hypot(q['px'],q['py']).round(1),'dist',best.x[22].round(0),best.x[29].round(0));print([ (n,v,w) for n,v,w in nm if abs(v-w)>5])
