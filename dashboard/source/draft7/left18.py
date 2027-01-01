"""Draft 7: left end of the driver's cover, redrawn from the scan of 29 Dec (dash axes = car axes before the dash's own move)."""
import numpy as np,trimesh,shapely,json
from shapely.geometry import LineString
from shapely.ops import linemerge
from scipy.interpolate import PchipInterpolator as I, CubicSpline
sm=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
DX,DY,DZ=2.,3.,0.   # ends against the first placing (scan minus 25 mm): the photos tie them to the gauges, the scan wants them higher
BOT=679.5+DZ; X0=493.; XB=522.; TH=3.2; N1,N2,N3=70,46,26
def outer(m,x):
    """outer profile (front edge -> crest -> rear -> bottom edge) of the present cover at X = x"""
    L=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0]); s=shapely.polygonize([LineString(l[:,1:]) for l in np.round(L,3)]) if 0 else None
    p=m.section([1,0,0],[x,0,0]); loops=[d[:,1:] for d in p.discrete]; d=max(loops,key=lambda q:np.ptp(q[:,0])+np.ptp(q[:,1])); d=d[:-1] if np.allclose(d[0],d[-1]) else d
    a=(d[:,0]).argmin(); f=np.flatnonzero(d[:,0]<d[:,0].min()+7); a=f[d[f,1].argmax()]; b=np.flatnonzero(d[:,1]<d[:,1].min()+.8); b=b[d[b,0].argmax()]
    q1=np.roll(d,-a,0)[:(b-a)%len(d)+1]; q2=np.roll(d[::-1],-(len(d)-1-a),0)[:(a-b)%len(d)+1]
    return max((q1,q2),key=lambda q:q[:,1].max()*1+q[:,0].max())
def res(p,n):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; k=np.r_[True,np.diff(s)>1e-6]; return np.c_[np.interp(np.linspace(0,s[-1],n),s[k],p[k,0]),np.interp(np.linspace(0,s[-1],n),s[k],p[k,1])]
def split(p,za,zb):
    """three stretches: front edge to shoulder, shoulder to lip, lip to bottom edge"""
    p=res(p,900); i=np.flatnonzero((p[:,1]<za)&(p[:,0]>1000)); i=i[0] if len(i) else len(p)//2; j=np.flatnonzero((p[:,1]<zb)&(np.arange(len(p))>i))[0]
    return np.r_[res(p[:i+1],N1),res(p[i:j+1],N2)[1:],res(p[j:],N3)[1:]]
def rnd(pts,r):
    """polyline with rounded corners"""
    o=[np.array(pts[0],float)]
    for a,b,c,q in zip(pts[:-2],pts[1:-1],pts[2:],r):
        a,b,c=map(lambda t:np.array(t,float),(a,b,c)); u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); h=np.arccos(np.clip(u@v,-1,1))/2; t=q/np.tan(h) if q else 0; w=(u+v)/np.linalg.norm(u+v); C=b+w*q/np.sin(h)
        if q<=0: o.append(b); continue
        A,B=b+u*t,b+v*t; s=np.linspace(0,1,14)[:,None]; g=A*(1-s)+B*s-C; o+=list(C+g/np.linalg.norm(g,axis=1,keepdims=True)*q)
    return np.array(o+[np.array(pts[-1],float)])
FE=I([493,515,560,600,632,660],[828,831,851,869,888,905]); FZ=I([493,515,560,600,632,660],[857,856,849,840,837,836])   # front edge, as before (follows the windshield)
YAW=True; EX=19.
def design(x):
    y0,z0=float(FE(x)),float(FZ(x)); dy=.10*(np.clip(x,520,650)-575) if YAW else 4.
    ty=np.array([y0,y0+30,960+DY,985+DY,1005+DY,1022+DY,1034+DY]); tz=np.array([z0,z0-.5,828.5+DZ,821+DZ,814.5+DZ,808.5+DZ,804+DZ]); g=np.linspace(y0,1034+DY,60); top=np.c_[g,CubicSpline(ty,tz,bc_type='natural')(g)]
    top[:,0]+=dy*sm((top[:,0]-960)/70)
    rear=rnd([top[-1],(1044.5+dy+DY,799.5+DZ),(1048+dy+DY,712.5+DZ),(1005+dy+DY,669.5+DZ)],[9,5.5]); return np.r_[top[:-1],rear]
