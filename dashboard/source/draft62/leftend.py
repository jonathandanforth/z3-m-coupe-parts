from groups import *
def yawlean(n,g): pass
c,q,P,_=OUT['lvent']; idx=[]
# right face plane, mirrored
Rv=trimesh.load('n7/side_vent_right.stl'); N=Rv.face_normals; k=(N@np.array([np.sin(np.radians(-7.1)),np.cos(np.radians(-7.1)),.166]))>.985; ce=Rv.triangles_center[k]; w=Rv.area_faces[k]; pl=(ce*w[:,None]).sum(0)/w.sum(); n=np.array([.1236,.9786,.1642]); n/=np.linalg.norm(n); pl=pl*[-1,1,1]
m=trimesh.load('s0/side_vent_left.stl'); N0=m.face_normals; n0=np.array([np.sin(np.radians(13.6))*np.cos(np.radians(15.9)),np.cos(np.radians(13.6))*np.cos(np.radians(15.9)),np.sin(np.radians(15.9))]); k=N0@n0>.99; ce=m.triangles_center[k]; w=m.area_faces[k]; pl0=(ce*w[:,None]).sum(0)/w.sum()
R1,_=Ro.align_vectors([n,[0,0,1]],[n0,[0,0,1]],weights=[1,1e-3])
ob=[('bl','LVa'),('bl','LVb'),('bl','LS'),('dv','LS')]; mm=M('side_vent_left','driver_cover','switch_panel_left','light_switch','light_switch_rim')
mm=trimesh.util.concatenate([trimesh.load(f's0/{a}.stl') for a in('side_vent_left','driver_cover','switch_panel_left','light_switch','light_switch_rim')])
PP=[];U=[]
for k_,nm in ob:
    uv=np.array(O[k_][nm],float); l,_,_=mm.ray.intersects_location([C0[k_][3:6]],[ray(C0[k_],uv)[0]],multiple_hits=False); PP.append(l[0]); U.append(uv)
PP=np.array(PP); print(PP.round(0).tolist())
f=lambda t:np.r_[[ (proj(C1[k_],R1.apply(p-pl0)+pl+t)[0]-u)/(1.5 if k_=='dv' else 2.) for (k_,_),p,u in zip(ob,PP,U)],[[t@n/2.,0]],[t[:2]/60]].ravel()
s=least_squares(f,np.zeros(3)); t=s.x; print('t',t.round(1),'plane offset',round(t@n,1),'px',[(o,(proj(C1[o[0]],R1.apply(p-pl0)+pl+t)[0]-u).round(1).tolist()) for o,p,u in zip(ob,PP,U)])
L=lambda X:R1.apply(np.asarray(X)-pl0)+pl+t
print('left',L(m.vertices).min(0).round(),L(m.vertices).max(0).round(),'right mirrored',(Rv.bounds*[-1,1,1]).round().tolist())
# check: can the close-up photo's own camera be solved on it?
V=[(n_,P[i]) for i,n_ in enumerate(['LVa','LVb','LVd','LM1','LM0','LS'])]; X=L(np.array([p for _,p in V])); u=np.array([O['ta'][n_] for n_,_ in V],float); c0=C1['ta'].copy()
g=lambda q:np.r_[(proj(np.r_[q[:7],c0[7:]],X)-u).ravel()/2,(q[6]-1177)/60]
s2=least_squares(g,c0[:7],x_scale=[.05]*3+[20]*3+[60]); print('close-up camera f',s2.x[6].round(),'eye',s2.x[3:6].round(),'px',np.linalg.norm(g(s2.x)[:-1].reshape(-1,2)*2,axis=1).round(1))
a=trimesh.load('n7/window_outlet_right.stl').bounds.mean(0)*[-1,1,1]; b=trimesh.load('s0/window_outlet_left.stl').bounds.mean(0)
pickle.dump(dict(lvent=(R1.as_matrix(),pl0,pl+t),outl=(Ro.from_euler('z',1.0,degrees=True).as_matrix(),b,a),ta=np.r_[s2.x[:7],c0[7:]]),open('work/ov/left.pkl','wb')); print('outlet left moves',(a-b).round(1))
