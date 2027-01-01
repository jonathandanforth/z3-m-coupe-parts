import sys,numpy as np,shapely,pickle
sys.stdout=open('/dev/null','w') if 0 else sys.stdout
from rect import *
from shapely.geometry import Polygon as SP,MultiPoint,Point
from scipy.interpolate import CubicSpline,PchipInterpolator as PC
S=lambda P,x0,y1,k:np.array([(x0+a/k,y1-b/k) for a,b in P],float)
side=dict(front=S([(462,1230),(452,1170),(432,1090),(412,1020),(385,930),(355,850),(318,765),(290,700),(255,630),(230,570),(212,510),(203,450),(205,400),(217,350),(240,300),(275,262),(320,228),(365,206),(410,200)],70,145,16),
 back=S([(990,1200),(1003,1130),(1030,1030),(1060,920),(1090,810),(1120,710),(1145,620),(1160,550),(1163,490),(1158,430),(1140,370),(1110,325),(1075,293),(1040,277)],70,145,16),
 cap=S([(480,195),(560,189),(640,189),(720,194),(800,204),(880,222),(950,245)],70,145,16),
 col=S([(245,480),(262,640),(280,830),(292,1000),(320,1055),(380,1100),(450,1140),(560,1165),(700,1180),(900,1188),(1100,1185),(1250,1170),(1400,1145),(1530,1115),(1620,1080),(1680,1030),(1700,970),(1705,800),(1720,600)],95,72,48),
 rim=S([(330,385),(450,412),(600,435),(800,447),(1000,447),(1150,440),(1300,425),(1450,405),(1600,378)],95,72,48))
front=dict(out=S([(478,1250),(462,1160),(440,1060),(415,960),(390,860),(365,760),(345,670),(330,580),(327,520),(332,460),(350,405),(380,360),(420,328),(1000,1250),(1015,1160),(1035,1060),(1062,960),(1092,860),(1125,760),(1150,680),(1170,590),(1177,520),(1175,460),(1160,400),(1130,345),(1085,300)],60,150,16),
 rim=S([(560,1348),(640,1358),(750,1362),(860,1360),(940,1348)],60,150,16),colb=S([(620,1596),(700,1606),(780,1606),(860,1597)],60,150,16),cols=S([(976,1420),(984,1370)],60,150,16),
 cap=S([(560,258),(640,234),(720,225),(800,226),(880,234),(960,252)],60,150,16))
below=dict(out=S([(600,136),(680,140),(780,165),(880,215),(950,275),(1040,420),(1075,510),(1098,610),(1105,700),(1098,800),(1080,900),(1040,1000),(990,1085),(930,1150),(850,1215),(760,1265),(670,1288),(600,1290),(400,1250),(320,1195),(240,1110),(180,1010),(140,900),(115,780),(110,680),(118,590),(140,500),(175,420),(330,232),(410,180),(500,148)],90,125,20),
 rim=S([(640,407),(760,425),(860,475),(940,560),(1000,680),(1018,790),(1000,900),(950,1010),(870,1100),(760,1160),(650,1178),(540,1160),(430,1105),(340,1020),(280,910),(257,790),(270,670),(320,560),(400,475),(510,420)],90,125,20))
FS=[1700,1900,2100,2300,2600]; CS={n:[] for n in('side','front','below')}
for f0 in FS:
    o=joint(['side','front','below'],f0=f0,sf=1.)
    for n in CS: CS[n].append(o[n]['C'])
CS={n:np.array(v) for n,v in CS.items()}; print({n:v.round(0).tolist() for n,v in CS.items()})
def cam(n,f): return np.array([np.interp(f,FS,CS[n][:,i]) for i in range(3)])
M=11; Z0=np.array([15.2,20,28,38,48,56,62,67,71,73.6,75.]); yF0=np.array([15.3,16,17.6,20.4,24,26.6,27.4,26.4,23.6,20,17]); yB0=np.array([15,15.5,17,20,23,25,25.4,24.4,22,19,17]); b0=np.array([14.9,15.2,16.2,18.4,20.8,22.4,22.8,22,20.2,18.2,16.8])
th=np.linspace(0,2*np.pi,48,endpoint=False)
def ring(z,yf,yb,b,p,tip): 
    c,s=np.cos(th),np.sin(th); e=2/p; y=np.where(c>0,yf,yb)*np.sign(c)*np.abs(c)**e; x=b*np.sign(s)*np.abs(s)**e; return np.c_[x,y,z+y*np.tan(tip)]
