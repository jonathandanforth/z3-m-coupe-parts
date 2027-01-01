from surf import TL; import numpy as np
for x in (600,620,640,655,670,685,700,710):
    z=np.arange(640,761,10); print(x,np.round(TL.y(np.full(len(z),float(x)),z)).astype(int))
