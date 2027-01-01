"""Outside of the door's pull handle (a grab handle on the door card): strap, switch housing at the upper end and flat foot at the lower end, blended into each other as distance fields, so there are no creases where they meet."""
from doorbase import *
import shapely, trimesh, pyvista as pv, hrim as HR, doorcut as DC
from scipy.ndimage import gaussian_filter
from scipy.interpolate import CubicSpline, RegularGridInterpolator
S3=F.S3
smin=lambda a,b,k:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k); smax=lambda a,b,k:-smin(-a,-b,k)
def d2(g,Y,Z):                             # signed distance to an outline in the door plane, negative inside
    p=shapely.points(Y,Z); return np.where(shapely.contains(g,p),-1,1)*shapely.distance(g.boundary,p)
_sec=[(-.55,0),(-.8,.07),(-.96,.24),(-1,.47),(-.93,.76),(-.7,.95),(-.3,1.),(.2,.99),(.62,.97),(.9,.88),(1.,.76),(.95,.63),(.72,.49),(.4,.35),(0,.19),(-.32,.06)]      # section: (across: -1 upper, 1 lower edge; depth: 0 toward the driver, 1 toward the door). Nose under the double seam, below it a broad face turned down
def section(m):
    P=np.array(_sec+_sec[:1],float)*[16.6,25]; t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=CubicSpline(t,P,bc_type='periodic')(np.linspace(0,t[-1],720,endpoint=False)); q=gaussian_filter(q,(14,0),mode='wrap'); q=(q-q.min(0))/(q.max(0)-q.min(0))*[2,1]-[1,0]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([q*[16.6,25],q[:1]*[16.6,25]]),axis=0),axis=1))]; q2=np.vstack([q,q[:1]]); g=np.linspace(0,d[-1],m,endpoint=False); return np.c_[np.interp(g,d,q2[:,0]),np.interp(g,d,q2[:,1])]
def strap(n=90,m=64):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(YZ,axis=0),axis=1))]; t=np.linspace(0,s[-1],n); f=lambda A:CubicSpline(s,gaussian_filter(np.asarray(A,float),(1.,)+(0,)*(np.ndim(A)-1),mode='nearest'))(t); C=f(YZ); H,x0,x1=f(Q[:,2]),f(Q[:,3]),f(Q[:,4]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]
    a=np.linspace(0,2*np.pi,m,endpoint=False); G=section(m); W=H[:,None]*G[None,:,0]; X=x0[:,None]+(x1-x0)[:,None]*G[None,:,1]; V=np.dstack([X,C[:,:1]+N[:,:1]*W,C[:,1:]+N[:,1:]*W])
    Fc=[]; 
    for i in range(n-1):
        for j in range(m): p,q=i*m+j,i*m+(j+1)%m; Fc+=[(p,q,p+m),(q,q+m,p+m)]
    P=np.vstack([V.reshape(-1,3),V[0].mean(0),V[-1].mean(0)]); k=n*m
    for j in range(m): Fc+=[(k,(j+1)%m,j),(k+1,(n-1)*m+j,(n-1)*m+(j+1)%m)]
    M_=trimesh.Trimesh(P,Fc,process=True); trimesh.repair.fix_normals(M_); return M_,C,H,x0,x1,T,N
SM,SC,SH,SX0,SX1,ST_,SN=strap()
T0,N0,c0=ST_[0],SN[0],SC[0]; locp=lambda P:SP([tuple(c0+T0*s+N0*w) for s,w in P]); XB=666.
_ar=[(0,-16.2),(0,16.2),(8,16.6),(18,16.),(29,13.),(39,8.5),(47,3.6),(50.5,0),(47,-3.6),(39,-8.5),(29,-13.),(18,-16.),(8,-16.6)]; ARCH=locp(_ar).buffer(-2).buffer(4,quad_segs=8).buffer(-2,quad_segs=8)
rm=HR.RIM.buffer(1.); rm=SP(F.soft([(p[0],p[1],668.) for p in np.array(rm.simplify(.6).exterior.coords)[:-1]],n=3,sharp=80) if 0 else [(p[0],p[1]) for p in np.array(rm.exterior.coords)])
def smooth(g,s=5.,n=160):                  # closed outline, evened out along its length
    e=g.exterior; P=np.array([e.interpolate(e.length*i/n).coords[0] for i in range(n)]); from scipy.ndimage import gaussian_filter1d as g1; q=g1(P,s*n/e.length,axis=0,mode='wrap'); r=SP(q); return r.buffer((g.area-r.area)/r.length)
_rear=SP([(a+DC.HD[0],b+DC.HD[1]) for a,b in [(1240, 690), (1250, 707.5), (1268, 707.5), (1276, 702.5), (1280, 696.5), (1282.5, 690), (1283, 681), (1281, 672), (1276, 664), (1270, 657), (1262, 651.5), (1240, 652)]]); RIMS=smooth(shapely.unary_union([rm,HSP,_rear]),6.); HSPS=smooth(shapely.unary_union([HSP,_rear]),5.)       # rear edge on the card: 9 mm further back than the loose handle's rim gave, from two photos with matched cameras
def seat(y,z):                               # front of the finished card where the handle sits on it, card frame
    X=np.full((len(y),len(z)),666.5); Y,Z=np.meshgrid(y,z,indexing='ij'); O_=np.c_[np.full(Y.size,560.),Y.ravel(),Z.ravel()]
    for n in('door_panel_main','door_insert_front','door_molding'):
        m=trimesh.load(f'work/w/out/{n}.stl'); m.vertices=F.tocard(m.vertices); l,i,_=m.ray.intersects_location(O_,np.tile([1.,0,0],(len(O_),1)),multiple_hits=False); q=np.full(Y.size,999.); q[i]=l.reshape(-1,3)[:,0]; X=np.minimum(X,q.reshape(Y.shape)-.08)
    from scipy.ndimage import median_filter,gaussian_filter as gf; return np.minimum(gf(median_filter(X,5),1.),666.5)
