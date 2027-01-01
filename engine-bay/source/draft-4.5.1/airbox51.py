"""stock airbox 4.5.1: horn, mouth, arm and wire clips measured in two photos solved together (R front, T above). The horn leans toward the engine and is 80 mm thick, was 97; the arm sits 6 mm further forward and its front wall leans back"""
import sys;SA=sys.argv[1:];sys.argv=['x']
import airbox45 as A
from airbox45 import *
OUT='work/n51/';os.makedirs(OUT+'fine',exist_ok=True)
# crease measured in the photos: y, half width of the cut line, its middle x z, height of the horn over the cut line
_C=np.array([(-219,1.6,337.2,723.7,.5),(-216,9.2,336.7,723.8,2.4),(-211,14.6,335.8,724,4.9),(-205,18.5,335.2,724.2,7.6),(-196,24,335.2,723.9,11.3),(-185,28.2,335.3,723.2,15.3),(-172,32,335.8,722.6,19.6),(-160,35.4,336.3,721.6,23.6),(-148,38.3,336.7,720.7,27.6)])
_r=(_C[:,1]**2+_C[:,4]**2)/2/_C[:,4];_d=_r-_C[:,4]
HY=np.r_[-300,_C[:,0],-124,-100,-79,-40.];HX=np.r_[337.,_C[:,2]-.4225*_d,334.2,335.6,335.4,335.2];HZ=np.r_[723,_C[:,3]-.906*_d,711.3,712.3,711.6,711.2]
RY=np.r_[-300,-220.5,_C[:,0],-124,-100,-88,-84.,-40];RR=np.r_[.2,.2,_r,41.,40.2,40,40.4,40.4]
# arm: y z, top edge flat, front wall leaning
ARM=np.array([(-226.,744.3),(-167.5,744.3),(-169.5,703.),(-198.,703.)])
def armsd(y,z,off=0,r=4.):
    from sdfkit import inpoly
    c=ARM.mean(0);n=len(ARM);L=[]
    # inset polygon by r, so that the corners come out round
    P=ARM;E=np.roll(P,-1,0)-P;s=np.sign(np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]));N_=np.c_[E[:,1],-E[:,0]]*s;N_/=np.linalg.norm(N_,axis=1)[:,None];d=np.sum(N_*P,1)-r;Q=[]
    for i in range(n):j=(i-1)%n;Q.append(np.linalg.solve(np.stack([N_[j],N_[i]]),[d[j],d[i]]))
    return inpoly(y,z,[tuple(q) for q in Q])-r-off
def back(h=1.):
    lo=(218,-342,536);hi=(424,-82,768);G,lo,n=grid(lo,hi,h);x,y,z=G[...,0],G[...,1],G[...,2]
    zz=z+.04*(y+230);b=inpoly(x,zz,A.SEC).astype('f4')
    X=np.linspace(236,424,400);fy=PC(A.FRX,A.FRY)(X)-np.interp(X,[250,280,340,380,400],[7,5.5,2,1,0]);D,T,S=poly2(x[:,:,0],y[:,:,0],np.c_[X,fy]);fr=np.where(y[:,:,0]>np.interp(x[:,:,0],X,fy),-D,D)[...,None]
    low=np.clip((738-zz)/170,0,1);fr=fr+low*(8+10*np.clip((330-x)/80,0,1))
    re=(y+111.5)+.22*np.clip(700-zz,0,200)*np.clip((420-x)/90,0,1)
    outer=smax(smax(b,fr,9.),re,9.);inner=smax(smax(b+3.,fr+3,7.),re+3,7.)
    yy=y[0,:,0];cx=PC(HY,HX)(yy).astype('f4')[None,:,None];cz=PC(HY,HZ)(yy).astype('f4')[None,:,None];rr=PC(RY,RR)(yy).astype('f4')[None,:,None]
    sl=np.gradient(cz[0,:,0],h);sx=np.gradient(cx[0,:,0],h);kz=(1/np.sqrt(1+sl**2))[None,:,None].astype('f4');kx=(1/np.sqrt(1+sx**2))[None,:,None].astype('f4')
    r=np.hypot(x-cx,z-cz);ho=np.maximum(np.maximum(r-rr,-(y+221)),y+84.);ho=np.maximum(ho,616-zz);hi_=np.maximum(r-rr+3.2,-(y+217))
    out=smin(outer,ho,1.3)
    d=armsd(y,z,2.6);stub=np.maximum(armsd(y,z,-.1),np.maximum(223-x,x-262));rim=smax(d,np.maximum(238.6-x,x-250),1.5)
    out=smin(out,rim,2.);out=np.minimum(out,stub)
    hol=np.minimum(inner,hi_);hol=np.minimum(hol,np.maximum(armsd(y,z,-2.6,3.),np.maximum(210-x,x-262)))
    fp=(x-404)*.8829-(z-712.)*.4695;f=np.maximum(np.maximum(out,-hol),fp+3.);f=np.maximum(f,-np.maximum(np.maximum(hol,-fp-30),fp-1))
    f=np.clip(f,-5,5);f=gaussian_filter(f.astype('f4'),.4/h);m=mesh(f,lo,h,n);print('raw',len(m.faces),m.is_watertight);return polish(m,f,lo,h,n)
