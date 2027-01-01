from r10 import *
def run(rays,mk,dys=np.arange(-12,31,3),t=np.arange(20,170,.25),er=5):
    D=[]
    for dy in dys:
        R=[]
        for n,s in V:
            m=ndi.binary_erosion(mk(samp(n,s,dy)),np.ones((er,er))); row=[]
            for c,a in rays:
                x=c[0]+t*np.cos(np.radians(a)); z=c[1]+t*np.sin(np.radians(a)); i=((x-xs[0])/q).astype(int); j=((z-zs[0])/q).astype(int); ok=(i>=0)&(i<len(xs))&(j>=0)&(j<len(zs)); v=np.zeros(len(t),bool); v[ok]=m[j[ok],i[ok]]; k=np.flatnonzero(v); row.append(t[k[0]]-.5 if len(k) else np.nan)
            R.append(row)
        D.append(R)
    return dys,np.array(D)   # dy,view,ray
if __name__=='__main__':
    rays=[((430,640),a) for a in range(100,221,20)]+[((590,660),a) for a in (90,75,60,45,30,20,10,0,-10,-20,-28)]+[((590,660),a) for a in (-60,-90,-120)]
    dys,D=run(rays,mask); vl=[0,2,4,6]; vr=[1,3,5,7]
    for k,(c,a) in enumerate(rays):
        l=np.nanstd(D[:,vl,k],1); r=np.nanstd(D[:,vr[:3] if c[0]>500 else vr,k],1); s=np.sqrt((l**2+r**2)/2); i=np.nanargmin(s); d=np.nanmedian(D[i][:,k]); x=c[0]+d*np.cos(np.radians(a)); z=c[1]+d*np.sin(np.radians(a))
        print(c,a,'best dy',dys[i],'l',dys[np.nanargmin(l)],'r',dys[np.nanargmin(r)],'x %.1f z %.1f'%(x,z),'spread',s.round(1)[[0,4,6,8,10,14]])
