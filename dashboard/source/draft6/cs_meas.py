from ovl import *
import pickle,skp
p=pickle.load(open('work/ov/cs_cam.pkl','rb')); S={k:np.array([-v[0],v[1],v[2]]) for k,v in skp.C.items()}
def plane(*P): P=np.array(P); c=P.mean(0); return c,np.linalg.svd(P-c)[2][2]
gp=plane((65.2,1129.5,633.3),(-65.2,1129.5,633.3),(65.2,1150.2,570.5),(-65.2,1150.2,570.5))
lp=plane((101,1166,540),(-101,1166,540),S['RS1'],S['RS10'],S['RS2'],S['RS3']); print('lower plane rms',np.abs((np.array([S[k] for k in('RS1','RS10','RS2','RS3')])-lp[0])@lp[1]).round(1))
def on(uv,pl): d=ray(p,uv); return p[3:6]+d*(((pl[0]-p[3:6])@pl[1])/(d@pl[1]))[:,None]
def ell(name,E,pl):
    a=on(E,pl); u=np.array([1.,0,0]); v=np.cross(pl[1],u); q=np.c_[(a-pl[0])@u,(a-pl[0])@v]; A=np.c_[2*q,np.ones(len(q))]; s=np.linalg.lstsq(A,(q**2).sum(1),rcond=None)[0]; r=np.sqrt(s[2]+s[:2]@s[:2]); print(name,'centre X',s[0].round(1),'dia',(2*r).round(1),'fit',(np.linalg.norm(q-s[:2],axis=1)-r).round(1))
ell('small hole 1',[(616,450),(877,500),(715,311),(775,671),(842,390),(660,600)],gp)
ell('small hole 2',[(284,690),(636,750),(450,530),(490,937),(590,590),(330,850)],gp)
ell('ring 1 outer',[(397,100),(722,60),(565,290),(690,200),(460,230)],gp); ell('ring 1 inner',[(415,60),(700,60),(575,270),(680,180)],gp)
ell('ring 2 outer',[(408,230),(200,528),(60,470),(370,400),(385,120)],gp)
c=on([(805,800),(725,890),(900,1080),(978,987)],lp); print('seat switch frame',np.linalg.norm(c[0]-c[1]).round(1),np.linalg.norm(c[2]-c[3]).round(1),np.linalg.norm(c[1]-c[2]).round(1),np.linalg.norm(c[0]-c[3]).round(1))
c=on([(600,1030),(503,1130),(675,1337),(795,1200)],lp); print('slot',np.linalg.norm(np.diff(c,axis=0),axis=1).round(1))
ell('lighter face',[(955,770),(1085,770),(1025,692),(1010,860)],(lp[0]+ (lp[1] if lp[1][2]>0 else -lp[1])*14,lp[1]))
# pulled switch: assume its bezel is as long as the slot's frame
print('row tops',on([(805,800),(705,905),(600,1025),(480,1150),(345,1290)],lp).round(1).tolist())
print('panel seam',on([(962,578),(82,1485)],lp).round(1).tolist(),'lighter',on([(955,860)],lp).round(1).tolist())
