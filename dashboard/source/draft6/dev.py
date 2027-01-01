import re
src=open('build_src.py').read(); i=src.index('from relief import *'); j=src.index('SK=3.; dF')
exec(src[:i]); exec(src[i:j]); np.set_printoptions(suppress=True,precision=1,linewidth=160)
for g,P in((d,vD),(p,vP)):
    pl=Plane(P,(0,1,0)); w=rnd(Polygon(pl.to(P)),5); print(w.bounds,'u',pl.u,'v',pl.v,'n',pl.n)
    for off in(0,3,6,10,14):
        c=np.array(w.buffer(off).exterior.coords); X=pl.o+c@np.array([pl.u,pl.v]); n=pl.n; # surface height along n by iterating
        z=np.zeros(len(c))
        for _ in range(30): q=X+z[:,None]*n; a,b,h=g.to(q); z-= (h-g.f.ev(a,b))*.6
        k=np.linspace(0,len(c)-1,14).astype(int); print(off,np.c_[c[k],z[k]].round(1).tolist())
