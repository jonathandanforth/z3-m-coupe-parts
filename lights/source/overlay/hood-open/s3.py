s=open('work/oh/s1.py').read().split("x0,y0,k=60")[0]; s=s[:s.rfind('q=p18.copy()')]; exec(s)
from h2 import L0,F
E18=dict(low=[(102,1051),(97.3,1094.5),(97.3,1120),(120,1236),(140,1262.7),(159,1283.6),(180,1301),(200,1314.5),(220,1327),(251,1340)],fold=[(185.5,1134.5),(220,1155.5),(260,1177),(300,1196),(340,1212.7),(387,1231),(440,1260),(460,1274.5),(480,1296),(500,1321.8),(523.6,1360)])
E98=dict(low=[(1401,1253),(1350,1276),(1310,1292),(1290,1299)],out=[(642.5,1225),(660,1265),(680,1310),(700,1337.5),(722,1362.5)],fold=[(867.5,1240),(900,1235),(980,1226),(1000,1221),(1080,1206),(1140,1192.5),(1200,1177.5),(1250,1172.5),(1290,1177.5),(1310,1186),(1340,1207.5),(1365,1227.5),(1401,1253)])
o=np.array([L0.exterior.interpolate(t).coords[0] for t in np.arange(0,L0.length,1.)]); C3=np.c_[-o[:,0],F(o[:,0],o[:,1]),o[:,1]]
up=(o[:,1]>511.5)&(o[:,0]<704)&~((o[:,0]>640)&(o[:,1]<600)); fo=C3[up]+[0,.6,-.6]; lo=C3[~up]
n=list(PT); A=np.array([PT[k][0] for k in n]); B=np.array([PT[k][1] for k in n]); sg=np.full(len(n),1.5)
def dl(c,cur,pts): u=ov.proj(c,cur); return cKDTree(u).query(np.array(pts,float))[0]
def cam(p,t): c=p.copy(); c[:3]=(Ro.from_rotvec(t[:3])*Ro.from_rotvec(p[:3])).as_rotvec(); c[3:6]+=t[3:6]; return c
SF=float(sys.argv[1]) if len(sys.argv)>1 else 3.
def e(t,full=0):
    a,b=cam(p98,t[:6]),cam(p18,t[6:12]); X=t[12:].reshape(-1,3); ra=ov.proj(a,X)-A; rb=ov.proj(b,X)-B
    L=[dl(b,lo,E18['low'])/2,dl(b,fo,E18['fold'])/SF,dl(a,lo,E98['low'])/2,dl(a,lo,E98['out'])/2.5,dl(a,fo,E98['fold'])/SF]
    if full: return ra,rb,[l*k for l,k in zip(L,(2,SF,2,2.5,SF))]
    return np.r_[(ra/1.5).ravel(),(rb/1.5).ravel(),*L,t[:3]/.02,t[3:6]/15,t[6:9]/.015,t[9:12]/10]
def tri(c1,c2,a,b):
    def ray(c,u): d=np.array([(u[0]-c[7])/c[6],(u[1]-c[8])/c[6],1])@Ro.from_rotvec(c[:3]).as_matrix(); return c[3:6],d/np.linalg.norm(d)
    (o1,d1),(o2,d2)=ray(c1,a),ray(c2,b); s=np.linalg.lstsq(np.c_[d1,-d2],o2-o1,rcond=None)[0]; return (o1+d1*s[0]+o2+d2*s[1])/2
if __name__=='__main__':
    X0=np.array([tri(p98,p18,a,b) for a,b in zip(A,B)])
    r=least_squares(e,np.r_[np.zeros(12),X0.ravel()],loss='soft_l1',x_scale=np.r_[[.01]*3,[10]*3,[.01]*3,[10]*3,np.full(X0.size,10)],diff_step=1e-6); a,b,L=e(r.x,1); print('before',[l.round(0).tolist() for l in e(np.r_[np.zeros(12),X0.ravel()],1)[2]]); print('change 98',r.x[:6].round(3),'18',r.x[6:12].round(3),'cost',r.cost)
    for l,k in zip(L,('18 low','18 fold','98 low','98 out','98 fold')): print(k,l.round(1).tolist())
    X=r.x[12:].reshape(-1,3); J=r.jac; sd=np.sqrt(np.diag(np.linalg.pinv(J.T@J)))[12:].reshape(-1,3)
    for k,x,s_,aa,bb in zip(n,X,sd,a,b): print(k,x.round(1),'+-',s_.round(1),'res',np.linalg.norm(aa).round(1),np.linalg.norm(bb).round(1))
    np.savez('s3.npz',c98=cam(p98,r.x[:6]),c18=cam(p18,r.x[6:12]),X=X,n=n)
