import sys;sys.path.insert(0,'work')
from vq import *
import trimesh,glob,rcam
def under(new=(),drop=('left-frame','right-frame','front-panel-lower'),body=('x_brace','front_crossmember','steering_rack.','exhaust_front','sway_bar_front','control_arm_front','bracket_bolts','gearbox.')):
    rcam.D='project/w/d3/light/';o=[]
    for m,c,n in rcam.table():
        if n.startswith(tuple(drop)):continue
        o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),c,n) if n in new else (m,c,n))
    for f in glob.glob('work/ub/*.stl'):
        if any(k in f for k in body):o.append((pv.wrap(trimesh.load(f)).translate((0,0,10)),'#555a60',f))
    return meshes(o)
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[2].split(',')));M=under(a[5].split(',') if len(a)>5 else ());L=panels('work/camun.npy','work/web/uf.png',box,float(a[3]),1.3,M=M)[:3];lay([L[i] for i in map(int,a[4].split(','))],a[1])
