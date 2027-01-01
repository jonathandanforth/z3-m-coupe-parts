import json,trimesh,numpy as np
from glass import air
M=np.array(json.load(open('seat.json')))
for n in('dash_body','driver_cover','passenger_cover','cover_flange','defrost_strip_left','defrost_strip_center','defrost_strip_right','dash_screw_cap','front_panel','window_outlet_left'):
    for i in range(json.load(open('out/parts.json'))[n]['n']):
        m=trimesh.load(f'out/{n}.{i}.stl'); V=np.array(m.vertices)@M[:,:3].T+M[:,3]; m.vertices=V; v=V[V[:,1]<950]
        if not len(v): continue
        a=air(v); print(n,i,m.is_watertight,round(a.min(),1),v[a.argmin()].round(0),m.bounds.round(0).tolist())
