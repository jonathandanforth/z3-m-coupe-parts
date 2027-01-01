import numpy as np,cv2,json
from scipy.optimize import least_squares
# name: {photo:[(uv),(sigma)]}; A left/right, others right side only unless L given
P={
'tip':dict(AL=(208,690,5),AR=(1748,622,5),B=(990,294,3),C=(1006,295,3)),
'otop':dict(AL=(341,632,8),AR=(1640,584,8),B=(890,257,4),C=(870,254,4)),
'obot':dict(AR=(1675,627,8),B=(894,297,4),C=(872,301,4)),
'v_to':dict(AL=(152,740,5),AR=(1803,660,5),B=(1068,329,4),C=(1118,347,4)),
'v_bo':dict(AL=(166,838,6),AR=(1787,745,6),B=(1058,468,4),C=(1098,537,4)),
'v_bi':dict(AR=(1688,744,8),B=(889,464,5),C=(848,520,5)),
'v_ti':dict(AR=(1693,664,8),B=(889,330,4),C=(856,350,4)),
'low':dict(AL=(185,862,6),AR=(1770,768,6),B=(1056,496,5),C=(1095,575,5)),
'lid_l':dict(AR=(1281,610,8),B=(308,296,4),C=(178,310,4),D=(895,130,6)),
'lid_br':dict(AR=(1672,668,8),B=(866,337,4),C=(826,358,5)),
'lid_tr':dict(AR=(1610,549,10),B=(863,212,5),C=(842,206,5)),
'txt':dict(AR=(1622,641,6),B=(803,303,3),C=(742,315,3)),
'pad':dict(AL=(942,698,4),AR=(1237,697,4),DL=(437,165,4),D=(840,165,4)),
'sill':dict(AL=(942,790,6),AR=(1235,781,6),DL=(445,333,6),D=(828,333,6)),
}
KN={'fan':((-65.2,1130.6,633.7),dict(D=(739,506,2),B=(117,648,2))),'temp':((0,1130.6,633.7),dict(D=(631,507,2),B=(18,641,4))),'dist':((65.2,1130.6,633.7),dict(D=(523,506,2))),
'oil':((-65.2,1151.3,571.2),dict(D=(735,618,2),B=(108,762,3))),'volt':((0,1151.3,571.2),dict(D=(627,616,2))),'clock':((65.2,1151.3,571.2),dict(D=(519,615,2)))}
names=list(P); N=len(names); c0={'A':(1024,768),'B':(605,454),'C':(605,454),'D':(605,454)}; f0={'A':(1612,120),'B':(1100,250),'C':(950,250),'D':(1100,250)}
def look(C,T):
    C=np.array(C,float); z=np.array(T,float)-C; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(z,x); return np.r_[cv2.Rodrigues(np.stack([x,y,z]))[0].ravel(),C]
def pj(q,X,k): c=(np.atleast_2d(X)-q[3:6])@cv2.Rodrigues(q[:3])[0].T; return np.c_[q[6]*c[:,0]/c[:,2]+c0[k][0],q[6]*c[:,1]/c[:,2]+c0[k][1]]
cams='ABCD'
def split(p): return {k:p[i*7:i*7+7] for i,k in enumerate(cams)},p[28:].reshape(-1,3)
def res(p,det=False):
    q,X=split(p); r=[]; D=[]
    for n,x in zip(names,X):
        for k,(u,v,s) in P[n].items():
            y=x*[-1,1,1] if len(k)>1 and k[1]=='L' else x; e=pj(q[k[0]],y,k[0])[0]-(u,v); r+=list(e/s); D.append((n,k,e.round(1)))
    for n,(x,m) in KN.items():
        for k,(u,v,s) in m.items(): e=pj(q[k],x,k)[0]-(u,v); r+=list(e/s); D.append((n,k,e.round(1)))
    for k in cams: r.append((q[k][6]-f0[k][0])/f0[k][1])
    r+=list(((X-X0)/60).ravel())
    return D if det else np.array(r)
import pickle; M=np.vstack([np.array(json.load(open('seat.json'))),[0,0,0,1]]); from geo import C as CA,Rc,on,ray
fin=lambda X:(np.atleast_2d(X)@M[:3,:3].T)+M[:3,3]
from pods import mir
d,pp=pickle.load(open('pods.pkl','rb')); vP=None
SV=np.array([[655,922,770.],[653,917,680.],[516,981,719.],[510,976,772.]])*[-1,1,1]
X0={'tip':[-616,891,794],'otop':[-525,866,826],'obot':[-544,919,795],'v_to':SV[0],'v_bo':SV[1],'v_bi':SV[2],'v_ti':SV[3],'low':[-646,910,667],'pad':[-103,1077,806],'sill':[-103,1077,745]}
def onp(uv): return pp.lift(on(np.array([uv],float),y=950.))[0]
for n in('lid_l','lid_br','lid_tr','txt'):
    lid=np.asarray(pp.lid); from geo import proj; q=proj(lid); X0[n]=lid[np.argmin(np.hypot(*(q-np.array(P[n]['AR'][:2])).T))]
X0=fin(np.array([X0[n] for n in names],float)); 
if __name__=='__main__':
    camA=np.r_[cv2.Rodrigues(Rc@np.linalg.inv(M[:3,:3]/np.cbrt(np.linalg.det(M[:3,:3]))))[0].ravel(),fin(CA)[0],1612]
    best=None
    for cb in((-300,1750,950),(-400,1600,900)):
        p0=np.r_[camA,look(cb,(-350,1000,730)),1100,look((-450,1600,950),(-450,1000,730)),950,look((0,1850,850),(0,1100,680)),1100,X0.ravel()]
        r=least_squares(res,p0,loss='soft_l1',x_scale=np.r_[np.tile(np.r_[[.1]*3,[50]*3,100],4),np.full(3*N,10.)],max_nfev=3000); print('cost',r.cost)
        if best is None or r.cost<best.cost: best=r
    q,X=split(best.x); np.save('ba.npy',best.x)
    for k in cams: print(k,q[k][3:].round(0))
    for n,x,y in zip(names,X,X0): print(f'{n:7s} model',y.round(0),'photos',x.round(0),'diff',(x-y).round(0))
    for t in res(best.x,True):
        if abs(t[2]).max()>5: print(*t)