XE=I([825,850,870,900,930,955+DY,1035+DY,1075+DY],[603,630,639,644.5,647,645+DX,629+DX,621+DX])
def wall(P,t0): return P
def build(m,x0=X0,xb=XB,sgn=1,des=design,za=(800+DZ,790),zb=(712+DZ,708+DZ)):
    A=split(outer(m,x0),za[0],zb[0]); B=split(outer(m,x0+(5 if x0<510 else 0)),za[0],zb[0]); T=(B-A)/5.*(x0<510); T=np.apply_along_axis(lambda c:np.convolve(np.pad(c,4,'edge'),np.ones(9)/9,'valid'),0,T); T=np.clip(T,-1.6,1.6)*np.r_[np.ones(len(T)-45),sm(np.linspace(1,0,45))][:,None]
    st=np.r_[np.linspace(0,xb-x0,22),np.linspace(xb-x0,640-x0,60)[1:]]; G=[]
    for d in st:
        x=x0+d; D=split(des(x),799+DZ,zb[1]); w=sm(d/(xb-x0)); M=A+T*d*(1-w*.5); Q=M*(1-w)+D*w; G.append(np.c_[np.full(len(Q),x),Q])
    G=np.array(G); f=(G[:,:,0]-x0)/(640-x0); xe=XE(G[:,:,1]); G[:,:,0]=np.where(G[:,:,0]>x0+45,x0+45+(G[:,:,0]-x0-45)*(xe-x0-45)/(640-x0-45),G[:,:,0]); return G
