"""Draft 6.1: passenger pad. Height field from points seen in two or more photos, lid outline from their outlines cast on the new surface."""
import sys; ARG=sys.argv[1:]; SMP,SMO=600.,9000.; sys.argv=['x']
exec(open('lidtri.py').read().split("lid=trimesh")[0])
from scipy.interpolate import RBFInterpolator,RegularGridInterpolator
from scipy.ndimage import gaussian_filter,distance_transform_edt
O='n6_60/'; T=lambda n:trimesh.load(O+n+'.stl')
gx=np.arange(-680,-60,4.); gy=np.arange(770,1130,4.)
import os
if not os.path.exists('work/S0.npy'):
    m=trimesh.util.concatenate([T('passenger_cover'),T('airbag_lid'),T('dash_body')]); X,Y=np.meshgrid(gx,gy,indexing='ij'); o=np.c_[X.ravel(),Y.ravel(),np.full(X.size,1000.)]
    l,ri,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(o),1))); Z=np.full(X.size,np.nan); 
    for a,b in zip(ri,l[:,2]): Z[a]=b if np.isnan(Z[a]) else max(Z[a],b)
    np.save('work/S0.npy',Z.reshape(X.shape))
Z0_=np.load('work/S0.npy'); bad=np.isnan(Z0_)|(Z0_<770)
i=distance_transform_edt(bad,return_distances=False,return_indices=True); Z=Z0_[tuple(i)]
from scipy.ndimage import grey_closing
import shapely as _sh
Z=gaussian_filter(grey_closing(Z,5),1.0); S=RegularGridInterpolator((gx,gy),Z,bounds_error=False,fill_value=None)
GX,GY=np.meshgrid(gx,gy,indexing='ij'); _E=np.load('work/edge0.npy'); _in=_sh.contains_xy(_sh.Polygon(_E).buffer(-3.5),GX,GY)&~bad; SLf=RBFInterpolator(np.c_[GX[_in],GY[_in]],Z0_[_in],kernel='thin_plate_spline',smoothing=2.,neighbors=50)
cr=np.array([(-134,1080,834),(-138,1060,840.5),(-146,1040,846.5),(-153,1020,851),(-163,1000,855),(-174,980,859),(-185,960,862),(-203,940,866),(-226,920,869),(-243,900,871),(-254,880,872),(-262,860,872.5),(-270,840,872.5),(-278,815,871)],float)
pad=lambda x,y:np.interp(y,[800,820,840,860,880,900,920,940,960,980,1000,1020,1040,1060,1080],[857.5,854.5,851.5,850,850,848,847,845,843,840,837.5,834.5,832,829,827.5])+0*x-.012*(-150-x)
K=[]
for x,y,z in cr:
    K+= [(x,y,z),(x-9,y,z-.3),(x+7,y,z-2.5)]
    for d in (18,30,50,75):
        if x+d<-122: K.append((x+d,y,pad(x+d,y)))
NC=len(K)
K+=[(-215,968,850),(-230,960,856),(-260,950,859.5),(-290,945,860),(-320,940,860),(-350,947,859.5),(-380,945,857.5),(-410,935,855),(-440,925,850),(-470,915,847),(-493,903,842)]
K+=[(-436,991,796),(-479,986,795),(-439,982,805),(-479,974,804),(-516,932,821),(-526,927,823),(-522,960,800),(-574,959,801),(-485,1011,787)]
K+=[(-172,1040,828),(-176,1020,834.5),(-183,1000,840),(-191,980,846)] # lid's left end
CA=[(x,y) for x in (-215,-245,-280,-315,-350) for y in (990,1015,1040)]+[(-385,990),(-385,1015),(-410,1005)]; K+=[(x,y,float(S([(x,y)])[0])-1.) for x,y in CA]
K=np.array(K,float); V=K[:,2]-S(K[:,:2])
Z0=[(x,y) for x,y in ((-170,1068),(-200,1077),(-230,1074),(-260,1072),(-290,1070),(-320,1062),(-350,1053),(-380,1041),(-410,1029),(-440,1018))]+[(x,1100) for x in range(-120,-500,-30)]+[(x,1125) for x in range(-120,-640,-40)]+[(-112,y) for y in range(800,1100,25)]+[(-625,y) for y in (1000,1040,1080)]+[(x,1050) for x in (-500,-540,-580)]
Z0=np.array(Z0,float); F0=[(x,802,6) for x in (-320,-360,-400,-440)]+[(-480,820,7),(-520,850,9),(-560,880,10),(-600,900,10),(-625,930,6)]
F0=np.array(F0,float)
P_=np.vstack([K[:,:2],Z0,F0[:,:2]]); V_=np.r_[V,np.zeros(len(Z0)),F0[:,2]]

