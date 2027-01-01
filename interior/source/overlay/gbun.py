# several photos of one car at once: cameras free, body fixed, each group of parts may shift (and tip) as one block
from ov3 import *; from feat import D,comp; from fitcam import G,BC
from scipy.optimize import least_squares
MS={}
def ms(f,k):
    if f not in MS: MS[f]=pickle.load(open(f'work/w/d11/{f}.pkl','rb'))
    return MS[f][k]
def dense(m,h=15,n=20000):
    try: v,f=__import__('trimesh').remesh.subdivide_to_size(m.vertices,m.faces,h,max_iter=14)
    except Exception: v=np.array(m.vertices)
    return np.asarray(v)[::max(1,len(v)//n)]
SR,SL=ms('doors','Door window seal on the body, right'),ms('doors','Door window seal on the body, left')
MESH=dict(ring=('C',D['shifter_ring']),rim=('W',D['steering_wheel_rim']),fuel=('B',ms('outside-details','Fuel door')),mirL=('B',ms('outside-details','Outer mirror glass, left')),mirR=('B',ms('outside-details','Outer mirror glass, right')),barL=('B',ms('door-insides','Door window division bar, left')),barR=('B',ms('door-insides','Door window division bar, right')),sealL=('B',SL),sealR=('B',SR),beltL=('B',ms('rear-body','Rear side glass seal, left')),beltR=('B',ms('rear-body','Rear side glass seal, right')),gas=('P',D['gas_pedal']),foot=('P',D['foot_rest']),abag=('D',D['dash:airbag_lid']),cvent=('D',D['dash:center_vent']),lidc=('C',D['console_lid']),mirLb=('B',ms('doors','Outer mirror, left')),mirRb=('B',ms('doors','Outer mirror, right')))
VV={k:(g,dense(m)) for k,(g,m) in MESH.items()}
PT={k:('C',v) for k,v in G.items()}
PT.update(haz=('C',BC('hazard_switch')),wsL=('C',np.array([71,1357,488])),wsR=('C',np.array([-71,1357,488])),lidFL=('C',np.array([-6,1454,519.])),lidFR=('C',np.array([-85,1454,519.])),badge=('W',BC('steering_wheel_badge')),clutch=('P',BC('clutch_pedal_pad')),brake=('P',BC('brake_pedal_pad')),light=('D',BC('dash:light_switch_rim')),sventL=('D',BC('dash:side_vent_left')),cv=('D',BC('dash:center_vent')),st1L=('B',np.array([764,1941,618.])),st2L=('B',np.array([764,1941,592.])),st1R=('B',np.array([-764,1941,618.])),st2R=('B',np.array([-764,1941,592.])),seamL=('C',np.array([-4,1678.5,534.])),seamR=('C',np.array([-88,1678.5,534.])))
PIV=np.array([0,1300,550.])
def tr(o,P): # o: dx dy dz(cm) pitch
    a=o[3]; R=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); return (P-PIV)@R.T+PIV+np.asarray(o[:3])*10
class Prob:
    def __init__(s,obs,cams,groups='CDWP',fixed=(),tip='CD',sg=(8,8,8,.06),fs=.2,share=None,fsig=None): s.obs=obs; s.cams=cams; s.v=[v for v in obs if v not in fixed]; s.fixed=fixed; s.g=groups; s.tip=tip; s.sg=sg; s.fs=fs; s.share=share
    def cam(s,x,v):
        if v in s.fixed: return s.cams[v]
        k=s.v.index(v); q=x[7*k:7*k+7]; c=s.cams[v]; return Cam(q[:3],q[3:6]*100,np.exp(q[6])*c.f,c.W,c.H,c.cx,c.cy,0)
    def off(s,x):
        o={'B':np.zeros(4)}; n=7*len(s.v)
        for i,g in enumerate(s.g): q=x[n+4*i:n+4*i+4].copy(); q[3]=q[3]/10 if g in s.tip else 0; o[g]=q
        return o
    def terms(s,x):
        o=s.off(x); PP={k:tr(o[g],p) for k,(g,p) in PT.items() if g in o}; MM={}; out=[]
        for v in s.obs:
            c=s.cam(x,v)
            for t in s.obs[v]:
                n=t[0]
                if n in PP and len(t[1:])>=1 and not isinstance(t[1][0],tuple):
                    sg=t[2] if len(t)>2 else 4; e=c.pj(PP[n])[0]-np.array(t[1],float); out+=[(v,n,'u',e[0],sg),(v,n,'v',e[1],sg)]
                elif n in VV:
                    if n not in MM: MM[n]=tr(o[VV[n][0]],VV[n][1])
                    (d,u),*r=t[1:]; sg=r[0] if r else 4; bd=r[1] if len(r)>1 else None; d=np.array(d,float); d/=np.linalg.norm(d); w=MM[n]; z=(w-c.C)@c.R[2]; q=c.pj(w[z>80]); 
                    if len(q)==0: out.append((v,n,'far',500.,sg)); continue
                    if bd: a=np.abs((q-u)@np.array([-d[1],d[0]])); q=q[a<bd] if (a<bd).any() else q[a.argsort()[:3]]
                    out.append((v,n,str(tuple(t[1][0])),(q@d).max()-np.dot(u,d),sg))
        return out
    def solve(s,x0=None,ini=None,verbose=1):
        n=7*len(s.v); x=np.concatenate([np.r_[s.cams[v].rv,s.cams[v].C/100,0] for v in s.v]+[np.zeros(4*len(s.g))]) if x0 is None else x0
        c0=np.concatenate([s.cams[v].C/100 for v in s.v]) if s.v else np.zeros(0)
        def r(x):
            t=s.terms(x); e=np.array([a[3]/a[4] for a in t]); p=[]
            for k,v in enumerate(s.v): p+=[x[7*k+6]/s.fs]
            if s.share:
                for grp in s.share: f=[x[7*s.v.index(v)+6]+np.log(s.cams[v].f) for v in grp if v in s.v]; p+=list((np.array(f)-np.mean(f))/.02)
            pc=(np.concatenate([x[7*k+3:7*k+6] for k in range(len(s.v))])-c0)/8 if s.v else []
            q=x[n:].reshape(-1,4)/np.r_[s.sg[:3],s.sg[3]*10]; return np.r_[e,p,pc,q.ravel()]
        S=least_squares(r,x,loss='soft_l1',f_scale=1.5,x_scale='jac',max_nfev=200); s.x=S.x; J=S.jac; cov=np.linalg.pinv(J.T@J)*max(1,2*S.cost/len(S.fun)); s.sd=np.sqrt(np.diag(cov))
        if verbose:
            print('cost',round(S.cost,1),'n',len(S.fun),'nfev',S.nfev)
            for v in s.v: c=s.cam(S.x,v); t=[a for a in s.terms(S.x) if a[0]==v]; print(v,'eye',c.C.round(),'f',round(c.f),'rms',round(float(np.sqrt(np.mean([a[3]**2 for a in t]))),1),' '.join(f'{a[1]}{a[2]}{a[3]:.0f}' for a in t))
            for i,g in enumerate(s.g): q=S.x[n+4*i:n+4*i+4]; d=s.sd[n+4*i:n+4*i+4]; print('group',g,'mm',(q[:3]*10).round(1),'+-',(d[:3]*10).round(1),'tip deg',round(np.degrees(q[3]/10),2) if g in s.tip else '','+-',round(np.degrees(d[3]/10),2))
        return S.x
