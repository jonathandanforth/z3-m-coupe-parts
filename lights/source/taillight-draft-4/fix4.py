import json,trimesh,numpy as np,math
from lib import M,T
c='work/lights/taillight-draft-4/car/taillight_lens_red_left.stl'; m=trimesh.load(c)
for e in (.01,.015,.02,.03):
    q=T(M(m).simplify(e)); print(e,len(q.faces),q.is_watertight)
    if len(q.faces)<290000: break
q.export('work/w/imp4/taillight_lens_red.stl')
A=trimesh.util.concatenate([trimesh.load(f'work/lights/taillight-draft-4/car/taillight_{n}_left.stl') for n in('lens_red','lens_clear_turn','lens_clear_reverse')]); v=A.vertices
def y(x,z):
    d=np.hypot(v[:,0]-x,v[:,2]-z); return v[d<5,1].max()
f='work/w/art2/project/try_it.tab.txt'; t=json.load(open(f)); g=t['scenes'][1]['props']
for k,p in g.items():
    x,_,z=[float(a.split()[0]) for a in p['at']]; X,Z=x,z+572-0   # props sit in the page's axes
    Y=y(X,min(max(Z-28-572+0,0)+572,750)) if 0 else None; zc=z-28; yy=y(x,zc); s=math.degrees(math.atan((y(x+12,zc)-y(x-12,zc))/24)); print(k,p['at'],p['turn'],'->',round(yy-2650-4,1),round(s)); p['at'][1]=f'{yy-2654:.1f} mm'; p['turn']=[0,0,f'{s:.0f} deg']
json.dump(t,open(f,'w'),indent=1)
