"""4.6: taped loom on the car's left fender after the owner's scan from above: it lies on the sheet in the corner beside the tower and dives under the end of
the front panel; thin hose, branch and plug beside it; ribbed rubber stops of the hood after the open-hood photo. Written in the new frame."""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2/t46']
from sdfkit import *
import move46 as MV
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d as G1
D='project/w/d3/';N='project/w/s2/t46/n46/'
A=trimesh.load(D+'light/front-apron.stl');AR=trimesh.load(D+'light/front-apron-right.stl')
def ztop(P,m=A):
    P=np.asarray(P,float);o=np.c_[P[:,:2],np.full(len(P),900.)];l,r,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(P),1)));z=np.full(len(P),np.nan)
    for p,i in zip(l,r):z[i]=np.nanmax([z[i],p[2]])
    return z
def spl(P,step=2.):
    P=np.asarray(P,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.7)];c=CubicSpline(t,P);q=c(np.linspace(0,t[-1],2000));s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.arange(0,s[-1],step);return np.c_[[np.interp(u,s,q[:,i]) for i in range(q.shape[1])]].T
def rest(Q,r,lift=.4):
    """height of a round cable that lies on the sheet"""
    a=np.linspace(0,2*np.pi,16,endpoint=False);z=np.full(len(Q),-1e9)
    for k in(0,.3,.55,.75,.9,.98):
        for t in a:
            h=ztop(Q[:,:2]+k*r*np.array([np.cos(t),np.sin(t)]));h=np.where(np.isfinite(h),h,-1e9);z=np.maximum(z,h+r*np.sqrt(1-k*k)*1.0)
    return z+lift+.6
def smoothup(z,s,n=60):
    y=z.copy()
    for _ in range(n):y=np.maximum(G1(y,s,mode='nearest'),z)
    return G1(y,s/2,mode='nearest')
def shift(P):
    P=np.asarray(P,float);Q=np.c_[P,np.full(len(P),700.)];return (Q+MV.disp('front-apron',Q))[:,:2]
def sweep(Q,r,name,h,cap,fine,tape=0,flat=1.,pitch=11.,out=N):
    Q=np.asarray(Q);d=spl(Q,.6);T=np.gradient(d,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(d,axis=0),axis=1))]
    lo=d.min(0)-r-3;hi=d.max(0)+r+3;G,lo,n=grid(tuple(lo),tuple(hi),h);sh=G.shape[:3];P=G.reshape(-1,3);tr=cKDTree(d);dist,i=tr.query(P,distance_upper_bound=r+4);ok=np.isfinite(dist);f=np.full(len(P),4.,np.float32);i=i[ok];v=P[ok]-d[i];t=T[i];al=(v*t).sum(1);w=v-al[:,None]*t;S_=s[i]+al
    up=np.array([0,0,1.])-t*t[:,2:3];up/=np.linalg.norm(up,axis=1)[:,None];sd=np.cross(t,up);x=(w*sd).sum(1);z=(w*up).sum(1);a=np.arctan2(z,x);rr=np.hypot(x,z/flat)
    g=rr-r
    if tape:
        u=(S_/pitch+a/(2*np.pi))%1.;g=g-tape*np.clip(np.minimum(u/.08,(1-u)/.92),0,1)
        g=g-.35*np.sin(S_/37.)*np.sin(2*a+S_/53.)                         # hand-wrapped, never quite round
    g=np.maximum(g,np.maximum(-S_-1.,S_-s[-1]-1.));f[ok]=np.clip(g,-4,4);f=f.reshape(sh);m=mesh(f,lo,h,n);m=polish(m,f,lo,h,n);return save(m,name,fine=fine,cap=cap,out=out)
from scipy.spatial import cKDTree
def main():
    old=trimesh.load(D+'stl/fender-harness.stl');V=np.asarray(old.vertices);end=V[V[:,1]>V[:,1].max()-5].mean(0) if V[:,1].max()>150 else np.array([645.3,157,751.])
    pl=shift([(647,120),(647,100),(646.5,60),(646,20),(639,-20),(632,-45),(616,-80),(600,-105),(593.5,-122),(593,-138),(600,-165),(610,-190),(616,-212)])
    R=8.;Q=spl(np.r_[[[645.3,157.5],[646,140]],pl,[[613.5,-234],[610,-252],[603,-270],[598,-290]]]);z=smoothup(rest(Q,R),5.,14);y=Q[:,1];z=np.where(y>125,z*(1-np.clip((y-125)/30,0,1))+np.maximum(z,751.)*np.clip((y-125)/30,0,1),z)
    lim=np.interp(-y,[240,250,262,276,290],[1e9,661.,653.,640.,616.]);z=np.where(y<-240,np.minimum(z,lim),z);z=G1(z,3,mode='nearest');L=np.c_[Q,z];print('loom',len(L),'z',L[::22].round(0).astype(int).tolist())
    sweep(L[::6],R,'fender-harness',.62,18000,45000,tape=.55);np.save('work/lm/loom.npy',L)
    # hose: beside the loom at the rear, then its own way over the ledge
    r=3.6;i=[np.argmin(abs(L[:,1]-v)) for v in(128,105,89,72,40,10,-15)];q=np.array([L[k,:2]+[e,0] for k,e in zip(i,(12.6,16.5,18.5,17.5,16.5,15.5,12.6))]);p2=shift([(641,-50),(643,-85),(646,-130),(646.5,-165),(645.5,-195),(639,-225),(631,-243)]);cl=trimesh.load(N+'harness-clip.stl');_z=globals()['ztop'];globals()['ztop']=lambda P,m=A:(lambda a,b:np.where(np.isfinite(b),np.maximum(a,b),a))(_z(P,m),_z(P,cl));H=spl(np.r_[q,p2,[[624,-253],[618,-268]]]);zh=rest(H,r);d=np.linalg.norm(H[:,None]-L[None,:,:2],axis=2);j=d.argmin(1);d=d.min(1);zl=np.where(d<R+r,L[j,2]+np.sqrt(np.maximum((R+r+.4)**2-d*d,0)),-1e9);zl=np.where(H[:,1]<-238,-1e9,zl);zh=smoothup(np.maximum(zh,zl),3.,8);zh=np.where(H[:,1]<-244,np.minimum(zh,np.interp(-H[:,1],[244,256,272],[664,660,655])),zh);globals()['ztop']=_z;C=np.c_[H,G1(zh,2,mode='nearest')];sweep(C[::5],r,'fender-cable',.5,14000,30000);np.save('work/lm/hose.npy',C)
    # branch: from the plug's front end along the inner side and down
    r=3.;b=shift([(616,-172),(607,-186),(601,-203),(599,-222),(601,-240)]);B=spl(b);zb=rest(B,r);d=np.linalg.norm(B[:,None]-L[None,:,:2],axis=2);j=d.argmin(1);d=d.min(1);zb=np.where(d<R+r,np.maximum(zb,L[j,2]+np.sqrt(np.maximum((R+r+.5)**2-d*d,0))),zb);zb=smoothup(zb,2.5,6);BB=np.c_[B,zb];sweep(BB[::4],r,'fender-branch',.42,6000,15000);np.save('work/lm/branch.npy',BB);print('branch',BB[::10].round(0).tolist())
