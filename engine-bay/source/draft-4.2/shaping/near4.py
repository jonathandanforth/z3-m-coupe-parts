"""grid search of a shift for one part: overlap with sheets + neighbours"""
import sys,numpy as np,itertools
from ov import A
n=sys.argv[1];m,b=A[n];N=[(k,q) for k,(q,c) in A.items() if k!=n and (b[0]-15<c[1]).all() and (c[0]-15<b[1]).all() and not k.startswith('growl')];o=[]
f=lambda d:sum((m.translate(tuple(map(float,d)))^q).volume() for k,q in N)/1e3
print(n,'now',round(f((0,0,0)),2))
for d in itertools.product((-12,-6,0,6,12),(-12,-6,0,6,12),(0,5,10,15)):o.append((f(d)+.03*np.linalg.norm(d),d,round(f(d),2)))
print(sorted(o)[:4])
