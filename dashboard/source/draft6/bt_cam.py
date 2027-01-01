from ovl import *
import pickle
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
K=1.024
nr=np.array([0,.948,.318]); ur=np.array([1.,0,0]); vr=np.cross(nr,ur); vr=vr if vr[2]>0 else -vr
ns=np.array([0,.299,.954]); vs=np.array([0,-.954,.299])  # up the panel (toward the dash)
C2=np.array([0,1150.2,570.5]); D=54.8
ell={0:[(245,330),(1143,330),(330,40),(1075,60),(695,748),(400,620),(1010,600)],-1:[(62,380)],1:[(1288,250),(1500,585)]}
F=[[(80,1045),(440,1003),(548,1690),(180,1745)],[(493,990),(860,945),(960,1605),(590,1672)],[(893,925),(1250,880),(1345,1535),(985,1590)]]
hole=[(574,1161),(832,1161),(703,1028),(703,1293),(612,1068),(795,1255)]
def cam(q,X):
    M=R.from_rotvec(q[:3]).as_matrix(); Y=(X-q[3:6])@M.T; return np.c_[768+q[6]*Y[:,0]/Y[:,2],1024+q[6]*Y[:,1]/Y[:,2]]
def back(q,uv,c,n):
    M=R.from_rotvec(q[:3]).as_matrix(); d=np.c_[(uv[:,0]-768)/q[6],(uv[:,1]-1024)/q[6],np.ones(len(uv))]@M; return q[3:6]+d*(((c-q[3:6])@n)/(d@n))[:,None]
def res(q,full=False):
    r=[]; global ns,vs; t=q[15]; ns=np.array([0,np.cos(t),np.sin(t)]); vs=np.array([0,-np.sin(t),np.cos(t)])
    for k,E in ell.items():
        c=C2+[-65.2*k,0,0]; P=back(q,np.array(E)*K,c,nr); r+=list((np.linalg.norm(P-c,axis=1)-D/2))
    x0,s0,w,h,p,hd,z0=q[7:14]
    o=np.array([0,1163.,543.])+0*ns  # seam between the two panels
    for i,f in enumerate(F):
        P=back(q,np.array(f)*K,o,ns); a=P[:,0]-(x0+p*i); b=(P-o)@vs-s0
        r+=list(a-np.array([w,-w,-w,w])/2)+list(b-np.array([h,h,-h,-h])/2)
    P=back(q,np.array(hole)*K,o,ns); a=P[:,0]-(x0+p); b=(P-o)@vs-s0-q[14]; r+=list(np.hypot(a,b)-hd/2)
    r+=[(q[6]-2400)/3000,z0/3]
    return np.array(r)
best=None
for d in(120,180,260,350):
  for tilt in(.3,.6,.9):
    for roll in(-.1,.2):
      look=np.array([0,-np.cos(tilt),-np.sin(tilt)]); xr=np.array([-1.,0,0]) if 0 else np.array([1.,0,0]); 
      # viewer faces forward (-Y): image right = car's right = -X
      for xr in(np.array([-1.,0,0]),):
        yd=np.cross(look,xr); M=np.array([xr,yd,look]); M=R.from_euler('z',roll).as_matrix()@M
        if np.linalg.det(M)<0: continue
        q0=np.r_[R.from_matrix(M).as_rotvec(),np.array([0,1150,585])-look*d,2000,26,0,22,40,-26,16,0,9,.9]
        s=least_squares(res,q0,loss='linear',bounds=(np.r_[-9*np.ones(3),-300,1000,560,900,-30,-40,17,30,-32,12,-8,4,.2],np.r_[9*np.ones(3),300,1700,1200,5000,60,60,30,50,-20,22,8,14,1.6]),x_scale=np.r_[.05*np.ones(3),20*np.ones(3),300,np.ones(8)*3,.1],max_nfev=400)
        if best is None or s.cost<best.cost: best=s
q=best.x; print('cost',best.cost); print('f',q[6].round(),'pos',q[3:6].round()); print('x0 s0 w h pitch hole z0 holeoff',q[7:].round(2)); print(res(q).round(2))
print('tilt of switch panel deg',np.degrees(q[15]),'gauge',18.5)
pickle.dump(q,open('work/ov/bt_cam.pkl','wb'))
