#!/usr/bin/env python3
"""compare.py PREFIX [SKIP]  differences between PREFIX_bare, _plain and _wiper, averaged after SKIP iterations.
The +- is the standard error of a wandering average, from means of blocks of 100 iterations."""
import sys,numpy as np
from windtunnel import series,RHO,V,AREA
pre=sys.argv[1]; skip=int(sys.argv[2]) if len(sys.argv)>2 else 400
N=.5*RHO*V*V*AREA; names=['drag','lift','front lift','rear lift']; R={}
for b in('bare','plain','wiper'):
    it,C=series(f'{pre}_{b}'); C=C[it>skip]; n=max(2,len(C)//100); B=np.array([x.mean(0) for x in np.array_split(C,n)])
    R[b]=(C.mean(0),B.std(0,ddof=1)/n**.5); print(f'{pre}_{b:6s} {len(C)} its, blocks of rear lift',B[:,3].round(3)); print('   ',' | '.join(f'{k} {m:+.3f} +-{e:.3f}' for k,m,e in zip(names,*R[b])))
for a,b in(('plain','bare'),('wiper','bare'),('wiper','plain')):
    d=R[a][0]-R[b][0]; e=np.hypot(R[a][1],R[b][1]); print(f'{a} minus {b}:',' | '.join(f'{k} {x:+.3f} +-{s:.3f} ({x*N/4.448:+.1f} lbf)' for k,x,s in zip(names,d,e)))