def normals(G):
    a=np.gradient(G,axis=0); b=np.gradient(G,axis=1); n=np.cross(a,b); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-12; c=G.mean((0,1)); n*=np.sign((n[len(G)//2,20]*[0,0,1]).sum()); return n
def capped(G,r=6.):
    """outer skin: grid plus a rounded edge at the car's side"""
    n=normals(G); e=G[-1]; ne=n[-1].copy(); ne[:,0]=0; ne/=np.linalg.norm(ne,axis=1,keepdims=True); rows=[g for g in G if (e[:,0]-g[:,0]).min()>r+.4]
    for a in np.linspace(0,90,10): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); q=e-ne*r*(1-c); q[:,0]=XE(q[:,1])-r+r*s; rows.append(q)
    return np.array(rows)
def tri(a,b): i=np.arange(a*b).reshape(a,b); p,q,r,s=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); return np.r_[np.c_[p,q,r],np.c_[p,r,s]]
def slab2(A,B):
    """closed solid between two grids of the same size"""
    a,b,_=A.shape; F=tri(a,b); n=a*b; i=np.arange(n).reshape(a,b); ring=np.r_[i[0,:],i[1:,-1],i[-1,-2::-1],i[-2:0:-1,0]]; q=np.roll(ring,-1)
    m=trimesh.Trimesh(np.r_[A.reshape(-1,3),B.reshape(-1,3)],np.r_[F,F[:,::-1]+n,np.c_[ring,ring+n,q],np.c_[q,ring+n,q+n]],process=False); m.merge_vertices(); trimesh.repair.fix_normals(m); 
    if m.volume<0: m.invert()
    return m
def endwall(R,y0=893.,bot=670.+DZ,th=TH,ny=90,nz=50):
    e=R[-1][:,1:]; k=e[:,0]>=y0-8; e=e[k]; pk=e[:,0].argmax(); up=e[:pk+1]; lo=e[pk:]; Y=np.linspace(y0,e[:,0].max()-.15,ny)
    hi=np.interp(Y,np.maximum.accumulate(up[:,0]),up[:,1])+.3; lw=np.where(Y>lo[-1,0],np.interp(Y,lo[::-1,0],lo[::-1,1]),bot)-.0; lw=np.minimum(lw,hi-.4)
    t=np.linspace(0,1,nz); y=np.repeat(Y[:,None],nz,1); z=lw[:,None]*(1-t)+hi[:,None]*t; x=XE(y); return slab2(np.dstack([x,y,z]),np.dstack([x-th,y,z]))
def M3(m): import manifold3d as md; m=m.copy(); m.merge_vertices(digits_vertex=5); return md.Manifold(md.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def T3(s): q=s.to_mesh(); return trimesh.Trimesh(np.asarray(q.vert_properties)[:,:3],np.asarray(q.tri_verts),process=False)
HZ=I([600,680,700,730,750,775,1200],[-53,-52,-36,-14,-8,0,0])
LIFT=0.
HZP=I([600,685,700,718,738,1200],[-40,-38,-22,-6,0,0])
def lip(m,hz=None,a=425.,b=491.,lift=None):
    """carry the sloped lip on toward the steering column (scan: down to X 480; fades out by X 425, a guess)"""
    hz=hz or HZ; lift=LIFT if lift is None else lift; m=m.copy(); v=m.vertices.copy(); w=sm((v[:,0]-a)/(b-a))*sm((v[:,1]-960)/40); v[:,1]+=w*hz(np.clip(v[:,2],600,1200)); v[:,2]+=w*lift*sm((704-v[:,2])/26); m.vertices=v; return m
def make(m,**k):
    G=build(m,**k); x0=k.get('x0',X0); A=split(outer(m,x0-1.5),800+DZ,712+DZ); G=np.r_[np.c_[np.full(len(A),x0-1.5),A][None],G]; R=capped(G); n=normals(R); return R,n
def solid(m,**k):
    import manifold3d as md
    R,n=make(m,**k); s=M3(slab2(R,R-n*TH)); w=M3(endwall(R)); print('skin',s.status(),s.genus(),'wall',w.status(),'cm3',s.volume()/1e3,w.volume()/1e3)
    x0=k.get('x0',X0); keep=M3(m)^M3(trimesh.creation.box(bounds=[[-2000,0,0],[x0-.7,3000,2000]])); print('old',keep.status(),keep.volume()/1e3); cutb=M3(trimesh.creation.box(bounds=[[380,700,600],[700,1200,BOT]])); H=R[:, :]; j=np.flatnonzero((R[len(R)//2,:,1]>985))[0]; H=R[:,j:]; V=M3(slab2(H,H-[0,26.,0])); print('body',V.status(),V.volume()/1e3); return keep-cutb,(s+w)-cutb,V-cutb,n
PFE=I([500,515,560,600,625,660],[814,813,824,832,849,875]); PFZ=I([500,515,560,600,625,660],[863,861,852,845,840,838])
def prism(A,x0,x1,y0,y1,r,g=0.,z=(-70,70)):
    """rounded opening in the vent's own axes; r = corner radii (outer-bottom, inner-bottom, inner-top, outer-top); g = how much larger"""
    c=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; o=[]
    for (x,y),q,(sx,sy) in zip(c,r,((1,1),(-1,1),(-1,-1),(1,-1))):
        a0={(1,1):180,(-1,1):270,(-1,-1):0,(1,-1):90}[(sx,sy)]; t=np.radians(np.linspace(a0,a0+90,12)); o+=list(zip(x+sx*q+q*np.cos(t),y+sy*q+q*np.sin(t)))
    P=shapely.Polygon(o).buffer(g); m=trimesh.creation.extrude_polygon(P,z[1]-z[0]); m.apply_translation([0,0,z[0]]); m.apply_transform(A); return M3(m)
def plane(P,c):
    q=P-P.mean(0); n=np.linalg.svd(q,full_matrices=False)[2][2]; n*=np.sign(n[2]); z=P.mean(0)[2]-((c-P.mean(0)[:2])@n[:2])/n[2]; return n,np.array([*c,z])
def reseat(old,new,out):
    """rigid move that takes the window outlet from the old cover's top to the new one's, same place seen from above"""
    b=out.vertices; c=(b.min(0)+b.max(0))[:2]/2; h=shapely.MultiPoint(b[:,:2]).convex_hull; R_=[]
    for m in(old,new):
        k=(m.face_normals[:,2]>.55); p=m.triangles_center[k]; d=np.array([h.distance(shapely.Point(*q)) for q in p[:,:2][np.abs(p[:,:2]-c).max(1)<75]]); q=p[np.abs(p[:,:2]-c).max(1)<75]; q=q[(d>9)&(d<16)&(q[:,2]>780)]; R_.append(plane(q,c))
    (n0,p0),(n1,p1)=R_; Rm=trimesh.geometry.align_vectors(n0,n1)[:3,:3]; v=np.cross(n0,n1); s_=np.linalg.norm(v); ca=n0@n1; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); Rm=np.eye(3)+K+K@K/(1+ca); T=np.eye(4); T[:3,:3]=Rm; T[:3,3]=p1-Rm@p0; print('outlet moves',(p1-p0).round(1),'tilts %.1f'%np.degrees(np.arccos(ca))); return T,n1
def hole(out,n,g=.35):
    """opening for the outlet: its outline seen along the surface normal"""
    u=np.cross([0,1,0],n); u/=np.linalg.norm(u); v=np.cross(n,u); B=np.eye(4); B[:3,:3]=np.c_[u,v,n]; B[:3,3]=out.vertices.mean(0); L=trimesh.transform_points(out.vertices,np.linalg.inv(B)); k=L[:,2]>L[:,2].max()-7
    f=out.faces[k[out.faces].all(1)]; P=shapely.union_all([q for q in(shapely.Polygon(L[t][:,:2]) for t in f) if q.area>1e-6]).buffer(.4).buffer(-.4); P=max(P.geoms,key=lambda q:q.area) if P.geom_type!='Polygon' else P; P=shapely.Polygon(P.exterior).buffer(g); m=trimesh.creation.extrude_polygon(P,60); m.apply_translation([0,0,-30]); m.apply_transform(B); return M3(m)
def ends():
    global FE,FZ,HZ,YAW
    A=np.load('place18.npy'); A[:3,3]+=[DX,DY,DZ]; AR=A.copy(); AR[:3,0]=[-1.01,0,0]; AR[:3,2]=[0,1.01*.998,.0622]; AR[:3,1]=[0,-.0622,1.01*.998]; AR[:3,3]=[622.-1.01*(67+EX),1048+DY+4-2.,A[2,3]]; o={}; F=np.diag([-1,1,1,1.]); TT={}
    def one(m0,m,kw,x1,r,out,A=A,x00=-67.):
        k,n,V,_=solid(m,**kw); c=k+n; pr=prism(A,x00,x1,-36.,44.5,r,.5); wl=(prism(A,x00,x1,-36.,44.5,r,3.,(-24,70))-pr)^V; full=(c-pr)+wl; q=T3(full); T,nn=reseat(m0,q,out); w=out.copy(); w.apply_transform(T); full=full-hole(w,nn); p=full.decompose(); print('pieces',[round(x.volume()/1e3,3) for x in p]); return T3(max(p,key=lambda x:x.volume())),w,T
    fl=lambda m:(lambda t:(t.apply_transform(F),t.invert() if t.volume<0 else 0,t)[2])(m.copy())
    OUTR=fl(trimesh.load('n7/window_outlet_right.stl')); OUTR.apply_translation([0,8.,0])
    p=fl(trimesh.load('n7/passenger_cover.stl')); f=FE,FZ; FE,FZ=PFE,PFZ; YAW=False; q,w,T=one(p,lip(p,HZP,400.,516.,-8.),dict(x0=518.5,xb=541.),14.3,(3,3,3,3),OUTR,AR,-67.-EX); FE,FZ=f; YAW=True; o['passenger_cover']=fl(q); o['window_outlet_right']=fl(w); TT['R']=T; rw=w
    m0=trimesh.load('n7/driver_cover.stl'); OLD=[T3(M3(p)),q]; q,w,T=one(OLD[1],lip(m0),{},53.5,(4,4,14,4),rw); o['driver_cover']=q; o['window_outlet_left']=w; TT['L']=T@TT['R']; return o,A,AR,TT
if __name__=='__main__':
    o,A,AR,TT=ends(); np.save('work/AR18.npy',AR); np.save('work/A18.npy',A); np.savez('work/TT18.npz',**TT)
    for k,q in o.items(): q.merge_vertices(digits_vertex=4); q.export(f'n8/{k}.stl'); print(k,q.is_watertight,round(q.volume/1e3,1),len(q.faces),q.bounds.round(1).tolist())
    F=np.diag([-1,1,1,1.])
    for n in('frame','grille','tab','wheel','m0','m1','m2','panel','knob','rim','body'):
        m=trimesh.load(f'v8/{n}.stl'); m.apply_transform(A); m.export(f'work/u_{n}.stl')
        if n in('frame','grille','tab','wheel','m0','m1','m2'): m=trimesh.load(f"v8/{'r' if n in('frame','grille','tab','wheel') else ''}{n}.stl"); m.apply_translation([0,0,{'m0':-18,'m1':-7.4,'m2':-4.4}.get(n,0)]); m.apply_transform(F@AR); m.invert() if m.volume<0 else 0; m.export(f'work/r_{n}.stl')
