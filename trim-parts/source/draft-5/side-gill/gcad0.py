import numpy as np
U0,U1=300.,832.; W0,W1=598.,718.
def knots(a,b,seg):
    t=[a]; 
    for end,h in seg:
        n=max(1,int(round((end-t[-1])/h))); t+=list(np.linspace(t[-1],end,n+1)[1:])
    return np.r_[[a]*3,t,[b]*3]
KY=knots(U0,U1,[(375,9),(385,5),(450,3.2),(480,6),(660,12),(U1,14)]); KZ=knots(W0,W1,[(618,5),(650,2.2),(682,5),(708,1.6),(W1,3.3)])
gr=lambda t:np.array([t[i+1:i+4].mean() for i in range(len(t)-4)])
GY,GZ=gr(KY),gr(KZ)
