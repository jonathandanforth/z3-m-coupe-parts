"""trial.py cam photo out box s gain panels name,name... : model with these new parts (from work/n45/fine) instead of the ones in d3"""
import sys;sys.path.insert(0,'work')
from vq import *
import rcam,trimesh
def trial(names,extra=()):
    rcam.D='project/w/d3/light/';T=[t for t in rcam.table()];o=[]
    print(len(T),T[0][2] if len(T[0])>2 else '')
    for m,c,n in T:
        o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),c,n) if n in names else (m,c,n))
    miss=set(names)-{t[2] for t in T}
    for n in miss:o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),'#bbbbbb',n))
    for n in extra:o.append((pv.wrap(trimesh.load('project/w/mst/stl/'+n+'.stl')).translate((0,0,10)),'#8899bb',n))
    return meshes(o)
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[4].split(',')));M=trial(a[8].split(','),['Hood_hinge,_strip_on_the_fender_wall,_right','Hood_hinge,_front_arm,_right','Hood_hinge,_rear_arm,_right','Hood_hinge_bolts,_body_side,_right','Hood_gas_strut,_lower_ball_socket,_right','Hood_gas_strut,_tube,_right']);M.save('work/Mtrial.vtp');L=panels(a[1],a[2],box,float(a[5]),float(a[6]),M=M)[:3];lay([L[i] for i in map(int,a[7].split(','))],a[3])
