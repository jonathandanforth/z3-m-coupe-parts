"""shift of single parts against the owner's scan: point to plane, only faces that look up or forward and can be seen from outside"""
import sys,os,numpy as np,trimesh
from scipy.spatial import cKDTree
z=np.load('project/w/s2/car3.npz');S=trimesh.Trimesh(z['v'],z['f'],process=False);sp,fi=trimesh.sample.sample_surface(S,900000,seed=1);sn=S.face_normals[fi];T=cKDTree(sp)
D='project/w/d3/stl/';N='work/n51/'
def fit(n,rot=False,lim=28,it=25,box=None):
    f=N+n+'.stl' if os.path.exists(N+n+'.stl') else D+n+'.stl';m=trimesh.load(f);p,i=trimesh.sample.sample_surface(m,9000,seed=2);q=m.face_normals[i]
    k=(q@np.array((0,-.5,.86))>.25)
    if box is not None:k&=((p>=box[0])&(p<=box[1])).all(1)
    p,q=p[k],q[k];t=np.zeros(3);c=p.mean(0);a=0.
    for _ in range(it):
        ca,sa=np.cos(a),np.sin(a);R=np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]);P=(p-c)@R.T+c+t;Q=q@R.T;d,j=T.query(P,k=1);g=(d<lim)&((sn[j]*Q).sum(1)>.6);r=((sp[j]-P)*Q).sum(1);g&=abs(r)<max(3*np.median(abs(r[g])),4) if g.any() else g
        A=Q[g];w=1/(1+(r[g]/3)**2)
        if rot:A=np.c_[A,np.cross(P[g]-c,Q[g])[:,0]]
        H=(A*w[:,None]).T@A+np.diag([w.sum()*.01]*3+([w.sum()*20.] if rot else []));x=np.linalg.solve(H,(A*w[:,None]).T@r[g]);t+=x[:3]
        if rot:a+=x[3]
    return t,np.degrees(a),g.mean(),np.median(abs(r[g])),np.median(abs(((sp-0)[T.query(p)[1]]-p)[:,2]))
if __name__=='__main__':
    for n in sys.argv[1:]:
        t,a,g,r,_=fit(n);u,b,h,s,_=fit(n,True);print(f'{n:28s} move',t.round(1),'used %.2f left %.1f'%(g,r),'| with pitch',u.round(1),'%.1f deg left %.1f'%(b,s))
