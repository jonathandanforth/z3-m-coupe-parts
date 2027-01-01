exec(open('wheel.py').read().split("A=np.radians(")[0])
s=1.024
O=s*np.array([(322,560),(330,430),(370,310),(440,190),(540,95),(640,30),(1180,25),(1290,90),(1390,180),(1470,300),(1515,420),(1530,560),(1505,700),(1440,850),(1350,960),(1260,1030),(340,720),(395,850),(470,960),(570,1050)],float)
pts=np.array([bs,ms]); up_=s*np.array([(942,526),(937,998)])
def res(q,c,full=0):
    h=proj(c,pose(q,rs)); H=h[ConvexHull(h).vertices]; seg=np.roll(H,-1,0)-H; r=[]
    for p in O:
        t=np.clip(((p-H)*seg).sum(1)/(seg**2).sum(1),0,1); d=H+seg*t[:,None]-p; r+=list(d[np.linalg.norm(d,axis=1).argmin()])
    e=proj(c,pose(q,pts))-up_
    return np.r_[r,e.ravel()*2] if not full else (np.linalg.norm(np.array(r).reshape(-1,2),axis=1).round(0),e.round(1))
for lab in ('left_k0','left_kfree','left_all'):
    c=pickle.load(open(f'work/ov/sw_{lab}.pkl','rb'))
    r=least_squares(lambda q:np.r_[res(q,c),q*[.02,.02,.02,.5,.5,.02]],np.zeros(6),x_scale=[5,5,5,1,1,2],diff_step=1e-2)
    print(lab,'dx dz daxis pitch yaw roll',r.x.round(1),*res(r.x,c,1)); pickle.dump(r.x,open(f'work/ov/wheel_sw_{lab}.pkl','wb'))
