import sys,trimesh,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,os
U='underbody/stl/';D='project/w/d3/stl/'
def ld(n):
    if n.startswith('U:'):return trimesh.load(U+n[2:]+'.stl')
    f=next(x for x in('work/n51/'+n+'.stl',D+n+'.stl') if os.path.exists(x));m=trimesh.load(f);m.apply_translation((0,0,-10));return m
def fig(out,cuts,names,dpi=70):
    P=[ld(n) for n in names];fg,ax=plt.subplots(1,len(cuts),figsize=(8*len(cuts),8));cl=['k','b','r','g','orange','m','c','brown']
    for a,(k,v,x0,x1,y0,y1) in zip(np.atleast_1d(ax),cuts):
        n=np.eye(3)[k];I=[i for i in range(3) if i!=k]
        for p,c,nm in zip(P,cl,names):
            for q in trimesh.intersections.mesh_plane(p,n,n*v)[:,:,I]:a.plot(q[:,0],q[:,1],c,lw=1)
            a.plot([],[],c,label=nm)
        a.set_xlim(x0,x1);a.set_ylim(y0,y1);a.set_aspect('equal');a.grid(alpha=.3);a.set_title('XYZ'[k]+' '+str(v))
    np.atleast_1d(ax)[0].legend(fontsize=7);plt.tight_layout();plt.savefig(out,dpi=dpi)
