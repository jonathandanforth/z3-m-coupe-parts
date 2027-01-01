"""Door pull handle, draft 13.3: the same outside as handlebody.py (strap, switch housing and foot blended as a distance field) as ONE smooth face instead of 5,000 flat ones: rays from a line inside the handle find the field's zero, a bicubic surface runs through them."""
import sys,re; sys.path.insert(0,'work/w/build')
from doorbase import *
import shapely, handlebody as HB, bspl, trimesh as TM, pyvista as pv
from handlebody import smooth,smin,smax,d2,S3,SM,SC,SX0,SX1,ST_,SN,T0,N0,c0,ARCH,HSPS,RIMS,MF,XB,_xy,_xx,seat
from scipy.interpolate import RegularGridInterpolator,CubicSpline,PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter1d as g1
from surfmesh import fmesh
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); say=lambda *a:print(*a,flush=True)
h=1.1; x=np.arange(600,700,h); y=np.arange(1196,1434,h); z=np.arange(548,728,h); X,Y,Z=np.meshgrid(x,y,z,indexing='ij')
g=pv.ImageData(dimensions=(len(x[::2]),len(y[::2]),len(z[::2])),spacing=(2*h,)*3,origin=(x[0],y[0],z[0])); sd=np.asarray(g.compute_implicit_distance(pv.wrap(SM))['implicit_distance']).reshape(g.dimensions,order='F'); sd=-sd if sd[0,0,0]<0 else sd
st=map_coordinates(sd,np.stack([(X-x[0])/(2*h),(Y-y[0])/(2*h),(Z-z[0])/(2*h)]),order=3,mode='nearest')
Y2,Z2=Y[0],Z[0]; a=d2(HSPS,Y2,Z2); b=d2(RIMS,Y2,Z2); cz=float(c0[1]); S_=np.clip((X-612)/40.,0,1); Zf=np.where(Z>cz,cz+(Z-cz)*(1-.20*S_),Z); c=d2(ARCH,Y,Zf); far=SC[SC[:,0]>1251]
ext=shapely.unary_union([HSPS.buffer(.4),shapely.LineString(far).buffer(34,cap_style='flat')]).buffer(10).buffer(-20).buffer(10); e=d2(ext,Y2,Z2)
st=smax(st,e[None],9.); t=S3((X-650)/14.); pod=smax(smax(a[None]*(1-t)+b[None]*t,(X-MF['O'][0])*MF['n'][0]+(Y-MF['O'][1])*MF['n'][1]+(Z-MF['O'][2])*MF['n'][2]-.6,7.),np.interp(Y,_xy,_xx)-X,8.); foot=smax(c,616.-X,6.)
d=smin(smin(st,pod,13.),foot,12.); say('field',d.shape)
D=lambda P:map_coordinates(dF,np.stack([(P[...,i]-o)/h for i,o in enumerate((x[0],y[0],z[0]))]),order=3,mode='nearest',prefilter=False)
# line inside the handle: middle of the strap, carried on straight into the housing
s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SC,axis=0),axis=1))]; L=s0[-1]; say('strap length',round(L,1),'ends at',SC[-1].round(1),'housing',np.round(RIMS.bounds,1),np.round(HSPS.bounds,1))
hc=np.array(HSPS.centroid.coords[0]); k=int(np.linalg.norm(SC-hc,axis=1).argmin()); say('station nearest to the housing middle',k,len(SC),SC[k].round(1),hc.round(1))
np.savez('work/w/c13/hfield.npz',d=d,x=x,y=y,z=z,SC=SC,SX0=SX0,SX1=SX1)
d=smax(d,X-674.,5.)
from scipy.ndimage import spline_filter; dF=spline_filter(d,order=3,mode='nearest')
Te=np.array([-.34,.94]); Te/=np.linalg.norm(Te); n0=58; S_p=np.r_[s0[0:n0:6],s0[n0-6]+np.linalg.norm(hc-SC[n0-6])*1.02]; P_p=np.vstack([SC[0:n0:6],hc]); cs=CubicSpline(S_p,P_p,bc_type=((1,T0),(1,Te))); Lc=S_p[-1]
xc=PchipInterpolator([0,40,75,120,Lc-45,Lc],[634,630,623,624,634,644])
NS,NA,NF=92,150,16; ss=np.r_[np.linspace(.25,Lc,NS)]; th=np.linspace(0,2*np.pi,NA+1)[:-1]; r_=np.arange(0,80,.4)
def shoot(O,U):       # first zero of the field along rays
    Q=O[...,None,:]+U[...,None,:]*r_[:,None]; v=D(Q); i=np.argmax(v>0,axis=-1); ok=(v>0).any(-1)&(v[...,0]<0); lo=r_[np.maximum(i-1,0)]; hi=r_[i]
    for _ in range(26): m=(lo+hi)/2; w=D(O+U*m[...,None])>0; hi=np.where(w,m,hi); lo=np.where(w,lo,m)
    n=((v[...,1:]>0)&(v[...,:-1]<=0)).sum(-1); return O+U*((lo+hi)/2)[...,None],ok,n
C2=cs(ss); T2=cs(ss,1); T2/=np.linalg.norm(T2,axis=1)[:,None]; O=np.c_[xc(ss),C2]; T3=np.c_[np.zeros(NS),T2]; N3=np.c_[np.zeros(NS),-T2[:,1],T2[:,0]]
def stretch(th): return th
Ua=lambda i:np.cos(th)[:,None]*np.array([1.,0,0])+np.sin(th)[:,None]*N3[i]
R1=[shoot(np.repeat(O[i][None],NA,0),Ua(i)) for i in range(NS)]
ph=np.linspace(0,np.pi/2,NF+1)[1:]; R2=[shoot(np.repeat(O[-1][None],NA,0),Ua(-1)*math.cos(p)+T3[-1]*math.sin(p)) for p in ph]
G=np.array([q[0] for q in R1+R2]); ok=np.array([q[1] for q in R1+R2]); cr=np.array([q[2] for q in R1+R2]); say('grid',G.shape,'missed',(~ok).sum(),'rays with more crossings',(cr>1).sum(), 'stations',np.unique(np.where(cr>1)[0]).tolist()[:40])
G[-1]=G[-1].mean(0)
# smooth a little along both ways only where the grid is noisier than the field: none needed; wrap for a clean seam at the back
G=np.concatenate([G,G[:,:1]],1)
np.save('work/w/c13/hgrid.npy',G)
m0=TM.load('work/w/raw/door_grab_handle.stl'); m0.vertices=F.tocard(m0.vertices)
say('raw handle in card frame',m0.bounds.round(1).tolist(),'grid',G.reshape(-1,3).min(0).round(1),G.reshape(-1,3).max(0).round(1))
k=G[:,:-1][::3,::5].reshape(-1,3); k=k[(k[:,0]<655)]; dd=TM.proximity.closest_point(m0,k)[1]; i=np.argsort(-dd)[:6]; say('grid to old handle: mean',dd.mean().round(3),'max',dd.max().round(2),[(k[j].round(0).tolist(),round(float(dd[j]),2)) for j in i])
