"""Edges of the side vent openings in the undeformed covers, matched to the outlines read from the photos -> work/ov/oedge.pkl (old points, new points)"""
import numpy as np,trimesh,cv2,pickle,vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from scipy.interpolate import interp1d
D='dashboard/stl/'
def loc(q):
    pd=vtk.vtkPolyData(); P=vtk.vtkPoints(); P.SetData(numpy_to_vtk(np.asarray(q.vertices).copy(),deep=1)); pd.SetPoints(P); c=np.c_[np.full(len(q.faces),3),q.faces].astype(np.int64).ravel(); ca=vtk.vtkCellArray(); ca.SetCells(len(q.faces),numpy_to_vtkIdTypeArray(c,deep=1)); pd.SetPolys(ca); O=vtk.vtkStaticCellLocator(); O.SetDataSet(pd); O.BuildLocator(); O.pd=pd; return O
def shoot(O,a,b):
    o=np.full((len(a),3),np.nan); t=vtk.reference(0.); x=[0,0,0]; pc=[0,0,0]; si=vtk.reference(0)
    for i in range(len(a)):
        if O.IntersectWithLine(a[i],b[i],1e-6,t,x,pc,si): o[i]=x
    return o
if 1: L,Rr=pickle.load(open('work/ov/vpose.pkl','rb')); A=[];B=[]
def corners(p):   # split a closed outline at its four corners, order TL TR BR BL
    c=p.mean(0); q=(p-c)/np.ptp(p,axis=0); return [int(np.argmax(q@np.array(s))) for s in((-1,1),(1,1),(1,-1),(-1,-1))]
def sides(p,m=14):
    i=corners(p); r=p-p.mean(0); t=np.roll(r,-1,0); a=(r[:,0]*t[:,1]-r[:,1]*t[:,0]).sum()
    if a>0: p=p[::-1]; i=corners(p)
    o=[]
    for k in range(4):
        s,e=i[k],i[(k+1)%4]; idx=np.arange(s,e+1 if e>s else e+len(p)+1)%len(p); g=p[idx]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(g,axis=0),axis=1))]; o.append((idx,d/d[-1]))
    return p,o
def new(side):
    if side=='left': P=[(-43.5,44),(54,44)]+[(83.6+15*np.sin(t),29+15*np.cos(t)) for t in np.linspace(0,np.pi/2,9)]+[(98.6,-33)]+[(90.6+8*np.cos(t),-33-8.5*np.sin(t)) for t in np.linspace(.2,np.pi/2,6)]+[(54,-48),(-43.5,-48)]; c,R=L[0],L[1]
    else: P=[(-60,42.7),(51.7,42.7),(51.7,-41),(-60,-41)]; c,R=Rr[0],Rr[1]
    P=np.array(P+[P[0]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return interp1d(d,P,axis=0)(np.linspace(0,d[-1],600,endpoint=False)),c,R
def main():
    for side,s,cov in(('left',1,'driver_cover'),('right',-1,'passenger_cover')):
        v=trimesh.load(D+f'side_vent_{side}.stl'); k=v.face_normals[:,1]>.6; N=(v.face_normals[k]*v.area_faces[k][:,None]).sum(0); N/=np.linalg.norm(N); u=np.cross([0,0,1],N); u/=np.linalg.norm(u); w=np.cross(N,u); h=v.vertices@N; F=v.vertices[h>h.max()-12]; c=F.mean(0)
        O=loc(trimesh.load(D+f'{cov}.stl')); g=np.arange(-110,110,1.); X,Y=np.meshgrid(g,g[::-1]); a=c+N*120+X.reshape(-1,1)*u+Y.reshape(-1,1)*w; H=shoot(O,a,a-N*175); free=np.isnan(H[:,0]).reshape(X.shape).astype('u1')
        n,l,st,_=cv2.connectedComponentsWithStats(free,connectivity=4); m=l[len(g)//2,len(g)//2]
        if m==0: m=max(range(1,n),key=lambda i:st[i][4] if st[i][0]>0 and st[i][1]>0 else 0)
        print(side,'open area',st[m],'grid',X.shape); k_,_=cv2.findContours((l==m).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k_=max(k_,key=len)[:,0]
        e=np.c_[g[k_[:,0]],g[::-1][k_[:,1]]]; e=e+(e-e.mean(0))/np.linalg.norm(e-e.mean(0),axis=1)[:,None]*2.; a=c+N*120+e[:,:1]*u+e[:,1:]*w; E=shoot(O,a,a-N*175); ok=~np.isnan(E[:,0]); e,E=e[ok],E[ok]; h=(E-c)@N; print('edge depth',np.percentile(h,[0,10,50,90,100]).round(1)); j=np.abs(h-np.median(h))<9; e,E=e[j],E[j]
        P,cn,R=new(side); eo=e.copy(); e,so=sides(e); E=E if np.allclose(eo,e) else E[::-1]; P,sn=sides(P); 
        for (i0,d0),(i1,d1) in zip(so,sn):
            for t in np.linspace(.04,.96,10): p=E[i0[np.argmin(abs(d0-t))]]; q=P[i1[np.argmin(abs(d1-t))]]; A.append(p); B.append(cn+q[0]*R[0]+q[1]*R[1]+5.*R[2])
    A_=np.array(A);B_=np.array(B); pickle.dump((A_,B_),open('work/ov/oedge.pkl','wb')); print(np.c_[A_,B_,np.linalg.norm(A_-B_,axis=1)][::5].round(0))

if __name__=='__main__': main()
