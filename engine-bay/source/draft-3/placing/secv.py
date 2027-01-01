"""secv.py out.png axis value a0,a1,b0,b1 names..: outline section of parts"""
import sys,trimesh,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as P
o,ax,val=sys.argv[1],'xyz'.index(sys.argv[2]),float(sys.argv[3]);l=list(map(float,sys.argv[4].split(',')));I=[i for i in range(3) if i!=ax];f=P.figure(figsize=(11,9));N=np.eye(3)[ax]
for k,n in enumerate(sys.argv[5:]):
    s=trimesh.load('/home/user/w/d3/stl/'+n+'.stl').section(N,N*val)
    if s is None:continue
    for j,p in enumerate(s.discrete):P.plot(p[:,I[0]],p[:,I[1]],color=f'C{k%10}',ls='-' if k<10 else '--',lw=1.3,label=n if j==0 else None)
P.axis('equal');P.xlim(l[:2]);P.ylim(l[2:]);P.grid(alpha=.3);P.legend(fontsize=8);P.tight_layout();P.savefig(o,dpi=80)
