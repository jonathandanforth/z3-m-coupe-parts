import shapely,sys; sys.path[:0]=['work/ov','work/w']
from ovt import *; from surf import TL; from h2 import fair; from lib import *; import rect as RR; import inspect
RR.cc=cc; print(inspect.signature(RR.rect))
import scipy.ndimage as ndi
q=.25; xs=np.arange(368,745,q); zs=np.arange(560,778,q); XX,ZZ=np.meshgrid(xs,zs)
L0=fair(rnd(outline('tail_lamp'),.6),3.); print('L0',np.round(L0.bounds,1))
V=[('b52',1),('b53',-1),('r38L',1),('r38R',-1),('r51L',1),('r51R',-1),('r40L',1),('r40R',-1)]
def samp(n,s,dy):
    return RR.rect(n,s,lambda x,z:TL.y(x,z)+dy,xs,zs)[0]
def mask(I):
    r,g,b=I[...,0],I[...,1],I[...,2]; return ((r>95)&(g>.55*r)&(b<.55*g)) 
if __name__=='__main__':
    # rays from two centres, distance to yellow
    rays=[((430,640),a) for a in range(95,275,15)]+[((590,660),a) for a in (100,80,60,45,30,15,0,-15,-30,-60,-90,-120)]
    for dy in (-6,0,6,12):
        R=[]
        for n,s in V:
            m=mask(samp(n,s,dy)); m=ndi.binary_erosion(m,np.ones((5,5))); row=[]
            for c,a in rays:
                t=np.arange(20,170,.25); x=c[0]+t*np.cos(np.radians(a)); z=c[1]+t*np.sin(np.radians(a)); i=((x-xs[0])/q).astype(int); j=((z-zs[0])/q).astype(int); ok=(i>=0)&(i<len(xs))&(j>=0)&(j<len(zs)); v=np.zeros(len(t),bool); v[ok]=m[j[ok],i[ok]]
                k=np.flatnonzero(v); row.append(t[k[0]]-.5 if len(k) else np.nan)
            R.append(row)
        R=np.array(R); l=np.nanstd(R[[0,2,4,6]],0); r=np.nanstd(R[[1,3,5]],0); print(dy,'sd left %.2f right %.2f'%(np.nanmean(l),np.nanmean(r)))
        if dy in(0,6):
            b=[]
            for c,a in rays:
                t=np.arange(20,170,.25); ins=[L0.contains(shapely.Point(c[0]+u*np.cos(np.radians(a)),c[1]+u*np.sin(np.radians(a)))) for u in t]; b.append(t[np.flatnonzero(~np.array(ins))[0]])
            for (c,a),v,w in zip(rays,R.T,b): print(c,a,np.round(v,1),'med %.1f L0 %.1f'%(np.nanmedian(v),w))
