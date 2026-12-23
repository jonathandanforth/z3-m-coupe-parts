import pycolmap as pc,numpy as np
from scipy.optimize import least_squares
R=pc.Reconstruction('sp/0');I={i.name[:4]:i for i in R.images.values()};cam=list(R.cameras.values())[0]
def proj(n,X):
    M=I[n].cam_from_world().matrix();Y=np.atleast_2d(X)@M[:,:3].T+M[:,3];f,cx,cy,k=cam.params;u=Y[:,:2]/Y[:,2:];r=(u**2).sum(1,keepdims=True);return u*(1+k*r)*f+[cx,cy]
def center(n):M=I[n].cam_from_world().matrix();return -M[:,:3].T@M[:,3]
def ray(n,p):
    M=I[n].cam_from_world().matrix();f,cx,cy,k=cam.params;d=np.array([(p[0]-cx)/f,(p[1]-cy)/f,1]);return M[:,:3].T@d
def tri(o):
    A=np.zeros((3,3));b=np.zeros(3)
    for n,p in o.items():
        d=ray(n,p);d/=np.linalg.norm(d);Q=np.eye(3)-np.outer(d,d);A+=Q;b+=Q@center(n)
    x=np.linalg.solve(A,b);x=least_squares(lambda x:np.concatenate([(proj(n,x)[0]-p) for n,p in o.items()]),x,loss='huber',f_scale=4).x
    return x,{n:np.round(proj(n,x)[0]-p,1).tolist() for n,p in o.items()}
P={'dome':{'0827':(588,1246),'0828':(343,1267),'0829':(770,1885),'0832':(1066,1270)},
'stud':{'0832':(905,1054),'0831':(602,1550),'0827':(283,1453),'0828':(38,1512),'0829':(968,2284)},
'ground':{'0832':(570,1243),'0831':(795,2112),'0827':(393,2092),'0828':(403,2240)},
'tabhole':{'0832':(769,1472),'0828':(785,1981),'0831':(1085,1957),'0827':(733,1888)},
'knob':{'0832':(278,1318),'0831':(858,2530)},
'label_tl':{'0832':(676,1732),'0827':(1055,1650),'0828':(1122,1742),'0831':(1372,1770)}}
L={}
for k,o in P.items():L[k],r=tri(o);print(k,L[k].round(3),r)
def circ(p,n=180):
    c=p[:3];w=p[3:6]/np.linalg.norm(p[3:6]);a=np.cross(w,[.3,.5,.81]);a/=np.linalg.norm(a);b=np.cross(w,a);t=np.linspace(0,2*np.pi,n);return c+abs(p[6])*(np.cos(t)[:,None]*a+np.sin(t)[:,None]*b)
def fitc(o,x0):
    def F(p):
        e=[]
        for n,pts in o.items():
            q=proj(n,circ(p))
            for s in pts:e.append(np.hypot(*(q-s).T).min())
        return np.array(e+[np.linalg.norm(p[3:6])-1])
    best=None
    for s in range(12):
        r=least_squares(F,np.r_[x0[0],np.random.default_rng(s).normal(size=3),x0[1]],loss='huber',f_scale=3)
        if best is None or r.cost<best.cost:best=r
    return best.x,F(best.x)
fun={'0832':[(786,962),(900,898),(989,942),(848,1013)],'0829':[(846,2348),(942,2330),(1254,2468),(1158,2480)],'0831':[(507,1520),(430,1670),(470,1764),(550,1617)],'0827':[(10,1555),(110,1401),(204,1525),(102,1673)]}
maf={'0829':[(445,885),(590,771),(745,840),(795,930),(790,990),(730,1085),(690,1097),(560,1050),(460,960)],'0831':[(1242,1254),(1312,1090),(1380,1206),(1255,1160)],'0827':[(1005,990),(1007,1070),(974,816)]}
cf,_=tri({'0832':(888,953),'0829':(1050,2405),'0831':(490,1642),'0827':(107,1537)});cm,_=tri({'0829':(620,935),'0831':(1311,1220),'0828':(1185,1180),'0827':(980,1015)})
for k,o,c in(('funnel',fun,cf),('maf',maf,cm)):
    p,e=fitc(o,(c,.3));L[k]=p;print(k,p.round(3),e.round(1),'w',(p[3:6]/np.linalg.norm(p[3:6])).round(3))
np.save('L.npy',L,allow_pickle=True)
# tape scale: 0829 tape starts on rail at hook, marks 10,20,30
def tape(n,start3,marks,st0=None):
    def F(q):
        return np.concatenate([proj(n,start3+q*s)[0]-m for s,m in marks.items()])
    best=min((least_squares(F,np.random.default_rng(s).normal(size=3)*.03) for s in range(10)),key=lambda r:r.cost);return np.linalg.norm(best.x),best.cost,best.x
# 0830: hook on dome
print('0830 dome tape',tape('0830',L['dome'],{10:(644,1762),20:(606,1313),30:(554,718),35:(517,338)}))
for hk in np.linspace(-.3,.6,7):
    d0=center('0830')-L['dome'];d0/=np.linalg.norm(d0);print(round(hk,2),tape('0830',L['dome']+0*d0,{10+hk:(644,1762),20+hk:(606,1313),30+hk:(554,718),35+hk:(517,338)})[:2])
print('dists dome-funnel,maf-funnel,dome-maf,dome-tab,dome-knob')
for a,b in(('dome','funnel'),('maf','funnel'),('dome','maf'),('dome','tabhole'),('dome','knob'),('dome','stud'),('tabhole','knob'),('funnel','tabhole'),('maf','tabhole'),('funnel','knob')):print(a,b,np.linalg.norm(L[a][:3]-L[b][:3]).round(4))
