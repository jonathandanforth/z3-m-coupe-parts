import sys; sys.path[:0]=['work/ov','work/w']
from crops import *; from surf import TL
from tl_dims import L0
from shapely.geometry import LineString
xo=lambda z:L0.intersection(LineString([(300,z),(900,z)])).bounds[2]
for z in (590,620,650,680,710,740):
    X=xo(z)-np.array([0,2,5,10,20,30,45,60,90,130,180]); print(z,round(xo(z),1),TL.y(X,np.full(X.shape,float(z))).round(0).tolist())
