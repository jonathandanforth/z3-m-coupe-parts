import sys,glob,os,numpy as np,trimesh;sys.path[:0]=['project/w/cad3/sheets','work']
from sdfkit import man
P={n:trimesh.load(f'work/n45/{n}.stl') for n in('oil-pan','engine-mount-arm-left','exhaust-manifold-front','exhaust-manifold-rear','oil-pan-bolts','engine-block')};O_={n:trimesh.load(f'project/w/d3_44/stl/{n}.stl') for n in('oil-pan','engine-mount-arm-left')}
K={n:man(m) for n,m in P.items()};KO={n:man(m) for n,m in O_.items()}
b=P['oil-pan'].bounds;lo=np.array((-300,-160,100));hi=np.array((300,560,700))
for f in sorted(glob.glob('project/w/mst/stl/*.stl')):
    n=os.path.basename(f)[:-4]
    if not any(k in n.lower() for k in('steer','cross','brace','buffer','undertray','sway','gearbox','transm','rack','control_arm','exhaust','bell','splash')):continue
    m=trimesh.load(f);m.vertices=m.vertices+np.array((0,0,10.))
    if (m.bounds[0]>hi).any() or (m.bounds[1]<lo).any():continue
    try:g=man(m)
    except Exception as e:print(n,'bad');continue
    r=[]
    for k in K:
        v=(g^K[k]).volume()/1e3
        if v>.05:
            q=(g^K[k]);bb=q.bounding_box();r.append(f"{k} {v:.2f}"+(f" (was {(g^KO[k]).volume()/1e3:.2f})" if k in KO else '')+' @'+str([round(x) for x in bb]))
    if r:print(n,'|',' ; '.join(r))
