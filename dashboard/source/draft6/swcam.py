import sys; sys.argv=['x']
from ov6 import *
from scipy.optimize import least_squares
def comps(f,off=0):
    m=trimesh.load(f); m.merge_vertices(digits_vertex=4); return [((c.bounds[0]+c.bounds[1])/2+off,c.extents) for c in m.split(only_watertight=False)]
G=comps(I+'gauge_rings.stl',OFF); G=sorted([c for c,e in G if e[0]>45],key=lambda c:(-round(c[2]/40),-c[0])); print(len(G),np.round(G,1).tolist())
D_=sorted([c for c,e in comps('n6/cluster_rings.stl')],key=lambda c:-c[0]); print(np.round(D_,1).tolist())
K=trimesh.load('n6/light_switch_rim.stl').bounds.mean(0); vm=[c for c,e in comps('n6/vent_marks.stl') if abs(c[0])<30]; print(K.round(1),np.round(vm,1).tolist())
s=1.0; U={}; X={}
def p(n,x,u): X[n]=np.array(x,float); U[n]=np.array(u,float)*s
for n,x,u in zip(('h1','h2','h3','g1','g2','g3'),G,((1582.5,880),(1731.5,895),(1877,910.5),(1573,1036.5),(1725,1052.5),(1874.5,1064))): p(n,x,u)
for n,x,u in zip(('fuel','speed','tach','temp'),D_,((696,379),(874,361.5),(1088,386),(1250,437))): p(n,x,u)
p('knob',K,(500,402)); vt=max(vm,key=lambda c:c[2]); vb=min(vm,key=lambda c:c[2]); p('v1',vt,(1795,474)); p('v0',vb,(1768,620))
names=list(X); XX=np.array([X[n] for n in names]); UU=np.array([U[n] for n in names])
def cam(q): return np.r_[q[:6],q[6],1024,576,q[7]]
best=None
for f0 in(1200,1600):
    for ey in((330,1750,880),(300,1900,950)):
        eye=np.array(ey,float); z=np.array([200,1100,740.])-eye; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(z,x); R0=Ro.from_matrix(np.array([x,y,z])).as_rotvec()
        w=np.array([1 for n in names])[:,None]
        r=least_squares(lambda q:np.r_[((proj(cam(q),XX)-UU)*w).ravel(),q[7]*30],np.r_[R0,eye,f0,0],x_scale=np.r_[[.05]*3,[20]*3,100,.05],loss='soft_l1',f_scale=6)
        if best is None or r.cost<best.cost: best=r
c=cam(best.x); print('f',c[6].round(0),'eye',c[3:6].round(0),'k',c[9].round(3))
for n,a,b in zip(names,proj(c,XX),UU): print(n,(a-b).round(1),end='  ')
pickle.dump(c,open('work/ov/sw_cam.pkl','wb'))
