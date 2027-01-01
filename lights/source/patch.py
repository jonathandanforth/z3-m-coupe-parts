import sys; sys.path.insert(0,'work/w')
from h2 import *; from newface import *
op=Polygon(HOOD_EDGE+BUMPER_EDGE); pt=fair(sbox(235,470,735,660).difference(op).union(Polygon([(712,613),(740,613),(740,470),(700,470)])) if 0 else sbox(235,470,735,660)); y=lambda x,z:F(x,np.clip(z,498,626))+np.where(z>621,(z-621)*1.4,0)-np.where(z<503,(503-z)*2.2,0)*np.interp(x,[250,740],[1,.8])
op=op.buffer(-1.5).buffer(1.5); k=vol(pt.difference(op),y,lambda x,z:y(x,z)+1.2,2,1.)-roundcut(op.buffer(0),lambda x,z:y(x,z),.8) if 0 else vol(pt.difference(op),y,lambda x,z:y(x,z)+1.2,2,1.)
T(k).export('work/w/patch.stl')
