from table import *
v=np.load('table.npy'); F1=v[0]*1000; K1=v[8]; R1,_=cv2.Rodrigues(v[1:4]); t1=v[4:7]*100
n=['A','B','C','D','bf','br','u1o','u1i','u2o','u2i','u3o','u3i','l1i','l2i','l3i','l3o','fu','fl','ru','rl','TL','BL','TR','BR','l1o','l2o']
g1=dict(C=(2531,843),D=(2525,358),bf=(304,587),br=(2489,619),u1o=(686,403),u1i=(832,551),u2o=(1052,416),u2i=(1189,557),u3o=(1425,448),u3i=(1545,567),l1i=(910,644),l2i=(1259,649),l3i=(1610,648),l3o=(1660,718),fu=(470,551),fl=(510,629),ru=(1880,577),rl=(1877,652),TL=(2270,452),BL=(2222,548),TR=(2466,452),BR=(2473,549))
g2=dict(B=(551,1301),C=(1926,1047),D=(1803,785),bf=(531,1130),br=(1849,925),u1o=(774,970),u1i=(885,1039),u2o=(999,940),u2i=(1103,1004),u3o=(1227,923),u3i=(1315,976),l1i=(945,1088),l2i=(1164,1056),l3i=(1375,1017),l3o=(1416,1062),fu=(643,1086),fl=(686,1131),ru=(1508,955),rl=(1528,1003),TL=(1699,853),BL=(1690,908),TR=(1811,838),BR=(1823,886),l1o=(995,1157),l2o=(1208,1111))
g2r=dict(B=(1657,781),C=(453,931),D=(446,694),bf=(1621,665),br=(486,810),u1o=(1412,606),u1i=(1368,668),u2o=(1243,632),u2i=(1194,684),u3o=(1053,669),u3i=(1010,715),l1i=(1342,715),l2i=(1164,742),l3i=(980,767),l3o=(957,803),fu=(1536,652),fl=(1520,693),ru=(840,745),rl=(833,790),l1o=(1313,774),l2o=(1140,792))
pts=[k for k in n if sum(k in g for g in(g1,g2,g2r))>=2]; ix={k:i for i,k in enumerate(pts)}; N=len(pts)
W2,H2=2016,1512
def cam(f,r,t,X,c,k=0): R,_=cv2.Rodrigues(r); Y=X@R.T+t; q=Y[:,:2]/Y[:,2:]; rr=(q**2).sum(1)[:,None]; return q*(1+k*rr)*f+c
def unpack(z): return z[:3*N].reshape(N,3)*100,z[3*N]*1000,z[3*N+1:3*N+7],z[3*N+7:3*N+13]
MIR=np.diag([1.,1,-1])
def obs(g): k=[q for q in pts if q in g]; return np.array([ix[q] for q in k]),np.array([g[q] for q in k],float),k
O1,O2,O3=obs(g1),obs(g2),obs(g2r)
def res(z):
    P,f,a,b=unpack(z); c2=np.array([W2/2,H2/2])
    e1=cam(F1,v[1:4],t1,P[O1[0]],np.array([W/2,H/2]),K1)-O1[1]
    e2=cam(f,a[:3],a[3:]*100,P[O2[0]],c2)-O2[1]; e3=cam(f,b[:3],b[3:]*100,P[O3[0]]@MIR,c2)-O3[1]
    return e1,e2,e3
def cost(z):
    e1,e2,e3=res(z); P=unpack(z)[0]; return np.r_[(e1/1.5).ravel(),(e2/1.5).ravel(),(e3/2.5).ravel(),(P[:,2].mean()-32)/1.,(z[3*N]-2.2)/1.]
if __name__=='__main__':
    # start: points on a plane 32 mm above the table
    C=-R1.T@t1; P0=np.zeros((N,3)); 
    for k,i in ix.items():
        if k in g1: d=R1.T@np.r_[(np.array(g1[k])-[W/2,H/2])/F1,1]; P0[i]=C+d*(32-C[2])/d[2]
    P0[ix['B']]=P0[ix['bf']]+[20,-62,-15]
    for k in('l1o','l2o'): P0[ix[k]]=P0[ix[k[:2]+'i']]+[10,-16,0]
    best=None
    for f0 in(1500,2200,3000):
        K=np.array([[f0,0,W2/2],[0,f0,H2/2],[0,0,1.]]); _,r2,t2=cv2.solvePnP(np.ascontiguousarray(P0[O2[0]]),np.ascontiguousarray(O2[1]),K,None); _,r3,t3=cv2.solvePnP(np.ascontiguousarray(P0[O3[0]]@MIR),np.ascontiguousarray(O3[1]),K,None)
        for fl in(0,1):
            z0=np.r_[P0.ravel()/100,f0/1000,r2.ravel(),t2.ravel()/100,r3.ravel(),t3.ravel()/100]; s=least_squares(cost,z0,loss='soft_l1',max_nfev=300)
            print(f0,s.cost,'f2',s.x[3*N]*1000,t2.ravel(),t3.ravel()); best=s if best is None or s.cost<best.cost else best; break
    z=best.x; np.save('ba.npy',z); P=unpack(z)[0]
    for o,e,nm in zip((O1,O2,O3),res(z),('g1','g2','g2r')): print(nm,'rms',np.sqrt((e**2).sum(1).mean()).round(2)); print({k:tuple(x) for k,x in zip(o[2],e.round(1).tolist())})
    for k in pts: print(k,P[ix[k]].round(1))
