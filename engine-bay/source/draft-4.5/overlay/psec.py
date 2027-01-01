import trimesh,numpy as np
m=trimesh.load('work/n45/oil-pan.stl')
for y in(-200,-160,-60,40):
    s=m.section(plane_origin=(0,y,0),plane_normal=(0,1,0));v=np.vstack([d for d in s.discrete]);o=[]
    for x in range(-80,150,12):
        w=v[abs(v[:,0]-x)<4]
        if len(w):o.append((x,round(w[:,2].min())))
    print(y,s.bounds.round(0)[:,[0,2]].tolist(),o)
