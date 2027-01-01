"""hp.py x0,x1,dx y0,y1,dy : height table; or hp.py P x,y x,y ... : heights at points"""
import sys,numpy as np
A=np.load('/home/user/w/s2/topmap.npz');B=np.load('/home/user/w/s2/topmap2.npz')
def H(x,y,r=1):
    m=B if y>200 else A;U,V=m['U'],m['V'];us=U[0] if U.ndim==2 else U;vs=V[:,0] if V.ndim==2 else V
    i=abs(us-x)<=r;j=abs(vs-y)<=r;q=m['z'][np.ix_(j,i)];return np.nanmedian(q) if np.isfinite(q).any() else np.nan
if __name__=='__main__':
    if sys.argv[1]=='P':
        for p in sys.argv[2:]:x,y=map(float,p.split(','));print(p,round(H(x,y)))
    else:
        a,b=[list(map(float,q.split(','))) for q in sys.argv[1:3]];xs=np.arange(*a);ys=np.arange(*b)[::-1];print('     '+''.join(f'{x:5.0f}' for x in xs))
        for y in ys:print(f'{y:5.0f}'+''.join(f'{H(x,y):5.0f}' for x in xs))
