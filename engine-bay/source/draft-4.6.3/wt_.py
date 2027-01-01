import numpy as np,manifold3d as M
def tube(p,d,a,b,r):
    d=d/np.linalg.norm(d);x=M.Manifold.cylinder(b-a,r,r,32);z=np.array([0,0,1.]);v=np.cross(z,d);c=d[2];K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);R=np.diag([1.,-1,-1]) if c<-.9999 else np.eye(3)+K+K@K/(1+c);q=p+d*a;return x.transform(np.c_[R,q])
