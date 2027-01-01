import sys; sys.argv=['x']
from ov6 import *
D='door-inside/stl/'
for n in ('door_hinge_pins','door_hinge_post_half','door_check_bracket','door_check_pin','door_hinge_post_bolts'):
    m=trimesh.load(D+n+'.stl'); m.merge_vertices(digits_vertex=4); cs=[x for x in m.split(only_watertight=False) if x.bounds.mean(0)[0]>0]
    print(n,len(cs))
    for x in sorted(cs,key=lambda x:-x.bounds.mean(0)[2])[:4]:
        ce=x.bounds.mean(0); print('   ',ce.round(0),x.extents.round(0),*[proj(pickle.load(open(f'work/ov/sw_{l}.pkl','rb')),x.vertices[::1]).mean(0).round(0) for l in ('left_k0','left_all','noleft')])
c=pickle.load(open('work/ov/sw_left_all.pkl','rb')); m=trimesh.load('n6/side_vent_left.stl'); h=proj(c,m.vertices); print('vent box left_all',h.min(0),h.max(0)); c=pickle.load(open('work/ov/sw_left_k0.pkl','rb')); h=proj(c,m.vertices); print('k0',h.min(0),h.max(0))
