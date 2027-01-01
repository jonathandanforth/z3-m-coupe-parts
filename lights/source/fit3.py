"small lamps: every pair of parts, and against the master car's neighbours"
from lib import *
import glob,itertools
from scipy.spatial import cKDTree
m={os.path.basename(f)[:-4]:trimesh.load(f) for f in glob.glob('work/w/out/*.stl')}
for pre in ('high_brake','plate_light','side_repeater','side_marker'):
    q={k:v for k,v in m.items() if k.startswith(pre)}; print(pre,len(q),'open:',[k for k,v in q.items() if not v.is_watertight],'inside out:',[k for k,v in q.items() if v.volume<0])
    K={k:M(v) for k,v in q.items()}
    for a,b in itertools.combinations(sorted(K),2):
        v=(K[a]^K[b]).volume()
        if v>1: print('  ',a[len(pre)+1:],'x',b[len(pre)+1:],round(v,1))
