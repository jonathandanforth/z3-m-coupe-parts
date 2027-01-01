"""Smooth space warp (cubic B-spline lattice) that moves the dash onto what the photos show."""
import numpy as np,pickle,cv2,ba
from scipy.interpolate import BSpline
from scipy.optimize import lsq_linear
import scipy.sparse as sp, scipy.sparse.linalg as sl
from ovl import proj,mat
C,X,R=pickle.load(open('work/ov/ba.pkl','rb'))
OFF=np.array([0,26.,-4.]); C0=pickle.load(open('work/ov/ba_pick.pkl','rb'))[0]
for k in C: C[k]=C[k].copy(); C[k][3:6]+=OFF
X={n:x+OFF for n,x in X.items()}
class Lat:
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,float); s.n=np.array([int(np.ceil((b-a)/k))+3 for a,b,k in zip(lo,hi,h)]); s.h=np.array(h,float); s.N=int(s.n.prod()); s.c=np.zeros((s.N,3))
    def B(s,P):
        P=np.atleast_2d(P); u=np.clip((P-s.lo)/s.h,0,s.n-3-1e-6); i=np.floor(u).astype(int); t=u-i
        w=np.stack([(1-t)**3,3*t**3-6*t**2+4,-3*t**3+3*t**2+3*t+1,t**3],-1)/6
        r=np.repeat(np.arange(len(P)),64); a,b,c=np.meshgrid(range(4),range(4),range(4),indexing='ij'); a,b,c=a.ravel(),b.ravel(),c.ravel()
        col=((i[:,0,None]+a)*s.n[1]+i[:,1,None]+b)*s.n[2]+i[:,2,None]+c; v=w[:,0][:,a]*w[:,1][:,b]*w[:,2][:,c]
        return sp.csr_matrix((v.ravel(),(r,col.ravel())),(len(P),s.N))
    def smooth(s):
        I=np.arange(s.N).reshape(s.n); L=[]
        for ax in range(3):
            J=np.moveaxis(I,ax,0); a,b,c=J[:-2].ravel(),J[1:-1].ravel(),J[2:].ravel(); m=len(a); q=np.arange(m)
            L.append(sp.csr_matrix((np.r_[np.ones(m),-2*np.ones(m),np.ones(m)],(np.r_[q,q,q],np.r_[a,b,c])),(m,s.N)))
        return sp.vstack(L)
    def __call__(s,P,chunk=200000):
        P=np.atleast_2d(np.asarray(P,float)); return np.vstack([P[k:k+chunk]+s.B(P[k:k+chunk])@s.c for k in range(0,len(P),chunk)])
