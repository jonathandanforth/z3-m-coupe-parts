# small brick model: a piece of the trim, the glue and the brace, 100 N on one end of the switch's floor
import numpy as np,trimesh,cv2,scipy.sparse as sp,pyamg,sys,time
X='project/work2/31bc1967/x/'
hx,hy,hz=.7,1.,.6
x0,x1,y0,y1,z0,z1=-37.1,16.1,-37.,39.,-36.1-.0,.5
nx=int(round((x1-x0)/hx));ny=int(round((y1-y0)/hy));nz=int(np.ceil((z1-z0)/hz))
xc=x0+hx*(np.arange(nx)+.5);yc=y0+hy*(np.arange(ny)+.5);zc=-2.5+hz*(np.arange(-56,5)+.5);nz=len(zc);z0=zc[0]-hz/2
def vox(m):
    V=np.zeros((nx,ny,nz),bool);sc=8
    for k,z in enumerate(zc):
        s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
        if s is None: continue
        im=np.zeros((ny*sc,nx*sc),np.uint8);L=[np.asarray(l)[:,:2] for l in s.discrete]
        P=[np.round(np.c_[(l[:,0]-x0)/hx*sc-.5,(l[:,1]-y0)/hy*sc-.5]).astype(np.int32) for l in L];cv2.fillPoly(im,P,1)
        V[:,:,k]=(cv2.resize(im.astype(np.float32),(nx,ny),interpolation=cv2.INTER_AREA)>.5).T
    return V
def trimv(whole):
    t=trimesh.load(X+'trim.stl');M=trimesh.transformations.euler_matrix(0,0,np.radians(-2.7))
    if whole: t.apply_scale([-1,1,1]);t.invert()   # driver's side has both walls whole
    M[:3,3]=[71,46.5,0]
    t.apply_transform(np.linalg.inv(M));return vox(t)
def KE(E,nu,a=hx,b=hy,c=hz):
    D=E/((1+nu)*(1-2*nu))*np.array([[1-nu,nu,nu,0,0,0],[nu,1-nu,nu,0,0,0],[nu,nu,1-nu,0,0,0],[0,0,0,(1-2*nu)/2,0,0],[0,0,0,0,(1-2*nu)/2,0],[0,0,0,0,0,(1-2*nu)/2]])
    N=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]]);g=1/np.sqrt(3);K=np.zeros((24,24))
    def B(p):
        d=np.zeros((3,8))
        for i,n in enumerate(N): d[0,i]=n[0]*(1+n[1]*p[1])*(1+n[2]*p[2])/8*2/a;d[1,i]=n[1]*(1+n[0]*p[0])*(1+n[2]*p[2])/8*2/b;d[2,i]=n[2]*(1+n[0]*p[0])*(1+n[1]*p[1])/8*2/c
        M=np.zeros((6,24))
        for i in range(8): x,y,z=d[:,i];M[:,3*i:3*i+3]=[[x,0,0],[0,y,0],[0,0,z],[y,x,0],[0,z,y],[z,0,x]]
        return M
    for p in N*g: b_=B(p);K+=b_.T@D@b_*a*b*c/8
    return K,D@B(np.zeros(3))
