from rect import *
V=[('z49b',-1),('z50a',1),('z17a',-1),('z17b',1),('z23',-1),('z63',-1)]
X=np.arange(240,480,.25)
def ray(n,s,x,z):
    p,_=cc(n); q=np.array([x*s,float(S.y(x,z)),z]); c=p[3:6].copy(); d=q-c; c[0]*=s; d[0]*=s; d/=np.linalg.norm(d); return c,d
def tri(L):
    A=np.zeros((3,3)); B=np.zeros(3)
    for c,d in L: M_=np.eye(3)-np.outer(d,d); A+=M_;B+=M_@c
    q=np.linalg.solve(A,B); return q,[np.linalg.norm((np.eye(3)-np.outer(d,d))@(q-c)) for c,d in L]
for use in (V,V[:5]):
  for zz in (515,530,545,560,575,590,600,608):
    row=[]
    for n,s in use:
        o,ok=rect(n,s,S.y,X,np.arange(zz-1,zz+1.1,.5)); a=o.mean(0); r,g,b=a.T; y=(r-b>60)&(r>110)
        k=[i for i in range(20,len(X)) if y[i-20:i].all() and ok[:,i].all()]; k=[i for i in k if not y[i:i+16].any()]; row.append(X[k[0]] if k else np.nan)
    row=np.array(row); L=[ray(n,s,x,zz) for (n,s),x in zip(use,row) if x==x]; q,e=tri(L); print(zz,row,'->',q.round(1),'dy',round(q[1]-float(S.y(q[0],q[2])),1),np.round(e,1))
for v in ('17','49','50','23','63'): print(v,np.load(f'c{v}.npy').round(2))
