import sys; sys.path.insert(0,'work/w/b1311')
from leather import *
from build123d import *
import time
from surfmesh import fmesh
G=surface(288,56); np.save('leather.npy',G); s=pface(G); v=s.is_valid; print('solid',v if isinstance(v,bool) else v(),round(s.volume))
t=time.time(); m=fmesh(s,.1,.3); print(m.is_watertight,len(m.faces),round(m.volume),round(time.time()-t,1)); m.export('leather.stl'); export_step(s,'leather.step')
import os; print(os.path.getsize('leather.step')//1000,'kB')
