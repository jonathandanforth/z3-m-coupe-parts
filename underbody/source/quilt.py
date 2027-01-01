"""Embossed heat-shield sheet: a thin closed solid lofted through cross-sections, with raised cells like BMW's quilted foil."""
from lib import *
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
def resample(L,n,K):
    """points along the section, always keeping its folds: K cells per segment"""
    o=[L[0]]
    for a,b,k in zip(L,L[1:],K): o+=[tuple(np.array(a)+(np.array(b)-np.array(a))*i/k) for i in range(1,k+1)]
    return np.array(o,float)
def split(L,n):
    d=np.linalg.norm(np.diff(np.array(L,float),axis=0),axis=1); K=[1]*len(d)
    while sum(K)<n-1: K[int(np.argmax(d/np.array(K)))]+=1
    return K
def quilt(st,nu,cell=30.,t=1.2,amp=2.4,side=1):
    """st: [(y,[(x,z)...])]; side +1 or -1 picks the face that gets the raised cells"""
    ys=[s[0] for s in st]; nv=max(2,int(round((ys[-1]-ys[0])/cell))+1); K=split(st[len(st)//2][1],nu); nu=sum(K)+1; S=np.array([resample(s[1],nu,K) for s in st]); yy=np.linspace(ys[0],ys[-1],nv)
    G=np.zeros((nv,nu,3)); 
    for i in range(nu):
        for a in(0,1): G[:,i,0 if a==0 else 2]=np.interp(yy,ys,S[:,i,a])
        G[:,i,1]=yy
    du=np.gradient(G,axis=1); dv=np.gradient(G,axis=0); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2,keepdims=True); N*=side; B=G-N*t; T=[]
    q=lambda *p:T.append(p)
    for j in range(nv-1):
        for i in range(nu-1):
            a,b,c,d=G[j,i],G[j,i+1],G[j+1,i+1],G[j+1,i]; m=(a+b+c+d)/4+(N[j,i]+N[j,i+1]+N[j+1,i+1]+N[j+1,i])/4*amp
            q(a,b,m);q(b,c,m);q(c,d,m);q(d,a,m); a,b,c,d=B[j,i],B[j,i+1],B[j+1,i+1],B[j+1,i]; q(a,b,c);q(a,c,d)
    for i in range(nu-1):
        for j in(0,nv-1): q(G[j,i],G[j,i+1],B[j,i+1]);q(G[j,i],B[j,i+1],B[j,i])
    for j in range(nv-1):
        for i in(0,nu-1): q(G[j,i],G[j+1,i],B[j+1,i]);q(G[j,i],B[j+1,i],B[j,i])
    sew=BRepBuilderAPI_Sewing(1e-4)
    for p in T: sew.Add(Face.makeFromWires(Wire.makePolygon([v(x) for x in p],close=True)).wrapped)
    sew.Perform(); sh=cq.Shape.cast(sew.SewedShape()); s=Solid.makeSolid(sh if isinstance(sh,cq.Shell) else sh.Shells()[0])
    from OCP.ShapeFix import ShapeFix_Solid
    f=ShapeFix_Solid(s.wrapped); f.Perform(); s=cq.Shape.cast(f.Solid()); return s if s.Volume()>0 else Solid(s.wrapped.Reversed())
