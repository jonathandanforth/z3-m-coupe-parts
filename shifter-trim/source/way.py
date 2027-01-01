import numpy as np
from con3 import M
C=M('out/console_frame.stl')
for n in('trim','plain'):
    t=M(f'out/{n}.stl').translate((0,0,7)); print(n); ok=True
    for a in np.arange(0,24.1,2):
        best=None
        for dy in np.arange(-1,16.1,1):
            for dz in(-7,-6.5,-6,-5,-4,-2,0,3):
                x=(t.rotate((a,0,0)).translate((0,dy,dz))^C).volume()
                if best is None or x<best[0]-.05: best=(round(x,1),dy,dz)
        print(a,best)
    for lift in(5,10,20,40): print('then up',lift,round((t.rotate((24,0,0)).translate((0,best[1],best[2]+lift))^C).volume(),1))
