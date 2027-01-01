from lib import *
import glob
N='m-coupe-master/for-other-threads-2026-12-30/'
P={os.path.basename(f)[10:-4]:trimesh.load(f) for f in sorted(glob.glob('out/headlight_*.stl')) if not f.endswith('_right.stl')}
for c in ('hood','front_bumper','side_panel','gill','kidney'):
    t=trimesh.load(N+c+'.stl'); t=t.slice_plane([200,0,0],[1,0,0]) if 0 else t
    k=M(t); print(c,k.status(),round(k.volume()/1e3))
    box=m3.Manifold.cube([560,700,400]).translate([240,-760,400]); k=k^box
    for n,m in P.items():
        q=M(m)^k; v=q.volume()
        if v>1: print('  ',n,round(v),[round(x) for x in q.bounding_box()])
