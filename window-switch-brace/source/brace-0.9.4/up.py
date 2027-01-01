# straight up from below, console out: free of trim and of everything screwed to it, whole way? and with the brace off by +/-0.5
import trimesh,numpy as np,sys
sys.path.insert(0,'gen')
from way import mf,m3
from env import E
M=trimesh.transformations.euler_matrix(0,0,np.radians(-2.7));M[:3,3]=[71,46.5,0];I=np.linalg.inv(M)[:3]
T=mf(trimesh.load('x/trim.stl')).transform(I);Tf=T-m3.Manifold.cube([19.5,5.6,12]).translate([-9.6,16.7,-14.8])
for v in('v_brace','v_brace_torn','v_brace_front','v_brace_both'):
    b=mf(trimesh.load(f'x/{v}.stl'));R={**E};obs={'trim':Tf if v[8:] in('front','both') else T,**{k:mf(m) for k,m in E.items()}}
    r=[]
    for dx,dy in((0,0),(.5,0),(-.5,0),(0,.5),(0,-.5)):
        r.append({k:round(min(b.translate([dx,dy,-z]).min_gap(o,4) for z in np.linspace(0,45,24)),2) for k,o in obs.items()})
    print(v,r[0],'| off 0.5, worst:',{k:min(q[k] for q in r[1:]) for k in obs})
