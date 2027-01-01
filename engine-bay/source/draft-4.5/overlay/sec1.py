"""sec1.py out plane(axis,value) x0,x1,y0,y1 names.. : section in engine coordinates"""
import sys;sys.path.insert(0,'work')
import numpy as np,trimesh,matplotlib,os;matplotlib.use('Agg');import matplotlib.pyplot as plt
from ef2 import *
out=sys.argv[1];ax_,v=sys.argv[2].split(',');v=float(v);k='uqh'.index(ax_);lim=list(map(float,sys.argv[3].split(',')));o=[i for i in range(3) if i!=k]
fig=plt.figure(figsize=(17,17*(lim[3]-lim[2])/(lim[1]-lim[0])));cm=plt.get_cmap('tab20');n=0
for a in sys.argv[4:]:
    if a.startswith('/'):m=trimesh.load(a);nm=os.path.basename(a)
    elif a=='scan':d=np.load('project/w/s2/car3.npz');m=trimesh.Trimesh(loc(d['v']),d['f'],process=False);nm=a
    else:
        f='work/n45/'+a[1:]+'.stl' if a[0]=='+' else f'project/w/d3/stl/{a}.stl';m=trimesh.load(f);m.vertices=loc(m.vertices);nm=a
    nr=np.zeros(3);nr[k]=1;s=trimesh.intersections.mesh_plane(m,nr,nr*v);c='k' if nm=='scan' else cm(n%20);n+=1
    if len(s)==0:print('no cut',nm);continue
    s=s[:,:,o];plt.plot(np.c_[s[:,0,0],s[:,1,0],np.full(len(s),np.nan)].ravel(),np.c_[s[:,0,1],s[:,1,1],np.full(len(s),np.nan)].ravel(),color=c,lw=1.3,label=nm)
plt.xlim(lim[:2]);plt.ylim(lim[2:]);plt.gca().set_aspect('equal');plt.grid(alpha=.4);plt.legend(fontsize=8,loc='upper left');plt.tight_layout();plt.savefig(out,dpi=70)
