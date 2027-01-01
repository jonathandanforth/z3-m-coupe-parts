import sys; sys.path.insert(0,'/tmp/w/eb')
import numpy as np,trimesh,json
from scipy.interpolate import CubicSpline,splprep,splev,griddata,RegularGridInterpolator,NearestNDInterpolator
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from scipy.spatial import cKDTree
from shapely.geometry import Polygon,LineString,Point
from shapely import contains_xy,distance,points
H=float(sys.argv[1]) if len(sys.argv)>1 else 1.
GUS=[652,677,702,727,752,777,802]
T,GAP,PG=5.4,1.5,4.5   # shell thickness, gap to the arch plastic, gap to the paint
# ---- arch edge from the scans, extended up the arch
E0=np.load('/tmp/w/curved/edge.npy'); up=np.array([[844.5,400],[848,420],[850.5,440],[853,460],[855,480],[857,500],[858,520],[858.5,545]])
P=np.r_[[[585,206],[594,205]],E0[::6],up]; tck,_=splprep(P.T,s=len(P)*1.5); f=np.linspace(0,1,1600); E=np.array(splev(f,tck)).T
S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]; tt=np.array(splev(f,tck,1)).T; tt/=np.linalg.norm(tt,axis=1,keepdims=True); N=np.c_[tt[:,1],-tt[:,0]]
# ---- wall behind (black plastic) as y(x,z)
d=np.load('/tmp/w/front.npz'); xs,zs,Y=d['xs'],d['zs'],d['Y'].copy(); o=np.argsort(zs); zs=zs[o]; Y=Y[o]
XX,ZZ=np.meshgrid(xs,zs); ok=np.isfinite(Y)&(Y>2700)&(XX<862)&(ZZ>205)
w=np.where(ok,Y,0); m=ok*1.; W=gaussian_filter(w,5)/np.maximum(gaussian_filter(m,5),1e-3); good=gaussian_filter(m,5)>.12
# carry the wall outward past the edge, level by level
W=np.where(good,W,NearestNDInterpolator(np.c_[XX[good],ZZ[good]],W[good])(XX,ZZ)); W=gaussian_filter(W,4)
wallf=RegularGridInterpolator((zs,xs),W,bounds_error=False,fill_value=None)
Yw=gaussian_filter1d(wallf(np.c_[(E-6*N)[:,1].clip(222,555),(E-6*N)[:,0].clip(640,850)]),25)
# ---- paint: how far the skin has curved away inward at depth D behind the wall edge
pts=[]
for n in('old_left','whole_left'):
    q=np.load(f'/tmp/w/n/loc_{n}.npz'); A,c=q['A'],q['c'].astype(int); y=(c[:,0]-c[:,2]>50)&(c[:,1]-c[:,2]>30); pts.append(A[y&(A[:,1]>2680)&(A[:,1]<2920)&(A[:,0]>600)&(A[:,2]>185)&(A[:,2]<560)])
A=np.vstack(pts); TE=cKDTree(E); _,i=TE.query(A[:,[0,2]])
for _ in range(4):
    r=A[:,[0,2]]-E[i]; i=np.clip(np.searchsorted(S,S[i]+(r*tt[i]).sum(1)*.7),0,len(E)-1)
r=A[:,[0,2]]-E[i]; ins=-(r*N[i]).sum(1); k=(abs((r*tt[i]).sum(1))<10)&(ins>-12)&(ins<60); ss,dd,ii=S[i][k],(A[:,1]-Yw[i])[k],ins[k]
sg=np.arange(0,S[-1]+10,12.); dg=np.arange(0,86,6.); G=np.full((len(sg),len(dg)),np.nan)
for a,u in enumerate(sg):
    for b,v in enumerate(dg):
        q=(abs(ss-u)<10)&(abs(dd-v)<5)
        if q.sum()>7: G[a,b]=np.percentile(ii[q],15)
