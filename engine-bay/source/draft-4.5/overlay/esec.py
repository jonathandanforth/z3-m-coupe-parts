"""sections of scan and parts in the engine frame of the front cover (t forward, l left, u up)"""
import sys,numpy as np,trimesh
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,'project/w/s2')
F=np.array((0,-.99922,.0396));LE=np.array((.866,0,.5));UE=np.cross(LE,F);UE/=np.linalg.norm(UE);UE=UE if UE[2]>0 else -UE;LE=LE/np.linalg.norm(LE)
import os;SC=os.environ.get('SCAN','car3e.npz');z=np.load('project/w/s2/'+SC);S=trimesh.Trimesh(z['v'],z['f'],process=False)
def go(out,O,ax,vals,meshes,rng,cols=3,dpi=70,fs=(7,4.6)):
    R=np.array([F,LE,UE]);r=(len(vals)+cols-1)//cols;fig,A=plt.subplots(r,cols,figsize=(cols*fs[0],r*fs[1]));A=np.atleast_1d(A).ravel();o=[i for i in range(3) if i!=ax]
    for a,v in zip(A,vals):
        for i,(nm,m) in enumerate([('scan',S)]+meshes):
            s=trimesh.intersections.mesh_plane(m,R[ax],np.array(O)+R[ax]*v)
            for q in s:p=(q-O)@R.T;a.plot(p[:,o[0]],p[:,o[1]],c='k' if i==0 else f'C{i-1}',lw=1.6 if i==0 else .9)
        a.set_xlim(*rng[0]);a.set_ylim(*rng[1]);a.set_aspect('equal');a.set_title('tlu'[ax]+f'={v}');a.minorticks_on();a.grid(alpha=.35);a.grid(which='minor',alpha=.15)
    plt.tight_layout();plt.savefig(out,dpi=dpi);plt.close()
