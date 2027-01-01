import trimesh,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f,ax=plt.subplots(1,2,figsize=(15,7))
for a,(x,y0,y1,z0,z1) in zip(ax,((-564.5,2172,2215,825,875),(-578.5,2212,2258,815,870))):
    for n,c in(('end_right','k'),('clips','r'),('bracket_right','b'),('nuts','g')):
        m=trimesh.load(f'out/cargo_cover_case_{n}.stl');s=trimesh.intersections.mesh_plane(m,[1,0,0],[x,0,0])
        for d in s: a.plot(d[:,1],d[:,2],c,lw=1.3)
    a.set_xlim(y0,y1);a.set_ylim(z0,z1);a.set_aspect('equal');a.set_title(str(x))
plt.savefig('work/sec.png',dpi=70)