from scipy.interpolate import PchipInterpolator,CubicSpline
crx=CubicSpline(cr[::-1,1],np.array([-277,-270,-262.5,-254,-244,-227,-204,-187,-174,-163,-154,-146.5,-140,-135.])); crz=lambda y:np.interp(y,[770,820,860,900,940,960,980,1000,1020,1040,1060,1080,1100],[868,871,872.5,871,866,862.5,859,855,851,846.5,840.5,834,826])
isC=0   # crest and pad rows are handled by the blend
ph=K[NC:-len(CA)]
# roll side: photo points tight, old surface loose
old=[(x,y) for x in range(-160,-640,-30) for y in range(800,1090,20)]; old=np.array([q for q in old if q[0]<crx(q[1])-40 and np.min(np.hypot(*(ph[:,:2]-q).T))>28],float)
oldz=S(old)+np.interp(old[:,1],[800,900,950,1000,1040],[8,9,6,1,0])*np.clip((-old[:,0]-250)/60,0,1)*np.clip((old[:,0]+640)/40,0,1)
cy=np.arange(800,1090,15.); cp_=np.c_[crx(cy)-4,cy]; low=np.array([(x,y) for x,y in Z0 if y<1085 and x>-450],float)
PP=np.vstack([ph[:,:2],cp_,low,old]); PV=np.r_[ph[:,2],crz(cy)-.5,S(low),oldz]; SM=np.r_[np.full(len(ph),SMP),np.full(len(cp_),SMP),np.full(len(low),SMP),np.full(len(old),SMO)]
xb=PchipInterpolator([780,825,840,855,870,885,900,915,930,945,960,975,990,1005,1020,1035,1050,1065,1080,1100],[-225,-206,-190,-178,-171,-167,-162,-160,-157,-153,-151,-146,-142,-138.5,-134,-130.5,-126,-122,-118,-115])
_y=np.arange(780,1101,10.); _z=gaussian_filter(S(np.c_[xb(_y)+18,_y]),1.5); _sl=gaussian_filter((S(np.c_[xb(_y)+18,_y])-S(np.c_[xb(_y)+48,_y]))/30,3)
def pad(x,y): d=xb(np.clip(y,780,1100))+18-x; return np.interp(y,_y,_z)+np.interp(y,_y,_sl)*np.clip(d,-60,45)*.8
seam=lambda y:np.where(y<1062,crx(np.clip(y,770,1100))+16,(crx(np.clip(y,770,1100))+16)*(1-smst((y-1062)/16))+xb(np.clip(y,780,1100))*smst((y-1062)/16))
def smst(t): t=np.clip(t,0,1); return t*t*(3-2*t)
roll=RBFInterpolator(PP,PV,kernel='thin_plate_spline',smoothing=SM)
print('photo points off by mm',(roll(ph[:,:2])-ph[:,2]).round(1).tolist())
G=np.stack(np.meshgrid(gx,gy,indexing='ij'),-1).reshape(-1,2); RG=roll(np.clip(G,[-640,795],[-110,1095]))
def smst(t): t=np.clip(t,0,1); return t*t*(3-2*t)
w_=smst((crx(np.clip(G[:,1],800,1095))+15-G[:,0])/17.)   # 0 on the flat pad, 1 on the roll
PAD=np.array([pad(x,y) for x,y in G]); T1=PAD*(1-w_)+RG*w_
edge=smst((1097-G[:,1])/26)*smst((G[:,0]+655)/30)*(1-smst((G[:,1]-968+40*smst((-582-G[:,0])/22))/25)*smst((-498-G[:,0])/14))*smst((xb(np.clip(G[:,1],780,1100))+24-G[:,0])/10)   # meets the old shape at the borders
SG=S(G); T1=SG+(T1-SG)*edge
ylow=lambda x:np.interp(-x,[110,170,200,230,260,290,320,350,380,410,440,470,500,520,660],[1088,1072,1077,1074,1072,1070,1062,1053,1041,1029,1018,1009,1003,1000,1000])
BC=gaussian_filter((T1-SG).reshape(len(gx),len(gy)),2.); fL=smst((G[:,1]-(ylow(G[:,0])-32))/26)*smst((-172-G[:,0])/14)*smst((G[:,0]+512)/8)*0; _b=(fL>0)&(G[:,1]<ylow(G[:,0])+18); SL=T1.copy(); SL[_b]=SLf(G[_b]); T1=T1*(1-fL)+SL*fL
BCI=RegularGridInterpolator((gx,gy),BC,bounds_error=False,fill_value=None)
ZN=T1.reshape(len(gx),len(gy)); ZN=gaussian_filter(ZN,.6); S1_=RegularGridInterpolator((gx,gy),ZN,bounds_error=False,fill_value=None,method='linear'); S1=lambda p:S1_(p)
BG=ZN-SG.reshape(ZN.shape); BI=RegularGridInterpolator((gx,gy),BG,bounds_error=False,fill_value=None)
def cast(k,pts,n=300):
    out=[]
    for px in dens(pts)[::max(1,300//n)]:
        o,d=ray(C[k],px); t=np.linspace(300,1300,2001); q=o+d*t[:,None]; h=q[:,2]-S1(q[:,:2]); ok=(q[:,0]>-600)&(q[:,0]<-125)&(q[:,1]>800)&(q[:,1]<1090); s=np.where((h[:-1]>0)&(h[1:]<=0)&ok[1:])[0]
        if len(s): out.append(q[s[0]])
    return np.array(out)
if __name__=='__main__' and 'plot' in ARG:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    f,a=plt.subplots(1,2,figsize=(18,8)); c=a[0].contourf(gx,gy,BG.T,20); plt.colorbar(c,ax=a[0]); a[1].contour(gx,gy,(Z+BG).T,np.arange(780,880,4),cmap='jet')
    v=T('airbag_lid').vertices; a[1].plot(v[:,0],v[:,1],',k')
    for k,cc in zip(Q,'rgb'): c_=cast(k,Q[k]); a[1].plot(c_[:,0],c_[:,1],'.'+cc,ms=3,label=k); print(k,len(c_))
    a[1].plot(cr[:,0],cr[:,1],'m-'); a[1].legend(); a[1].set_xlim(-60,-660); a[0].set_xlim(-60,-660); [x.invert_yaxis() for x in a]; plt.savefig('work/pad.png',dpi=70)
# ---- lid outline: old edge (model) -> new edge (mean of the photos), by angle about the middle
from shapely.geometry import MultiPoint,Polygon
import shapely
lid=T('airbag_lid')
def oldedge():
    v=lid.vertices; from scipy.spatial import Delaunay
    f=lid.faces; pp=[Polygon(v[t][:,:2]) for t in f]; u=shapely.unary_union([p for p in pp if p.area>1e-6]).buffer(1).buffer(-1); u=max(getattr(u,'geoms',[u]),key=lambda g:g.area); return np.array(u.exterior.coords)
def newedge():
    A=[cast(k,Q[k]) for k in Q]; A[1]=A[1][A[1][:,0]>-430]; return A
def polar(P,c): d=P[:,:2]-c; return np.arctan2(d[:,1],d[:,0]),np.hypot(d[:,0],d[:,1])
SMP,SMO=SMP,SMO
CN=np.array([-335.,1000.]); CO=np.array([-335.,965.])
th=np.radians(np.arange(-180,180,3))
E0=oldedge(); E1=newedge()
def rad(P,c):
    a,r=polar(P,c); o=np.argsort(a); a=a[o]; r=r[o]; R_=np.array([np.median(r[abs((a-t+np.pi)%(2*np.pi)-np.pi)<.05]) if (abs((a-t+np.pi)%(2*np.pi)-np.pi)<.05).any() else np.nan for t in th]); ok=~np.isnan(R_); return np.interp(th,th[ok],R_[ok],period=2*np.pi)
def resamp(P,c,n=200):   # points along the edge, matched by corners: arclength between four corners
    return P
if 'edge' in ARG:
    r1=np.array([rad(e,CN) for e in E1 if len(e)>250]); print('photo spread mm',np.abs(r1-np.median(r1,0)).max(1).round(1)); 
    e1=CN+np.median(r1,0)[:,None]*np.c_[np.cos(th),np.sin(th)]
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    f,a=plt.subplots(1,2,figsize=(18,8)); c=a[0].contourf(gx,gy,BG.T,20); plt.colorbar(c,ax=a[0]); a[1].contour(gx,gy,(Z+BG).T,np.arange(780,880,4),cmap='jet'); a[1].plot(*E0.T,'k-'); a[1].plot(*e1.T,'r.-'); [x.set_xlim(-60,-660) for x in a]; [x.invert_yaxis() for x in a]; a[1].set_aspect('equal'); plt.savefig('work/pad.png',dpi=70); np.save('work/edge1.npy',e1); np.save('work/edge0.npy',E0)

UX=np.array([-150,-172,-200,-250,-310,-370,-430,-480,-500,-540.])[::-1]; UN=np.array([1010,1000,973,953,942,939,930,916,912,905.])[::-1]
from scipy.interpolate import PchipInterpolator
up1=PchipInterpolator(UX,UN)
_t=E0[np.argsort(E0[:,0])]; _x=np.arange(-498,-182,4.); _u=np.array([E0[abs(E0[:,0]-x)<5][:,1].min() for x in _x]); up0=lambda x:np.interp(x,_x,_u)
def dxy(p):
    x,y=p[:,0],p[:,1]; u=up0(x); d=(up1(np.clip(x,-540,-150))-u)*np.clip((x+192)/-25,0,1)*np.clip((x+525)/25,0,1); d=np.maximum(d,0)
    sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
    w=np.where(y<u+14,sm((y-800)/np.maximum(u-14-800,20)),1-sm((y-u-14)/np.maximum(1030-u-14,60)))
    w=np.where(abs(y-u)<=14,1,w); return np.c_[0*x,d*w]
NOXY=True
def F(P,skin=False):   # draft 6 -> 6.1: smooth lift; where the photos give the surface, the skin is laid exactly on it
    P=np.asarray(P,float).copy(); a=P[:,:2]; ins=(a[:,0]<-105)&(a[:,1]<1130)&(P[:,2]>740); k=np.clip((P[:,2]-742)/40,0,1); s0=S(a); s1=S1(a); z=P[:,2]+BCI(a)*k
    if skin:
        zone=np.where(a[:,0]<-172,smst((ylow(a[:,0])-3-a[:,1])/8),1)*np.where(a[:,0]<-500,smst((900-a[:,1])/20),1)*smst((1092-a[:,1])/12)
        d=P[:,2]-s0; t=np.where(abs(d)<1.6,1,np.where(d>0,np.clip(1-(abs(d)-1.6)/3,0,1),np.clip(1-(abs(d)-1.6)/1.0,0,1)))*np.clip((-112-a[:,0])/8,0,1)*np.clip((a[:,0]+632)/8,0,1)*zone; z=z*(1-t)+s1*t
    P[ins,2]=z[ins]; return P
def Fb(P):   # hidden parts: only follow the height
    P=np.asarray(P,float).copy(); ins=(P[:,0]<-105)&(P[:,1]<1130)&(P[:,2]>740); k=np.clip((P[:,2]-742)/40,0,1); P[ins,2]+=(BI(P[:,:2])*k)[ins]; return P
