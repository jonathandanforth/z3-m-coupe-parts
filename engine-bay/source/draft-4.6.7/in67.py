import numpy as np,trimesh,os,sys;from firewall467 import man,M
from concurrent.futures import ThreadPoolExecutor as T
S='interior/draft13/stl/';S2='interior/stl/'
n=[a[:-4] for a in os.listdir(S)];n+=[a[:-4] for a in os.listdir(S2) if a[:-4] not in n]
W=man(trimesh.load('work/raw_FW.stl'));O=man(trimesh.load('project/w/d3/light/firewall.stl'))
def f(a):
    p=(S if os.path.exists(S+a+'.stl') else S2)+a+'.stl'
    if os.path.getsize(p)>12e6:return a,'big'
    m=trimesh.load(p);b=m.bounds
    if b[0,1]>640:return None
    wheel=any(w in a for w in('steering','column','stalk','spindle'))
    m.apply_translation((-10.8 if wheel else 0,0,35));
    try:k=man(m);v=(k^W);return a,b.round().tolist(),'new',round(v.volume()),'old',round((k^O).volume()),np.round(v.bounding_box()).tolist() if v.volume()>1 else ''
    except Exception as e:return a,str(e)
with T(8) as t:
    for r in t.map(f,n):
        if r:print(*r)