ok=np.isfinite(G); sG,dG=np.meshgrid(sg,dg,indexing='ij'); Gf=np.where(ok,G,NearestNDInterpolator(np.c_[sG[ok],dG[ok]*2],G[ok])(sG,dG*2)); Gf=np.minimum.accumulate(Gf[:,::-1],axis=1)[:,::-1]; Gf=gaussian_filter(Gf,(2.4,1.)); Gf=np.maximum(Gf-1,-4)-3.2*np.exp(-((sg-S[TE.query([819,287])[1]])/38)**2)[:,None]
skin=RegularGridInterpolator((sg,dg),Gf,bounds_error=False,fill_value=None)
# ---- curves traced from the original
pl=np.load('/tmp/w/eb/placed.npz')
def spl(p,n,s=0,per=False): t,_=splprep(np.array(p,float).T,s=s,per=per); return np.array(splev(np.linspace(0,1,n),t)).T
# crest depth behind the wall, by height along the edge (original: 49 mm inner end, 45 middle, 22 at the arm tip)
sz=lambda x,z:S[TE.query([x,z])[1]]
kn=[(0,48),(sz(640,202),49),(sz(700,208),47),(sz(777,242),45),(sz(818,284),41),(sz(840,371),35),(sz(853,460),29),(sz(858,515),20),(S[-1],15)]
Dc=np.interp(S,*np.array(kn).T); Dc=gaussian_filter1d(Dc,60)
crest_in=skin(np.c_[S,Dc]); crest_o=-crest_in+PG+T/2; crest_o=gaussian_filter1d(crest_o,70); Cxz=E+crest_o[:,None]*N
rim=spl([(624,196),(625,176),(637,150),(663,132),(702,126.5),(752,125.5),(796,131),(829,148),(851,182),(861,229),(865.5,286),(869,347),(873,412),(876,470),(876,500),(871.5,517)],500)
k0=np.argmin(abs(Cxz[:,0]-625)+(Cxz[:,1]>260)*999); k1=np.argmin(abs(Cxz[:,1]-516)); C=Cxz[k0:k1+1]
SK=Polygon(np.r_[rim,C[::-1]]).buffer(0); SK=max(SK.geoms,key=lambda g:g.area) if SK.geom_type!='Polygon' else SK
web=spl([(625,200),(625,232),(627,239),(634,241),(635.5,250),(635.5,300),(639,315),(650,320),(672,318),(703,316.5),(739,318.5),(773,328),(797,346),(808,372),(810,410),(812,445),(815,474),(821,492),(832,501),(847,507),(853,502)],600)
kk=(E[:,0]>625)&~((E[:,1]>501)&(E[:,0]>800)); L=(E+(PG+T/2)*N)[kk]
WB=Polygon(np.r_[web,L[::-1]]).buffer(0); WB=max(WB.geoms,key=lambda g:g.area) if WB.geom_type!='Polygon' else WB
print('skirt',[round(v) for v in SK.bounds],'web',[round(v) for v in WB.bounds],'crest gap line',C[::200].round().tolist())
# ---- skirt height field by relaxation: crest depth on one side, rim plane on the other
x=np.arange(604,888,H); z=np.arange(118,534,H); X,Z=np.meshgrid(x,z); Pxz=np.c_[X.ravel(),Z.ravel()]
hc=2.; xc=np.arange(600,892,hc); zc=np.arange(114,538,hc); Xc,Zc=np.meshgrid(xc,zc); inside=contains_xy(SK,Xc,Zc); q=np.c_[Xc.ravel(),Zc.ravel()]
# the plastic wall as one smooth surface (degree 5), kept in front of every bump in the scan
def terms(x_,z_): a,b=(x_-740)/110,(z_-370)/160; return np.stack([a**i*b**j for i in range(5) for j in range(6-i)],-1)
qx,qz=np.meshgrid(np.arange(616,856,3.),np.arange(216,536,3.)); g_=contains_xy(WB.buffer(9),qx,qz); wv=wallf(np.c_[qz[g_].clip(222,535),qx[g_].clip(640,848)]); co_=np.linalg.lstsq(terms(qx[g_],qz[g_]),wv,rcond=None)[0]; rs=wv-terms(qx[g_],qz[g_])@co_; print('wall fit residual 2/50/98%',np.percentile(rs,[2,50,98]).round(1))
arm=lambda z_:np.clip((z_-380)/50,0,1)
Tw=lambda z_:T-2.2*arm(z_); Gp=lambda z_:GAP-.2*arm(z_)
face=lambda q:terms(q[:,0].clip(616,856),q[:,1].clip(216,532))@co_+np.percentile(rs,5)*.5-Gp(q[:,1])-Tw(q[:,1])/2
cT=cKDTree(C); rT=cKDTree(rim); dc,ic=cT.query(q); dr,_=rT.query(q); yc=(Yw+Dc)[k0:k1+1][ic]; U=(dc/(dc+dr+1e-6)).reshape(Xc.shape); fixed=~inside; U0=np.where(dc<dr,0.,1.).reshape(Xc.shape); U[fixed]=U0[fixed]
for _ in range(2500):
    V=.25*(np.roll(U,1,0)+np.roll(U,-1,0)+np.roll(U,1,1)+np.roll(U,-1,1)); U=np.where(fixed,U0,V)
