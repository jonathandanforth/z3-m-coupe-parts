import numpy as np
w=np.load('work/w/s10/wing.npz'); H=w['H']; X=w['X']; U=-w['Y']
S=(H+H[:,::-1])/2; S=np.where(np.isfinite(H)&np.isfinite(H[:,::-1]),S,np.nan)
def row(u,xs,h=4): 
    j=np.abs(U-u)<=h; return [np.nanmedian(S[np.ix_(j,np.abs(np.abs(X)-x)<=2)]) for x in xs]
