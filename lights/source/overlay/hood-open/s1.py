import sys; sys.path[:0]=['work/oh','work/ov','work/w']
from c import *; import ov
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
PT=dict(c2a=((784.5,1198.5),(168,1059)),c2b=((804,1198),(174.5,1069)),c1a=((1107.5,1146),(366.4,1165.5)),c1b=((1123.7,1141),(380.4,1172.2)),
w2a=((857,1144.5),(235.5,1054.5)),w2b=((870.5,1143),(248,1056.7)),w2c=((879.3,1158),(240,1074.5)),w2d=((867.5,1160),(233,1071.8)),
w1a=((1127,1087),(436.4,1132.7)),w1b=((1140,1084.5),(449.5,1137.3)),w1c=((1147.5,1098.7),(444.5,1153.6)),w1d=((1136.7,1099.5),(435,1149)),
b1=((1133,1062.5),(444,1109)),g2r=((946,1173.7),(257,1110)),g2l=((851,1181),(205.5,1078)),g1r=((1194,1107.5),(464,1182.7)),g1l=((1133.7,1125),(402.7,1165.5)),apex=((996,1126),(340,1102.7)),
tl=((878,1309.5),(231,1212.4)),c3=((1308.7,1155),(604.5,1321)),h=((1270.5,1038),(568.5,1165.5)),s1=((1315,1031.7),(600,1180.5)),s2=((1341,1022.5),(664.5,1180)),r1=((996.5,1100),(331,1077)),r2=((1059,1092),(374.5,1100)))
for _k in ('tl','c3','s2'): PT.pop(_k)
p98,i98=flat('0698'); p18,i18=flat('0718')
M='m-coupe-master/for-other-threads-2026-12-30/'; v,f=ov.mesh(M+'front_bumper.stl')
q=p18.copy(); x0,y0,k=60,1000,3.; q[6]*=k; q[7]=(q[7]-x0)*k; q[8]=(q[8]-y0)*k; ID,Z,N=ov.render(q,[('b',v,f)],1000,900)
# rim beside the lamp: first bumper pixel going outward from the lamp, per row
R=[]
for r in range(150,840,8):
    row=ID[r,:600]; j=np.where(row>0)[0]; j=j[(j<330)]; 
    if not len(j): continue
    c=j.max(); 
    if c>200 and r<700: continue
    R.append(ov.back(q,Z,c-1,r))
R=np.array(R); print(R.round()[::8])
rim98=np.array([(626,1192),(640,1230),(660,1272),(680,1309),(702,1340),(722,1362)],float)
n=list(PT); A=np.array([PT[k][0] for k in n]); B=np.array([PT[k][1] for k in n]); sg=np.array([1.5]*len(n)); 
for k,s in (('apex',3),('r1',3),('r2',3)): sg[n.index(k)]=s
def dens(P,m=300):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,d[-1],m); return np.stack([np.interp(t,d,P[:,i]) for i in range(P.shape[1])],1)
K=cKDTree(dens(rim98)); Rr=R[(R[:,2]>522)]
def cam(t): c=p98.copy(); c[:3]=(Ro.from_rotvec(t[:3])*Ro.from_rotvec(p98[:3])).as_rotvec(); c[3:6]+=t[3:6]; c[6]+=t[6]; return c
def e(t,full=0):
    c=cam(t); X=t[7:].reshape(-1,3); a=(ov.proj(c,X)-A)/sg[:,None]; b=(ov.proj(p18,X)-B)/sg[:,None]; u=ov.proj(c,Rr); d,_=K.query(u); d=np.minimum(d,30)/1.5
    if full: return a*sg[:,None],b*sg[:,None],d*1.5
    return np.r_[a.ravel(),b.ravel(),d*.35,t[:3]/.02,t[3:6]/15,t[6]/25]
def tri(c,a,b):
    def ray(c,u): d=np.array([(u[0]-c[7])/c[6],(u[1]-c[8])/c[6],1])@Ro.from_rotvec(c[:3]).as_matrix(); return c[3:6],d/np.linalg.norm(d)
    (o1,d1),(o2,d2)=ray(c,a),ray(p18,b); s=np.linalg.lstsq(np.c_[d1,-d2],o2-o1,rcond=None)[0]; return (o1+d1*s[0]+o2+d2*s[1])/2
X0=np.array([tri(p98,a,b) for a,b in zip(A,B)]); print('with the given cameras'); 
for k,x in zip(n,X0): print(k,x.round(1),end='; ')
r=least_squares(e,np.r_[np.zeros(7),X0.ravel()],loss='soft_l1',x_scale=np.r_[[.01]*3,[10]*3,10,np.full(X0.size,10)]); a,b,d=e(r.x,1); c=cam(r.x); print('\nchange',r.x[:7].round(3),'cost',r.cost)
X=r.x[7:].reshape(-1,3)
for k,x,aa,bb in zip(n,X,a,b): print(k,x.round(1),'res',np.linalg.norm(aa).round(1),np.linalg.norm(bb).round(1))
print('rim',d.round(1)); np.save('c98.npy',c); np.save('X.npy',X)
