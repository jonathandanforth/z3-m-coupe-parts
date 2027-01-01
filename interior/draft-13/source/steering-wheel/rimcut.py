"""Seat for the airbag cover and the hub's arms in the leather of the lower spoke and side arms."""
import sys; sys.path.insert(0,'work/w/b1311'); sys.argv=['x']
from col1311 import *; import pad
from build123d import offset,Kind
f=make_face(Wire(pad.outl())) if True else None; t=offset(f,.6,kind=Kind.ARC); t=WL()*(Pos(0,0,-11.6)*extrude(t,80)); hub=import_step(N+'steering_wheel_spokes.step').solids()[0]
o=[]
for s in import_step(ALL+'steering_wheel_rim.step').solids():
    q=s-t; q=max(q.solids(),key=lambda x:x.volume); q=q-hub; q=max(q.solids(),key=lambda x:x.volume); print(round(s.volume),'->',round(q.volume),val(q),flush=True); o.append(q)
c=Compound(children=o); export_step(c,'rimc.step'); os.system('python work/w/build/sharestep.py rimc.step new/steering_wheel_rim.step')
