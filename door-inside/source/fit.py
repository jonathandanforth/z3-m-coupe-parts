from cam import *
d=trimesh.load('m/Door_left.stl'); 
def edge(ax,sign,vals):  # outer hem edge of skin
    o=[]
    for v in vals:
        n=[0,0,0];n[ax]=1;q=[0,0,0];q[ax]=v;s=d.section(n,q)
        if s is None: continue
        w=s.vertices; b=2 if ax==1 else 1; e=w[w[:,b].min()+1.5>w[:,b]] if sign<0 else w[w[:,b].max()-1.5<w[:,b]]; e=e[e[:,0]<=np.median(e[:,0])+20]; o.append(e.mean(0))
    return np.array(o)
bot=edge(1,-1,np.linspace(828,1845,60)); fr=edge(2,-1,np.linspace(302,770,50))
top=np.array([(680,268),(770,262),(850,263),(1000,268),(1150,278),(1300,290),(1350,293)])*K
rgt=np.array([(1353,293),(1341,400),(1327,480),(1290,680),(1250,900),(1213,1130),(1190,1300),(1165,1470),(1150,1555)])*K
P3=[(773,825,300,1353,293,2),(776,1847,300,1149,1557,2),(690,1944,770,560,1668,.5),(690,900,800,612,400,.4),(690,1900,800,548,1630,.6),(743,1930,606,838,1655,.8)]
P3=np.array(P3,float)
def res(p,full=0):
    r=[]
    for c,o in((fr,top),(bot,rgt)):
        q=proj(p,c); t=cKDTree(np.vstack([q[:-1]+(q[1:]-q[:-1])*k for k in np.linspace(0,1,12)])); r.append(t.query(o)[0])
    q=proj(p,P3[:,:3])-P3[:,3:5]*K; 
    if full: print('pts',q.round(1).tolist(),'curves',[x.round(1).tolist() for x in r])
    return np.r_[r[0],r[1],(q*P3[:,5:6]).ravel(),(p[6]-1560)/40]
best=None
for a in(-.3,0,.3):
  for b in(-.3,0,.3):
    r0=(R.from_euler('xyz',[a,b,-.08])*R.from_matrix(R0)).as_rotvec()
    s=least_squares(res,np.r_[r0,(200,-20,1500),1560],x_scale=[.05]*3+[50]*3+[50],loss='soft_l1',f_scale=6)
    if best is None or s.cost<best.cost: best=s
    print(a,b,round(s.cost,1),s.x.round(3))
np.save('cam.npy',best.x);res(best.x,1)
C=-R.from_rotvec(best.x[:3]).inv().apply(best.x[3:6])+[740,1385,560];print('camera at',C)
