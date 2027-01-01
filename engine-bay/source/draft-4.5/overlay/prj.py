from scal import *
def _b(X):return (np.atleast_2d(np.asarray(X,float))-PV-np.array([0,-3.,-.7]))@M_+PV
def pR(X):
    """engine-frame point of the model -> pixel of straightened photo R"""
    f,rx,ry,rz,tx,ty,tz,k1,cx,cy=CR;R_=Ro.from_rotvec((rx,ry,rz)).as_matrix();q=(_b(X)-(tx,ty,tz))@R_.T;return q[:,:2]/q[:,2:]*f+(cx,cy)+SHR
