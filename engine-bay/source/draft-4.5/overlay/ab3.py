import trimesh,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
D='project/w/d3/stl/';F,A=plt.subplots(2,4,figsize=(30,17));A=A.ravel()
for a,y in zip(A,(-90,-120,-150,-190,-230,-255,-290,-325)):
    for n,c in(('stock-airbox-back-half','k'),('stock-airbox-front-half','C1'),('stock-airbox-filter-cover','r'),('stock-airbox-outlet-trumpet','b'),('stock-airbox-resonator','g'),('front-apron','C8'),('stock-airbox-panel-filter','C4'),('radiator','C5'),('alternator','C6')):
        m=trimesh.load(D+n+'.stl')
        for s in trimesh.intersections.mesh_plane(m,(0,1,0),(0,y,0)):a.plot(s[:,0],s[:,2],c=c,lw=1.2)
    a.set_xlim(210,520);a.set_ylim(480,780);a.set_aspect('equal');a.minorticks_on();a.grid(alpha=.4);a.grid(which='minor',alpha=.15);a.set_title(f'y={y}')
plt.tight_layout();plt.savefig('work/web/ab3.png',dpi=55)
