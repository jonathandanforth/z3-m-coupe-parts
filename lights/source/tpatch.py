from tl_dims import *
# painted body round the lamp for pictures: follows the lens skin, falls away outside the lamp
from h2 import vol
pt=sbox(330,470,760,830); s=lambda u:np.clip(u,0,1)
Y=lambda x,z:TL.y(np.clip(x,384,722),np.clip(z,574,757))-1.5-np.clip(x-722,0,99)*2.2+np.clip(574-z,0,99)*1.0*(1-s((x-690)/60))-np.clip(z-757,0,99)*(.25+.9*s((x-520)/150))
seam=unary_union([LineString([(507.5,757),(512,840)]).buffer(2.2),LineString([(300,571.5),(382,571.5)]).buffer(2.4),LineString([(724,597),(770,594)]).buffer(2.)])
a,b=pt.difference(OPEN).difference(seam),None
def sk(g):
    x,z=np.meshgrid(np.arange(328,763,2.),np.arange(468,833,2.),indexing='ij'); y=Y(x,z); return grid((np.stack([x,y,z],-1),np.stack([x,y-1.5,z],-1)))^prism(g,2500,3400)
T(add(*[sk(g) for g in geoms(a)])).export('work/w/tpatch.stl')
