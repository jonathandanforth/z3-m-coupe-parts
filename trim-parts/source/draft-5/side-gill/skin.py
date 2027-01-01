import trimesh,numpy as np
from scipy.optimize import least_squares
m=trimesh.load('project/w/n8/mgill.stl'); m.merge_vertices(); n=m.face_normals; c=m.triangles_center; a=m.area_faces
# outer skin: first hit from outside
ys,zs=np.meshgrid(np.arange(322,816,4.),np.arange(606,707,2.5),indexing='ij'); o=np.c_[np.full(ys.size,900.),ys.ravel(),zs.ravel()]
loc,ir,it=m.ray.intersects_location(o,np.tile([-1.,0,0],(len(o),1)),multiple_hits=False)
Y,Z,X=loc[:,1],loc[:,2],loc[:,0]; k=n[it][:,0]>.6; Y,Z,X=Y[k],Z[k],X[k]
def Bs(y,z):
    u=(np.asarray(y,float)-570)/250; w=(np.asarray(z,float)-657)/50; return np.stack([u**i*w**j for i in range(5) for j in range(6) if i+j<=6],-1)
W=np.ones(len(X))
for _ in range(25):
    Ck=np.linalg.lstsq(Bs(Y,Z)*W[:,None],X*W,rcond=None)[0]; r=X-Bs(Y,Z)@Ck; W=1/(1+(r/.25)**2)
S=lambda y,z:Bs(y,z)@Ck
if __name__=='__main__':
    print(len(X),'in',(abs(r)<.4).mean(),'rms in',r[abs(r)<.4].std()); 
    for y0 in(330,400,500,600,700,800): print(y0,[round(float(S(y0,z)),1) for z in range(606,708,10)])
    np.save('skinC.npy',Ck); K=abs(r)>1; print('out', [(round(a),round(b),round(d,1)) for a,b,d in zip(Y[K][::40],Z[K][::40],r[K][::40])])
    import cv2
    from ba import *
    z=np.load('ba.npy'); P=unpack(z)[0]
    use=[q for q in('B','C','D','fu','fl','ru','TL','BL','BR') if q in ix]
    def g(q,full=0):
        R=cv2.Rodrigues(q[:3])[0]; Q=np.exp(q[6])*P@R.T+q[3:6]*100; d=Q[:,0]-S(Q[:,1],Q[:,2]); return (Q,d) if full else np.r_[[d[ix[u]] for u in use],(Q[ix['C']][1]-818)/3,(Q[ix['D']][1]-811)/3,(Q[ix['D']][2]-708)/2,(Q[ix['C']][2]-609)/2,(Q[ix['B']][2]-604)/2]
    R0=np.array([[0,0,1.],[1,0,0],[0,1,0]]); r0=cv2.Rodrigues(R0)[0].ravel(); s=least_squares(g,np.r_[r0,(np.array([800,600,660])-P.mean(0)@R0.T)/100,0.]); Q,d=g(s.x,1); print('scale',np.exp(s.x[6]),'cost',s.cost,s.fun.round(1)); np.save('simi.npy',s.x)
    for k in pts: print(k,Q[ix[k]].round(1),'above skin',d[ix[k]].round(1))
