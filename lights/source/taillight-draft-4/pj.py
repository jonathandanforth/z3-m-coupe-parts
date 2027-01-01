import json,numpy as np
d=json.load(open('work/overlay-check/cameras/right-rear-corner-3.json'))['cameras']
from scipy.optimize import least_squares
def pj(n,P):
    c=d[n]; P=np.atleast_2d(np.array(P,float))*[-1,1,1]; q=(P-np.array(c['C']))@np.array(c['R']).T; a,b=q[:,0]/q[:,2],q[:,1]/q[:,2]; r=a*a+b*b; s=1+c.get('k',0)*r+c.get('k4',0)*r**2+c.get('k6',0)*r**3; return np.c_[a*s*c['f']+c['cx'],b*s*c['f']+c['cy']]
def ray(n,u,v):
    c=d[n]; a0,b0=(u-c['cx'])/c['f'],(v-c['cy'])/c['f']; a,b=a0,b0
    for _ in range(20): r=a*a+b*b; s=1+c.get('k',0)*r+c.get('k4',0)*r**2+c.get('k6',0)*r**3; a,b=a0/s,b0/s
    r=np.array(c['R']).T@[a,b,1]; return np.array(c['C'])*[-1,1,1],r/np.linalg.norm(r)*[-1,1,1]
def tri(obs):
    A=np.zeros((3,3));b=np.zeros(3)
    for n,u,v in obs:
        C,r=ray(n,u,v); Q=np.eye(3)-np.outer(r,r); A+=Q; b+=Q@C
    X=least_squares(lambda X:np.concatenate([pj(n,X)[0]-[u,v] for n,u,v in obs]),np.linalg.solve(A,b)).x
    return X.round(1),[float(np.linalg.norm(pj(n,X)[0]-[u,v]).round(1)) for n,u,v in obs]
H={k:v['center'] for k,v in json.load(open('work/m-coupe-master/for-other-threads-2027-01-01/taillight/tail-panel.json'))['holes'].items()}
