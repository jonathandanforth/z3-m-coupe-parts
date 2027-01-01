exec(open('swcam.py').read().split("G=comps")[0])
def cv(f,off=0,mn=0):
    m=trimesh.load(f); m.merge_vertices(digits_vertex=4); return [c.vertices+off for c in m.split(only_watertight=False) if c.extents[0]>mn]
G=sorted(cv(I+'gauge_rings.stl',OFF,45),key=lambda v:(-round(v[:,2].mean()/40),-v[:,0].mean()))
D_=sorted(cv('n6/cluster_rings.stl',0,40),key=lambda v:-v[:,0].mean()); print(len(D_),[ (np.ptp(v,0)).round(1).tolist() for v in D_])
K=trimesh.load('n6/light_switch_rim.stl').vertices
vm=sorted([v.mean(0) for v in cv('n6/vent_marks.stl') if abs(v[:,0].mean())<30],key=lambda c:c[2])
O=[] # name, verts, what, px
N_=None
for n,v,(l,r,t,b) in zip(('heat1','heat2','heat3','clock','volt','oil'),G,((1511,1655,808,951),(1660,1803,823,967),(1807,1948,839,982),(1507,1639,970,1103),(1659,1791,985,1120),(1809,1940,998,N_))): O.append((n,v,(l,r,t,b)))
for n,v,q in zip(('fuel','speed','tach','temp'),D_,((634,758,317,N_),(768.5,N_,253,N_),(N_,1192.5,279,N_),(N_,1311,376,N_))): O.append((n,v,q))
O.append(('knob',K,(N_,535,N_,436)))
P2=np.array([vm[-1],vm[0]]); U2=np.array([(1795,474),(1768,620)],float)
def res(q,full=0):
    c=cam(q); out=[]; nm=[]
    for n,v,o in O:
        h=proj(c,v); e=(h[:,0].min(),h[:,0].max(),h[:,1].min(),h[:,1].max())
        for k,(a,b) in enumerate(zip(e,o)):
            if b is not None: out.append(a-b); nm.append(n+'LRTB'[k])
    out+=list((proj(c,P2)-U2).ravel()); nm+=['v1x','v1y','v0x','v0y']
    return (nm,out) if full else np.r_[out,q[7]*20]
def cam(q): return np.r_[q[:6],q[6],1024,576,q[7]]
c0=pickle.load(open('work/ov/sw_cam.pkl','rb'))
r=least_squares(res,np.r_[c0[:7],c0[9]],x_scale=np.r_[[.05]*3,[20]*3,100,.05],loss='soft_l1',f_scale=4)
print('f',r.x[6].round(),'eye',r.x[3:6].round(),'k',r.x[7].round(3)); nm,o=res(r.x,1); print('  '.join(f'{a} {b:.1f}' for a,b in zip(nm,o)))
J=r.jac; cv_=np.linalg.pinv(J.T@J)*9; print('sd eye (3px)',np.sqrt(np.diag(cv_))[3:7].round(1))
pickle.dump(cam(r.x),open('work/ov/sw_cam.pkl','wb'))
