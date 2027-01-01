import numpy as np
L=np.array([[404,-83,736],[491,-78,689],[511,-329,696],[424,-335,742]],float)
O=L.mean(0);U=(L[1]+L[2]-L[0]-L[3]);U/=np.linalg.norm(U);V=(L[0]+L[1]-L[2]-L[3]);V-=U*(V@U);V/=np.linalg.norm(V);W=np.cross(U,V)
loc=lambda p:(np.asarray(p,float)-O)@np.array([U,V,W]).T
