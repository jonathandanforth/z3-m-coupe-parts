exec(open('swcam2.py').read().split("def res(q")[0].replace("O.append(('knob',K,(N_,535,N_,436)))",""))
# left vent: recess corners picked from the model's side vent silhouette: use its slot ends
m=trimesh.load('n6/side_vent_left.stl'); print('vent',m.bounds.round(1).tolist())
b=m.bounds
Lf=[('knob',K,(N_,535,N_,436))]
MODE=0
def cam(q): return np.r_[q[:6],q[6],1024+q[8],576+q[9],q[7]]
def res(q,full=0,left=1,kf=20,pf=.02):
    c=cam(q); out=[]; nm=[]
    for n,v,o in O+(Lf if left else []):
        h=proj(c,v); e=(h[:,0].min(),h[:,0].max(),h[:,1].min(),h[:,1].max())
        for k,(a,b_) in enumerate(zip(e,o)):
            if b_ is not None:
                w=1
                if n.startswith('heat') and not full: w=.4
                out.append((a-b_)*w); nm.append(n+'LRTB'[k])
    out+=list((proj(c,P2)-U2).ravel()); nm+=['v1x','v1y','v0x','v0y']
    return (nm,out) if full else np.r_[out,q[7]*kf,q[8:]*pf]
c0=pickle.load(open('work/ov/sw_cam.pkl','rb')); q0=np.r_[c0[:7],0,0,0]
for lab,kw in dict(noleft=dict(left=0,kf=1e4,pf=10),left_k0=dict(kf=1e4,pf=10),left_kfree=dict(kf=20,pf=10),left_all=dict(kf=20,pf=.03)).items():
    r=least_squares(lambda q:res(q,**kw),q0,x_scale=np.r_[[.05]*3,[20]*3,100,.05,50,50],loss='soft_l1',f_scale=4)
    nm,o=res(r.x,1); print('\n##',lab,'cost',round(r.cost),'f',r.x[6].round(),'eye',r.x[3:6].round(),'k pp',r.x[7:].round(3)); print('  '.join(f'{a} {b:.0f}' for a,b in zip(nm,o)))
    pickle.dump(cam(r.x),open(f'work/ov/sw_{lab}.pkl','wb'))
