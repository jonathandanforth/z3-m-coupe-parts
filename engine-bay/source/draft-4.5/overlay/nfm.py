import sys;sys.path.insert(0,'work')
from tri2 import ray
import numpy as np
v=np.load('work/camnf.npy')
def onz(px,z):d=ray(v,px,1536,2048);t=(z-v[6])/d[2];return (v[4:7]+t*d).round(0).tolist()
q=lambda X,Y:(X/.9,1000+Y/.9)
for n,p in dict(box_tl=(192,752),box_tr=(268,757),box_br=(262,885),box_bl=(172,875),box_in_tr=(262,765),box_in_br=(252,872),rail_in_top=(190,740),rail_in_low=(160,880),rail_out=(35,740),rail_ed2=(100,870),rail_in_up=(250,520),rail_in_up2=(215,640)).items():print(n,onz(q(*p),450),onz(q(*p),430))
