"""4.6.3: coolant temperature sensor and screw plug follow the head's flank, which stands 6 mm further out below the intake flange (photos 1913, 1917). Local axes"""
import sys;sys.path[:0]=['project/w/s3','work']
from lo import lo
for n,dq in(('coolant-sensor',6.5),('coolant-plug',6.)):
    for d in('stl','light'):t=lo(n,'project/w/d3/%s/'%d);t.vertices=t.vertices+[0,dq,0];t.export('work/p463/%s/%s.stl'%(d,n));print(n,d,t.is_watertight,t.bounds.round(1).tolist())
