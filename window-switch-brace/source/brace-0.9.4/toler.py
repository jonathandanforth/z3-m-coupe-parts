# Does the switch still go in if it is bigger or smaller, or the brace sits off its place?
import numpy as np,trimesh,manifold3d as m3,itertools
X='project/work2/31bc1967/x/'
def mf(m): m=m.copy();m.merge_vertices();return m3.Manifold(m3.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def box(a,b): return m3.Manifold.cube([b[i]-a[i] for i in range(3)]).translate(list(a))
def switch(L=34.8,W=18.84,lip=36.9,h=10.92,H=24.63,rib=.5):
    s=box((-W/2,-L/2,-H),(W/2,L/2,-h+.05))+box((-5.3,-lip/2,-h),(5.3,lip/2,-h+1.19))+box((-9.25,-18,-6),(9.25,18,0))+box((-8.5,-16.2,-h),(8.5,16.2,-5.9))
    for sx in(-1,1):
        for y in(-15.7,14.7): x0,x1=sorted((sx*(W/2-.2),sx*(W/2+rib)));s+=box((x0,y,-h-3),(x1,y+1,-h))
    s+=box((.35,-8.2,-H-5.7),(8.45,8.2,-H+.1));return s
br={n:mf(trimesh.load(X+f'v_{n}.stl')) for n in('brace','brace_torn','brace_both')}
trim=mf(trimesh.load(X+'trim.stl'));A=np.linalg.inv(np.block([[trimesh.transformations.euler_matrix(0,0,np.radians(-2.7))[:3,:3],np.array([[71],[46.5],[0]])],[np.zeros((1,3)),np.ones((1,1))]]));T=trim.transform(A[:3])
def seat(S,B,dx,dy):
    """lowest the switch gets, pushed straight down, sliding up to 0.4 mm in the hole; z of its cap edge, 0 = flush"""
    best=9
    for x in(-.4,0,.4):
        for y in(-.4,0,.4):
            lo,hi=-2.5,3.
            f=lambda z:(S.translate([x-dx,y-dy,z])^B).volume()>.02
            if f(hi): continue
            while hi-lo>.02:
                m=(lo+hi)/2
                if any(f(q) for q in np.linspace(m,3,8)): lo=m
                else: hi=m
            best=min(best,hi)
    return best
if __name__=='__main__':
    print('level the switch comes to rest on the brace alone (0 = drawn height, minus = brace lower, so the switch goes home)')
    for n in br:
        r=[]
        for d in(-.5,0,.5):
            for k in('L','W','h','H'): pass
        base=seat(switch(),br[n],0,0);print(n,'as measured %.2f'%base,end=' | ')
        for name,kw in(('all +0.5',dict(L=35.3,W=19.34,lip=37.4,h=11.42,H=25.13)),('all -0.5',dict(L=34.3,W=18.34,lip=36.4,h=10.42,H=24.13)),('lip 0.5 lower',dict(h=11.42)),('base 0.5 deeper',dict(H=25.13))): print(name,'%.2f'%seat(switch(**kw),br[n],0,0),end=' | ')
        print()
        for dx,dy in((.7,0),(-.3,0),(0,.5),(0,-.5),(.7,.5),(-.3,-.5)): print('   brace off by',(dx,dy),'%.2f'%seat(switch(),br[n],dx,dy),end='')
        print()
