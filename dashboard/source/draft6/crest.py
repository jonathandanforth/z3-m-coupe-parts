import sys; sys.argv=['x']
from ov6 import *
Q=dict(sw=[(1928,370),(1943,390),(1977,414),(2002,433),(2029,454),(2048,469)],sj=[(145,255),(170,240),(215,225),(260,202),(310,182),(350,170),(400,155),(450,142),(500,134),(575,127),(650,125)],ff=[(875,90),(877,65),(887,45),(905,32),(940,25)])
def ray(c,px):
    u=cv2.undistortPoints(np.array([[px]],float),np.array([[c[6],0,c[7]],[0,c[6],c[8]],[0,0,1.]]),np.array([c[9],0,0,0]))[0,0]; d=np.array([u[0],u[1],1.])@Ro.from_rotvec(c[:3]).as_matrix(); return c[3:6],d/np.linalg.norm(d)
def dens(p): 
    p=np.array(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; t=np.linspace(0,s[-1],300); return np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])]
for k in Q: print(k,'eye',C[k][3:6].round(0),'f',C[k][6].round(),'k',C[k][9].round(3))
cov=trimesh.load('n6/passenger_cover.stl'); body=trimesh.load('n6/dash_body.stl'); al=trimesh.util.concatenate([cov,body])
W={}
for Y in range(840,1090,20):
    for k in Q:
        P=[]
        for px in dens(Q[k]):
            o,d=ray(C[k],px); t=(Y-o[1])/d[1]
            if t>0: P.append(o+d*t)
        W[k,Y]=np.array(P)
    for a,b in (('sw','sj'),('sj','ff')):
        A,B=W[a,Y][:,[0,2]],W[b,Y][:,[0,2]]; D=np.linalg.norm(A[:,None]-B[None],axis=2); i,j=np.unravel_index(D.argmin(),D.shape)
        x,z=(A[i]+B[j])/2
        l,_,_=al.ray.intersects_location([[x,Y,1000]],[[0,0,-1.]]); top=l[:,2].max() if len(l) else np.nan
        if D.min()<4: print(Y,a+b,'x z',x.round(1),z.round(1),'gap',D.min().round(1),'model top there',np.round(top,1))
# model sections
for Y in (870,900,940,980,1020,1060):
    r=[]
    for x in range(-90,-420,-20):
        l,_,_=al.ray.intersects_location([[x,Y,1000]],[[0,0,-1.]]); r.append(np.round(l[:,2].max()) if len(l) else np.nan)
    print(Y,r)
