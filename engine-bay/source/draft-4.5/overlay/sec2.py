"""sec2.py out axis,value x0,x1,y0,y1 name..: section of lo_ parts drawn as lines"""
import sys,trimesh,numpy as np
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
o,av,box=sys.argv[1:4];a,v=av.split(',');v=float(v);i='uqh'.index(a);J=[j for j in range(3) if j!=i];b=list(map(float,box.split(',')));f=plt.figure(figsize=(12,12*(b[3]-b[2])/(b[1]-b[0])));ax=f.add_axes([.04,.04,.95,.95]);cs=plt.cm.tab20.colors
for k,n in enumerate(sys.argv[4:]):
    import os;os.path.exists(f'work/lo_{n}.stl') or os.system(f'python3 work/tolo.py {n}');m=trimesh.load(f'work/lo_{n}.stl');nn=np.zeros(3);nn[i]=1;oo=np.zeros(3);oo[i]=v;s=trimesh.intersections.mesh_plane(m,nn,oo)
    if len(s)==0:continue
    from matplotlib.collections import LineCollection
    ax.add_collection(LineCollection(s[:,:,J],colors=[cs[k%20]],linewidths=1.2));ax.plot([],[],color=cs[k%20],label=n)
ax.set_xlim(b[0],b[1]);ax.set_ylim(b[2],b[3]);ax.set_aspect('equal');ax.grid(alpha=.3);ax.legend(fontsize=7,loc='upper right');f.savefig(o,dpi=85)
