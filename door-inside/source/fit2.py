from cam import *
exec(open('fit.py').read().split("P3=[")[0].split("from cam import *")[1])
def edgeR(vals): 
    o=[]
    for v in vals:
        w=d.section([0,0,1],[0,0,v]).vertices; e=w[w[:,1]>w[:,1].max()-1.5]; e=e[e[:,0]<=np.median(e[:,0])+20]; o.append(e.mean(0))
    return np.array(o)
rear=edgeR(np.linspace(305,700,50))
def pj(p,P,c=(768,1024)):
    P=np.atleast_2d(P)-[740,1385,560]; q=R.from_rotvec(p[:3]).apply(P)+p[3:6]; return np.c_[p[6]*q[:,0]/q[:,2]+c[0],p[6]*q[:,1]/q[:,2]+c[1]]
C2=(1024,682.5)
bB=np.array([(330,1190),(500,1183),(690,1172),(900,1160),(1100,1150),(1400,1142),(1700,1130),(1855,1123)])*K
rB=np.array([(122,520),(150,650),(185,790),(205,860),(240,975),(275,1080),(303,1175)])*K
c2=lambda x,y:((x/1.9+540)/K,(y/1.9+880)/K)
N=['bez_ft','bez_fb','bez_rb','bez_rt','pk1','pk2','pk3','em_f','em_rt','em_rb','lat_hi','lat_lo','cap']
A=np.array([c2(385,330),c2(525,330),c2(535,570),c2(385,572),(1228,655),(1178,1015),(1130,1325),c2(1165,1165),c2(950,1395),c2(1120,1370),c2(558,1515),c2(636,1545),c2(215,1500)])*K
B=np.array([(1180,522),(1180,640),(1010,642),(1015,517),(1580,1088),(1190,1098),(758,1115),(560,1122),(362,1008),(368,1130),(240,712),(246,771),(207,428)])*K
def cv(p,c,o,cc=(768,1024)):
    q=pj(p,c,cc); return cKDTree(np.vstack([q[:-1]+(q[1:]-q[:-1])*k for k in np.linspace(0,1,8)])).query(o)[0]
X0=np.array([[668,1305,690],[668,1305,622],[668,1405,622],[668,1405,690],[730,1100,350],[730,1400,350],[730,1680,350],[720,1780,350],[720,1840,400],[740,1840,350],[715,1935,640],[715,1935,580],[660,1920,745]],float)
def res(x):
    a,b,X=x[:7],x[7:14],x[14:].reshape(-1,3)
    return np.r_[cv(a,fr,top),cv(a,bot,rgt),cv(b,bot,bB,C2),cv(b,rear,rB,C2),(pj(a,np.array([(773,825,300),(776,1847,300)]))-np.array([(1353,293),(1149,1557)])*K).ravel(),
      (pj(b,[(776,1847,300)],C2)-np.array([(310,1191)])*K).ravel(),(a[6]-1560)/60,(b[6]-1700)/200,(pj(a,X)-A).ravel()*.7,(pj(b,X,C2)-B).ravel()*.7,(X[:,0]-X0[:,0])/60]
a0=np.load('cam.npy'); best=None
Rb=np.array([[0,-1.,0],[0,0,-1],[1,0,0]])
for yaw in(-.5,-.25,0,.25,.5):
    r=(R.from_euler('y',yaw)*R.from_matrix(Rb)).as_rotvec()
    s=least_squares(res,np.r_[a0,r,0,0,1500,1700,X0.ravel()],x_scale=np.r_[[.05]*3,[50]*3,50,[.05]*3,[50]*3,50,[20]*39],loss='soft_l1',f_scale=5,max_nfev=150)
    print(yaw,round(s.cost,1),s.x[7:14].round(2),flush=True)
    if best is None or s.cost<best.cost: best=s
a,b,X=best.x[:7],best.x[7:14],best.x[14:].reshape(-1,3); np.savez('cam2.npz',a=a,b=b,X=X)
r=res(best.x);print('skin A',r[:16].round(1),'B',r[16:31].round(1)); ea=np.hypot(*(pj(a,X)-A).T);eb=np.hypot(*(pj(b,X,C2)-B).T)
for n,x,i,j in zip(N,X,ea,eb): print(n,x.round(0),i.round(1),j.round(1))
print('f',a[6],b[6],'camA',(-R.from_rotvec(a[:3]).inv().apply(a[3:6])+[740,1385,560]).round())
