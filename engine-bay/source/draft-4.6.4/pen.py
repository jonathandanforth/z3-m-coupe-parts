import sys,re;from apron464 import *
import trimesh
from scipy.interpolate import RegularGridInterpolator as RG
D='project/w/d3/stl/';G={}
for s in 'LR':
    q=np.load(f'T_{s}.npz');o=np.load(f'old_{s}.npz');k=sm((q['ys'][:,None]-0)/1);G[s]=(RG((q['ys'],q['xs']),q['T'],bounds_error=False),RG((q['ys'],q['xs']),q['U'],bounds_error=False),RG((o['ys'],o['xs']),o['T'],bounds_error=False))
txt=open('work/clash464.txt').read()
for s,key in(('R','front-apron-right'),('L','front-apron')):
    b=txt.split(key+' [')[1].split(']\n]')[0]
    for v,n in re.findall(r"(\d+), '([^']+)'",b):
        m=trimesh.load((D if os.path.exists(D+n+'.stl') else 'work/n464/stl/')+n+'.stl');p,_=trimesh.sample.sample_surface(m,20000,seed=1);q=p*[1 if s=='L' else -1,1,1];T=G[s][0](q[:,1::-1]);U=G[s][1](q[:,1::-1]);O=G[s][2](q[:,1::-1]);f=np.isfinite(T)
        ins=f&(q[:,2]<T)&(q[:,2]>U);be=f&(q[:,2]<=U)
        d=(T-q[:,2])[ins]
        print(f'{key[-5:]:6s}{n:26s} vol {m.volume:7.0f} in {v:>5s} inside {ins.mean():.2f} below {be.mean():.2f} above {(f&(q[:,2]>=T)).mean():.2f} depth med {np.median(d) if len(d) else 0:.1f} max {d.max() if len(d) else 0:.1f} new-old {np.median((T-O)[ins]) if ins.any() else 0:.1f}')