MF=dict(np.load('work/w/build/mirror_face.npz')); MF['O']=MF['O']+np.r_[0,DC.HD]; MF['r3o']=MF['r3o']+np.r_[0,DC.HD]     # face with the mirror switch: turned toward the driver, from a close-up of a stitched handle and the straight-on door photo solved together
_o=np.argsort(SC[:,0]); _xy=np.r_[1201.,SC[_o,0]]; _xx=np.r_[646.,SX0[_o]+1.5]
def footcut(g=.45,x1=666.):                    # pocket in the armrest for the foot: the foot's top rises toward the door with the armrest's slope
    a=np.array([ARCH.buffer(g).exterior.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,72,endpoint=False)]); o=[]
    for x in(600.,612.,632.,652.,x1): s=min(1.,max(0.,(x-612)/40.)); q=a.copy(); k=q[:,1]>c0[1]; q[k,1]=c0[1]+(q[k,1]-c0[1])/(1-.20*s); o.append([(x,float(y),float(z)) for y,z in q])
    return polyloft(o,False) if 0 else polyloft(o)
def body(h=1.2):
    x=np.arange(603,672,h); y=np.arange(1200,1430,h); z=np.arange(552,724,h); X,Y,Z=np.meshgrid(x,y,z,indexing='ij'); g=pv.ImageData(dimensions=(len(x[::2]),len(y[::2]),len(z[::2])),spacing=(2*h,)*3,origin=(x[0],y[0],z[0])); sd=g.compute_implicit_distance(pv.wrap(SM))['implicit_distance']; sd=np.asarray(sd).reshape(g.dimensions,order='F')
    if sd[tuple(np.array(sd.shape)//2*0)]<0: sd=-sd
    I=RegularGridInterpolator((x[::2],y[::2],z[::2]),sd,bounds_error=False,fill_value=None); st=I(np.c_[X.ravel(),Y.ravel(),Z.ravel()]).reshape(X.shape)
    Y2,Z2=Y[0],Z[0]; a=d2(HSPS,Y2,Z2); b=d2(RIMS,Y2,Z2); cz=float(c0[1]); S_=np.clip((X-612)/40.,0,1); Zf=np.where(Z>cz,cz+(Z-cz)*(1-.20*S_),Z); c=d2(ARCH,Y,Zf); far=SC[SC[:,0]>1251]; ext=shapely.unary_union([HSPS.buffer(.4),shapely.LineString(far).buffer(34,cap_style='flat')]); ext=ext.buffer(10).buffer(-20).buffer(10); e=d2(ext,Y2,Z2)
    st=smax(st,e[None],9.); t=S3((X-650)/14.); pod=smax(smax(a[None]*(1-t)+b[None]*t,(X-MF['O'][0])*MF['n'][0]+(Y-MF['O'][1])*MF['n'][1]+(Z-MF['O'][2])*MF['n'][2]-.6,7.),np.interp(Y,_xy,_xx)-X,8.); pod=np.maximum(pod,X-666.5); foot=np.maximum(smax(c,616.-X,6.),X-XB); d=smin(smin(st,pod,13.),foot,12.); d=np.maximum(d,X-666.5); d=smax(d,(X-XB-np.maximum(0,1379-Y)*.55)/1.14,2.); lo=(Y-c0[0])*T0[0]+(Z-c0[1])*T0[1]; d=np.where(np.hypot(Y-c0[0],Z-c0[1])<40,smax(d,-lo,3.),d)
    d=np.maximum(d,X-seat(y,z)[None])
    g=pv.ImageData(dimensions=d.shape,spacing=(h,)*3,origin=(x[0],y[0],z[0])); g['d']=d.ravel(order='F'); c_=g.contour([0.],scalars='d',method='flying_edges').triangulate(); m=trimesh.Trimesh(c_.points,c_.faces.reshape(-1,4)[:,1:],process=True); m=max(m.split(only_watertight=False),key=lambda q:len(q.faces)); return m
def solid(m,n=5200):
    p=pv.wrap(m).decimate_pro(1-n/len(m.faces),feature_angle=25,preserve_topology=True) if 0 else pv.wrap(m).decimate(1-n/len(m.faces)); q=trimesh.Trimesh(p.points,p.faces.reshape(-1,4)[:,1:],process=True); q.update_faces(q.nondegenerate_faces()); q.merge_vertices(); trimesh.repair.fix_normals(q); print('handle mesh',len(m.faces),len(q.faces),q.is_watertight,round(q.volume/1e3,1))
    V=[Vector(*map(float,r)) for r in q.vertices]; s=Solid(Shell([Face(Wire.make_polygon([V[a],V[b],V[c]],close=True)) for a,b,c in q.faces])); return s,q
if __name__=='__main__':
    m=body(); s,q=solid(m); print(s.is_valid,s.volume/1e3); q.export('work/w/e1/o/hb.stl'); np.savez('work/w/build/handlebody.npz',v=q.vertices,f=q.faces)
