"""rise of the cabin parts in the car model, mm. points: n x 3 array in car axes"""
import numpy as np
S5=lambda t:(lambda t:t*t*t*(10-15*t+6*t*t))(np.clip(t,0,1))
S3=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
H=25.
PG=[8.115277779518823e-16, 9.615117026590137e-16, -3.5484733001789943e-10, -4.0100192387324544e-10, 0.0005087803191601247, 3.5075852261321485e-05, 667.5588401024503]   # glass inner face at Z 862: Y over X
YG=lambda x:np.polyval(PG,np.clip(x,-640,640))
def field(P,k):
    x,y,z=P.T
    if k=='w': return np.full(len(P),H)
    if k=='col': return H*np.clip((y-620)/630,0,1)
    R=S3((y-YG(x)-15)/125); A=H*(1-S3((y-1150)/800))
    if k=='d': return (H+9*S3((z-765)/105))*R
    if k=='c': return A*R
    if k=='lev': return A*S3((z-393)/60)
    if k=='f': return A*R*S3((z-212)/215)*(1-S3((abs(x)-230)/90))

def sideways(P,k):
    """shift toward the center, mm (negative X), left side only"""
    x,y,z=P.T; W=-10.8
    if k=='w': return np.full(len(P),W)
    if k=='col': return W*np.clip((y-620)/630,0,1)
    if k=='d': return W*S3((x-150)/85)*(1-S3((x-628)/32))*S3((y-YG(x)-15)/125)
    return 0*x
