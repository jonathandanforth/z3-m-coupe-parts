"""Places shared by the console shell, its leather sides, brackets and screws (car axes), draft 13.1."""
import numpy as np
DX=-1.3        # the trim, gauge panel and everything on them sit 1.3 mm further to the passenger side than in draft 13 (scan made in the car, seen from above)
SCF={1:[(903.5,513.1),(1009.3,593.4)],-1:[(937.1,517.2),(1033.1,594.6)]}; SCR={1:(1911.3,425.3),-1:(1912.6,423.3)}
# recesses for the three screws of each leather side: y, z, half length, half height, depth of the floor from the outer skin. Middle and rear ones measured on bench-IMG_1013, 1015 and 1016 with cameras solved on the gauges and the trim
CUPS={1:[(1194.4,491.6,11,12,12.2),(1385.,460.3,11,11.5,9.6),(1105,641,11,14,12.2)],-1:[(1194.0,491.6,11,12,12.2),(1381.,459.8,11,11.5,9.6),(1116,641,11,14,12.2)]}
ysh=lambda s,y:y+(0 if s>0 else float(np.interp(y,[1105,1135,1180,1210],[11,6,3,0])))        # the passenger side's front end starts further back
