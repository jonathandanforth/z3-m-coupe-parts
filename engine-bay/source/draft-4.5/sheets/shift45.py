"""small parts moved out of the way of the redrawn ones (STL and STEP)"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
from cut45 import *
from move45x import put
def ov(n,d,L):
    a=man(D+n+'.stl').translate(tuple(d));b=np.array(a.bounding_box()).reshape(2,3);v=0
    for q in L:
        g=T.setdefault(q,man(src(q)));w=np.array(g.bounding_box()).reshape(2,3)
        if (b[0]>w[1]).any() or (w[0]>b[1]).any():continue
        v+=(a^g).volume()/1e3
    return v
T={}
if __name__=='__main__':
    for n,L,c in (('oil-label',['timing-cover','valve-cover'],[(0,0,z) for z in np.arange(0,16,.5)]),('intake-manifold-cap',['intake-manifold','engine-block','cylinder-head','intake-lower-cover'],[(0,0,-z) for z in range(0,130,5)]+[(0,20,-z) for z in range(0,130,5)]),('intake-wire-clip',['intake-manifold','cylinder-head','engine-loom'],[(0,0,-z) for z in range(0,130,5)]),
      ('engine-fan',['lower-radiator-hose'],[(0,0,0)])):
        try:r=[(round(ov(n,d,[q for q in L if os.path.exists(src(q))]),2),d) for d in c]
        except Exception as e:print(n,e);continue
        print(n,np.array(man(D+n+'.stl').bounding_box()).round(0).tolist(),[(v,d[2]) for v,d in r][:27])
    a=man(D+'engine-fan.stl')^man(src('lower-radiator-hose'));print('fan and hose meet',np.array(a.bounding_box()).round(0))