ycs=gaussian_filter(yc.reshape(Xc.shape),6); zl=np.arange(110,545.); bl=np.clip((zl-320)/90,0,1); yl=face(np.c_[795+40*bl*bl*(3-2*bl),zl.clip(262,526)]); yf=np.interp(Zc,zl,gaussian_filter1d(yl,14))
r_in=np.clip((Zc-146)/52,0,1); r_in=r_in*r_in*(3-2*r_in)*np.clip((681-Xc)/42,0,1)*.9
ext=np.where(Zc<240,-6*np.clip((240-Zc)/110,0,1),0)          # the rim comes 6 mm forward of the web at the bottom
SY=yf+ext+(ycs-yf-ext)*((1-U)**6+1e-9+0*U+(((1-U)**1.35)**4+r_in**4)-((1-U)**6))**.25; SY=gaussian_filter(SY,1.2)
SYf=RegularGridInterpolator((zc,xc),SY,method='linear',bounds_error=False,fill_value=None)(Pxz[:,::-1]).reshape(X.shape); SYf=gaussian_filter(SYf,1.5/H)
WY=gaussian_filter(face(Pxz).reshape(X.shape),2/H)
def sheet(Yh,poly,t,yy,round_edge=True):
    gy,gx=np.gradient(Yh,H); n=np.sqrt(1+gx**2+gy**2); pt=points(X,Z); de=distance(poly.exterior,pt); de=np.where(contains_xy(poly,X,Z),-de,de)
    a=np.abs(yy[:,None,None]-Yh)/n; e=np.maximum(de+t/2,0)*1.; return (np.sqrt(a*a+e*e)-t/2).astype('f4')
yy=np.arange(2692,2872,H); 
TS=5.2-1.2*arm(Z); sk_s=sheet(SYf,SK.buffer(.5),TS,yy)
# ledge: offset of the paint, from the web sheet back to the crest
_,i=TE.query(Pxz)
for _ in range(4):
    r=Pxz-E[i]; i=np.clip(np.searchsorted(S,S[i]+(r*tt[i]).sum(1)*.7),0,len(E)-1)
r=Pxz-E[i]; oo=(r*N[i]).sum(1).reshape(X.shape); si=S[i].reshape(X.shape); Ywi=Yw[i].reshape(X.shape); Dci=Dc[i].reshape(X.shape); kend=np.maximum(S[k0]-si,si-S[k1])
e_=np.clip((oo+58)/30,0,1); e_=1.1*e_*e_*(3-2*e_)*(1-arm(Z+30)); web_s=sheet(gaussian_filter(WY+e_/2,1.5/H),WB,Tw(Z)+e_,yy)
lead=np.empty((len(yy),)+X.shape,'f4'); near=abs(oo)<45
for j,yv in enumerate(yy):
    D=yv-Ywi; g=np.full(X.shape,60.); a=near&(D>-25)&(D<70)
    if a.any():
        line=-skin(np.c_[si[a],D[a].clip(0,80)])+PG+T/2; u=oo[a]-line; v=np.maximum(np.maximum(-GAP-T/2-D[a],D[a]-Dci[a]),0); w_=np.maximum(kend[a],0); g[a]=np.sqrt(u*u*.92+v*v+w_*w_)-T/2
    lead[j]=g
