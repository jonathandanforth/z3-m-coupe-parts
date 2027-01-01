import sys;sys.path.insert(0,'work')
from vq import *
import trimesh,glob,rcam
EXTRA={'steering-pressure-pipe':'#c9cbbd','steering-pressure-bolt':'#c9a94a','block-front-boss':'#3a3b3d','tensioner-struts':'#9a9da1'}
def under(new=(),drop=('left-frame','right-frame','front-panel-lower'),body=('x_brace','front_crossmember','exhaust_front','control_arm_front','bracket_bolts','gearbox.','ball_joint','xx')):
    rcam.D='project/w/d3/light/';o=[]
    for m,c,n in rcam.table():
        if n.startswith(tuple(drop)):continue
        o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),c,n) if n in new else (m,c,n))
    for f in glob.glob('work/ub/*.stl'):
        if any(k in f for k in body):o.append((pv.wrap(trimesh.load(f)).translate((0,0,10)),'#555a60',f))
    have={n for _,_,n in o}
    for n in new:
        if n not in have:o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),EXTRA.get(n,'#b4b7bb'),n))
    return meshes(o)
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[2].split(',')));M=under(a[5].split(',') if len(a)>5 else ());L=panels('work/camdr.npy','work/web/dr.png',box,float(a[3]),1.3,M=M)[:3];lay([L[i] for i in map(int,a[4].split(','))],a[1])
