import sys;sys.path.insert(0,'work/w/ov');from ov import *
X='project/work2/31bc1967/x/'
def zid(m,c,W,H):
    """depth and face id"""
    p,z=pr(c,m.vertices);Z=np.full((H,W),1e9);I=np.full((H,W),-1,int);T=m.faces;P=p[T];zi=1/z[T];ok=(z[T]>1).all(1)
    lo=np.floor(P.min(1)).astype(int);hi=np.ceil(P.max(1)).astype(int);ok&=(hi[:,0]>=0)&(hi[:,1]>=0)&(lo[:,0]<W)&(lo[:,1]<H)
    for i in np.nonzero(ok)[0]:
        x0,y0=max(lo[i,0],0),max(lo[i,1],0);x1,y1=min(hi[i,0]+1,W),min(hi[i,1]+1,H)
        if x1<=x0 or y1<=y0: continue
        a,b,d=P[i];den=(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])
        if abs(den)<1e-9: continue
        U,V=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
        w1=((U-a[0])*(d[1]-a[1])-(V-a[1])*(d[0]-a[0]))/den;w2=((b[0]-a[0])*(V-a[1])-(b[1]-a[1])*(U-a[0]))/den;w0=1-w1-w2
        M=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6)
        if not M.any(): continue
        zz=1/(w0*zi[i,0]+w1*zi[i,1]+w2*zi[i,2]);s=Z[y0:y1,x0:x1];u=M&(zz<s);s[u]=zz[u];I[y0:y1,x0:x1][u]=i
    return Z,I
def scam(c,s,ox=0,oy=0):
    c=c.copy();c[6]*=s;c[7]=(c[7]+.5)*s-.5-ox;c[8]=(c[8]+.5)*s-.5-oy;return c
def Gs(s):
    a=-s*np.radians(2.7);G=np.eye(4);G[:2,:2]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]];G[:3,3]=[s*71,46.5,0];return G
def side(name,s):
    """part drawn for the passenger's switch hole, put on side s (+1 passenger, -1 driver, mirrored)"""
    m=trimesh.load(X+name+'.stl')
    if s<0: m=trimesh.Trimesh(m.vertices*[-1,1,1],m.faces[:,::-1],process=False)
    m.apply_transform(Gs(s));return m
