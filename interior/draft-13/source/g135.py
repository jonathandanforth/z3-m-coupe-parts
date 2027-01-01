"""Outline of the door's loudspeaker cover (51418397539), read in the straight-on photo of a stock 1999 M Coupe, 6x enlarged: one smooth curve from the upper front corner round the rear nose to the lower front corner, then three straight edges."""
import numpy as np
from scipy.interpolate import splprep,splev
from shapely.geometry import Polygon
TOP=[(1033.5,241.9),(991.7,247.4),(941.7,253.6),(905,259.2),(875,264.6),(858.3,269.6),(848.6,276.0),(843.9,283.3),(842.4,290.),(843.9,298.3),(848.4,306.3),(855,312.0),(863.3,316.0),(875,319.0),(891.7,321.5),(925,323.6),(975,326.0),(1025.5,328.4)]
FRONT=[(1042.9,318.6),(1046.4,256.2)]
def outline(F,x,r=2.5,n=160):
    P=np.array([F.D(*p,x) for p in TOP]); t,_=splprep(P.T,s=len(P)*.25**2,k=3); c=np.array(splev(np.linspace(0,1,n),t)).T; q=[F.D(*p,x) for p in FRONT]
    s=Polygon([*map(tuple,c),*q]); s=s.buffer(-r,quad_segs=12).buffer(2*r,quad_segs=12).buffer(-r,quad_segs=12) if r else s
    print('outline: spline off the points by',round(max(min(np.linalg.norm(c-p,axis=1)) for p in P),2),'mm, bounds',np.round(s.bounds,1),flush=True); return s.simplify(.02),(c,q)