def rings(g):       # leather body
    z,yf,yb,b=g['z'],g['yf'],g['yb'],g['b']; t=np.r_[0,np.cumsum(np.hypot(np.diff(z),np.diff((yf+yb+2*b)/4)))]; u=np.linspace(0,t[-1],26); q=[CubicSpline(t,a)(u) for a in(z,yf,yb,b)]
    return [ring(*[a[i] for a in q],g['p'],g['tip']*S3((q[0][i]-20)/45)) for i in range(26)]
S3=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
def collar(g):
    o=[]
    for z,r in((15,g['Rt']),(8.5,(g['Rt']+g['Rb'])/2),(2.4,g['Rb']),(.9,g['Rb']-.75),(.15,g['Rb']-2.0),(0,g['Rb']-3.0)): o.append(np.c_[r*np.sin(th),r*np.cos(th),np.full(48,z)])
    return o
def dome(g):
    o=[]; R=rings(g)[-1]; c=R.mean(0); 
    for k in(0,.3,.55,.75,.9,1.): a=np.sqrt(max(0,1-k)) ; q=c+(R-c)*a*.985; q=q+[0,0,g['h']*k]; o.append(q)
    return o
def hull(L): return shapely.unary_union([MultiPoint(np.vstack([a,b])).convex_hull for a,b in zip(L,L[1:])])
def rot(rv): return Ro.from_rotvec(rv).as_matrix()
def shadow(P,C): return (C+(P-C)*(C[2]/(C[2]-P[:,2:])))[:,:2]
def pose_side(g,ps):       # lies on belly and collar: x_k up, y_k -> -X sheet, z_k -> +Y sheet
    X,Y,ang,rho=ps; B=np.array([[0,-1,0],[0,0,1],[1,0,0]],float)     # sheet = B @ knob
    R=rot([0,0,ang])@B@rot([0,0,rho]); A=np.vstack(rings(g)+collar(g)); Q=A@R.T; lo=[]     # tip so that it rests at two places
    ax=R@[0,0,1.]; n=np.cross([0,0,1.],ax)
    zc=A[:,2]; 
    f=lambda t:(lambda V:(V[zc<8].min()-V[zc>40].min()))((Q@rot(n*t).T)[:,2])
    a,b=-.3,.3
    fa=f(a)
    for _ in range(22):
        m=(a+b)/2; fm=f(m)
        if (fm>0)==(fa>0): a,fa=m,fm
        else: b=m
    R=rot(n*a)@R; h=-(A@R.T)[:,2].min(); return R,np.array([X,Y,h])
def pose_below(g,ps):
    X,Y,tx,ty,rz=ps; R=rot([0,0,rz])@rot([tx,ty,0])@np.array([[-1,0,0],[0,1,0],[0,0,-1.]]); A=np.vstack(dome(g)+rings(g)); return R,np.array([X,Y,-(A@R.T)[:,2].min()])
def pose_front(ps):         # seen from the back: y_k down into the sheet, z_k -> +Y sheet
    B=np.array([[1,0,0],[0,0,1],[0,-1,0]],float); return rot(ps[3:6])@B,np.array(ps[:3])
N=dict(z=M,yf=M,yb=M,b=M)
def unpack(v):
    g={}; i=0
    for k in('z','yf','yb','b'): g[k]=v[i:i+M]; i+=M
    for k in('p','tip','Rt','Rb','h','f'): g[k]=v[i]; i+=1
    g['f']*=1000; return g,v[i:i+4],v[i+4:i+9],v[i+9:i+15]
