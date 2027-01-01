exec(open('swc7.py').read().split("def cam(q)")[0].replace("def res(","def res_old("))
import bao as ba; from field import *; from ovl import ray
Ob=ba.O; _,_,C1,B1=pts(); 
for k in C1: C1[k]=C1[k].copy(); C1[k][3:6]+=OFF
g=pickle.load(open('work/ov/groups.pkl','rb')); LF=pickle.load(open('work/ov/left.pkl','rb'))
Pcl=g['cluster'][3]; obcl=[(k,n) for k,l in dict(dv='R1 R2 R3 R4 NL NR',ff='R4 R3 R2 AR').items() for n in l.split()]
cc=Pcl.mean(0)
# left group points already placed: bl LVa LVb LS, dv LS
exec(open('leftend.py').read().split("f=lambda t")[0].split("mm=trimesh.util")[1].join(["mm=trimesh.util",""])) if 0 else None
C0,_,_,_=pts(); 
for k in C0: C0[k]=C0[k].copy(); C0[k][3:6]+=OFF
mm=trimesh.util.concatenate([trimesh.load(f's0/{a}.stl') for a in('side_vent_left','driver_cover','switch_panel_left','light_switch','light_switch_rim')])
R1,a0,b0=LF['lvent']; obl=[('bl','LVa'),('bl','LVb'),('bl','LS'),('dv','LS')]; Pl=[]
for k,n in obl: l,_,_=mm.ray.intersects_location([C0[k][3:6]],[ray(C0[k],np.array(Ob[k][n],float))[0]],multiple_hits=False); Pl.append((l[0]-a0)@R1.T+b0)
Pl=np.array(Pl)
ex=trimesh.util.concatenate([trimesh.load(f's0/{a}.stl') for a in('instrument_cluster','cluster_face','cluster_rings','cluster_markings','cluster_needles')]); import turn
_o=[];_P=[]
for k,n in obcl:
    l,_,_=ex.ray.intersects_location([C0[k][3:6]],[ray(C0[k],np.array(Ob[k][n],float))[0]],multiple_hits=False)
    if len(l): _o.append((k,n)); _P.append(l[0])
obcl=_o; Pc=turn.T('cluster',np.array(_P)); print(obcl)
def Tc(X,t): X=np.asarray(X)-cc; R=Ro.from_euler('xz',[t[3],t[4]]).as_matrix(); return X@R.T+cc+t[:3]
def res(v,full=0):
    c=np.r_[v[:6],v[6],1024,576,v[7]]; t=v[8:13]; l=v[13:16]; out=[];nm=[]
    for n,V,o in O:
        X=Tc(V,t) if n in('fuel','speed','tach','temp') else V+l if n=='knob' else V
        h=proj(c,X); e=(h[:,0].min(),h[:,0].max(),h[:,1].min(),h[:,1].max())
        for k,(a,b) in enumerate(zip(e,o)):
            if b is not None: out.append((a-b)); nm.append(n+'LRTB'[k])
    out+=list((proj(c,P2)-U2).ravel()); nm+=['v1x','v1y','v0x','v0y']
    r=np.array(out)/2.5; X=Tc(Pc,t); e1=np.array([proj(C1[k],x)[0]-Ob[k][n] for (k,n),x in zip(obcl,X)]); e2=np.array([proj(C1[k],x+l)[0]-Ob[k][n] for (k,n),x in zip(obl,Pl)])
    if full: return dict(zip(nm,np.round(out,1))),e1.round(1).tolist(),e2.round(1).tolist()
    return np.r_[r,e1.ravel()/1.2,(e2/np.array([2,2,2,1.2])[:,None]).ravel(),v[7]*10,(v[6]-1550)/120,t[:3]/15,t[3:]/.03,(l@np.array([.1236,.9786,.1642]))/6,l/20]
c0=pickle.load(open('work/ov/sw_new.pkl','rb')); v0=np.r_[c0[:7],c0[9],np.zeros(8)]
s=least_squares(res,v0,x_scale=np.r_[[.05]*3,[20]*3,100,.05,[5]*3,[.02]*2,[5]*3],loss='soft_l1',f_scale=2); v=s.x; J=s.jac; sd=np.sqrt(np.diag(np.linalg.pinv(J.T@J)))
print('cam f',v[6].round(),'eye',v[3:6].round(),'k',v[7].round(3)); print('cluster shift',v[8:11].round(1),'+-',sd[8:11].round(1),'pitch yaw',np.degrees(v[11:13]).round(1),'left shift',v[13:16].round(1),'+-',sd[13:16].round(1)); [print(x) for x in res(v,1)]
pickle.dump(np.r_[v[:7],1024,576,v[7]],open('work/ov/sw_new.pkl','wb')); pickle.dump((cc,v[8:13],v[13:16]),open('work/ov/joint7.pkl','wb'))
