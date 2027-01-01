"""outer edge of the inner fenders, after two photos solved together (silver roadster, gray car): the sheet rolls over beside the
strut tower and drops to the edge of the wheel arch; behind it the side wall stands at the outer end of the fender flange, with two pressed folds."""
from sdfkit import *
D='project/w/d3/stl/';N='work/n45/';O4='project/w/d3_44/stl/'
ip=np.interp
FL=[(150,719.5),(190,720.5),(250,725.5),(310,729.5),(400,733),(460,735),(520,737),(550,742),(600,746),(640,744)]
arch=lambda y:217.4+np.sqrt(np.maximum(485.4**2-(np.asarray(y,float)-3.9)**2,1))
xe=lambda y:ip(y,[-318,-280,-230,-150,-60,0,300],[727,722.5,719,719.5,723,726,729])
class Top:
    """highest surface of a sheet, seen from above"""
    def __init__(s,f,R):s.m=trimesh.load(f);s.R=-1 if R else 1
    def __call__(s,x,y):
        o=np.c_[s.R*np.asarray(x,float),np.asarray(y,float),np.full(len(x),900.)];k,i,_=s.m.ray.intersects_location(o,np.tile((0,0,-1.),(len(o),1)),multiple_hits=True);z=np.full(len(o),np.nan)
        for a,b in zip(i,k[:,2]):z[a]=b if np.isnan(z[a]) else max(z[a],b)
        return z
def bez(P,r,n=5):
    """polyline with rounded corners"""
    P=[np.array(p,float) for p in P];o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b;q=min(r,.45*np.linalg.norm(u),.45*np.linalg.norm(v));u=b+u/np.linalg.norm(u)*q;v=b+v/np.linalg.norm(v)*q
        for t in np.linspace(0,1,n):o.append((1-t)**2*u+2*t*(1-t)*b+t*t*v)
    return np.array(o+[P[-1]])
def dense(p,m):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];t=np.linspace(0,s[-1],m);return np.c_[ip(t,s,p[:,0]),ip(t,s,p[:,1])],s[-1]
def sweep(secs,ys,th,R,weld=28.):
    """sheet of thickness th from cross sections in planes across the car; a row of small spot welds along its outer edge"""
    n=len(secs[0]);A=[];B=[];L=np.r_[0,np.cumsum(np.hypot(np.diff(ys),np.diff([s[-1][1] for s in secs])))]
    for s,y,l in zip(secs,ys,L):
        t=np.gradient(s,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nn=np.c_[-t[:,1],t[:,0]];nn*=np.where(nn[:1,1]<0,-1,1)
        d=np.hypot(s[:,0]-s[-1,0],s[:,1]-s[-1,1]);a=((l+weld/2)%weld)-weld/2;w=.9*np.clip(1-((d-7)**2+a*a)/3.2**2,0,1)**.7
        a_=s-nn*w[:,None];b_=s-nn*(th+w[:,None]*.6);A.append(np.c_[a_[:,0],np.full(n,y),a_[:,1]]);B.append(np.c_[b_[:,0],np.full(n,y),b_[:,1]])
    A,B=np.array(A),np.array(B);k=len(ys);V=np.vstack([A.reshape(-1,3),B.reshape(-1,3)]);I=lambda i,j,b=0:b*k*n+i*n+j;F=[]
    q=lambda a,b,c,d:F.extend([(a,b,c),(a,c,d)])
    for i in range(k-1):
        for j in range(n-1):q(I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1));q(I(i,j,1),I(i,j+1,1),I(i+1,j+1,1),I(i+1,j,1))
        q(I(i,0),I(i,0,1),I(i+1,0,1),I(i+1,0));q(I(i,n-1),I(i+1,n-1),I(i+1,n-1,1),I(i,n-1,1))
    for j in range(n-1):q(I(0,j),I(0,j+1),I(0,j+1,1),I(0,j,1));q(I(k-1,j),I(k-1,j,1),I(k-1,j+1,1),I(k-1,j+1))
    if R:V[:,0]*=-1
    t=trimesh.Trimesh(V,F)
    if t.volume<0:t.invert()
    return t
def front(R):
    n='front-apron'+('-right' if R else '');T=Top(O4+n+'.stl',R);ys=np.r_[np.arange(-315,156,3.),155.8];m=len(ys);XB=[]
    g=np.arange(600,712,1.)
    for y in ys:z=T(g,np.full(len(g),y));XB.append(g[np.isfinite(z)].max())
    from scipy.ndimage import gaussian_filter1d as g1
    XB=np.minimum(g1(np.array(XB),2),np.array(XB))-1.2;zb=T(XB,ys);zi=T(XB-9,ys);zb=g1(np.where(np.isfinite(zb),zb,np.nanmean(zb)),1.2);zi=g1(zi,1.2)
    zc=np.minimum(ip(ys,[-318,-289,-261,-241,-214,-190,-162,-120],[616,624,637,652,667,679,690,730]),zb-3.2-4*np.clip((ys-60)/90,0,1));xc=np.maximum(ip(ys,[-318,-290,-262,-240,-214,-190,-60,156],[721,716.5,711.5,712,713.5,714.5,716.5,717.5]),XB+2.5)
    S=[]
    for y,a,b,i,c,d in zip(ys,XB,zb,zi,xc,zc):
        e=float(arch(y));p=bez([(a-9,i-.35),(a,b-.1),(c,d),(float(xe(y)),e)],7);S.append(dense(p,30)[0])
    s=sweep(S,ys,2.,R);print(n,'strip',s.is_watertight,s.bounds.round(0).tolist())
    k=man(trimesh.load(O4+n+'.stl'))+man(s)
    # front end: the sheet turns down behind the headlight, welded along a seam
    q=S[0];o=[(x,z-.6) for x,z in q[::3]]+[tuple(q[-1])];lo=560.;pl=[(q[0][0]-28,o[0][1])]+o+[(q[-1][0],lo+6),(q[-1][0]-6,lo),(q[0][0]-28,lo)];sg=-1 if R else 1
    c=M.CrossSection([[(p[0],p[1]) for p in (pl if poly_area(pl)>0 else pl[::-1])]]).extrude(2.).rotate((90,0,0)).translate((0,-314.,0));c=c if not R else c.mirror((1,0,0))
    K=k+c;t=big(unman(K));print('joined',t.is_watertight,t.bounds.round(0).tolist(),len(t.faces));save(t,n,19000,fine=34000)
