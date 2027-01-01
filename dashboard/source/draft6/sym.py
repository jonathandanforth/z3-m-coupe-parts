import numpy as np,cv2
from scipy.optimize import least_squares
PR=dict(end_front=((141,733),(1808,655),3),end_rear=((146,636),(1777,580),6),out_tip=((208,690),(1748,622),4),out_top=((341,632),(1640,584),7),out_bot=((303,695),(1690,632),7),
 open_to=((152,740),(1803,660),5),open_bo=((166,838),(1787,745),6),open_bi=((340,822),(1688,744),8),low_out=((185,862),(1770,768),4),pad=((942,698),(1237,697),4),stalk=((937,862),(1246,838),8),vsill=((942,790),(1235,781),5),openlip=((942,706),(1238,700),6),joint=((655,503),(1319,484),4),slot=((830,489),(1166,484),6))
n=list(PR); L=np.array([PR[k][0] for k in n],float);R_=np.array([PR[k][1] for k in n],float);S=np.array([PR[k][2] for k in n],float)
def proj(rt,X,f): c=X@cv2.Rodrigues(rt[:3])[0].T+rt[3:6]; return np.c_[f*c[:,0]/c[:,2]+1024,f*c[:,1]/c[:,2]+768]
W=1340.
def unpack(p): X=p[6:].reshape(-1,3).copy(); return p[:6],X
def res(p,f):
    rt,X=unpack(p); M=X*[-1,1,1]; r=np.r_[((proj(rt,X,f)-L)/S[:,None]).ravel(),((proj(rt,M,f)-R_)/S[:,None]).ravel()]
    e=n.index('end_front'); return np.r_[r,(X[e,0]-W/2)/.5,X[e,1:]/1.,(X[n.index('pad'),2]-0)/1. if 0 else rt[0]*0, (X[:,1:]).ravel()/2000]
# dash frame: X car-left, Y rearward (toward camera), Z up. camera x right = -X
R0=np.array([[-1,0,0],[0,.5,-.86],[0,-.86,-.5]]) # rows: cam axes in dash frame
R0=np.array([[-1.,0,0],[0,.55,-.835],[0,-.835,-.55]]);print(np.linalg.det(R0))
if __name__=="__main__":
  for f in(1450,1540,1612,1700):
      rv=cv2.Rodrigues(R0)[0].ravel(); X0=np.zeros((len(n),3)); 
      for i in range(len(n)): X0[i,0]=(1.0*(R_[i,0]-L[i,0]))/2*.8
      p0=np.r_[rv,-60,-100,1350,X0.ravel()]
      r=least_squares(res,p0,args=(f,),loss='soft_l1',max_nfev=600); rt,X=unpack(r.x); print('f',f,'cost',round(r.cost,2),'t',rt[3:6].round(),'dist')
      if f==1612: B=r.x
  rt,X=unpack(B); R=cv2.Rodrigues(rt[:3])[0]; print(R.round(3))
  a=proj(rt,X,1612)-L;b=proj(rt,X*[-1,1,1],1612)-R_
  for k,x,i,j in zip(n,X,a,b): print(k,x.round(),i.round(1),j.round(1), 'depth L/R',round(float((R@x+rt[3:6])[2])),round(float((R@(x*[-1,1,1])+rt[3:6])[2])))
  np.save('symcam.npy',B)
