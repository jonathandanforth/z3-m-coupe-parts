"""clamps go with the cable they hold"""
import trimesh,numpy as np
S='project/w/d3_451/';N='project/w/s2/t46/n46/'
def cen(p,n,y):
    s=trimesh.load(p+n+'.stl').section(plane_origin=[0,y,0],plane_normal=[0,1,0]);c=[np.asarray(e)[:-1].mean(0) for e in s.discrete];return c
for k,c in(('hood-cable-clamp-1','fender-cable'),('hood-cable-clamp-2','fender-cable'),('harness-clip','fender-harness')):
    a=trimesh.load(S+'stl/'+k+'.stl');y=a.bounds.mean(0)[1];o=min(cen(S+'stl/',c,y),key=lambda q:np.linalg.norm(q-a.bounds.mean(0)));n=min(cen(N,c,y+1.5),key=lambda q:np.linalg.norm(q-a.bounds.mean(0)));t=n-o;print(k,'old',o.round(1),'to',a.bounds.mean(0).round(1),'move',t.round(1))
    for d,f in(('stl/',''),('light/','light/')):m=trimesh.load(S+d+k+'.stl');m.apply_translation(t);m.export(N+f+k+'.stl')