def dens(L,n=80):
    L=np.array(L,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; q=np.linspace(0,s[-1],n); return np.c_[np.interp(q,s,L[:,0]),np.interp(q,s,L[:,1])]
DM={}
def pick(k,uv,rad=3):
    if k not in DM: DM[k]=np.load(f'work/ov/d_{k}.npy')
    D=DM[k]; p=C0[k]; o=[]
    for u,v in np.atleast_2d(uv):
        i,j=int(round(v)),int(round(u)); w=D[max(i-rad,0):i+rad+1,max(j-rad,0):j+rad+1]; d=np.min(w); o.append(p[3:6]+np.array([(u-p[7])/p[6]*d,(v-p[8])/p[6]*d,d])@mat(p))
    return np.array(o)
# (camera, curve on the drawn model, same curve on the photo)
CUR=[
('sj',[(306,264),(310,275),(320,285),(350,295),(400,298),(450,297),(510,292),(600,293),(700,299),(800,307),(830,309),(860,300),(878,272),(870,235),(862,207),(845,192)],[(307,244),(313,257),(330,268),(350,275),(400,280),(500,281),(600,283),(700,283),(750,285),(810,286),(845,280),(863,264),(866,235),(863,200),(850,180),(835,170),(800,163)]),
('sj',[(306,264),(315,245),(350,225),(400,200),(450,186),(500,176)],[(307,244),(315,230),(350,210),(400,190),(450,173),(500,161),(600,154)]),
('sj',[(170,256),(200,238),(250,216),(300,200),(350,184),(400,173),(450,167),(500,165)],[(150,250),(200,228),(250,208),(300,188),(350,171),(400,156),(450,146),(500,140),(600,132)]),
('sj',[(600,165),(700,170),(800,180),(900,193),(1000,205),(1060,220)],[(600,132),(700,139),(800,147),(900,158),(950,163),(1010,174),(1060,186)]),
('sj',[(143,285),(135,310),(133,335),(137,370),(143,410)],[(145,258),(120,280),(107,305),(101,330),(103,355),(113,380),(133,400),(165,428)]),
('sj',[(450,440),(550,443),(650,445),(750,447),(850,449)],[(430,446),(600,446),(700,446),(900,449)]),
('sj',[(1108,250),(1122,270),(1130,315),(1125,370),(1113,440)],[(1070,195),(1074,230),(1072,275),(1068,330),(1062,420)]),
('ff',[(445,62),(450,90),(443,130),(437,180),(437,240)],[(433,55),(440,85),(437,115),(430,150),(427,200),(431,250),(440,285)]),
('ff',[(803,64),(802,90),(812,115),(826,145),(829,180),(827,240)],[(843,55),(833,85),(838,115),(845,150),(848,200),(845,250),(837,285)]),
('ff',[(886,90),(890,110),(905,135),(930,152),(960,160),(1040,165),(1120,162),(1200,167)],[(890,90),(895,110),(915,125),(950,135),(1050,141),(1200,139)]),
('dv',[(422,325),(420,300),(430,275),(450,251),(480,232),(520,218),(560,212),(620,211),(660,214),(700,222),(750,238),(790,262),(814,290),(820,315)],[(391,341),(387,320),(388,300),(395,275),(410,255),(430,238),(460,222),(500,204),(550,192),(600,187),(650,187),(700,193),(740,205),(780,225),(805,245),(820,265),(830,290),(830,310),(817,329)]),
('dv',[(430,263),(460,236),(500,213),(550,198),(600,194),(650,196),(700,203),(750,214),(800,231)],[(400,260),(430,232),(460,210),(500,190),(550,172),(600,165),(650,167),(700,175),(750,190),(780,202),(830,238)]),
('ri',[(27,480),(36,537),(73,597),(145,640),(242,654),(606,654),(1030,650),(1151,622),(1195,573),(1200,520)],[(0,520),(10,580),(60,630),(150,655),(300,662),(600,657),(900,655),(1040,652),(1090,640),(1140,610),(1165,560),(1170,500)]),
]
OPEN=pickle.load(open('work/ov/oedge.pkl','rb'))   # edges of the side vent openings: model points, places read from the photos (body frame)
PT=[('sj',(899,229),'D1'),('sj',(1069,269),'D2'),('sj',(938,284),'D3'),('sj',(758,253),'TX'),('ff',(445,139),'CEL'),('ff',(824,143),'CER')]
LEFT=[((547,968,791),(552,1036,817)),((640,918,793),(612,1006,809)),((533,903,820),(553,966,834))]   # driver's end, from b11, cc93, cc77, bl, ta (model point, place with the console where it was)
FIX=[]   # points that must stay: front edge under the windshield, pad on the centre line's front
for x in range(-520,521,80): FIX.append((x,720+abs(x)**2/520**2*50,885-abs(x)*.03))
def fit(lam=.6,rounds=8,verbose=True):
    L=Lat((-760,560,560),(760,1300,960),(62,62,55)); S=L.smooth(); mir=np.array([-1,1,1])
    P3=[(pick(k,uv)[0],X[n]) for k,uv,n in PT]
    # mirrored on the driver's side (vents, end of the dash)
    P3+=[(np.array(a,float),np.array(b,float)+OFF) for a,b in LEFT]
    P3+=[(a,b) for a,b in zip(*OPEN)]
    c3=[(k,pick(k,dens(m,40)),dens(g,300)) for k,m,g in CUR]
    ends=[(k,A*mir,None) for k,A,_ in c3[6:7]]
    for it in range(rounds):
        rows=[];rhs=[];res=[]
        def add(P,J,r,w): # J (n,m,3) rows
            B=L.B(P).tocoo(); n,m,_=J.shape
            for a in range(m):
                ro=B.row; rows.append(sp.csr_matrix((np.concatenate([w*J[ro,a,e]*B.data for e in range(3)]),(np.tile(ro,3),np.concatenate([B.col+e*L.N for e in range(3)]))),(n,3*L.N))); rhs.append(w*r[:,a])
        for i,(a,b) in enumerate(P3): add(a[None],np.eye(3)[None],(b-a)[None],1/12. if i<len(PT) else 1/5. if i<len(PT)+len(LEFT) else 1/4.)
        for (k0,uv,n),(a,b) in zip(PT,P3):
            for k in ('sj','qx','ff','dv','bl'):
                if n not in ba.O[k]: continue
                q=L(a)[0]; u=proj(C[k],q)[0]; G=np.stack([proj(C[k],q+np.eye(3)[e])[0]-u for e in range(3)],1); mm=C[k][6]/np.linalg.norm(q-C[k][3:6]); g=np.array(ba.O[k][n]); w=(.4 if k=='bl' else 2.)/3/mm
                add(a[None],G[None]*w,((g-u+G@(q-a))*w)[None],1.); 
                if it==rounds-1: res.append((n,k,((proj(C[k],q)[0]-g)/mm).round(1).tolist()))
        a=np.array(FIX); add(a,np.repeat(np.eye(3)[None],len(a),0),0*a,1/1.2)
        for k,A,g in c3:
            q=L(A); u=proj(C[k],q); d=((u[:,None]-g[None])**2).sum(2); j=d.argmin(1); end=(j==0)|(j==len(g)-1); t=np.gradient(g,axis=0)[j]; t/=np.linalg.norm(t,axis=1)[:,None]; nn=np.c_[-t[:,1],t[:,0]]
            G=np.stack([(proj(C[k],q+np.eye(3)[e])-u) for e in range(3)],2); Jn=np.einsum('ni,nie->ne',nn,G)[:,None]; r0=((g[j]-u)*nn).sum(1); mm=1/np.linalg.norm(Jn[:,0],axis=1)
            r=r0+np.einsum('ne,ne->n',Jn[:,0],q-A); w=np.where(end,0,1.); res.append((k,round(float(np.sqrt(np.mean((r0*mm)[~end]**2))),1)))
            add(A,Jn*(w*mm/4/2.5)[:,None,None],(r*w*mm/4/2.5)[:,None],2.5)
        # symmetry of the ends and of the pad: d(x,y,z)=mirror d(-x)
        g=np.array([(x,y,z) for x in(0,60,110) for y in(720,800,880,960,1040,1110) for z in(680,740,800,860)],float); 
        for e,s in((0,1.),(1,-1.),(2,-1.)):
            B1=L.B(g);B2=L.B(g*mir); M=(B1+s*B2)*.5; Z=[sp.csr_matrix((len(g),L.N))]*3; Z=list(Z); Z[e]=M; rows.append(sp.hstack(Z).tocsr()); rhs.append(np.zeros(len(g)))
        Sm=sp.block_diag([S*lam]*3); rows.append(Sm); rhs.append(np.zeros(Sm.shape[0])); rows.append(sp.eye(3*L.N)*.01); rhs.append(np.zeros(3*L.N))
        A_=sp.vstack(rows).tocsr(); b=np.concatenate(rhs); x=sl.spsolve((A_.T@A_).tocsc(),A_.T@b); L.c=x.reshape(3,-1).T
    if verbose:
        [print(r) for r in res]
        for (a,b),(k,uv,n) in zip(P3,PT+[(0,0,'left')]*len(LEFT)+[(0,0,'opening')]*len(OPEN[0])): print(n,a.round(),'->',b.round(),'warp gives',L(a)[0].round(1))
        a=np.array(FIX); print('front edge moves',np.abs(L(a)-a).max(0).round(1))
        q=np.array([(x,y,z) for x in range(-660,661,60) for y in range(760,1120,60) for z in(700,760,820,860)],float); J=np.stack([(L(q+np.eye(3)[e])-L(q)) for e in range(3)],2); sv=np.linalg.svd(J)[1]; print('stretch',sv.min().round(2),sv.max().round(2))
    return L
if __name__=='__main__':
    import sys; L=fit(float(sys.argv[1]) if len(sys.argv)>1 else .03); pickle.dump(L,open('ffd.pkl','wb'))
