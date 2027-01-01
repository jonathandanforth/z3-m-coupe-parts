# assembled clearance to the steel bracket's screw head and tab (measured from photos)
from way2_h import *
import numpy as np
for p in('trim','plain_solid'):
    t=M(f'out/{p}.stl')
    for s in(1,-1):
        f=lambda m: m.rotate((0,0,-s*2.7)).translate((s*71,46.5,0))
        for gr in(0,1,2,3):
            head=mf.Manifold.cylinder(60,3.6+gr,3.6+gr,40).translate((s*10.9,-4.4,-22-60))   # screwdriver path straight down
            sheet=mf.Manifold.cube((8,44,30)).translate((12.9-gr if s>0 else -12.9-8+gr,-14,-47))
            print(p,s,'grow',gr,'driver path',round((t^f(head)).volume(),1),'bracket',round((t^f(sheet)).volume(),1))
