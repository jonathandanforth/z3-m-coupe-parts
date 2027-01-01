import trimesh,sys,os
for n in sys.argv[1:]:
    f=f'work/n45/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl'
    b=trimesh.load(f).bounds.round(0).astype(int);print('%-26s'%n,'n45' if 'n45' in f else 'd3 ','X %5d %5d  Y %5d %5d  Z %5d %5d  c %s'%(b[0][0],b[1][0],b[0][1],b[1][1],b[0][2],b[1][2],((b[0]+b[1])//2)))
