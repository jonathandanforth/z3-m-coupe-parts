"""Take the waves out of the free outer ends of the two covers with a small extra shift that fades 90 mm inward."""
from wcad import *
import trimesh
for n,sg in(('driver_cover',1),('passenger_cover',-1))[:int(sys.argv[1]) if len(sys.argv)>1 else 2]:
    s=rd(f'w6/dash_{n}.brep'); m=trimesh.load(f'w6/dash_{n}.stl'); v=m.vertices; hi=1050 if sg>0 else 992; ys=np.arange(892 if sg>0 else 868,hi,4.); X=np.array([(v[abs(v[:,1]-y)<5][:,0]*sg).max() for y in ys]); X=np.maximum(np.maximum(X,np.r_[X[1:],X[-1]]-1.5),np.r_[X[0],X[:-1]]-1.5); X=np.convolve(np.pad(X,1,mode='edge'),np.ones(3)/3,'valid')
    c=np.polyfit(ys,X,2 if sg>0 else 1); w=X-np.polyval(c,ys); print(n,'waves',w.min().round(1),w.max().round(1))
    def fn(P):
        P=np.asarray(P).copy(); x=P[:,0]*sg; e=np.interp(P[:,1],ys,X); d=np.clip((e-x)/90,0,1); f=(1-d)**2*(1+2*d); g=np.interp(P[:,1],ys,w); k=np.clip((P[:,1]-(ys[0]-30))/30,0,1)*np.clip((ys[-1]+30-P[:,1])/30,0,1); P[:,0]-=sg*f*g*k; return P
    r=warp(s,fn,1e9); r,ok=fixed(r); BRepTools.Write_s(r,f'f6_{n}.brep'); m=mesh(r,f'n6/{n}.stl'); X2=np.array([(m.vertices[abs(m.vertices[:,1]-y)<3][:,0]*sg).max() for y in ys]); print(ok,'tol',round(tol(r),2),m.is_watertight,round(m.volume/1e3,1),'left over',(X2-np.polyval(c,ys)).min().round(1),(X2-np.polyval(c,ys)).max().round(1),flush=True)
