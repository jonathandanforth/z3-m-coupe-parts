"""Fine surface detail read from the dash photo, laid on the smooth fields: rims, bands, frames, grooves."""
from pods import *
from scipy.spatial import cKDTree
from types import SimpleNamespace as NS
H=2.
def grid(a,n2): return a  # kept for clarity
def resample(g,rel=None,h=H):
    x=np.linspace(g.x[0],g.x[-1],2*int(round((g.x[-1]-g.x[0])/h/2))+1); q=np.linspace(g.q[0],g.q[-1],2*int(round((g.q[-1]-g.q[0])/h/2))+1)
    X,Q_=np.meshgrid(x,q,indexing='ij'); Z=g.f(x,q)
    if rel:   # sampled 4x finer and averaged down, so thin edges stay smooth
        from scipy.ndimage import gaussian_filter
        k=4; xf=np.linspace(x[0],x[-1],k*(len(x)-1)+1); qf=np.linspace(q[0],q[-1],k*(len(q)-1)+1); zf=g.f(xf,qf); A,B=np.meshgrid(xf,qf,indexing='ij')
        P=np.stack([A,0*A,0*A],-1)+B[...,None]*g.Q+zf[...,None]*g.D; Z=Z+gaussian_filter(rel(P.reshape(-1,3)).reshape(A.shape),2.6)[::k,::k]
    n=HF.__new__(HF); n.D,n.Q,n.x,n.q,n.h=g.D,g.Q,x,q,h; n.H=Z; n.f=RectBivariateSpline(x,q,Z,s=0); return n
def dist(P,c): t=cKDTree(c); return t.query(P)
def fill(c,closed=False,step=.8):
    c=np.asarray(c,float); c=np.r_[c,c[:1]] if closed else c; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; t=np.linspace(0,s[-1],int(s[-1]/step)+2); return np.stack([np.interp(t,s,c[:,i]) for i in range(3)],1)
bump=lambda d,a,b,h:h*np.clip(1-((d-(a+b)/2)/((b-a)/2))**2,0,1)
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def hitc(g,uv,n=90): P,ok=g.hit(dens(uv,n) if len(uv)>2 else np.linspace(uv[0],uv[1],n)); return fill(P[ok])
def band(P,seam,inner,hb,hv,end=30):
    """shoulder band between the pad seam and the inner line, with a valley beyond it"""
    ds,i=dist(P,seam); w=cKDTree(inner).query(seam)[0]; wi=np.clip(w[i],8,34); _,j=dist(P,inner); L=len(inner)*.8; s=j*.8; tp=sm(s/end)*sm((L-s)/end)
    ex=np.minimum(dist(P,inner[:1])[0],dist(P,inner[-1:])[0]); u=ds/wi; e=ds-wi
    return tp*np.where(u<1,hb*(4*np.clip(u,0,1)*(1-np.clip(u,0,1)))**.7,-hv*(e/5)*np.exp(1-np.maximum(e,0)/5))
SEAM3=fill(SM)
BAND_D=[(640,533),(700,537),(760,548),(805,563),(838,581),(872,603),(890,634),(906,673),(915,707),(916,744),(922,785),(927,815)]
BAND_P=[(1272,790),(1269,740),(1264,690),(1261,638),(1264,593),(1284,554),(1314,529),(1365,516),(1432,512),(1494,512),(1540,517)]
def rel_driver(d,vent,outl,pockets):
    ed=fill(d.edge,True); a,_=d.hit([(334,706)]); b,_=d.hit([(870,684)]); a,b=a[0],b[0]; I=fill(hitc(d,BAND_D)); V,O=fill(vent,True),fill(outl,True); K=[fill(q,True) for q in pockets]
    G1=hitc(d,[(158,846),(220,848),(290,846),(350,843)]); 
    def f(P):
        e,_=dist(P,ed); zl=a[2]+(P[:,0]-a[0])/(b[0]-a[0])*(b[2]-a[2]); lo=sm((zl-P[:,2])/2.5+.5)
        r=lo*(bump(e,-1,16,4.2)-bump(e,15,23,1.6))+(1-lo)*(3.2*np.clip(1-e/20,0,1)**.7)
        r+=band(P,SEAM3,I,2.4,2.6)
        o,_=dist(P,O); r+=bump(o,.5,7,2.3)-bump(o,7,10.5,1.)
        for k in K: q,_=dist(P,k); r+=bump(q,-2,4.5,1.5)
        return r
    return f
def rel_pass(p,vent,outl,lid):
    I=fill(hitc(p,BAND_P)); V,O=fill(vent,True),fill(outl,True); S=SEAM3*[-1,1,1]; L=fill(lid,True); G1=hitc(p,[(1677,754),(1730,752),(1786,750)])
    def f(P):
        r=band(P,S,I,2.2,2.2); o,_=dist(P,O); r+=bump(o,.5,7,2.3)-bump(o,7,10.5,1.)
        l,_=dist(P,L); r-=bump(l,-4,4,1.0); return r
    return f
if __name__=='__main__':
    import pickle; d,p=pickle.load(open('pods.pkl','rb')); print(len(hitc(d,BAND_D)),len(hitc(p,BAND_P)))
