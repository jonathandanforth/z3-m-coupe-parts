import sys; sys.path[1:1]=['work/w/build']
from build123d import *; from surfmesh import fmesh; from unpinch import unpinch; import trimesh, numpy as np, collections
import shutil; shutil.copy("work/w/b137/raw/main_joined.step","work/w/c13/new/door_panel_main.step")
b=import_step('work/w/c13/new/door_panel_main.step')
for t,a,d in((.06,.25,3),(.07,.25,3),(.08,.2,3)):
    f=fmesh(b,t,a,d); g=unpinch(f); V,T=np.array(g.vertices),np.array(g.faces); e=collections.Counter(map(tuple,np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),axis=1)))
    nb={p[1]:p[0] for p in map(tuple,np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]])) if e[tuple(sorted(p))]==1}; add=[]          # open edges, turned round
    while nb:
        s,x=nb.popitem(); l=[s,x]
        while l[-1] in nb: l.append(nb.pop(l[-1]))
        l=l[:-1] if l[-1]==l[0] else l; print('gap of',len(l),'corners, widest side',max(np.linalg.norm(V[l[i]]-V[l[i-1]]) for i in range(len(l))).round(2),'area',round(float(np.linalg.norm(np.cross(V[l[1]]-V[l[0]],V[l[2]]-V[l[0]]))/2),4)); add+=[(l[0],l[i],l[i+1]) for i in range(1,len(l)-1)]
    g=trimesh.Trimesh(V,np.vstack([T,np.array(add)]) if add else T,process=False); print(t,g.is_watertight,g.is_winding_consistent,len(g.faces),round(g.volume/1e3,1),flush=True)
    if g.is_watertight: break
g.export('work/w/c13/new/door_panel_main.stl'); q=trimesh.load('work/w/c13/new/door_panel_main.stl'); print('reloaded',q.is_watertight)
