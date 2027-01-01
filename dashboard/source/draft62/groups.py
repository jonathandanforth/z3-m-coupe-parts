from field import *; import bao as ba,trimesh,os
from ovl import proj,ray
from scipy.optimize import least_squares
O=ba.O; C0,A,C1,B=pts()
for C in(C0,C1):
    for k in C: C[k]=C[k].copy(); C[k][3:6]+=OFF
M=lambda *n:trimesh.util.concatenate([trimesh.load(f'n6/{a}.stl') for a in n if os.path.exists(f'n6/{a}.stl')])
G=dict(
 vent=('center_vent dash_body driver_cover passenger_cover',dict(ff='VLm VRm VSL VSR',dv='VSR',bl='VLm VRm')),
 cluster=('instrument_cluster cluster_face cluster_rings cluster_markings cluster_needles',dict(dv='R1 R2 R3 R4 NL NR',ff='R4 R3 R2 AR',ri='R1 R2 R3 R4 AL_ AR')),
 lvent=('side_vent_left driver_cover switch_panel_left light_switch vent_wheels vent_marks light_switch_rim',dict(ta='LVa LVb LVd LM1 LM0 LS',bl='LVa LVb LS',dv='LS')),
 rvent=('side_vent_right passenger_cover vent_wheels vent_marks',dict(sj='SVa SVb SVc SVd SM1 SM0 SL1 SL2',qx='SVa SVb SVc SVd SM1 SM0 SL1 SL2',bl='SVa SVb SVc SVd',bd='SVa SVb SVc SVd')),
 glove=('glove_box glove_box_handle glove_box_lock dash_lower_end dash_lower_end_button passenger_cover glove_box_frame',dict(ff='GC GGT GK',sj='GC GGT GK HK1 HK2 GH GL0 GL1',qx='GC GGT GK HK1 HK2 GH GL0 GL1')),
 lid=('airbag_lid passenger_cover dash_body',dict(sj='AT1 AT2 AC1 AC2 TX',qx='AT1 AT2 AC1 AC2 TX',bl='AT2',ff='')),
 outr=('window_outlet_right passenger_cover',dict(sj='D1 D2 D3',qx='D1 D2 D3',bl='D2 D3',bd='D1 D2 D3')),
 outl=('window_outlet_left driver_cover',dict(ta='LD3',bd='LD1 LD2 LD3')))
OUT={}
for g,(parts,ob) in G.items():
    m=M(*parts.split()); P=[];K=[];U=[];nm=[]
    for k,l in ob.items():
        for n in l.split():
            uv=np.array(O[k][n],float); d=ray(C0[k],uv)[0]; loc,_,_=m.ray.intersects_location([C0[k][3:6]],[d],multiple_hits=False)
            if len(loc): P.append(loc[0]); K.append(k); U.append(uv); nm.append((k,n))
    P=np.array(P); c=P.mean(0); d0=np.array([np.linalg.norm(p-C1[k][3:6]) for p,k in zip(P,K)])
    med={}  # points whose old depth disagrees between photos are dropped
    good=[i for i in range(len(P))]
    def T(q,X): a=TH+q[0]; Y=X-c; R=Ro.from_euler('zyx',[-a,q[4],q[5]]).as_matrix(); return Y@R.T+rot(c[None])[0]+q[1:4]
    W=np.array([dict(bd=4.,bl=2.,ta=2.).get(k,1.5) for k in K])
    def res(q,full=False):
        Y=T(q,P); e=np.array([proj(C1[k],y)[0]-u for k,y,u in zip(K,Y,U)]); 
        return e if full else np.r_[(e/W[:,None]).ravel(),q[0]/.06,q[1:4]/20,q[4:6]/.02]
    s=least_squares(res,np.zeros(6),x_scale=[.02,5,5,5,.02,.02],loss='soft_l1'); q=s.x; e=np.linalg.norm(res(q,True),axis=1); e0=np.linalg.norm(res(np.zeros(6),True),axis=1); sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))
    print(g,'n',len(P),'turn total %.1f+-%.1f deg'%(np.degrees(TH+q[0]),np.degrees(sd[0])),'shift',q[1:4].round(1),'+-',sd[1:4].round(1),'tilt',np.degrees(q[4:]).round(1),'| px plain turn %.1f -> %.1f'%(np.sqrt((e0**2).mean()),np.sqrt((e**2).mean())),'worst',sorted(zip(e.round(1).tolist(),nm))[-3:])
    OUT[g]=(c,q,P,T(q,P))
pickle.dump({g:(c,q,P,Q) for g,(c,q,P,Q) in OUT.items()},open('work/ov/groups.pkl','wb'))
