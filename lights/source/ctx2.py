import pickle; from lib import *
R='m-coupe-master/for-lights-2026-12-29/'; x,z=np.meshgrid(np.linspace(382,730,60),np.linspace(584,768,40),indexing='ij'); Y=3007.8-.452*(x-520)+.035*(z-640)
s=grid((np.stack([x,Y,z],-1),np.stack([x,Y-.8,z],-1)))
for X,Z,w,h in ((444,661,37,33),(460,616,31,30),(499,632,25,46),(541,629,29,30),(621,625,42,34),(552,703,34,46)): s=s-m3.Manifold.cube([w,60,h]).translate([X-w/2,3008-.452*(X-520)-30,Z-h/2])
t=T(s); L=[('T','sheet',t.vertices,t.faces)]
for n in ('quarter','rear_bumper'): m=trimesh.load(R+n+'.stl'); L.append(('T',n,m.vertices,m.faces))
pickle.dump(L,open('work/w/ctx2.pkl','wb'))
