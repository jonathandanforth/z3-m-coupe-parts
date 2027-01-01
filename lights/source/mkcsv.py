import sys; sys.path.insert(0,'work/w'); import numpy as np
from newface import *
from h2 import fair
from shapely.geometry import Polygon
D='lights/draft-3/for-car-model/'
q=fair(Polygon(COVER),3.).exterior; P=np.array([q.interpolate(t).coords[0] for t in np.arange(0,q.length,2.)])
def wr(n,P,close=0):
    P=np.array(P,float); X=np.c_[P[:,0],YF(P[:,0],P[:,1]),P[:,1]]; X=np.r_[X,X[:1]] if close else X; np.savetxt(D+n,X,fmt='%.2f',delimiter=',',header='x,y,z',comments=''); return X
wr('cover_outline.csv',P,1); wr('hood_edge_over_lamp.csv',HOOD_EDGE); wr('bumper_edge_round_lamp.csv',BUMPER_EDGE)
open(D+'hood_bumper_seam_beside_lamp.csv','w').write('x,y,z\n712.5,%.1f,618.5\n806.1,-255.6,615.7\n'%YF(712.5,618))
x,z=np.meshgrid(np.arange(255,721,5.),np.arange(498,626,4.),indexing='ij'); np.savetxt(D+'cover_face_grid.csv',np.c_[x.ravel(),YF(x,z).ravel(),z.ravel()],fmt='%.2f',delimiter=',',header='x,y,z',comments='')
print(YF(np.array([400.,700]),np.array([510.,610])))
