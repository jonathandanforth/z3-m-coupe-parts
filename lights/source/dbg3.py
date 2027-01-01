from h2 import *
SQ=sq(L0,2.9); zt=lambda x:SQ.intersection(LineString([(x,560),(x,700)])).bounds[3]
dk=lambda x,t:float(F(x,608)+DEPTH(x,608))+4+t*(float(YRF(x))-float(F(x,608)+DEPTH(x,608))-6)
for x in (452,500,560): print(x,zt(x),F(x,608),DEPTH(x,608),YB(x,608),float(YRF(x)),dk(x,.02),dk(x,.95))
h=trimesh.load('out/headlight_housing.stl'); 
for x in (452,500,530,560):
    for y in np.linspace(dk(x,.02),dk(x,.95),4):
        l,_,_=h.ray.intersects_location([[x,y,700]],[[0,0,-1]]); print(x,round(y),l[:,2].max().round(1) if len(l) else None,end=' ')
r=trimesh.load('out/headlight_beam_ring_low.stl'); print(r.bounds.round(1).tolist(),r.volume)
P=[(500,-466),(504,-528),(505.6,-528),(501.6,-466)]
k=polyz(P,600,611); print(k.volume(),k.bounding_box()); k=polyz(P[::-1],600,611); print(k.volume())
