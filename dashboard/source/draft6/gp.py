import trimesh,numpy as np,json
M=np.array(json.load(open('seat.json')));M4=np.eye(4)
print(M.shape); M4[:M.shape[0]]=M if M.shape[1]==4 else 0
cv=trimesh.load('out/center_vent.0.stl'); cv.apply_transform(M4); print('vent',cv.bounds.round(1))
for n in('gauge_panel','radio','heater_dials','console_body','knee_panel','glove_box','steering_column_tube'):
    m=trimesh.load(f'interior/stl/{n}.stl'); print(n,m.bounds.round(1).tolist())
g=trimesh.load('interior/stl/gauge_panel.stl')
for nm,m in(('panel',g),('vent',cv)):
    p=m.section([1,0,0],[95 if nm=='panel' else 3,0,0]).vertices; print(nm,p[np.argsort(-p[:,2])][::max(1,len(p)//14)].round(1)[:,1:].tolist())
# scan panel: profile along the middle column of the panel's side rails, scan x about 0.095 from centre
s=list(trimesh.load('scan/stack.glb').geometry.values())[0]; V=s.vertices
c=(V[:,0]>-.01)&(V[:,0]<.01)
for y in np.arange(.2,.435,.01):
    for q in(-.105,-.03,.06):
        k=(abs(V[:,1]-y)<.004)&(abs(V[:,0]-q)<.006); print(round(y*1000),q,(V[k,2].mean()*1000).round(1) if k.any() else '-',end=' | ')
    print()
