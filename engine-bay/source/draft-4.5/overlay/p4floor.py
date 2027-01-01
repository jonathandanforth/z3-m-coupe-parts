import sys;sys.argv=['x'];sys.path.insert(0,'/tmp')
from p4ov import *
p,r,H_,_=solve(LOW,0);R,T,C_,a,b=pose(H_,F_)
S=place(True,(np.radians(-43),np.radians(-66)))
for k,n in((2,'exhaust'),(3,'intake')):
    v=(S[k][0]-T)@R;d=v[:,2]
    for lo in range(-400,300,91):
        m=(v[:,0]>lo)&(v[:,0]<lo+91);
        if m.any():print(n,lo,'lowest depth %.1f'%d[m].max(),'at v %.0f'%v[m][d[m].argmax(),1])
