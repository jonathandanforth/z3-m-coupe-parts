"""4.6: parts that sit on the front panel follow its new surface (in the frame of 4.5.1, before the move)"""
import trimesh,numpy as np,sys
S='project/w/d3_451/';O='project/w/s2/t46/old46/'
a=trimesh.load(S+'light/front-panel.stl');b=trimesh.load(O+'light/front-panel.stl')
def top(m,P,zr=None):
    o=np.c_[P[:,:2],np.full(len(P),900.)];l,r,_=m.ray.intersects_location(o,np.tile([0,0,-1.],(len(P),1)));z=np.full(len(P),np.nan)
    for p,i in zip(l,r):z[i]=np.nanmax([z[i],p[2]])
    return z
for n in 'warning-label warning-label-print-left warning-label-print-right panel-plug-1 panel-plug-2 panel-plug-3 panel-bushing front-panel-bolt panel-clip-1 panel-clip-2 latch-pad radiator-latch radiator-foam condenser-mount-screws'.split():
    m=trimesh.load(S+'stl/'+n+'.stl');V=np.asarray(m.vertices);
    if n.startswith('warning'):
        d=top(b,V)-top(a,V);d[~np.isfinite(d)]=np.nanmedian(d);h=V[:,2]-top(a,V);print(n,'above panel',np.nanpercentile(h,[2,50,98]).round(2),'shift',np.percentile(d,[2,50,98]).round(2))
    else:
        for c in m.split(only_watertight=False) if n in('condenser-mount-screws',) else [m]:
            C=np.asarray(c.vertices);mm=C.mean(0);r=np.ptp(C[:,:2],0).max()/2;t=np.linspace(0,2*np.pi,24,endpoint=False);
            for k in(.75,1.05):
                P=np.c_[(C[:,0].min()+C[:,0].max())/2+k*r*np.cos(t),(C[:,1].min()+C[:,1].max())/2+k*r*np.sin(t)];x,y=top(a,P),top(b,P);q=y-x;print(n,k,'size',C.min(0).round(0),C.max(0).round(0),'old',np.nanpercentile(x,[10,50,90]).round(1),'new',np.nanpercentile(y,[10,50,90]).round(1),'shift',np.nanmedian(q).round(2) if np.isfinite(q).any() else None)
