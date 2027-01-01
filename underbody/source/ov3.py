import re
s=open('ov.py').read().replace("glob.glob('project/m/stl/*.stl')","glob.glob('project/m2/near/*.stl')").replace("skip=('Floor_stand','Tire','Wheel','Brake_disc')","skip=('Exhaust','Rear_muffler','Floor_pan','Heat_shield','Plastic_well','Rear_wheel_housing')").replace('v>1 and','v>.2 and')
exec(s)