v0=np.r_[Z0,yF0,yB0,b0,2.15,.09,14.6,13.8,4.,2.2, 115,49,0,0, 121,86,0,0,0, 107,52,20,0,0,0]
sd=lambda G,P:np.where(shapely.contains(G,shapely.points(P)),1,-1)*shapely.distance(G.boundary,shapely.points(P))
def res(v,full=False):
    g,ps,pb,pf=unpack(v); L,Cc,Dm=rings(g),collar(g),dome(g); r={}
    R,t=pose_side(g,ps); C=cam('side',g['f']); T=lambda Q:[shadow(q@R.T+t,C) for q in Q]; GL,GC,GD=hull(T(L)),hull(T(Cc)),hull(T(Dm)); 
    r['side front']=sd(GL,side['front']); r['side back']=sd(GL,side['back']); r['side cap']=sd(shapely.union(GD,GL),side['cap']); r['side collar']=sd(GC,side['col']); u=T(Cc[:1])[0]; r['side rim']=sd(SP(u),side['rim'])
    R,t=pose_front(pf); C=cam('front',g['f']); GL,GC,GD=hull(T(L)),hull(T(Cc)),hull(T(Dm)); r['front out']=sd(GL,front['out']); r['front rim']=sd(SP(T(Cc[:1])[0]),front['rim']); r['front collar']=sd(GC,np.vstack([front['colb'],front['cols']])); r['front cap']=sd(shapely.union(GD,GL),front['cap'])
    R,t=pose_below(g,pb); C=cam('below',g['f']); GL=hull(T(L)); r['below out']=sd(GL,below['out']); r['below rim']=sd(SP(T(L[:1])[0]),below['rim'])
    if full: return r
    pr=[(g['f']-2200)/600,(g['p']-2.15)/.15,(g['h']-4)/1.5]+list(.25*(g['z']-Z0)/1.)+list(.5*np.diff(g['yf']-np.interp(g['z'],Z0,yF0),2))+list(.5*np.diff(g['yb']-np.interp(g['z'],Z0,yB0),2))+list(.5*np.diff(g['b']-np.interp(g['z'],Z0,b0),2))+[.5*(g['b'][-1]-b0[-1]),.5*(g['yf'][-1]-g['yb'][-1])]
    return np.r_[np.concatenate(list(r.values()))*2.5,np.array(pr)]
NR=S([(480,308),(540,309),(600,310),(700,312),(800,312),(900,311),(960,307)],60,150,16)
_res=res
def res(v,full=False):
    r=_res(v,full); g,ps,pb,pf=unpack(v); R,t=pose_front(pf); C=cam('front',g['f']); q=shadow(rings(g)[-1]@R.T+t,C); c_=rings(g)[-1].mean(0); q2=q[np.argsort(q[:,1])]
    P=SP(q); e=sd(P,NR); near=np.where(NR[:,1]<shadow(c_[None]@R.T+t,C)[0,1]+.5,0,2.)          # must be the arc towards the camera
    el=(R@[0,0,1.])[2]                                                                       # looked at from above: the head leans up to the camera
    if full: r['front cap rim']=e; return r
    return np.r_[r,e*2.5,near,max(0,.02-el)*200]
if __name__=='__main__':
    import time; t0=time.time(); res(v0); print('one',time.time()-t0)
    v1=np.load('v.npy').copy(); v1[-6:]=[105.5,52.3,20.,.25,0.,0.]
    s=least_squares(res,v1,x_scale=np.r_[np.ones(4*M),.1,.03,.5,.5,1,.2, 2,2,.05,.1, 2,2,.05,.05,.1, 2,2,5,.05,.05,.05],diff_step=1e-4,loss='soft_l1',f_scale=1.,max_nfev=60)
    v=s.x; g,ps,pb,pf=unpack(v); print('time',round(time.time()-t0),s.message); np.save('vup.npy',v)
    for k,a in res(v,1).items(): print(f'{k:14s} rms {np.sqrt((a**2).mean()):.2f} max {np.abs(a).max():.2f} mm')
    R,t=pose_front(pf); C=cam('front',g['f']); print('front pose',pf.round(3),'axis',(R@[0,0,1.]).round(3)); o=unpack(np.load('v.npy'))[0]
    for k in('z','yf','yb','b'): print(k,g[k].round(1).tolist(),'| before',o[k].round(1).tolist())
    print({k:(round(float(g[k]),3),round(float(o[k]),3)) for k in('p','tip','Rt','Rb','h','f')})
