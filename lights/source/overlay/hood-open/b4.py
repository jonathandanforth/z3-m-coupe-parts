import sys; sys.path[:0]=['work/w']; import os; os.chdir('work/w')
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import CubicSpline
from h2 import L0,F
os.chdir('work/oh')
SC={'19':(130,150,1/1.5),'18':(130,130,1/1.5),'22':(100,130,1/1.35),'13':(30,50,1.0075/1.3)}
def cv(v,p): a,b,k=SC[v]; return np.atleast_2d(np.array(p,float))*k+[a,b]
V=['19','18','22','13']
P=dict(cAfl=[(637,610),(719,547),(838,293),(822,255)],cAfr=[(690,612),(773,550),(891,294),(871,257)],cArl=[(640,536),(718,487),(838,243),(819,209)],cArr=[(688,536),(769,483),(890,241),(867,209)],
 cBfl=[(1565,466),(1628,370),(1684,254),(1575,245)],cBfr=[(1612,447),(1672,351),(1721,243),(1604,236)],
 bAl=[(398,588),(468,545),(596,262),(590,222)],bAr=[(588,590),None,(795,262),(766,228)],bAe=[None,None,(758,118),(737,93)],
 bBl=[(1157,535),(1240,450),(1340,262),(1270,237)],bBr=[(1418,480),(1487,388),(1558,248),(1475,229)],bBe=[(1375,262),(1437,175),(1505,93),(1408,95)],
 tab=[(1978,190),(1978,105),(1955,145),(1780,152)],lb1=[(660,432),(720,380),(841,192),(806,170)],lb2=[(888,402),(948,340),(1054,187),(1005,170)],lb3=[(897,458),(957,406),(1070,222),(1010,200)],lb4=[(660,510),(730,453),(850,234),(822,208)],
 rib=[(980,455),(1043,384),(1140,220),(1103,200)],adj=[(980,128),(1015,80),(1103,58),(1033,65)])
SEAL=dict(zip(V,[[(430,606),(540,606),(720,600),(880,591),(1040,574),(1150,556),(1280,532),(1430,502),(1560,470),(1700,415),(1800,365),(1900,305),(1960,258)],[(470,556),(560,553),(700,549),(780,544),(900,530),(1040,508),(1180,480),(1300,450),(1420,420),(1560,385),(1680,348),(1800,290),(1900,230),(1965,180)],[(700,291),(820,293),(920,295),(1100,294),(1300,285),(1480,274),(1620,262),(1730,242),(1830,218),(1955,183)],[(600,250),(800,254),(900,259),(1100,256),(1250,252),(1400,245),(1530,235),(1620,226),(1790,185)]]))
CRE=dict(zip(V,[[(330,705),(420,685),(560,675),(720,660),(880,655),(1060,640),(1200,625)],[(390,660),(470,640),(620,620),(780,606),(940,588),(1100,562),(1250,530)],[(520,350),(620,333),(800,333),(1000,332),(1200,327),(1400,312),(1600,293),(1800,275)],[(500,300),(600,290),(750,291),(900,296),(1100,293),(1300,278),(1500,265)]]))
FOLD=dict(zip(V,[[(330,795),(420,783),(560,773),(720,756),(880,740),(1040,717),(1160,697),(1290,667),(1400,637)],[(330,777),(420,748),(560,722),(700,702),(850,682),(1000,656),(1150,630),(1300,592),(1400,565)],[(330,480),(400,443),(480,423),(600,410),(800,408),(1000,405),(1200,395),(1400,380),(1600,357),(1800,324),(1940,290)],[(330,420),(400,385),(500,362),(650,358),(800,360),(1000,357),(1200,350),(1400,337),(1600,322)]]))
LOW=dict(zip(V,[[(20,1078),(200,1090),(500,1093),(800,1085),(1000,1073),(1200,1048),(1400,1005),(1550,950),(1700,860),(1800,745),(1880,590),(1925,420)],[(48,1103),(300,1092),(600,1072),(900,1043),(1200,995),(1400,947),(1600,875),(1750,775),(1830,640),(1900,500),(1945,350)],[(25,847),(200,865),(500,875),(800,872),(1000,866),(1200,851),(1400,825),(1600,782),(1720,730),(1790,680),(1850,580),(1920,440),(1962,300)],[(22,794),(200,800),(500,802),(800,797),(1000,787),(1200,770),(1400,735),(1550,693),(1640,640),(1700,560),(1760,420),(1805,270)]]))
G=dict(cAfl=(438,-525,628),cAfr=(449,-520,628),cArl=(438,-515,632),cArr=(449,-510,632),cBfl=(625,-430,625),cBfr=(636,-420,625),bAl=(379,-531,628),bAr=(425,-517,628),bAe=(393,-505,650),bBl=(549,-464,628),bBr=(601,-429,628),bBe=(575,-420,650),tab=(705,-350,625),lb1=(440,-470,630),lb2=(490,-450,630),lb3=(490,-460,628),lb4=(440,-485,628),rib=(495,-455,628),adj=(470,-380,650))
o=np.array([L0.exterior.interpolate(t).coords[0] for t in np.arange(0,L0.length,1.)]); C3=np.c_[o[:,0],F(o[:,0],o[:,1]),o[:,1]]
up=(o[:,1]>545)&(o[:,0]<704)&~((o[:,0]>640)&(o[:,1]<600)); fo=C3[up]; lo=C3[~up]; TIP=C3[np.argmin(o[:,0])]
def pr(c,X): Y=(np.atleast_2d(X)-c[3:6])@Ro.from_rotvec(c[:3]).as_matrix().T; r=Y[:,:2]/Y[:,2:]; r2=(r**2).sum(1)[:,None]; return r*(1+c[7]*r2)*c[6]+[800,602]
n=list(P); obs=[(i,j,cv(V[j],P[k][j])[0]) for i,k in enumerate(n) for j in range(4) if P[k][j]]
KX=np.array([330,380,450,540,620,700.]); KC=np.array([330,380,450,540,620,690.])
def cur(K,a,m=250): t=np.linspace(K[0]-14,K[-1]+4,m); return np.c_[t,CubicSpline(K,a[:6])(t),CubicSpline(K,a[6:])(t)]
nc=8*4; npnt=3*len(n)
def split(q): return q[:nc].reshape(4,8),q[nc:nc+npnt].reshape(-1,3),q[nc+npnt:nc+npnt+12],q[nc+npnt+12:]
def ds(c,C,p): return cKDTree(pr(c,C)).query(p)[0]
def err(q,full=0):
    c,X,s,k=split(q); S=cur(KX,s); K=cur(KC,k); e=[]; rep={}
    for j,v in enumerate(V):
        L=[ds(c[j],lo,cv(v,LOW[v])),ds(c[j],fo,cv(v,FOLD[v])),ds(c[j],S,cv(v,SEAL[v])),ds(c[j],K,cv(v,CRE[v]))]; rep[v]=L
        e+=[L[0]/3,L[1]/3,L[2]/2.5,L[3]/3,(pr(c[j],TIP)[0]-cv(v,LOW[v][0])[0])/6,[(c[j,6]-1250)/150,c[j,7]/.08]]
    R=np.array([pr(c[j],X[i])[0]-uv for i,j,uv in obs]); e.append(R.ravel()/3)
    e.append((X-np.array([G[a] for a in n])).ravel()/60); e.append((s-s0)/60); e.append((k-k0)/60)
    # clips' front corners lie at the seal
    e.append(np.diff(s[:6],3)/8); e.append(np.diff(s[6:],2)/8); e.append(np.diff(k[6:],2)/8)
    return (rep,R) if full else np.concatenate([np.ravel(a) for a in e])