def solve(brace,trim,glue,load=(0,13.5),F=100.,E=(1600.,2000.,400.)):
    """materials: brace ASA warm, trim ABS-PC warm, glue"""
    mat=np.zeros((nx,ny,nz),int);mat[trim]=2;mat[brace&~trim]=1;mat[glue&(mat==0)]=3
    e=np.argwhere(mat>0);nid=lambda i,j,k:(i*(ny+1)+j)*(nz+1)+k;i,j,k=e.T
    C=np.c_[nid(i,j,k),nid(i+1,j,k),nid(i+1,j+1,k),nid(i,j+1,k),nid(i,j,k+1),nid(i+1,j,k+1),nid(i+1,j+1,k+1),nid(i,j+1,k+1)]
    u,inv=np.unique(C,return_inverse=True);C=inv.reshape(C.shape);dof=(C[:,:,None]*3+np.arange(3)).reshape(len(C),24);m=mat[i,j,k]
    KS=[KE(v,.38) for v in E];V=np.stack([KS[q-1][0].ravel() for q in(1,2,3)])[m-1];I=np.repeat(dof,24,1).ravel();J=np.tile(dof,(1,24)).ravel();n=3*len(u)
    K=sp.csr_matrix((V.ravel(),(I,J)),(n,n))
    co=np.c_[u//((ny+1)*(nz+1)),(u//(nz+1))%(ny+1),u%(nz+1)];P=np.c_[x0+co[:,0]*hx,y0+co[:,1]*hy,z0+co[:,2]*hz]
    # trim is held where this piece meets the rest of it: front, rear and door side
    tn=np.unique(C[m==2]);fx=np.zeros(len(u),bool);fx[tn]=(P[tn,1]<y0+.1)|(P[tn,1]>y1-.1)|(P[tn,0]>x1-.1);fix=np.repeat(fx,3)
    f=np.zeros(n);pad=(np.abs(P[:,2]+26.1)<.35)&(np.abs(P[:,0]-load[0])<8.6)&(np.abs(P[:,1]-load[1])<1.6);bn=np.zeros(len(u),bool);bn[np.unique(C[m==1])]=True;pad&=bn;f[3*np.nonzero(pad)[0]+2]=-F/pad.sum()
    fr=~fix;A=K[fr][:,fr];BB=np.zeros((n,6));BB[0::3,0]=BB[1::3,1]=BB[2::3,2]=1;BB[0::3,3]=-P[:,1];BB[1::3,3]=P[:,0];BB[1::3,4]=-P[:,2];BB[2::3,4]=P[:,1];BB[0::3,5]=P[:,2];BB[2::3,5]=-P[:,0]
    ml=pyamg.smoothed_aggregation_solver(A.tobsr((3,3)) if fr.sum()%3==0 else A,B=BB[fr],max_coarse=300);r=[]
    U=np.zeros(n);U[fr]=ml.solve(f[fr],tol=1e-6,accel='cg',maxiter=300,residuals=r)
    g=m==3;S=U[dof[g]]@KS[2][1].T;solve.b=(e[m==1],U[dof[m==1]]@KS[0][1].T);return e[g],S,U[dof[:, 2::3]].min(),len(e),r[-1]/r[0],pad.sum()
def glues(brace,trim,sleeve=True,rear=False):
    """bond gaps filled: under the trim over the brace's top edge, and beside the sleeve"""
    G=np.zeros_like(brace);kt=np.argmin(abs(zc-(-3.7-hz/2)));top=brace[:,:,kt];
    for k in range(kt+1,nz):
        if zc[k]<-2.5: G[:,:,k]|=top
    under=G&~trim&~brace;S=np.zeros_like(brace)
    if sleeve:
        ix=np.argmin(abs(xc+12.75));S[ix-1:ix+2,(yc>-20)&(yc<19),:]=True;S[:,:,(zc<-13.1)|(zc>-2.5)]=False
        S&=~trim&~brace
    return under,S
def rep(name,e,S,un,sl):
    """largest stress averaged over about 3 x 3 mm of glue"""
    T=np.zeros((nx,ny,nz,6));T[e[:,0],e[:,1],e[:,2]]=S;out={}
    for n,G in(('under trim',un),('sleeve side',sl)):
        ax=2 if n=='under trim' else 0;w=G.any(ax);cnt=np.maximum(G.sum(ax),1);Q=(T*G[...,None]).sum(ax)/cnt[...,None]
        t=Q[...,2] if ax==2 else Q[...,0];s=np.hypot(Q[...,4],Q[...,5]) if ax==2 else np.hypot(Q[...,3],Q[...,5])
        k=(5,3) if ax==2 else (3,5);W=cv2.blur(w.astype(np.float32),k[::-1]);tm=np.where(w,cv2.blur((t*w).astype(np.float32),k[::-1])/np.maximum(W,1e-6),0);sm=np.where(w,cv2.blur((s*w).astype(np.float32),k[::-1])/np.maximum(W,1e-6),0)
        a=w.sum()*(hx*hy if ax==2 else hy*hz);c=np.sqrt(np.clip(tm,0,None)**2+sm**2);i=np.unravel_index(c.argmax(),c.shape);out[n]=(a,t[w].mean(),tm.max(),sm.max(),c.max())
        print(f'  {name:26s} {n:12s} area {a:4.0f} mm2  mean pull {t[w].mean():5.2f}  peak pull {tm.max():5.2f}  peak shear {sm.max():5.2f}  peak both {c.max():5.2f} MPa at',i)
    return out
if __name__=='__main__':
    t0=time.time();Tt=trimv(False);Tw=trimv(True);b=vox(trimesh.load(X+'v_brace_torn.stl'));p=vox(trimesh.load(X+'v_brace.stl'));print('voxels',Tt.sum(),Tw.sum(),b.sum(),round(time.time()-t0))
    print('overlap',(b&Tt).sum(),(p&Tw).sum())
    np.savez_compressed('v.npz',Tt=Tt,Tw=Tw,b=b,p=p)
    for n,B,T in(('0.9.1 rear wall, torn trim',b,Tt),('0.9.1 plain, whole trim',p,Tw)):
        un,sl=glues(B,T)
        for ld,l in(('front end',(0,13.5)),('rear end',(0,-14.5))):
            t0=time.time();e,S,d,ne,rr,np_=solve(B,T,un|sl,l);print(n,ld,'elements',ne,'pad',np_,'res %.1e'%rr,'down %.2f mm'%d,round(time.time()-t0),'s');rep(n,e,S,un,sl)
