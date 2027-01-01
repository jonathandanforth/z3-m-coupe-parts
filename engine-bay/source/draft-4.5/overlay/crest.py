import numpy as np
from ms import S
P=S.sample(900000);import scipy.ndimage as nd
# height map, top surface
x0,y0=-40,-140;h=3;H=np.full((90,190),np.nan)
i=((P[:,0]-x0)/h).astype(int);j=((P[:,1]-y0)/h).astype(int);k=(i>=0)&(i<90)&(j>=0)&(j<190)&(P[:,2]>690)&(P[:,2]<785)
np.fmax.at(H,(i[k],j[k]),P[k,2])
np.save('work/hm.npy',H)
for x in(0,20,40,60,80,100,120,140,150,160,170,185):
    r=H[int((x-x0)/h)];r=nd.gaussian_filter1d(np.nan_to_num(r,nan=730),1.2);tr=nd.gaussian_filter1d(r,9);d=r-tr
    ys=y0+h*(np.arange(190)+.5);mx=[(int(ys[a]),round(float(r[a]),1),round(float(d[a]),1)) for a in range(2,188) if d[a]>d[a-1] and d[a]>=d[a+1] and -120<ys[a]<380 and d[a]>.3]
    mn=[(int(ys[a]),round(float(d[a]),1)) for a in range(2,188) if d[a]<d[a-1] and d[a]<=d[a+1] and -120<ys[a]<380 and d[a]<-.3]
    print(x,'max',mx,'min',mn)
