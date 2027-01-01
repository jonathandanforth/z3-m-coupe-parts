import sys,os;sys.path[:0]=['project/w/s6']
from clash466 import g,bb
import manifold3d as M
U='underbody/stl/';N='work/n466/stl/'
S=[f for f in sorted(os.listdir(U)) if f.endswith('.stl') and not any(k in f for k in('rear','tail','muffler','wheel','tire','tank','floor','tunnel'))]
for n in('engine-mount','engine-mount-arm-left','engine-mount-arm-right','engine-mount-nuts','engine-mount-heat-shield','zz-nuts-right-check','zz-mount-right-check'):
    a=g(N+n+'.stl').translate([0,0,-10]);lo,hi=bb(N+n+'.stl');lo=lo-[0,0,10];hi=hi-[0,0,10];o=[]
    for f in S:
        l,h=bb(U+f)
        for mir in(0,1):
            if mir: l,h=[-h[0],l[1],l[2]],[-l[0],h[1],h[2]]
            if (l<hi+1).all() and (h>lo-1).all():
                k=g(U+f);k=k.mirror([1,0,0]) if mir else k;x=a^k
                if x.volume()>3:b=x.bounding_box();o.append((round(x.volume()),f[:-4]+(' (mirrored)' if mir else ''),[round((b[i]+b[i+3])/2) for i in range(3)],[round(b[i+3]-b[i]) for i in range(3)]))
    print(n,sorted(o,reverse=True))