def small():
    L=np.load('work/lm/loom.npy');S='project/w/d3_451/'
    at=lambda y:L[np.argmin(abs(L[:,1]-y))]
    # round plug beside the loom, outboard, axis along the loom
    for d,f in(('stl/',''),('light/','light/')):
        m=trimesh.load(S+d+'harness-plug.stl');b=m.bounds;c=b.mean(0);y=-141.;l=at(y);x=l[0]+8+ (b[1][0]-b[0][0])/2+.6;z=np.nanmax(ztop([(x+a,y+b_) for a in(-8,0,8) for b_ in(-20,0,20)]))+(b[1][2]-b[0][2])/2+.4
        m.apply_translation(np.array([x,y,z])-c);m.export(N+f+'harness-plug.stl')
        if f=='':
            pb=m.bounds;q=m.section(plane_origin=[0,y-6,0],plane_normal=[0,1,0]);qq=np.vstack([e for e in q.discrete])[:,[0,2]];print('plug',(m.bounds).round(0).tolist())
        c=trimesh.load(S+d+'harness-clip.stl');cb=c.bounds;l2=at(28.);o=np.array([641.,28.,751.]) if False else None
    a=np.linspace(0,2*np.pi,48,endpoint=False);l=at(y-6);pts=np.vstack([np.c_[l[0]+8.3*np.cos(a),l[2]+8.3*np.sin(a)],qq+.0]);from scipy.spatial import ConvexHull as CH
    c0=pts[CH(pts).vertices];CS=M.CrossSection;inn=CS([c0]).offset(.15,M.JoinType.Round,2,24);o=inn.offset(1.5,M.JoinType.Round,2,24);band=M.Manifold.extrude(o-inn,9.);box=CS.square((9,7)).translate((l[0]-8.3-7.5,l[2]-1));lockb=M.Manifold.extrude(box-inn,11.).translate((0,0,-1));tail=M.Manifold.extrude(CS([[(l[0]-15,l[2]+4.2),(l[0]-15,l[2]+2.6),(l[0]-36,l[2]-3.4),(l[0]-36,l[2]-1.8)]]),7.).translate((0,0,1));w=band+lockb+tail
    w=w.transform(np.array([[1,0,0,0],[0,0,-1,y-1.5],[0,1,0,0]],float));t=unman(w);print('tie',t.is_watertight,len(t.faces),t.bounds.round(0).tolist())
    for f in('','light/'):t.export(N+f+'harness-tie.stl')
def knob(c,m,name):
    """rubber stop of the hood: tapered, eight ribs, flat top"""
    h=.36;z0=np.nanmedian(ztop([(c[0]+8*np.cos(a),c[1]+8*np.sin(a)) for a in np.linspace(0,6.2,12)],m));G,lo,n=grid((-15,-15,-12),(15,15,25),h);x,y,z=G[...,0],G[...,1],G[...,2];r=np.hypot(x,y);a=np.arctan2(y,x);k=np.pi/4;b=(a+k/2)%k-k/2
    R=np.interp(z,[0,2,4,17,21],[12.2,12.2,11.4,10.2,9.8]);rib=.75*(1-np.clip(np.abs(b)*r/2.1,0,1)**2)*np.clip((z-2)/2,0,1)*np.clip((20.4-z)/1.5,0,1)
    f=smax(r-R+.35-rib*1.6,np.maximum(z-20.6,-z),1.4);f=np.minimum(f,smax(np.hypot(x*np.cos(b*0),y)-3.4,np.maximum(z-1,-11-z),.4));f=np.minimum(f,smax(r-4.6,np.abs(z+4.4)-1.6,.8));f=smax(f,-(smax(r-5.2,19.6-z,.2)),.4)
    m_=mesh(np.clip(f,-4,4).astype('f4'),lo,h,n);m_=polish(m_,f,lo,h,n);m_.vertices=m_.vertices+[c[0],c[1],z0-.1];return save(m_,name,fine=24000,cap=9000,out=N)
if __name__=='__main__':
    w=sys.argv[1:] or ['m','k']
    if 'm' in w:main()
    if 's' in w or 'm' in w:small()
    if 'k' in w:knob((657.5,-189.5),A,'fender-knob');knob((-669.,-204.),AR,'fender-knob-right')
