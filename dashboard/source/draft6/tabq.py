import json
src=open('final.py').read(); i=src.index("trim('center_vent'"); exec(src[:i])
from OCP.Bnd import Bnd_Box; from OCP.BRepBndLib import BRepBndLib
def bb(s): b=Bnd_Box(); BRepBndLib.AddOptimal_s(s,b); return [round(v) for v in b.Get()]
for k,s in enumerate(S['cover_brackets']):
    print(k,bb(s),round(vol(s)))
    for b in('driver_cover','passenger_cover','window_outlet_left','window_outlet_right'):
        r=main(cut(s,[S[b][0]]),.0)
        if len(r)>1: print('   ',b,[(bb(x),round(vol(x))) for x in r])
print('outlet',bb(S['window_outlet_left'][0]),bb(S['window_outlet_right'][0]),'vent',bb(S['side_vent_left'][0]))
