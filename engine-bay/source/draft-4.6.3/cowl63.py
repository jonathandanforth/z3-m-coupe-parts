"""4.6.3: cowl cover without waves. Each calm field (rear strip under the windshield, tray in the middle, slopes beside it) gets one smooth surface through the same points; the sheet keeps its thickness, holes and outlines.
Works on the finished meshes: every point moves only up or down, by a smooth field. Car axes, writes work/n463"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from hm import hmap
from scipy.ndimage import gaussian_filter,binary_erosion,binary_dilation,map_coordinates,label,distance_transform_edt as edt
D='project/w/d3/';xs,ys,Z=hmap(D+'light/cowl-cover.stl',-700,700,440,860,1.);X,Y=np.meshgrid(xs,ys);ok=np.isfinite(Z)
def robust(k,B,it=12,s=.5):
    A=B(X[k],Y[k]);b=Z[k];w=np.ones(len(b))
    for _ in range(it):C=np.linalg.lstsq(A*w[:,None],b*w,rcond=None)[0];e=A@C-b;w=1/np.sqrt(1+(e/s)**2)
    print('  points',len(b),'off',np.percentile(abs(e),[50,90,99]).round(2));return lambda x,y:B(x,y)@C
def poly(nx,ny,x0,sx,y0,sy):return lambda x,y:np.stack([((np.asarray(x,float)-x0)/sx)**i*((np.asarray(y,float)-y0)/sy)**j for i in range(nx+1) for j in range(ny+1)],-1)
def disk(r):g=np.arange(-r,r+1);return g[:,None]**2+g[None]**2<=r*r
def norm_blur(F,k,g):
    """carry the values of the cells k smoothly into their surroundings"""
    o=np.where(k,F,0.);out=np.zeros_like(F);have=np.zeros(F.shape,bool)
    for q in g:a=gaussian_filter(o,q);b=gaussian_filter(k.astype(float),q);h=(b>.02)&~have;out[h]=(a/np.maximum(b,1e-9))[h];have|=h
    return np.where(k,F,out)
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
ip=np.interp;CLIPS=[(79,615,1.),(281,635.5,8.),(445.5,676,15.),(604.5,753,29.)]
def edge():
    e=np.array([ys[np.flatnonzero(ok[:,i])[-1]] if ok[:,i].any() else np.nan for i in range(len(xs))]);a=np.abs(xs);k=(a<640)&np.isfinite(e);A=np.abs(xs[k])/640;B=lambda u:np.stack([u**0,u**2,u**3,u**4,u**6,np.clip(u-.3,0,1)**3,np.clip(u-.6,0,1)**3],-1);w=np.ones(k.sum())
    for _ in range(60):C=np.linalg.lstsq(B(A)*w[:,None],e[k]*w,rcond=None)[0];r=e[k]-B(A)@C;w=1/np.sqrt(1+(np.maximum(r,0)/.3)**2+(np.minimum(r,0)/1.5)**2)
    f=lambda x:B(np.minimum(np.abs(np.asarray(x,float)),640)/640)@C;print('rear edge: sticks out up to',r.max().round(1),'in by',(-r.min()).round(1),[(int(x),round(float(f(x)),1)) for x in(0,100,200,300,400,500,600)]);return e,f
def field():
    e0,f=edge();a=np.abs(X);win=sm((655-a)/30)
    E0=gaussian_filter(np.where(np.isfinite(e0),e0,np.nan_to_num(f(xs))),1.);E1=f(xs)
    # 1. the sheet drawn straight at the rear: points move along the car so that the edge is one clean curve
    d0=E0[None]-Y;dy=(E1-E0)[None]*sm((48-d0)/40)*win
    # 2. heights of the strip, as a function of the place across and the distance from the edge
    Z1=np.full_like(Z,np.nan)
    for i in range(len(xs)):
        c=ok[:,i]
        if c.sum()>5:yn=ys[c]+dy[c,i];o=np.argsort(yn);Z1[:,i]=np.interp(ys,yn[o],Z[c,i][o],left=np.nan,right=np.nan)
    d=E1[None]-Y;ok1=np.isfinite(Z1);cl=np.zeros(Z.shape,bool)
    for x,y,g in CLIPS:
        for q in(1,-1):k_=np.radians(g*q);cl|=(np.abs((X-q*x)*np.cos(k_)+(Y-y)*np.sin(k_))<18.5)&(np.abs(-(X-q*x)*np.sin(k_)+(Y-y)*np.cos(k_))<12.5)
    grill=binary_dilation(~ok1,iterations=5)
    def fit(k,nd,it=25,s=.4):
        U=lambda u:np.stack([u**0,u**2,u**4,u**6,np.clip(u-.35,0,1)**3,np.clip(u-.6,0,1)**3],-1);B=lambda x,t:np.stack([p*(t/20)**j for p in U(np.abs(x)/640).T for j in range(nd+1)],-1);A=B(X[k],d[k]);b=Z1[k];w=np.ones(len(b))
        for _ in range(it):C=np.linalg.lstsq(A*w[:,None],b*w,rcond=None)[0];r=A@C-b;w=1/np.sqrt(1+(r/s)**2)
        print('  strip',len(b),'off',np.percentile(abs(r),[50,90,99]).round(2));return (B(X.ravel(),d.ravel())@C).reshape(X.shape)
    lo=gaussian_filter(np.where(ok1,Z1,0),0)
    gy=np.gradient(np.where(ok1,Z1,np.nan),axis=0)
    zo=(a<628)&ok1&~cl
    A_=fit(zo&(d>26)&(d<52)&~binary_dilation(~ok1,iterations=3),2);B_=fit(zo&(d>1.5)&(d<11),1);h=2.5;T=.5*(A_+B_-np.sqrt((A_-B_)**2+h*h*4))
    w=sm((46-d)/14)*win;dz=np.where(ok1&~cl,np.clip(T-Z1,-15,15),np.nan);k=np.isfinite(dz)&(d<60)&(d>-1);dz=norm_blur(np.nan_to_num(dz),k,(6,12,25,60))*w
    # 3. floor of the tray in the middle: one calm surface, the same left and right
    hw=ip(Y,[466,480,490,510,560,575,586],[92,97,101,108,122,124,112]);holes=((np.abs(X-88)<21)&(np.abs(Y-495)<24))|(np.hypot((X+92)/17,(Y-483)/21)<1)|(np.hypot(X+22,Y-515)<16);step=(X>25)&(Y<482)
    m=ok&(np.abs(X)<hw)&(Y>468)&(Y<584)&~holes&~step;U=lambda x,y:np.stack([(x/100)**i*((y-525)/55)**j for i in(0,2,4) for j in range(5)],-1);A=U(X[m],Y[m]);b=Z[m];w=np.ones(len(b))
    for _ in range(40):C=np.linalg.lstsq(A*w[:,None],b*w,rcond=None)[0];r=A@C-b;w=1/np.sqrt(1+(r/.5)**2)
    print('  tray',len(b),'off',np.percentile(abs(r),[50,90,99]).round(2));F=(U(X.ravel(),Y.ravel())@C).reshape(X.shape)-Z
    r=np.hypot(X-88,(Y-495)/1.08);dep=float(np.median((-F)[ok&(r>17)&(r<25)&(Y>490)]));print('  recess at the middle wiper spindle',round(dep,1));F=F+dep*sm((45-r)/21)                # clean round recess, as deep as before
    ins=np.minimum.reduce([hw+5-np.abs(X),Y-463,588-Y]);ma=ok&(np.abs(X)<hw)&(Y>468)&(Y<584)&(np.hypot((X+92)/17,(Y-483)/21)>=1)&~step;t=norm_blur(np.nan_to_num(np.where(ma,F,0)),ma,(4,8,16,40));t=np.where((np.hypot((X+92)/17,(Y-483)/21)<1.1)&(np.abs(X)<hw),gaussian_filter(t,4),t)*sm((ins+6)/12);t*=1-sm((X-15)/20)*sm((487-Y)/12);dz+=np.where(ok1,t,0)
    # 4. the crease across the slopes beside the tray, left by an old change of scale at y 520
    q=np.where(ok1,Z1,0);g=gaussian_filter(q,(11,5))/np.maximum(gaussian_filter(ok1.astype(float),(11,5)),1e-6);far=edt(ok1)
    w=sm((34-np.abs(Y-519))/18)*sm((np.abs(X)-ip(Y,[480,520,560],[128,138,150]))/10)*sm((far-6)/10)*(1-sm((np.abs(X)-225)/12)*(X<0))*(np.abs(X)<330);dz+=np.where(ok1,(g-Z1)*w,0)
    return dy,dz,Z1,ok1,d,f
if __name__=='__main__':
    dy,dz,Z1,ok1,d,fe=field();np.savez('work/cowlf.npz',dy=dy,dz=dz,Z1=Z1,xs=xs,ys=ys);k=ok1&(d<46)&(np.abs(X)<620);print('dz',np.percentile(dz[k],[1,10,50,90,99]).round(2),'dy',np.nanmin(dy).round(1),np.nanmax(dy).round(1))
    from scipy.interpolate import RectBivariateSpline as RS
    def past(z):
        z=z.copy();e=np.argmax(np.where(np.isfinite(z),np.arange(len(ys))[:,None],-1),0)
        for i in range(len(xs)):
            j=e[i]
            if np.isfinite(z[:,i]).sum()>20:g=(z[j-3,i]-z[j-9,i])/6;z[j-2:,i]=z[j-3,i]+g*np.arange(1,len(ys)-j+3)
        return np.nan_to_num(z)
    Ze0=past(Z1);Ze1=past(Z1+dz);okf=Ze0>1
    if sys.argv[1:]!=['look']:
        from dec63 import good,closed
        from sdfkit import man
        import manifold3d as M
        ex=np.r_[np.arange(-628,629,4.)];cv=fe(ex)-(1.1+1.4*sm((abs(ex)-400)/50))*sm((628-abs(ex))/25);tool=M.Manifold.batch_boolean([M.Manifold.hull_points(np.array([(a,y0,z) for a,y0 in((x0,c0),(x1,c1),(x0,c0+40),(x1,c1+40)) for z in(780,930)],'f4')) for x0,x1,c0,c1 in zip(ex,ex[1:],cv,cv[1:])],M.OpType.Add)
        fy=RS(ys,xs,np.nan_to_num(dy),kx=1,ky=1);fz=RS(ys,xs,dz,kx=1,ky=1)
        for d_,cap in(("light",70000),("stl",19400)):
            t=trimesh.load(D+'light/cowl-cover.stl');n0=len(t.faces);t=t.subdivide_to_size(3.2);v=t.vertices.copy();y=v[:,1]+fy.ev(v[:,1],v[:,0]);zo=RS(ys,xs,Ze0,kx=1,ky=1).ev(y,v[:,0]);zn=RS(ys,xs,gaussian_filter(Ze1,1.2),kx=3,ky=3).ev(y,v[:,0]);top=abs(v[:,2]-zo)<.4;z2=v[:,2]+fz.ev(y,v[:,0]);wd=gaussian_filter(((abs(dz)>.02)&(edt(okf)>4)).astype(float),3);wv=RS(ys,xs,wd,kx=1,ky=1).ev(y,v[:,0]).clip(0,1);v[:,2]=np.where(top,z2+(zn-z2)*wv*(abs(zn-z2)<1.5),z2);v[:,1]=y;k=man(trimesh.Trimesh(v,t.faces,process=False))-tool;k=max(k.decompose(),key=lambda x:x.volume());q=closed(k);q=q if len(q.faces)<=cap else good(q,cap)
            print(d_,n0,len(t.faces),len(q.faces),q.is_watertight,round(t.volume/1e3,1),round(q.volume/1e3,1));q.export('work/n463/%s/cowl-cover.stl'%d_)
    if sys.argv[1:]!=['look']:
        for n in sorted(os.listdir(D+'stl')):
            n=n[:-4]
            if not n.startswith(('cowl-clip','cowl-pattern','cowl-grille','cowl-flange')):continue
            for d_ in('stl','light'):
                f='project/w/d3/%s/%s.stl'%(d_,n);f=f if os.path.exists(f) else D+'stl/%s.stl'%n;t=trimesh.load(f)
                if n.startswith('cowl-clip'):
                    B=[]
                    for b in t.split(only_watertight=False):c=b.bounds.mean(0);b.vertices=b.vertices+[0,float(fy.ev(c[1],c[0])),float(fz.ev(c[1],c[0]))];B.append(b)
                    t=trimesh.util.concatenate(B)
                else:
                    c0=len(t.faces);t=t.subdivide_to_size(6.);v=t.vertices.copy();y=v[:,1]+fy.ev(v[:,1],v[:,0]);v[:,2]+=fz.ev(y,v[:,0]);v[:,1]=y;t=closed(man(trimesh.Trimesh(v,t.faces,process=False)));cap=max(c0,17000) if d_=='stl' else max(c0,30000);t=t if len(t.faces)<=cap else good(t,cap,1)
                t.export('work/n463/%s/%s.stl'%(d_,n));print(n,d_,len(t.faces),t.is_watertight) if d_=='stl' or not t.is_watertight else 0
    if sys.argv[1:]==['look']:
        import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
        f,A=plt.subplots(2,1,figsize=(20,12))
        for q,z in zip(A,(Z1+dz,dz)):
            if z is dz:q.imshow(np.where(ok1,z,np.nan),origin='lower',cmap='RdBu',vmin=-5,vmax=5,extent=(-700,700,440,860));continue
            g=np.gradient(z);q.imshow((-g[1]*.5-g[0]*.5+.6)/np.sqrt(1+g[0]**2+g[1]**2),origin='lower',cmap='gray',extent=(-700,700,440,860),vmin=0,vmax=1)
        plt.tight_layout();plt.savefig('work/refx/w4.png',dpi=70)
