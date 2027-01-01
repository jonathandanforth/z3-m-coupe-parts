"""Front crossmember 31112229040, four small shop photos solved together. C = front frame bolt (side of the steering rack), A = rear frame bolt, M1/M2 = holes of the engine mount, B = ball joint. Photo 2 and 4 from below. Frame: X left, Y rear, Z up; scale: frame bolts at X 395 (BMW: 790 between front axle mounts)."""
import numpy as np,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
N=['A','C','B','M1','M2','O','S1','S2','Ab','Cb','Bb','H','H0','T','SL','K']
I={n:i for i,n in enumerate(N)}
# photo 1 and 3 are seen from the front, above: right end of the picture is the car's LEFT end
P={3:{'+':dict(A=(181.5,45.5),C=(377,138),B=(155,186.5),M1=(113.5,107.5),M2=(125.5,138.5),O=(269.5,108.5),S1=(219.5,166.5),S2=(97,214))},
1:{'+':dict(A=(335,87.8),C=(386.5,104.5),B=(324.5,115.5),M1=(313.5,100.8),M2=(317,107.5),O=(359,102),S1=(343,112.3),S2=(308,122.5)),'-':dict(A=(16,141),C=(46,171.5),M1=(53,148),M2=(66,153.5),O=(31,165),S1=(67.5,167.5))},
2:{'+':dict(Cb=(31.5,132.7),Ab=(26.2,204.8),Bb=(75,186.9),H=(193,191.2),T=(178.1,207.5),SL=(149.4,200.6),K=(181.5,153.1)),'-':dict(H0=(243.1,187.8),H=(292.1,178),T=(298.1,189.9),Cb=(388.1,101.1),Ab=(362,162),K=(286,141.1))},
4:{'+':dict(Cb=(62,71),Ab=(29.6,130.9),Bb=(78.4,133.8),H=(178,182.8),T=(159,190.9),SL=(136.8,174),K=(183,145.3)),'-':dict(H0=(222.6,199.3),H=(268.5,209),T=(269.1,222),Cb=(380.9,179.9),Ab=(336,222.7),K=(277,175.4))}}
# photos 2 and 4 look from below with the front at the top: picture left is then the car's ... decided by sign s
def proj(c,X):
    R=Ro.from_rotvec(c[:3]).as_matrix();q=X@R.T+c[3:6]*100;f=np.exp(c[6]);return np.c_[f*q[:,0]/q[:,2]+200,f*q[:,1]/q[:,2]+150]
G=dict(A=(395,136,10),C=(395,-32,10),B=(310,54,0),M1=(325,132,-10),M2=(315,100,-10),O=(395,52,0),S1=(335,36,0),S2=(265,74,-20),Ab=(395,136,-45),Cb=(395,-32,-45),Bb=(310,54,-45),H=(100,10,-110),H0=(0,10,-110),T=(130,60,-110),SL=(190,50,-90),K=(120,-50,-40))
X0=np.array([G[n] for n in N],float);nX=3*len(N);ph=[1,3,2,4]
def unpack(p):return p[:nX].reshape(-1,3),{k:p[nX+7*i:nX+7*i+7] for i,k in enumerate(ph)}
SG=1
def obs(X,c,out=None):
    r=[]
    for k in ph:
        for s in P[k]:
            L=list(P[k][s]);Y=X[[I[n] for n in L]].copy();sg=(1 if s=='+' else -1)*(SG if k in(2,4) else 1)
            Y[:,0]*=sg;d=proj(c[k],Y)-np.array([P[k][s][n] for n in L]);r.append(d.ravel()/.8)
            if out is not None:out+= [(k,s,n,*np.round(q,1)) for n,q in zip(L,d)]
    return np.concatenate(r)
EX=lambda X:[]
def res(p):
    X,c=unpack(p);x=lambda n:X[I[n]]
    pr=[(x('A')[0]-395)/3,(x('C')[0]-395)/3,(x('C')[1]+32)/.5,(x('C')[2]-10)/.5,(x('A')[2]-x('C')[2])/4,x('H0')[0]/1.5,(x('H0')[1]-x('H')[1])/2,(x('H0')[2]-x('H')[2])/3,(x('M1')[2]-x('M2')[2])/2]
    for a,b in(('A','Ab'),('C','Cb'),('B','Bb')):pr+=[(x(a)[0]-x(b)[0])/2.5,(x(a)[1]-x(b)[1])/2.5]
    pr+=[(c[k][6]-np.log(800))/.7 for k in ph]+list(((X-X0)/80).ravel())+list(EX(X));return np.r_[obs(X,c),pr]
def cam0(d,up,dist,f,tgt):
    d=np.array(d,float);d/=np.linalg.norm(d);C=np.array(tgt)+d*dist;z=-d;x=np.cross(z,up);x/=np.linalg.norm(x);y=np.cross(z,x);R=np.array([x,y,z]);return np.r_[Ro.from_matrix(R).as_rotvec(),-R@C/100,np.log(f)]
def fit(c0,n=300):
    s=least_squares(res,np.r_[X0.ravel(),*[c0[k] for k in ph]],loss='soft_l1',max_nfev=n,x_scale='jac');return s
if __name__=='__main__':
    best=None
    for SG in(1,-1):
      for a in(-.4,.2):
        # seen from the front: looking toward +Y, picture right = +X (car's left)
        c0={1:cam0((a,-1,.55),(0,0,1),1700,800,(0,40,-20)),3:cam0((a,-1,.9),(0,0,1),550,800,(330,50,0)),
            2:cam0((SG*.5,-.3,-1),(0,-1,0),1600,800,(0,40,-60)),4:cam0((SG*.5,-.5,-1),(0,-1,.3),1600,800,(0,40,-60))}
        # picture-left in 2/4 is '+': for a view from below with the front up, left of the picture = car's right, so SG=-1 is expected
        s=fit(c0);print(SG,a,round(s.cost,1),s.nfev,flush=True)
        if best is None or s.cost<best[0]:best=(s.cost,SG,s)
    SG=best[1];s=best[2];X,c=unpack(s.x);o=[];obs(X,c,o)
    sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))[:nX].reshape(-1,3)
    for n in N:print(n,X[I[n]].round(1),'+-',sd[I[n]].round(1))
    print('f',{k:round(float(np.exp(c[k][6]))) for k in ph});print('rms',{k:round(float(np.sqrt(np.mean([q[3]**2+q[4]**2 for q in o if q[0]==k]))),2) for k in ph});print('big',[q for q in o if abs(q[3])+abs(q[4])>1.8])
    np.save('work/xm/sol.npy',s.x)