def ring(prof,ax=(335.3,711.4),n=180):
    """turned part: prof is r,y"""
    c=M.CrossSection([np.array(prof,float)]);c=c if c.area()>0 else M.CrossSection([np.array(prof,float)[::-1]])
    return M.Manifold.revolve(c,n).transform(np.array([[1,0,0,ax[0]],[0,0,1,0],[0,-1,0,ax[1]]],float))
def bead(r,y,q=1.):a=np.linspace(0,2*np.pi,17)[:-1];return ring(np.c_[r+q*np.cos(a),y+q*np.sin(a)])
def cap(p,r,n=20):
    from pipe5 import sweep
    return man(sweep(np.asarray(p,float),r))
def socket():
    s=ring([(40.8,-50),(45.2,-50),(45.6,-52),(45.6,-68),(43.2,-73),(43.2,-83.6),(37.4+3.,-84.1),(36.9,-84.1),(36.7,-97.5),(34.6,-98.5),(34.6,-82.5),(40.1,-80.8),(40.1,-63),(43.2,-62.4),(43.2,-53.8),(40.8,-53.2)])
    for y,r in((-63.2,45.6),(-66.4,45.6),(-77.6,43.2),(-81.,43.2)):s=s+bead(r,y)
    for sd in(1,-1):
        k=M.CrossSection([np.array([(-6.,0),(6.5,0),(7.,2.2),(3.2,3.4),(1.4,1.6),(-6,1.2)][::1],float)]);k=k if k.area()>0 else M.CrossSection([np.array([(-6.,0),(6.5,0),(7.,2.2),(3.2,3.4),(1.4,1.6),(-6,1.2)],float)[::-1]])
        # catch: block with a hook edge pointing forward
        b=M.Manifold.cube((6.4,9.5,13.),True).translate((335.3+sd*45.4,-76.5,711.4))+M.Manifold.cube((3.,3.,13.),True).translate((335.3+sd*49.6,-73.2,711.4));s=s+b
    return s-ring([(0,-200),(34.6,-200),(34.6,-90),(34.6,-40),(0,-40)])
