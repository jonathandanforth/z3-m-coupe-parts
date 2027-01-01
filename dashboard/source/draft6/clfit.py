import space,json,trimesh,numpy as np
from space import mf
D=space.load(); J=json.load(open('cb/parts.json')); D={k:v for k,v in D.items() if k.split('/')[1].split('.')[0] not in set(J)|{'cluster_plug_sockets'}}
N={}
for n,m in J.items():
    for i in range(m['n']):
        t=trimesh.load(f'cb/{n}.{i}.stl'); t.merge_vertices(digits_vertex=4); x=mf(t); N[f'{n}.{i}']=x
        if not(x.volume()>0 and t.is_watertight): print('BAD',n,i,x.volume(),t.is_watertight)
K=list(N)
for a in K:
    for r in space.clash(N[a],D,lim=1): print(a,'x',r)
for i,a in enumerate(K):
    for b in K[i+1:]:
        q=N[a]^N[b]; v=q.volume()
        if v>.3: print(a,'x',b,round(v,1),[round(q) for q in q.bounding_box()])
