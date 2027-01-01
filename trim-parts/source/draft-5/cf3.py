"""joint solve on four cores. args: start file, views, out, iterations"""
import sys,cf,time; from cf import *
from multiprocessing import Pool
def ld(f):
    v=np.load(f); L=len(v)-28
    if L==m-1: return np.r_[v[:L],0.,v[-28:]]
    if L==m-6: return np.r_[v[:L],np.zeros(6),v[-28:]]
    return v if L==m else np.r_[v[:L-1],np.zeros(m-L+1),v[-28:]]
def merge(a,b):  # upper, shared and cameras 0,3 from a; lower and cameras 1,2 from b
    low=set("d0 d1 d2 d3 n0 n1 n2 n3 kF kCl s0 s1 us dx du rx ru xa xb ua ub Ax Au Bx Bu a0 a1 aC".split())
    va,vb=ld(a),ld(b); v=va.copy()
    for i,k in enumerate(N):
        if k in low: v[i]=vb[i]
    v[m+7:m+21]=vb[m+7:m+21]; return v
def col(a): x,i,h=a; y=x.copy(); y[i]+=h; return fun(y)
if __name__=='__main__':
    t0=time.time(); v=merge(*sys.argv[1].split('+')) if '+' in sys.argv[1] else ld(sys.argv[1]); cf.USE=eval(sys.argv[2]); out=sys.argv[3]; lim=float(sys.argv[4])
    xs=np.r_[np.ones(m),np.tile([.05,.05,.05,20,20,20,.1],4)]; big=np.tile([1.2,1.2,1.2,400,400,900,1.],4); lo=np.r_[-3.5*np.ones(m),v[m:]-big]; hi=np.r_[3.5*np.ones(m),v[m:]+big]
    with Pool(4) as P:
        def jac(x): f=fun(x); h=1e-5*xs; return np.array([(c-f)/h[i] for i,c in enumerate(P.map(col,[(x,i,h[i]) for i in range(len(x))],chunksize=6))]).T
        for fs in(6,3):
            n=0; 
            while True:
                o=least_squares(fun,np.clip(v,lo+1e-6,hi-1e-6),jac,bounds=(lo,hi),loss='soft_l1',f_scale=fs,x_scale=xs,max_nfev=12); v=o.x; print('fs',fs,'cost',round(o.cost,1),round(time.time()-t0),'s',flush=True)
                if o.status!=0 or time.time()-t0>lim*(.5 if fs==6 else 1): break
    s,q=split(v); print({k:round(float(x),2) for k,x in s.d.items()}); print('f',[round(float(np.exp(a[6]))) for a in q[:3]]); report(v); np.save(out,v)