def clip(sd):
    """wire clip: closed loop, hangs in the lug of the air meter and snaps over the catch"""
    from scipy.interpolate import splprep,splev
    c=335.3;P=[(52.2,-45.5,0),(52.4,-45.6,7),(54.6,-48,9.6),(57.4,-57,10),(57.6,-68,10),(55,-79,9.7),(51.4,-81.2,7.5),(50.4,-81.4,0)];P=P+[(a,b,-q) for a,b,q in P[-2:0:-1]];P=np.array([(c+sd*a,b,711.4+q) for a,b,q in P]);P=np.r_[P,P[:1]]
    t,_=splprep(P.T,s=1.5,k=3,per=True);q=np.array(splev(np.linspace(0,1,181),t)).T;L=[]
    a=np.linspace(0,2*np.pi,13)[:-1];n=len(q)-1;q=q[:-1];T=np.roll(q,-1,0)-np.roll(q,1,0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T,(sd,0.2,0));u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u)
    V=(q[:,None]+1.15*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None])).reshape(-1,3);k=len(a);F=[]
    for i in range(n):
        for j in range(k):A_,B_=i*k+j,i*k+(j+1)%k;C_,D_=((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k;F+=[(A_,B_,D_),(A_,D_,C_)]
    m=trimesh.Trimesh(V,F);m.invert() if m.volume<0 else None;return m
def duct():
    ins=lambda o:M.CrossSection([np.array(o,float)])
    P=ARM if np.sum(ARM[:,0]*np.roll(ARM[:,1],-1)-np.roll(ARM[:,0],-1)*ARM[:,1])>0 else ARM[::-1]
    c=M.CrossSection([P]).offset(-4.,M.JoinType.Miter,4,24).offset(4.,M.JoinType.Round,2,40)
    tube=lambda q,x0,x1:M.Manifold.extrude(q,x1-x0).transform(np.array([[0,0,1,x0],[1,0,0,0],[0,1,0,0]],float))
    o=tube(c,121.5,234)
    for i in range(7):o=o+tube(c.offset(-(3.9-i*.62),M.JoinType.Round,2,24),116.9+i*.7,117.7+i*.7)
    # closed end toward the engine, open into the airbox; seam rib low on both long walls
    i=c.offset(-2.3,M.JoinType.Round,2,24);r=o-tube(i,120.6,240)
    s=c.offset(1.3,M.JoinType.Round,2,24);rib=(tube(s,122.5,222)-tube(i,120,240))^M.Manifold.cube((200,90,2.2)).translate((100,-240,707.))
    r=r+rib-tube(c.offset(.15-.1,M.JoinType.Round,2,24)-c.offset(-60,M.JoinType.Miter,2,24),222.8,240);return r
def trumpet():
    m=trimesh.load(D3+'stock-airbox-outlet-trumpet.stl');v=np.asarray(m.vertices);cy=v[:,1];cx=np.interp(cy,[-190,-100],[322,335.5]);cz=np.interp(cy,[-190,-100],[702,711.5]);k=.79;v=np.c_[cx+(v[:,0]-332.5)*k,cy,cz+(v[:,2]-711.5)*k];m.vertices=v;return m
if __name__=='__main__':
    if 'back' in SA:
        m=decimate(back(float(SA[SA.index('back')+1])),130000);b=man(m)+A.frame();d=sorted(b.decompose(),key=lambda q:-q.volume());print('bodies',[round(q.volume()) for q in d][:5]);k=unman(d[0]);k.export(OUT+'fine/_back.stl');save(k,'stock-airbox-back-half',fine=52000,cap=18500)
        import shutil
        for s_ in('','fine/'):shutil.move('work/n45/'+s_+'stock-airbox-back-half.stl',OUT+s_+'stock-airbox-back-half.stl') if os.path.exists('work/n45/'+s_+'stock-airbox-back-half.stl') else None
    if 'small' in SA:
        for n,k in(('stock-airbox-resonator',duct()),('stock-airbox-sensor-socket',socket()),('stock-airbox-clip-1',clip(1)),('stock-airbox-clip-2',clip(-1)),('stock-airbox-outlet-trumpet',trumpet())):
            m=k if isinstance(k,trimesh.Trimesh) else unman(k);print(n,m.is_watertight,len(m.faces),m.body_count,m.bounds.round(1).tolist(),round(m.volume))
            for s_ in('','fine/'):m.export(OUT+s_+n+'.stl')
