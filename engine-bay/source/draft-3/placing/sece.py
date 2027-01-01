import sys;sys.path.insert(0,'../cad3')
import ef,numpy as np,trimesh,glob,os,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as P
o=ef.EP(0,0,0);F=(ef.EP(1,0,0)-o);L=ef.EP(0,1,0)-o;U=ef.EP(0,0,1)-o
us=list(map(float,sys.argv[2].split(',')));v0,v1,w0,w1=map(float,sys.argv[3].split(','));f,ax=P.subplots(1,len(us),figsize=(9*len(us),9),squeeze=False)
for a,u in zip(ax[0],us):
    i=0
    for g in sorted(glob.glob('/home/user/w/d3/stl/*.stl')):
        n=os.path.basename(g)[:-4]
        m=trimesh.load(g);q=(m.bounds-o)
        s=m.section(F,ef.EP(u,0,0))
        if s is None:continue
        d=False
        for p in s.discrete:
            x=(p-o)@np.array([L,U]).T
            if ((x[:,0]>v0)&(x[:,0]<v1)&(x[:,1]>w0)&(x[:,1]<w1)).any():a.plot(x[:,0],x[:,1],color=f'C{i%10}',ls=['-','--',':'][i//10%3],label=None if d else n);d=True
        i+=d
    a.set_xlim(v0,v1);a.set_ylim(w0,w1);a.set_aspect('equal');a.grid(alpha=.3);a.legend(fontsize=9);a.set_title(u)
P.tight_layout();P.savefig(sys.argv[1],dpi=65)
