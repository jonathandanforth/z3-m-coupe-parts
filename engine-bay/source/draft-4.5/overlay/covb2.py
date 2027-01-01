from covb import *
print('--- C')
import trimesh
m=trimesh.load('work/n45/timing-cover-bolts.stl');c=[q.bounds for q in m.split(only_watertight=False)];print([b.round(1).tolist() for b in c][:4])
f=trimesh.load('project/w/d3/stl/oil-filter-cap.stl');print('of',f.bounds.round(1).tolist())
g=trimesh.load('project/w/d3/stl/oil-filler-cap.stl')
def top(m,p=.5):
    v=np.asarray(m.vertices);k=v[v[:,2]>v[:,2].max()-p];return (k.min(0)+k.max(0))/2
P=[('of bolt',top(f),bb(1443,1078)),('bolt up',None,bb(860,1003))]
for q in m.split(only_watertight=False):
    if len(q.faces)>50:print('bolt c',q.centroid.round(1),'B',prB(q.centroid).round(1),'R',pr(q.centroid).round(1))
a=prB(top(f));print('ofbolt',top(f).round(1),'res B',(bb(1443,1078)-a).round(1),'R model',pr(top(f)).round(1));print('photo B bolt up',bb(860,1003),'low',bb(340,1335))
