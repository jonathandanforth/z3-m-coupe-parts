from lib import *
g=lambda n:M(trimesh.load(f'out/headlight_{n}.stl'))
for a,bs in (('reflector','beam_lens_high beam_lens_low housing housing_rear ball_socket_inner ball_socket_outer ball_socket_lower vent_high cover'),('beam_ring_high','reflector housing beam_lens_high'),('beam_ring_low','reflector housing beam_lens_low')):
    k=g(a); print(a,k.volume())
    for b in bs.split():
        i=k^g(b); k2=k-g(b); q=T(k2).split(only_watertight=False)
        if i.volume()>1: print('  ',b,round(i.volume()),[round(v) for v in i.bounding_box()],[round(abs(p.volume)) for p in q if abs(p.volume)>5])
k=g('clip_4')^g('housing'); print(k.volume())
