"""model + master body parts (raised 10 mm) as one mesh; python3 gm.py cam photo out box s gain panels"""
import sys;sys.path.insert(0,'work')
from vq import *
import trimesh
BD=['Hood_hinge,_front_arm,_right','Hood_hinge,_pins_on_the_strip,_right','Hood_hinge,_rear_arm,_right','Hood_hinge,_strip_on_the_fender_wall,_right','Hood_hinge_bolts,_body_side,_right','Front_wheel_arch_liner,_right','Hood_gas_strut,_lower_ball_socket,_right','Hood_gas_strut,_tube,_right','Front_wheel_housing_side_shield,_right','Inner_side_panel_behind_the_wheel_housing,_right']
def withbody(names=BD):
    L=[(pv.wrap(trimesh.load('project/w/mst/stl/'+n+'.stl')).translate((0,0,10)),'#8899bb',n) for n in names];return pv.merge([allm(),meshes(L)],merge_points=False)
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[4].split(',')));L=panels(a[1],a[2],box,float(a[5]),float(a[6]),M=withbody())[:3];lay([L[i] for i in map(int,a[7].split(','))],a[3])
