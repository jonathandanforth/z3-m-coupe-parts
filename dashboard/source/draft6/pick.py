import trimesh,numpy as np
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk
s=list(trimesh.load('scan/stack.glb').geometry.values())[0]
def picker(d,c,h,W=1600,H=1300):
    d=np.array(d,float);d/=np.linalg.norm(d);r=np.cross([0,1,0],d);r/=np.linalg.norm(r);u=np.cross(d,r);c=np.array(c,float);px=h/H
    V=s.vertices-c;A=np.c_[V@r,V@u,V@d]/[px,-px,1]+[W/2,H/2,0];tri=A[s.faces]
    def f(x,y):
        p=np.array([x,y]);a,b,q=tri[:,0,:2],tri[:,1,:2],tri[:,2,:2];v0=b-a;v1=q-a;v2=p-a;D=v0[:,0]*v1[:,1]-v1[:,0]*v0[:,1]+1e-12;l1=(v2[:,0]*v1[:,1]-v1[:,0]*v2[:,1])/D;l2=(v0[:,0]*v2[:,1]-v2[:,0]*v0[:,1])/D;k=(l1>=0)&(l2>=0)&(l1+l2<=1);z=(tri[k,0,2]*(1-l1-l2)[k]+tri[k,1,2]*l1[k]+tri[k,2,2]*l2[k]).max();o=c+r*(x-W/2)*px+u*(H/2-y)*px+d*z;return np.array([-o[0],o[2],o[1]])*1000
    return f
f=picker((0,1,.12),(-.04,.2,-.03),.40)
L=dict(ringL=(628,640),ringR=(1088,580),ringF=(850,497),ringB=(915,1022),scrF1=(741,515),scrF2=(954,491),scrB1=(854,1017),scrB2=(977,1003),hz1=(972,1128),hz2=(1163,1108),hz3=(1172,1190),hz4=(985,1203),trimRL=(670,1107),trimRR=(1160,1060),trimFL=(540,330),trimFR=(1170,310))
G={k:f(*v) for k,v in L.items()}
c=np.array([-.03535,.3150,-.1766])  # replaced below
V=s.vertices;t=V[V[:,1]>.2];c=t.mean(0);q=t-c;n=np.linalg.svd(q[::20])[2][2];n*=np.sign(n[2])
g=picker(n,c,.36)
for k,v in dict(panTL=(432,285),panTR=(1192,298),panBL=(450,958),panBR=(1145,965)).items(): G[k]=g(*v)
h=picker(n,(c[0],.40,c[2]-.02),.11)
for k,v in dict(zero=(837,607),slotB=(837,562),gr1=(837,655),rid=(837,712),gr2=(837,762),panT=(837,800),winL=(300,540),winR=(1300,565)).items(): G[k]=h(*v)
hz=sum(G[f'hz{i}'] for i in(1,2,3,4))/4
ax=(G['panTL']+G['panTR'])/2-(G['trimRL']+G['trimRR'])/2; yaw=np.arctan2(ax[0],-ax[1]); print('yaw axis',np.degrees(yaw)); e=G['panTR']-G['panTL']; print('yaw edge',np.degrees(np.arctan2(e[1],-e[0])),'roll',np.degrees(np.arcsin(e[2]/np.linalg.norm(e))),'width',np.linalg.norm(e))
def R(a):return np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]])
y=np.arctan2(e[1],-e[0]); 
if __name__=='__main__':
  for a in(yaw,-yaw):
    M=R(a); q=M@ax; print(q)
  a=min((yaw,-yaw),key=lambda a:abs((R(a)@ax)[0])); M=R(a); T=np.array([-39,1429,482.])-M@hz
  for k,v in G.items(): print(k,(M@v+T).round(1))
  np.savez('scan/align.npz',R=M,T=T)