bead=np.empty_like(lead)
for j,yv in enumerate(yy): bead[j]=np.sqrt((oo-RegularGridInterpolator((S,),crest_o,bounds_error=False,fill_value=None)(si.ravel()[:,None]).reshape(X.shape))**2*.95+(yv-Ywi-Dci)**2+np.maximum(kend,0)**2)-3.7
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
F=smin(smin(web_s,lead,8.),sk_s,5.); F=smin(F,bead,2.5)
del lead,bead,sk_s,web_s
# keep clear of paint and wall: cut anything closer than 1.8 mm
paint=np.empty(F.shape,'f4')
for j,yv in enumerate(yy): D=yv-Ywi; paint[j]=np.where((D>-1)&near&(oo>-30)&(yv>WY+T/2+3.2),oo+skin(np.c_[si.ravel(),D.ravel().clip(0,80)]).reshape(X.shape)-(PG-.6),9)
F=np.maximum(F,-paint)
# gussets in the groove on the wheel side: they tie the skirt to the ledge and the web, and taper out toward the rim
dSK=distance(SK.exterior,points(X,Z)); dSK=np.where(contains_xy(SK,X,Z),-dSK,dSK)
for gx in GUS:
    g=np.maximum(np.maximum(np.maximum(abs(X-gx)-2.1,dSK+3),PG-oo)[None],np.maximum(yy[:,None,None]-SYf,(WY-Tw(Z)/2+np.clip(oo-PG-14,0,None)*.62)-yy[:,None,None])).astype('f4'); F=smin(F,g,2.5)
# screws: a small pad to the plastic behind, a 5.5 hole
REST=[('r1',671,232),('r2',722,250),('r3',796,292)]
SCR=[('in',655,267),('mid',763,287),('out',816,347),('arm',820,398),('top',823,456)]; info=[]
Tt=trimesh.load('/tmp/w/ctx/car_tires.stl'); 
for nm,a,b in SCR:
    ya=float(np.interp(0,[0],[WY[abs(z-b).argmin(),abs(x-a).argmin()]])); gy,gx=np.gradient(WY,H); jz,jx=abs(z-b).argmin(),abs(x-a).argmin(); nrm=np.array([-gx[jz,jx],1,-gy[jz,jx]]); nrm/=np.linalg.norm(nrm)
    Q=np.stack([np.broadcast_to(X,F.shape)-a,np.broadcast_to(yy[:,None,None],F.shape)-ya,np.broadcast_to(Z,F.shape)-b]).astype('f4'); h=np.tensordot(nrm,Q,1); rr=np.sqrt(np.maximum((Q**2).sum(0)-h*h,0)); F=smin(F,np.maximum(rr-8.,np.maximum(-h,h-(Tw(b)/2+Gp(b)-.4))),1.5); F=np.maximum(F,2.75-rr); F=np.where((rr<7.5)&(h<-Tw(b)/2)&(h>-8),np.maximum(F,-(h+Tw(b)/2)),F); info.append((nm,[a,ya,b],nrm.tolist()))
    del Q,h,rr
rinfo=[]
for nm,a,b in REST:
    jz,jx=abs(z-b).argmin(),abs(x-a).argmin(); ya=float(WY[jz,jx]); gy,gx=np.gradient(WY,H); nrm=np.array([-gx[jz,jx],1,-gy[jz,jx]]); nrm/=np.linalg.norm(nrm); rinfo.append((nm,[a,ya,b],nrm.tolist()))
    pass
