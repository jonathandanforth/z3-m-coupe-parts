"""wiring and hoses on the right fender: lowered by a smooth amount along the car, so that the closed hood clears them"""
from washer65 import *
D='project/w/d3/';O='project/w/s6/out/';OL='project/w/s6/outl/';os.makedirs(OL,exist_ok=True)
Y=np.arange(-130.,461,6.)
def need(names,margin,x1=-560,dx=None):
    g=np.zeros(len(Y))
    for n in names:
        t=trimesh.load(D+'stl/'+n+'.stl');Q,_=trimesh.sample.sample_surface(t,26000);Q=Q[Q[:,0]<x1];Q=Q if dx is None else Q+np.c_[dx(Q[:,1]),np.zeros((len(Q),2))]
        # only the upper side matters
        for i,y in enumerate(Y):
            q=Q[abs(Q[:,1]-y)<3.5]
            if not len(q): continue
            # highest point in each 5 mm strip across
            b=np.round(q[:,0]/5);w=np.array([q[b==v][q[b==v][:,2].argmax()] for v in np.unique(b)])
            for a in w:
                l=low(a[0],a[1],1.)
                if l is not None: g[i]=min(g[i],l-margin-a[2])
    return g
def smooth(g,w=6):
    k=np.array([g[max(0,i-w):i+w+1].min() for i in range(len(g))]);r=np.hanning(2*w+3)[1:-1];r/=r.sum();return np.convolve(np.r_[np.full(w,k[0]),k,np.full(w,k[-1])],r,'valid')
