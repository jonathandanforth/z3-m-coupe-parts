from rect import *
# start of the yellow body beside the lamp, on the uncorrected surface, by height
X=np.arange(640,765,.25)
V=[('z49a',-1),('z50b',1),('z17a',-1),('z17b',1),('z23',-1),('z63',-1)]
R=[]
for zz in (520,530,540,550,560,570,580,590,600,606):
    row=[]
    for n,s in V:
        o,ok=rect(n,s,S.y,X,np.arange(zz-1.5,zz+1.6,.5)); a=o.mean(0); r,g,b=a.T; y=(r-b>70)&(r>120)&ok.all(0)
        # first x after which yellow stays for 5 mm, also darkest gap start
        k=[i for i in range(len(X)-20) if y[i:i+20].all()]; row.append(X[k[0]] if k else np.nan)
    row=np.array(row); 
    # solve x,y by least squares: reading_i = projection of true point to the surface; do it with rays
    P=[];
    def ray(n,s,x):
        p,_=cc(n); q=np.array([x*s,float(S.y(x,zz)),zz]); c=p[3:6].copy(); d=q-c; c[0]*=s; d[0]*=s; d/=np.linalg.norm(d); return c,d
    A=np.zeros((3,3)); B=np.zeros(3)
    for (n,s),x in zip(V,row):
        if np.isnan(x): continue
        c,d=ray(n,s,x); M_=np.eye(3)-np.outer(d,d); A+=M_;B+=M_@c
    q=np.linalg.solve(A,B); e=[]
    for (n,s),x in zip(V,row):
        if np.isnan(x): e.append(np.nan); continue
        c,d=ray(n,s,x); e.append(np.linalg.norm((np.eye(3)-np.outer(d,d))@(q-c)))
    print(zz,row.round(1),'-> x y z',q.round(1),'dy',round(q[1]-float(S.y(q[0],q[2])),1),'miss',np.round(e,1))
