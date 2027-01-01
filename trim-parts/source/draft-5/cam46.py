import numpy as np, json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
import tri2 as T
from tri2 import C,ray
PAIR={ # name: (0946, 0948, pixel sigma)
'cup in rear':((1622,777),(2200,1126),2),'cup in front':((1794,826),(2153,1262),2),'cup out front':((1828,757),(2217,1301),3),
'pin rear':((1690.5,767),(2216,1188),1.5),'pin front':((1763,781),(2197.5,1243.5),1.5),
'cup rim in rear':((1660,777),(2205,1158),1.5),'cup rim in front':((1771,806),(2171,1246),1.5),'cup rim out rear':((1697,738),(2248,1201),2.5),'cup rim out front':((1785,761),(2225,1262),2.5),
'well A rear':((1073,609),(2438,641),2),'well A front':((1163,609),(2434,722),2),'well B rear':((1075,632),(2408,641),2),'well B front':((1162,632),(2403,719),2),
'well diag low':((1384,777),(2213,916),2),'well diag up':((1399,759),(2237,934),2),
'win out rear':((1423,779.5),(2210,954),1.5),'win out front':((1456,779.5),(2208,983),1.5),'win in rear':((1434,814),(2174,957),2.5),'win in front':((1466,814),(2173,985),2.5),'step front':((1472,841),(2147.5,985),2)}
Z0,Y0=610.1,3015.9; zz=lambda y:Z0+.033*(y-Y0)+.7
def slot(x):
    a=np.linspace(0,np.pi,25); r=5.75; y0,y1=3045.7-24.05,3045.7+24.05; p=np.r_[np.c_[x+r*np.cos(a),y0-r*np.sin(a)],np.c_[np.full(20,x-r),np.linspace(y0,y1,22)[1:-1]],np.c_[x-r*np.cos(a),y1+r*np.sin(a)],np.c_[np.full(20,x+r),np.linspace(y1,y0,22)[1:-1]]]; h=np.where(p[:,0]>238,(p[:,0]-238)**2/150,0); return np.c_[p,zz(p[:,1])+h]
s=lambda l:np.array([(x/3.6,1180+y/3.6) for x,y in l])
PAD={252.4:s([(400,183),(700,172),(1000,163),(1240,155),(1290,180),(1313,235),(1290,300),(1230,350),(1150,379),(900,389),(600,399),(300,411)]),231.4:s([(100,607),(400,590),(700,575),(1040,560),(1100,580),(1138,640),(1100,720),(1030,790),(960,816),(700,829),(400,844),(100,859)])}
SQ3=np.array([[342.8,2996.6,740.],[344.6,3020.,739.8],[331.1,3021.,718.8],[329.2,2997.5,718.9]]); SQ2=np.array([(310,422),(181,418),(212,551),(338,551)],float)
c0=C['0946']
def P(w,X):
    q=(np.atleast_2d(X)-np.array(c0['C'])-w[3:6]*30)@np.array(c0['R']).T; q=Ro.from_rotvec(np.radians(w[:3]*3)).apply(q); f=c0['f']*(1+w[6]*.1); a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r=a*a+b*b; k=1+w[7]*.05*r; return np.c_[a*k*f+c0['cx'],b*k*f+c0['cy']]
N=list(PAIR); R8={n:ray('0948',PAIR[n][1]) for n in N}
def pts(z): return np.array([R8[n][0]+R8[n][1]*((z[i]*10+480-R8[n][0][2])/R8[n][1][2]) for i,n in enumerate(N)])
def dist(c,Q):
    a,b=c,np.roll(c,-1,0); d=b-a; t=np.clip(((Q[:,None]-a)*d).sum(2)/(d*d).sum(1),0,1); return np.linalg.norm(Q[:,None]-a-t[...,None]*d,axis=2).min(1)
def sdist(c,Q): # signed, smooth
    a,b=c,np.roll(c,-1,0); d=b-a; t=np.clip(((Q[:,None]-a)*d).sum(2)/(d*d).sum(1),0,1); v=Q[:,None]-a-t[...,None]*d; m=np.linalg.norm(v,axis=2); i=m.argmin(1); j=np.arange(len(Q)); n=np.c_[d[i,1],-d[i,0]]/np.linalg.norm(d[i],axis=1)[:,None]; return (v[j,i]*n).sum(1)
def fun(p,full=0):
    w,z=p[:8],p[8:]; X=pts(z); e=P(w,X)-np.array([PAIR[n][0] for n in N]); r=[(e/np.array([PAIR[n][2] for n in N])[:,None]).ravel()]; rep={n:(e[i].round(1).tolist(),X[i].round(1).tolist()) for i,n in enumerate(N)}
    for x,Q in PAD.items(): d=sdist(P(w,slot(x)),Q); rep['pad',x]=d.round(1).tolist(); r.append(d/1.)
    d=P(w,SQ3)-SQ2; rep['sq']=d.round(1).tolist(); r.append(d.ravel()/6); r.append(z*.1); r.append(w*[.05]*7+[0.] if 0 else w*.1)
    return rep if full else np.concatenate(r)
if __name__=='__main__':
    S=least_squares(fun,np.zeros(8+len(N)),loss='soft_l1',f_scale=2); p=S.x; print('cost',S.cost,'w',p[:8].round(3))
    for k,v in fun(p,1).items(): print(k,v)
    w=p[:8]; RR=Ro.from_rotvec(np.radians(w[:3]*3)).as_matrix()@np.array(c0['R']); out=dict(C=(np.array(c0['C'])+w[3:6]*30).round(2).tolist(),R=RR.round(6).tolist(),f=round(c0['f']*(1+w[6]*.1),1),cx=1288.,cy=724.5,k=round(w[7]*.05,5),fit='sill pads, tie-down and corner well shared with 0948'); print(out); json.dump(out,open('cam46.json','w'))
    J=np.linalg.inv(S.jac.T@S.jac); print('z sigma',(np.sqrt(np.diag(J))[8:]*10).round(1).tolist())