def poly_area(p):p=np.array(p);q=np.roll(p,-1,0);return .5*(p[:,0]*q[:,1]-q[:,0]*p[:,1]).sum()
def rear(R):
    n='rear-inner-fender'+('-right' if R else '');T=Top(O4+n+'.stl',R);ys=np.r_[157.4,np.arange(160,301,3.)];zb=T(np.full(len(ys),709.),ys);zi=T(np.full(len(ys),698.),ys);S=[]
    for y,b,i in zip(ys,zb,zi):S.append(dense(bez([(698,i-.35),(709,b-.1),(716,min(b-1.5,float(arch(y))+16)),(float(xe(y)),float(arch(y)))],6),26)[0])
    s=sweep(S,ys,2.,R);k=man(trimesh.load(O4+n+'.stl'))+man(s);t=big(unman(k));print(n,s.is_watertight,t.is_watertight,t.bounds.round(0).tolist(),len(t.faces));save(t,n,17500,fine=26000)
SO=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
def wall(R,h=.8):
    n='fender-side-wall'+('-right' if R else '');T=Top(N+'rear-inner-fender'+('-right' if R else '')+'.stl',R);g=np.r_[np.arange(158,556,4.),555.];lo1=T(np.full(len(g),709.6),g);lo0=T(np.full(len(g),691.),g)
    P,lo,nn=grid((684,154,400),(716,644,752),h);x,y,z=P[...,0],P[...,1],P[...,2];Y=y[0,:,0];w=SO((Y-396)/14)
    fz=ip(Y,*zip(*FL));bz=np.where(Y<400,ip(Y,g,lo1),ip(Y,g,lo0));bz=np.where((Y>=396)&(Y<=410),np.minimum(ip(Y,g,lo1),ip(Y,g,lo0)),bz)+.3
    fz,bz,w=[np.broadcast_to(a[None,:,None],x.shape) for a in(fz.astype('f4'),bz.astype('f4'),w.astype('f4'))]
    dep=0.
    for c,b in((272.,9.5),(325.,10.5)):dep=dep+7.5*np.exp(-np.abs((y-c)/b)**3)*SO((z-(bz+8))/26)
    xs=(709.9-dep)*(1-w)+691.2*w
    # pressed pads in the set-back part, as before
    for c,L in((470.,1),(530.,1)):
        a,b=bz+30,fz-34;m=(a+b)/2;q=np.maximum(abs(y-c)-13,abs(z-m)-np.maximum(b-a,0)/2);xs=xs+3.2*SO(.5-q/7)*w*(b-a>50)
    if not R:q=np.maximum(abs(y-602)-13,abs(z-(bz+fz)/2)-100);xs=xs+3.2*SO(.5-q/7)
    gx=np.abs(np.diff(xs,axis=1,append=xs[:,-1:]))/h;f=(abs(x-xs)*1/np.sqrt(1+gx*gx))-1.
    f=np.maximum(f,np.maximum(bz-z,z-fz));out=np.where(w>.5,711.,xs+1.);out=xs+1.+(711.-xs-1.)*w
    fl=np.maximum(np.maximum(689.8-x,x-out),np.maximum(z-fz,fz-2.-z));f=smin(f,fl,2.5);f=np.maximum(f,z-fz)
    f=np.maximum(f,np.maximum(157.4-y,y-640.))
    for yy in range(200,640,88):
        zz=float(ip(yy,*zip(*FL)));pd=np.maximum(np.maximum(abs(y-yy)-13,abs(x-700.5)-6.8),np.maximum(z-zz-1.2,zz-1-z));f=smin(f,pd,.6);f=np.maximum(f,np.maximum(3.4-np.hypot(x-700.5,y-yy),-1e3)*np.where(abs(z-zz)<6,1,-1e3) if 0 else np.where(abs(z-zz)<6,3.4-np.hypot(x-700.5,y-yy),-1e3))
    yy,zz=(602.,float((ip(555,g,lo0)+ip(602,*zip(*FL)))/2)) if R else (372.,690.);f=np.maximum(f,11-np.hypot(y-yy,z-zz))
    if R:
        for a,b in((428.,700.),(448.,697.)):f=np.maximum(f,4.5-np.hypot(y-a,z-b))
    t=polish(mesh(f,lo,h,nn),f,lo,h,nn);t=remesh(t,.05,1.6,3,feat=40) if 0 else t
    if R:t.vertices[:,0]*=-1;t.invert()
    print(n,t.is_watertight,t.bounds.round(0).tolist(),len(t.faces),t.body_count);save(t,n,17500,fine=26000)
if __name__=='__main__':
    for a in sys.argv[1:] or ['f','r','w']:
        for R in(0,1):{'f':front,'r':rear,'w':wall}[a](R)