yf=F(KX,np.full(6,612.)); s0=np.r_[yf+50,np.full(6,630.)]; k0=np.r_[yf+25,np.full(6,624.)]
if __name__=='__main__':
    q0=[]
    for j,v in enumerate(V):
        ks=[k for k in n if P[k][j]]; A=np.array([TIP,(709,F(709,590),590)]+[G[k] for k in ks],float); U=np.vstack([cv(v,LOW[v][0]),cv(v,LOW[v][-1])]+[cv(v,P[k][j]) for k in ks])
        best=None
        for el in (15,35,55,75):
            fw=np.array([0,np.cos(np.radians(el)),-np.sin(np.radians(el))]); rt=np.array([1.,0,0]); dn=np.cross(fw,rt); Rm=np.array([rt,dn,fw])
            c0=np.r_[Ro.from_matrix(Rm).as_rotvec(),np.array([490,-450,580])-fw*450]
            r=least_squares(lambda t:(pr(np.r_[t,1250,0],A)-U).ravel()/10,c0,loss='soft_l1',x_scale=[.1]*3+[50]*3,max_nfev=200)
            if best is None or r.cost<best.cost: best=r
        print(v,'start cost',best.cost); q0+=[*best.x,1250,0.]
    q0=np.r_[q0,np.array([G[k] for k in n],float).ravel(),s0,k0]
    xs=np.r_[np.tile([.05]*3+[20]*3+[60,.03],4),np.full(npnt+24,10.)]
    for rd in range(3): r=least_squares(err,q0,loss='soft_l1',x_scale=xs,max_nfev=60); q0=r.x
    rep,R=err(q0,1); c,X,s,k=split(q0); print('cost',r.cost); print(c.round(3))
    for v in V: print(v,*[f"{a}:{l.round(0).astype(int).tolist()}" for a,l in zip(('low','fold','seal','crease'),rep[v])])
    J=r.jac; sd=np.sqrt(np.diag(np.linalg.pinv(J.T@J))); sx=sd[nc:nc+npnt].reshape(-1,3)
    for i,a in enumerate(n): print(a,X[i].round(1),'+-',sx[i].round(1),'res',[int(np.linalg.norm(R[m])) for m,(ii,_,_) in enumerate(obs) if ii==i])
    print('seal x',KX,'behind front',(s[:6]-F(KX,np.full(6,612.))).round(1),'z',s[6:].round(1)); print('sd',sd[nc+npnt:nc+npnt+12].round(1))
    print('crease behind',(k[:6]-F(KC,np.full(6,612.))).round(1),'z',k[6:].round(1)); np.save('b4.npy',q0)
