from lib import *
h=trimesh.load('out/headlight_housing_rear.stl')
for z in (570,580,590,597):
    for y in (-534,-528,-522,-516):
        l,_,_=h.ray.intersects_location([[290,y,z]],[[1,0,0]],multiple_hits=True); print(z,y,sorted(l[:,0].round(1))[:8])
