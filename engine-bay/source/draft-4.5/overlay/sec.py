"""sections of scan (gray) and model parts (colors). args: out axis values.. | parts | ranges"""
import sys,numpy as np,trimesh
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,'project/w/s2')
z=np.load('project/w/s2/car3.npz');S=trimesh.Trimesh(z['v'],z['f'],process=False)
def go(out,ax,vals,parts,rng,D='project/w/d3/stl/',cols=3,over={}):
    M=[(n,trimesh.load(over.get(n,D+n+'.stl'))) for n in parts];r=(len(vals)+cols-1)//cols
    fig,A=plt.subplots(r,cols,figsize=(cols*7,r*4.6));A=np.atleast_1d(A).ravel()
    n=np.eye(3)[ax];o=[i for i in range(3) if i!=ax]
    for a,v in zip(A,vals):
        for i,(nm,m) in enumerate([('scan',S)]+M):
            s=trimesh.intersections.mesh_plane(m,n,n*v)
            if len(s):
                for q in s:a.plot(q[:,o[0]],q[:,o[1]],c='k' if i==0 else f'C{i-1}',lw=1.6 if i==0 else .9)
        a.set_xlim(*rng[0]);a.set_ylim(*rng[1]);a.set_aspect('equal');a.set_title('xyz'[ax]+f'={v}');a.grid(alpha=.3);a.minorticks_on();a.grid(which='minor',alpha=.12)
    plt.tight_layout();plt.savefig(out,dpi=70);plt.close()
