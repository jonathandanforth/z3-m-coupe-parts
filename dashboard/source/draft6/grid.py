import sys; sys.argv=['x']
from ov6 import *
M={n:trimesh.load(f'n6/{n}.stl') for n in ('dash_body','passenger_cover','airbag_lid','airbag_lid_frame','airbag_box','window_outlet_right','cover_flange','defrost_strip_center','defrost_strip_right','side_vent_right')}
for n,m in M.items(): print(n,m.bounds.round(0).tolist(),len(m.faces))
def top(m,x,y):
    l,_,_=m.ray.intersects_location([[x,y,1000]],[[0,0,-1.]]); return f'{l[:,2].max():4.0f}' if len(l) else '   .'
xs=list(range(-80,-660,-30)); print('x      ',*[f'{x:4d}' for x in xs])
for Y in range(780,1101,20):
    for n in ('dash_body','passenger_cover','airbag_lid'): print(Y,n[:4],*[top(M[n],x,Y) for x in xs])