np.savez('field.npz',F=F.astype('f4'),x=x,y=yy,z=z); json.dump({'screws':info,'rests':rinfo,'T':T,'GAP':GAP},open('info.json','w'))
from skimage.measure import marching_cubes
def mesh(F,sm=True):
    G=np.pad(gaussian_filter(F,.6),1,constant_values=5); v,f_,_,_=marching_cubes(G,0.); v=(v-1)*H; v=np.c_[v[:,2]+x[0],v[:,0]+yy[0],v[:,1]+z[0]]; M=trimesh.Trimesh(v,f_); M=max(M.split(),key=lambda a:a.volume) if len(M.split())>1 else M
    if M.volume<0: M.invert()
    return M
if __name__=='__main__':
  if 1:
    M=mesh(F); print('watertight',M.is_watertight,'bounds',M.bounds.round().tolist(),'cm3',round(M.volume/1000),'g',round(M.volume*.00126)); M.export('whole.stl')
    v=M.vertices; r=np.hypot(v[:,1]-2459,v[:,2]-314); TT=cKDTree(trimesh.sample.sample_surface(Tt,300000,seed=1)[0]); g,_=TT.query(v)
    for a,b in((118,180),(180,240),(240,330),(330,420),(420,470),(470,530)): k=(v[:,2]>=a)&(v[:,2]<b); j=np.where(k)[0][g[k].argmin()]; print('tire gap z',a,b,round(g[k].min(),1),'at',v[j].round())

    # two printable pieces: a half-thickness lap from Z 357 to 376
    from scipy.ndimage import distance_transform_edt as edt
    a,b=350.,382.; k=(z>=a-4)&(z<=b+4); f3=F[:,k]; sol=f3<0; seen=np.cumsum(sol,axis=0)==0; hole=np.zeros_like(sol)
    dW=edt(~(seen&~sol))*H; dB=edt(~(~seen&~sol))*H; half=(gaussian_filter(dW-dB,1.))/2.
    zz=z[k][None,:,None]; big=F.copy(); lo=F.copy(); C_=.12
    lz=zz-376+C_; uz=357+C_-zz
    # lower piece: everything under 344, plus the bumper-side half up to 368
    lo[:,z>z[k][-1]]=9; l=np.minimum(np.maximum(half*-1+C_,lz),zz-357+C_); lo[:,k]=np.maximum(f3,l)
    up=F.copy(); up[:,z<z[k][0]]=9; u=np.minimum(np.maximum(half+C_,uz),376+C_-zz); up[:,k]=np.maximum(f3,u)
    def mesh2(G): 
        P=np.pad(G,1,constant_values=5); v,f_,_,_=marching_cubes(P,0.); v=(v-1)*H; v=np.c_[v[:,2]+x[0],v[:,0]+yy[0],v[:,1]+z[0]]; M=trimesh.Trimesh(v,f_); c=M.split(only_watertight=False); M=max(c,key=lambda a:len(a.faces)); 
        if M.volume<0: M.invert()
        return M
    import manifold3d as m3
    for n,G in(('lower',lo),('arm',up)):
        G=gaussian_filter(G,.5); M=mesh2(G); q=m3.Manifold(m3.Mesh(M.vertices.astype('f4'),M.faces.astype('u4'))); 
        print(n,'status',q.status(),end=' '); q=q.simplify(.03); 
        for nm,(px,py,pz),nv in info:
            if (n=='arm')!=(nm in('top','arm')): continue
            t_=float(Tw(pz)); nv=np.array(nv); ang=np.degrees([np.arctan2(-nv[2],nv[1]),np.arctan2(nv[0],nv[1])]); 
            # exact flat pad and bore, along the pad's own direction
            from scipy.spatial.transform import Rotation as Ro
            R_=Ro.align_vectors([nv],[[0,0,1]])[0].as_matrix(); tr=lambda m:m.transform(np.c_[R_,[px,py,pz]])
            q=q+tr(m3.Manifold.cylinder(float(Gp(pz))+1.3,14.5 if n=='lower' else 9.5,8.5,96).translate([0,0,t_/2-1.5]))-(tr(m3.Manifold.cylinder(1.6,8.5,10.5,96).translate([0,0,t_/2+float(Gp(pz))-.2])) if n=='lower' else m3.Manifold())
            q=q-tr(m3.Manifold.cylinder(24,2.75,2.75,64).translate([0,0,-12]))-tr(m3.Manifold.cylinder(2.5,9.9,9.9,96).translate([0,0,-t_/2-2.5]))
        if n=='lower':
            for nm,(px,py,pz),nv in rinfo: R_=Ro.align_vectors([nv],[[0,0,1]])[0].as_matrix(); q=q+m3.Manifold.cylinder(GAP+1.3,(27 if nm=='r2' else 26 if nm=='r3' else 20),(18 if nm=='r2' else 15 if nm=='r3' else 11.5),128).translate([0,0,T/2-1.5]).transform(np.c_[R_,[px,py,pz]])
        q=max(q.decompose(),key=lambda a:a.volume()); r=q.to_mesh(); M=trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts); print('watertight',M.is_watertight,'size',M.extents.round(),'cm3',round(M.volume/1000,1),'faces',len(M.faces)); M.export(n+'.stl')
    # the plastic wall behind, for the page and for the test: the same smooth surface, 3 mm thick, inside the arch edge
    wx,wz=np.arange(618,862,4.),np.arange(208,524,4.); A_,B_=np.meshgrid(wx,wz); yW=(terms(A_.ravel(),B_.ravel())@co_+np.percentile(rs,5)*.5).reshape(A_.shape)
    n,m=A_.shape; a=np.c_[A_.ravel(),yW.ravel(),B_.ravel()]; bb=a+[0,3,0]; V=np.r_[a,bb]; Nn=n*m; r,c=np.meshgrid(np.arange(n-1),np.arange(m-1),indexing='ij'); r=r.ravel();c=c.ravel(); i=lambda r,c:r*m+c; q=[i(r,c),i(r,c+1),i(r+1,c+1),i(r+1,c)]; Fc=[np.c_[q[0],q[1],q[2]],np.c_[q[0],q[2],q[3]],np.c_[q[2],q[1],q[0]]+Nn,np.c_[q[3],q[2],q[0]]+Nn]
    L_=np.r_[i(0,np.arange(m)),i(np.arange(1,n),m-1),i(n-1,np.arange(m-2,-1,-1)),i(np.arange(n-2,0,-1),0)]; Mm=np.roll(L_,-1); Fc+=[np.c_[Mm,L_,L_+Nn],np.c_[Mm,L_+Nn,Mm+Nn]]; s_=trimesh.Trimesh(V,np.concatenate(Fc)); 
    if s_.volume<0: s_.invert()
    ed=E-9*N; ed=ed[(ed[:,0]>622)&(ed[:,1]<520)]; pg=np.r_[ed,[[ed[-1,0],520],[622,520]]]; pp=Polygon(pg*[1,-1]).buffer(0).simplify(.05); pp=max(pp.geoms,key=lambda g:g.area) if pp.geom_type!='Polygon' else pp; c_=np.array(pp.exterior.coords)[:-1]; cs=m3.CrossSection([c_ if pp.exterior.is_ccw else c_[::-1]]).extrude(300).rotate([-90,0,0]).translate([0,2650,0]); w_=m3.Manifold(m3.Mesh(s_.vertices.astype('f4'),s_.faces.astype('u4')))^cs
    for nm,a,b in SCR: w_=w_-m3.Manifold.cylinder(300,3.2,3.2,24).rotate([-90,0,0]).translate([a,2650,b])
    r=w_.to_mesh(); w1=trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts); print('wall',w1.bounds.round().tolist(),w1.volume); w1.export('wall_left.stl')
    w2=w1.copy(); w2.vertices*=[-1,1,1]; w2.invert(); trimesh.util.concatenate([w1,w2]).export('arch_wall.stl')
