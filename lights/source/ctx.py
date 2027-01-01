# neighbours of the lamps, gathered once for fit checks
import trimesh,glob,os,numpy as np
O={}
for f in glob.glob('m-coupe-master/body-update-2026-12-27/*.stl'): O['body:'+os.path.basename(f)[:-4]]=(f,0)
for f in glob.glob('engine-bay/stl/*.stl'): O['bay:'+os.path.basename(f)[:-4]]=(f,-10)
for f in glob.glob('m-coupe-master/gaps-2026-12-28/stl/*.stl'): O['gap:'+os.path.basename(f)[:-4]]=(f,0)
for f in glob.glob('underbody/**/*.stl',recursive=True)+glob.glob('trim-parts/car/**/*.stl',recursive=True):
    if 'old' not in f and 'supersed' not in f: O[('under:' if 'underbody' in f else 'trim:')+os.path.basename(f)[:-4]]=(f,0)
from concurrent.futures import ThreadPoolExecutor
def one(kv):
    k,(f,dz)=kv
    try: m=trimesh.load(f,process=True)
    except Exception as e: return
    m.apply_translation([0,0,dz]); r=[]
    for tag,lo,hi in (('H',(270,-700,450),(740,-330,700)),('T',(360,2850,540),(740,3160,790))):
        b=m.bounds
        if (b[1]>lo).all() and (b[0]<hi).all():
            c=m.triangles; q=((c.max(1)>lo)&(c.min(1)<hi)).all(1)
            if q.any(): r.append((tag,k,m))
    return r
import pickle
R=[x for y in ThreadPoolExecutor(4).map(one,O.items()) if y for x in y]
pickle.dump([(t,k,np.asarray(m.vertices),np.asarray(m.faces)) for t,k,m in R],open('ctx.pkl','wb'))
for t in 'HT': print(t,[k for a,k,_ in R if a==t])
